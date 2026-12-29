#!/usr/bin/env python3
"""MiniDrone57: inventário USB e coleta MSP/CLI Betaflight somente leitura.

O modo padrão não abre portas seriais. A coleta exige porta explícita, identidade
USB correspondente, confirmação física do operador e confirmação da identidade.
MSP API_VERSION/FC_VARIANT são consultados antes de qualquer transição à CLI.
Somente comandos da allowlist de leitura são aceitos.

Adaptado de Scripts/microdrone_diagnostico_usb.py do projeto Microdrone
(mantido somente leitura); evidências são gravadas apenas no MiniDrone57.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

ROOT = Path(__file__).resolve().parents[1]
LOG_ROOT = ROOT / "Logs" / "USB"
MSP_API_VERSION = 1
MSP_FC_VARIANT = 2
MSP_FC_VERSION = 3
MSP_BOARD_INFO = 4
MSP_BUILD_INFO = 5
MSP_READ_COMMANDS = (
    MSP_API_VERSION, MSP_FC_VARIANT, MSP_FC_VERSION,
    MSP_BOARD_INFO, MSP_BUILD_INFO,
)
CLI_READONLY_COMMANDS = (
    "version", "status", "board_name", "manufacturer_id", "resource", "timer",
    "dma", "serial", "feature", "tasks", "profile", "rateprofile", "get",
    "dump all", "diff all", "flash_info",
)


def run_readonly(command: list[str], timeout: float = 10) -> dict[str, Any]:
    """Run a passive inventory command and preserve its complete output."""
    try:
        result = subprocess.run(
            command, capture_output=True, text=True, timeout=timeout,
            check=False,
        )
        return {
            "command": command, "returncode": result.returncode,
            "stdout": result.stdout, "stderr": result.stderr,
            "status": "success" if result.returncode == 0 else "failed",
        }
    except subprocess.TimeoutExpired as exc:
        return {
            "command": command, "status": "incomplete",
            "stdout": decode_output(exc.stdout), "stderr": decode_output(exc.stderr),
            "error": "timeout",
        }
    except (FileNotFoundError, OSError) as exc:
        return {"command": command, "status": "failed", "error": repr(exc)}


def decode_output(value: str | bytes | None) -> str:
    if value is None:
        return ""
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    return value


def serial_ports() -> list[str]:
    """Enumerate names only; this function never opens a serial device."""
    ports: set[str] = set()
    for pattern in ("ttyACM*", "ttyUSB*"):
        ports.update(str(path) for path in Path("/dev").glob(pattern))
    return sorted(ports)


def usb_identity(port: str) -> dict[str, Any]:
    """Resolve tty -> USB parent in sysfs without opening the device."""
    tty = Path(port).name
    device = Path("/sys/class/tty") / tty / "device"
    if not device.exists():
        return {"port": port, "associated": False, "error": "sysfs_tty_missing"}
    current = device.resolve()
    for candidate in (current, *current.parents):
        vendor = candidate / "idVendor"
        product = candidate / "idProduct"
        if vendor.is_file() and product.is_file():
            def read(name: str) -> str | None:
                p = candidate / name
                try:
                    return p.read_text(encoding="utf-8").strip() if p.is_file() else None
                except OSError:
                    return None
            return {
                "port": port, "associated": True,
                "vid": read("idVendor"), "pid": read("idProduct"),
                "manufacturer": read("manufacturer"), "product": read("product"),
                "serial": read("serial"), "sysfs_path": str(candidate),
            }
    return {"port": port, "associated": False, "sysfs_path": str(current),
            "error": "usb_parent_not_found"}


def query_udev(port: str) -> dict[str, Any]:
    """Query udev only for the selected tty; never export the complete database."""
    result = run_readonly(["udevadm", "info", "--query=property", "--name", port])
    properties: dict[str, str] = {}
    if result.get("status") == "success":
        for line in result.get("stdout", "").splitlines():
            if "=" in line:
                key, value = line.split("=", 1)
                properties[key] = value
    result["properties"] = properties
    return result


def inventory_payload(
    command_runner: Callable[[list[str]], dict[str, Any]] = run_readonly,
    port_finder: Callable[[], list[str]] = serial_ports,
    identity_lookup: Callable[[str], dict[str, Any]] = usb_identity,
    udev_lookup: Callable[[str], dict[str, Any]] = query_udev,
) -> dict[str, Any]:
    ports = []
    for port in port_finder():
        ports.append({
            "port": port,
            "usb_identity": identity_lookup(port),
            "udev": udev_lookup(port),
        })
    commands = [
        command_runner(["lsusb"]),
        command_runner(["lsusb", "-t"]),
    ]
    command_statuses = [item.get("status") for item in commands]
    inventory_status = (
        "failed" if "failed" in command_statuses
        else "incomplete" if "incomplete" in command_statuses
        else "success"
    )
    return {
        "captured_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "host": {"name": os.uname().nodename, "system": os.uname().sysname,
                 "release": os.uname().release, "machine": os.uname().machine},
        "serial_devices": ports,
        "commands": commands,
        "serial_ports_opened": False,
        "status": inventory_status,
        "device_status": "not_detected" if not ports else "enumerated_not_opened",
    }


def msp_request(command: int, payload: bytes = b"") -> bytes:
    if not 0 <= command <= 255 or len(payload) > 255:
        raise ValueError("MSPv1 command/payload fora do intervalo")
    checksum = len(payload) ^ command
    for byte in payload:
        checksum ^= byte
    return b"$M<" + bytes((len(payload), command)) + payload + bytes((checksum,))


def read_msp_response(connection: Any, deadline: float) -> dict[str, Any] | None:
    """Read one MSPv1 response using a monotonic deadline; tolerate leading noise."""
    buffer = bytearray()
    while time.monotonic() < deadline:
        chunk = connection.read(1)
        if not chunk:
            continue
        buffer.extend(chunk)
        if len(buffer) > 2048:
            del buffer[:-5]
        marker = buffer.find(b"$M")
        if marker < 0:
            continue
        if len(buffer) < marker + 3:
            continue
        direction = buffer[marker + 2:marker + 3]
        if direction not in (b">", b"!"):
            del buffer[:marker + 2]
            continue
        if len(buffer) < marker + 6:
            continue
        size = buffer[marker + 3]
        total = marker + 6 + size
        if len(buffer) < total:
            continue
        frame = bytes(buffer[marker:total])
        body = frame[3:-1]
        checksum = 0
        for byte in body:
            checksum ^= byte
        valid = checksum == frame[-1]
        return {
            "direction": direction.decode("ascii"),
            "size": size, "command": body[1] if len(body) > 1 else None,
            "payload_hex": body[2:].hex() if len(body) > 2 else "",
            "checksum_valid": valid, "raw_hex": frame.hex(),
            "status": "success" if valid and direction == b">" else "failed",
        }
    return None


def _msp_query(connection: Any, command: int, timeout: float) -> dict[str, Any]:
    connection.write(msp_request(command))
    connection.flush()
    response = read_msp_response(connection, time.monotonic() + timeout)
    if response is None:
        return {"command": command, "status": "incomplete", "error": "response_timeout"}
    response["requested_command"] = command
    if response.get("command") != command:
        response["status"] = "failed"
        response["error"] = "command_mismatch"
    return response


def msp_identity(connection: Any, timeout: float) -> dict[str, Any]:
    api = _msp_query(connection, MSP_API_VERSION, timeout)
    if api["status"] != "success":
        return {"detected": False, "status": api["status"], "api_version": api}

    queries = {"api_version": api}
    for command, name in (
        (MSP_FC_VARIANT, "fc_variant"),
        (MSP_FC_VERSION, "fc_version"),
        (MSP_BOARD_INFO, "board_info"),
        (MSP_BUILD_INFO, "build_info"),
    ):
        queries[name] = _msp_query(connection, command, timeout)

    variant_payload = bytes.fromhex(queries["fc_variant"].get("payload_hex", ""))
    version_payload = bytes.fromhex(queries["fc_version"].get("payload_hex", ""))
    board_payload = bytes.fromhex(queries["board_info"].get("payload_hex", ""))
    build_payload = bytes.fromhex(queries["build_info"].get("payload_hex", ""))
    api_payload = bytes.fromhex(api.get("payload_hex", ""))
    api_decoded = None
    if len(api_payload) >= 3:
        api_decoded = {"protocol": api_payload[0], "major": api_payload[1],
                       "minor": api_payload[2]}
    version_decoded = None
    if len(version_payload) >= 3:
        version_decoded = {"major": version_payload[0], "minor": version_payload[1],
                           "patch": version_payload[2]}
    build_decoded = {"raw": build_payload.decode("utf-8", errors="replace").rstrip("\x00")}
    if len(build_payload) >= 26:
        build_decoded.update({
            "date": build_payload[:11].decode("ascii", errors="replace"),
            "time": build_payload[11:19].decode("ascii", errors="replace"),
            "git_revision": build_payload[19:26].decode("ascii", errors="replace"),
        })
    def lp_string(offset: int) -> tuple[str, int]:
        if offset >= len(board_payload):
            return "", offset
        size = board_payload[offset]
        offset += 1
        value = board_payload[offset:offset + size].decode("utf-8", errors="replace")
        return value, offset + size

    board_identifier = board_payload[:4].decode("ascii", errors="replace")
    board_details: dict[str, Any] = {"board_identifier": board_identifier}
    if len(board_payload) >= 8:
        hardware_revision = int.from_bytes(board_payload[4:6], "little")
        board_details["hardware_revision"] = hardware_revision
        board_details["board_type"] = board_payload[6]
        board_details["target_capabilities"] = board_payload[7]
        target_name, offset = lp_string(8)
        board_name, offset = lp_string(offset)
        manufacturer_id, offset = lp_string(offset)
        board_details.update({
            "target_name": target_name,
            "board_name": board_name,
            "manufacturer_id": manufacturer_id,
        })
        if offset + 32 <= len(board_payload):
            signature = board_payload[offset:offset + 32]
            board_details["signature_present"] = any(signature)
    return {
        "detected": True,
        "status": "success" if variant_payload[:4] == b"BTFL" else "incomplete",
        "api_version": api_decoded,
        "fc_variant": variant_payload.decode("ascii", errors="replace"),
        "fc_version": version_decoded,
        **board_details,
        "build_info": build_decoded,
        "queries": queries,
    }


def is_cli_prompt(data: bytes) -> bool:
    # Betaflight CLI prompt is a final line containing '#'; require FC identity
    # via MSP first, so a generic shell prompt cannot authorize commands.
    return bool(re.search(rb"(?:^|[\r\n])#\s*$", data))


def read_until_prompt(connection: Any, timeout: float) -> tuple[bytes, bool]:
    deadline = time.monotonic() + timeout
    data = bytearray()
    while time.monotonic() < deadline:
        chunk = connection.read(256)
        if chunk:
            data.extend(chunk)
            if is_cli_prompt(bytes(data)):
                return bytes(data), True
    return bytes(data), False


def validate_expected_identity(identity: dict[str, Any], expected_vid_pid: str,
                               expected_serial: str | None) -> tuple[bool, str]:
    expected = expected_vid_pid.lower().replace(":", "")
    actual = (str(identity.get("vid", "")) + str(identity.get("pid", ""))).lower()
    if not identity.get("associated"):
        return False, "tty_without_associated_usb_device"
    if actual != expected:
        return False, "usb_vid_pid_mismatch"
    if expected_serial and identity.get("serial") != expected_serial:
        return False, "usb_serial_mismatch"
    return True, "identity_match"


def capture_cli(
    port: str,
    expected_vid_pid: str,
    *,
    expected_serial: str | None = None,
    confirm_physical_safety: bool = False,
    confirm_device_identity: bool = False,
    serial_factory: Callable[..., Any] | None = None,
    identity_lookup: Callable[[str], dict[str, Any]] = usb_identity,
    udev_lookup: Callable[[str], dict[str, Any]] = query_udev,
    msp_timeout: float = 1.0,
    prompt_timeout: float = 2.0,
    command_timeout: float = 8.0,
) -> dict[str, Any]:
    result: dict[str, Any] = {
        "port": port, "status": "failed", "opened": False,
        "commands": [], "partial_capture_preserved": True,
        "safety": {
            "no_configuration_or_write_commands": True,
            "no_save_defaults_flash_reboot_dfu_or_swd": True,
            "physical_safety_confirmed": confirm_physical_safety,
            "device_identity_confirmed": confirm_device_identity,
        },
    }
    if not confirm_physical_safety or not confirm_device_identity:
        result["error"] = "explicit_safety_and_identity_confirmation_required"
        return result
    if not re.fullmatch(r"[0-9a-fA-F]{4}:[0-9a-fA-F]{4}", expected_vid_pid):
        result["error"] = "expected_vid_pid_must_be_four_hex_digits_colon_four_hex_digits"
        return result

    identity = identity_lookup(port)
    udev = udev_lookup(port)
    result["usb_identity"] = identity
    result["udev"] = udev
    matches, reason = validate_expected_identity(identity, expected_vid_pid, expected_serial)
    result["identity_validation"] = {"status": "success" if matches else "failed",
                                     "reason": reason}
    if not matches:
        result["error"] = "device_identity_not_validated"
        return result

    if serial_factory is None:
        try:
            import serial  # type: ignore[import-not-found]
        except ImportError as exc:
            result["error"] = "pyserial_unavailable"
            result["detail"] = str(exc)
            return result
        serial_factory = serial.Serial

    connection = None
    try:
        # Keep modem-control lines disabled to avoid reset/boot-mode side effects.
        # Construct closed, set modem-control lines before opening, and only
        # then attach the already-validated path. PySerial doesn't accept dtr/rts
        # as constructor keywords; passing port here would open too early.
        connection = serial_factory(
            port=None, baudrate=115200, timeout=0.1, write_timeout=2,
            dsrdtr=False, rtscts=False,
        )
        connection.dtr = False
        connection.rts = False
        connection.port = port
        connection.open()
        result["opened"] = True
        result["msp"] = msp_identity(connection, msp_timeout)
        if not result["msp"].get("detected"):
            result["status"] = "incomplete"
            result["error"] = "MSP_API_VERSION_not_confirmed; CLI_not_entered"
            return result
        if result["msp"].get("fc_variant") != "BTFL":
            result["status"] = "failed"
            result["error"] = "MSP_variant_is_not_Betaflight; CLI_not_entered"
            return result

        # '#' only requests the CLI prompt; no query is sent until the verified
        # Betaflight prompt is observed. MSP already confirmed the FC identity.
        connection.write(b"#\n")
        connection.flush()
        prompt_bytes, prompt_seen = read_until_prompt(connection, prompt_timeout)
        result["cli_prompt"] = {
            "verified": prompt_seen,
            "output": prompt_bytes.decode("utf-8", errors="replace"),
        }
        if not prompt_seen:
            result["status"] = "incomplete"
            result["error"] = "Betaflight_CLI_prompt_not_detected;_no_queries_sent"
            return result

        for command in CLI_READONLY_COMMANDS:
            if command not in CLI_READONLY_COMMANDS:
                raise AssertionError("CLI allowlist violation")
            connection.write(command.encode("ascii") + b"\n")
            connection.flush()
            data, complete = read_until_prompt(
                connection, command_timeout * (4 if command == "dump all" else 1)
            )
            item = {
                "command": command,
                "output": data.decode("utf-8", errors="replace"),
                "status": "success" if complete else "incomplete",
                "terminator_prompt_seen": complete,
            }
            result["commands"].append(item)
            if not complete:
                result["status"] = "incomplete"
                result["error"] = f"incomplete_response:{command}"
                return result
            if "###ERROR IN " in item["output"]:
                item["semantic_status"] = "warning"
                if "NO CONFIG FOUND" in item["output"]:
                    item["warning_code"] = "custom_defaults_not_found"
                    warning = (
                        "NO_CONFIG_FOUND denotes absent compiled custom defaults, "
                        "not necessarily a missing saved configuration."
                    )
                    result["custom_defaults_status"] = "not_found"
                else:
                    item["warning_code"] = "cli_reported_error"
                    warning = "CLI returned an explicit command error; inspect the preserved response."
                item["warnings"] = [warning]
                result.setdefault("warnings", []).append({
                    "command": command,
                    "code": item["warning_code"],
                    "message": warning,
                })
            elif command == "version" and "config: YES" in item["output"]:
                result["custom_defaults_status"] = "found"
        result["status"] = "success"
        return result
    except Exception as exc:  # preserve partial transcript for serial/OS errors
        result["status"] = "failed" if not result["commands"] else "incomplete"
        result["error"] = "serial_or_protocol_exception"
        result["exception_type"] = type(exc).__name__
        result["exception"] = str(exc)
        return result
    finally:
        if connection is not None:
            try:
                connection.close()
            except Exception as exc:
                result.setdefault("close_error", repr(exc))


def write_evidence(payload: dict[str, Any], log_root: Path = LOG_ROOT) -> dict[str, str]:
    """Create unique evidence and sidecar with O_EXCL; never overwrite a capture."""
    log_root.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")
    stem = f"diagnostico-usb-{stamp}-{time.time_ns()}"
    raw = (json.dumps(payload, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    for suffix in range(100):
        candidate = log_root / f"{stem}-{suffix:02d}.json"
        try:
            fd = os.open(candidate, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        except FileExistsError:
            continue
        with os.fdopen(fd, "wb") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        digest = hashlib.sha256(raw).hexdigest()
        sidecar = candidate.with_suffix(".sha256")
        sidecar_data = f"{digest}  {candidate.name}\n".encode("ascii")
        try:
            side_fd = os.open(sidecar, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        except FileExistsError as exc:
            # Keep the JSON evidence; report inability to produce a sidecar.
            return {"log": str(candidate), "sha256": digest,
                    "sidecar_error": repr(exc)}
        with os.fdopen(side_fd, "wb") as stream:
            stream.write(sidecar_data)
            stream.flush()
            os.fsync(stream.fileno())
        return {"log": str(candidate), "sha256": digest, "sidecar": str(sidecar)}
    raise FileExistsError("não foi possível alocar um nome de evidência exclusivo")


def main(
    argv: list[str] | None = None,
    *,
    log_root: Path = LOG_ROOT,
    command_runner: Callable[[list[str]], dict[str, Any]] = run_readonly,
    port_finder: Callable[[], list[str]] = serial_ports,
    identity_lookup: Callable[[str], dict[str, Any]] = usb_identity,
    udev_lookup: Callable[[str], dict[str, Any]] = query_udev,
    serial_factory: Callable[..., Any] | None = None,
) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli-readonly", metavar="PORT",
                        help="consulta MSP/CLI somente na porta explicitamente identificada")
    parser.add_argument("--expected-vid-pid", metavar="VVVV:PPPP",
                        help="VID:PID esperado, obrigatório para abrir porta")
    parser.add_argument("--expected-serial", help="número serial USB esperado (opcional)")
    parser.add_argument("--confirm-physical-safety", action="store_true",
                        help="confirma hélices removidas, bateria desconectada e alimentação USB segura")
    parser.add_argument("--confirm-device-identity", action="store_true",
                        help="confirma que VID:PID/serial e porta correspondem à controladora")
    args = parser.parse_args(argv)
    if args.cli_readonly and not args.expected_vid_pid:
        parser.error("--cli-readonly exige --expected-vid-pid")
    if args.expected_serial and not args.cli_readonly:
        parser.error("--expected-serial requer --cli-readonly")

    payload = inventory_payload(command_runner, port_finder, identity_lookup, udev_lookup)
    payload["cli_mode"] = "not_requested"
    if args.cli_readonly:
        payload["cli_mode"] = "explicit_readonly"
        payload["cli"] = capture_cli(
            args.cli_readonly, args.expected_vid_pid,
            expected_serial=args.expected_serial,
            confirm_physical_safety=args.confirm_physical_safety,
            confirm_device_identity=args.confirm_device_identity,
            serial_factory=serial_factory,
            identity_lookup=identity_lookup, udev_lookup=udev_lookup,
        )
        payload["status"] = payload["cli"]["status"]
        payload["device_status"] = "queried" if payload["cli"]["status"] == "success" else "query_failed_or_incomplete"
        payload["serial_ports_opened"] = bool(payload["cli"].get("opened"))

    evidence = write_evidence(payload, log_root)
    print(json.dumps({**evidence, "status": payload["status"],
                      "device_status": payload["device_status"],
                      "serial_ports_opened": bool(args.cli_readonly)},
                     ensure_ascii=False, indent=2))
    return 0 if payload["status"] == "success" else 1


if __name__ == "__main__":
    raise SystemExit(main())
