#!/usr/bin/env python3
"""Aplicação/reversão restrita MD57-FC-004 com backup e verificação pós-save.

Sem --apply e as confirmações de identidade/segurança, nenhuma escrita ocorre.
Não envia MSP, defaults, firmware, DFU, ARM ou comandos de motor.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / "Configuracoes/Original/20261202T035443Z-PreFC004/dump-all-pre.txt"
BASELINE_SHA256 = "151feac0677f0fda2c5f09080557fe3e5dbe3a947e9f0f5a1d1f98f17f8e98ce"
APPLY_FILE = ROOT / "Configuracoes/Aplicacao/MD57-FC-004-aplicacao.cli"
REVERT_FILE = ROOT / "Configuracoes/Reversao/MD57-FC-004-reversao.cli"
LOG_ROOT = ROOT / "Logs/Configuracao"
VERIFY_ROOT = ROOT / "Configuracoes/Verificacao"
EXPECTED_USB = ("0483", "5740", "0x8000000")
EXPECTED_MCU = "004600663431500e20393556"
PROMPT = re.compile(rb"(?:^|[\r\n])#\s*$")
KNOWN_ERRORS = {
    "version": "###ERROR IN version: NO CONFIG FOUND####",
    "dump all": "###ERROR IN dump: NO CONFIG FOUND###",
    "diff all": "###ERROR IN diff: NO CONFIG FOUND###",
}

PID_FIELDS = {
    "p_roll": (0, 250), "i_roll": (0, 250), "d_roll": (0, 250),
    "f_roll": (0, 1000), "d_min_roll": (0, 250),
    "p_pitch": (0, 250), "i_pitch": (0, 250), "d_pitch": (0, 250),
    "f_pitch": (0, 1000), "d_min_pitch": (0, 250),
    "p_yaw": (0, 250), "i_yaw": (0, 250), "d_yaw": (0, 250),
    "f_yaw": (0, 1000), "level_limit": (10, 90),
}
RATE_FIELDS = {
    "roll_rc_rate": (1, 200), "pitch_rc_rate": (1, 200),
    "yaw_rc_rate": (1, 200), "roll_expo": (0, 100),
    "pitch_expo": (0, 100), "yaw_expo": (0, 100),
    "roll_srate": (0, 200), "pitch_srate": (0, 200),
    "yaw_srate": (0, 200), "throttle_limit_percent": (25, 100),
}
APPLY_VALUES: dict[str, str] = {
    "global.motor_pwm_protocol": "BRUSHED",
    "global.motor_pwm_rate": "16000",
    "global.feature:TELEMETRY": "ON",
    "profile 1.profile_name": "MD57STB",
    "profile 1.p_roll": "40", "profile 1.i_roll": "80",
    "profile 1.d_roll": "30", "profile 1.f_roll": "80",
    "profile 1.d_min_roll": "22", "profile 1.p_pitch": "42",
    "profile 1.i_pitch": "84", "profile 1.d_pitch": "34",
    "profile 1.f_pitch": "85", "profile 1.d_min_pitch": "25",
    "profile 1.p_yaw": "45", "profile 1.i_yaw": "80",
    "profile 1.d_yaw": "0", "profile 1.f_yaw": "80",
    "profile 1.level_limit": "30",
    "profile 2.profile_name": "MD57REF",
    "profile 3.profile_name": "MD57EXP",
    "profile 3.p_roll": "45", "profile 3.i_roll": "80",
    "profile 3.d_roll": "35", "profile 3.f_roll": "100",
    "profile 3.d_min_roll": "26", "profile 3.p_pitch": "47",
    "profile 3.i_pitch": "84", "profile 3.d_pitch": "40",
    "profile 3.f_pitch": "105", "profile 3.d_min_pitch": "30",
    "profile 3.p_yaw": "45", "profile 3.i_yaw": "80",
    "profile 3.d_yaw": "0", "profile 3.f_yaw": "100",
    "profile 3.level_limit": "35",
    "rateprofile 1.rateprofile_name": "INDOOR",
    "rateprofile 1.rates_type": "ACTUAL",
    "rateprofile 1.roll_rc_rate": "15",
    "rateprofile 1.pitch_rc_rate": "15",
    "rateprofile 1.yaw_rc_rate": "17",
    "rateprofile 1.roll_expo": "30",
    "rateprofile 1.pitch_expo": "30",
    "rateprofile 1.yaw_expo": "30",
    "rateprofile 1.roll_srate": "30",
    "rateprofile 1.pitch_srate": "30",
    "rateprofile 1.yaw_srate": "35",
    "rateprofile 1.throttle_limit_type": "OFF",
    "rateprofile 1.throttle_limit_percent": "100",
    "rateprofile 2.rateprofile_name": "NORMAL",
    "rateprofile 3.rateprofile_name": "ECONOMIA",
    "rateprofile 3.throttle_limit_type": "SCALE",
    "rateprofile 3.throttle_limit_percent": "85",
    "__selected_profile": "1",
    "__selected_rateprofile": "1",
}
APPLY_ALLOWED = {
    "set motor_pwm_protocol = BRUSHED", "set motor_pwm_rate = 16000",
    "feature TELEMETRY", "profile 1", "set profile_name = MD57STB",
    "set p_roll = 40", "set i_roll = 80", "set d_roll = 30",
    "set f_roll = 80", "set d_min_roll = 22", "set p_pitch = 42",
    "set i_pitch = 84", "set d_pitch = 34", "set f_pitch = 85",
    "set d_min_pitch = 25", "set p_yaw = 45", "set i_yaw = 80",
    "set d_yaw = 0", "set f_yaw = 80", "set level_limit = 30",
    "profile 2", "set profile_name = MD57REF", "profile 3",
    "set profile_name = MD57EXP", "set p_roll = 45", "set i_roll = 80",
    "set d_roll = 35", "set f_roll = 100", "set d_min_roll = 26",
    "set p_pitch = 47", "set i_pitch = 84", "set d_pitch = 40",
    "set f_pitch = 105", "set d_min_pitch = 30", "set p_yaw = 45",
    "set d_yaw = 0", "set f_yaw = 100", "set level_limit = 35",
    "rateprofile 1", "set rateprofile_name = INDOOR",
    "set rates_type = ACTUAL", "set roll_rc_rate = 15",
    "set pitch_rc_rate = 15", "set yaw_rc_rate = 17",
    "set roll_expo = 30", "set pitch_expo = 30", "set yaw_expo = 30",
    "set roll_srate = 30", "set pitch_srate = 30", "set yaw_srate = 35",
    "set throttle_limit_type = OFF", "set throttle_limit_percent = 100",
    "rateprofile 2", "set rateprofile_name = NORMAL", "rateprofile 3",
    "set rateprofile_name = ECONOMIA", "set throttle_limit_type = SCALE",
    "set throttle_limit_percent = 85", "profile 1", "rateprofile 1", "save",
}
REVERT_ALLOWED = {
    "set motor_pwm_protocol = BRUSHED", "set motor_pwm_rate = 480",
    "feature -TELEMETRY", "profile 1", "set profile_name = -",
    "set p_roll = 45", "set i_roll = 80", "set d_roll = 40",
    "set f_roll = 120", "set d_min_roll = 30", "set p_pitch = 47",
    "set i_pitch = 84", "set d_pitch = 46", "set f_pitch = 125",
    "set d_min_pitch = 34", "set p_yaw = 45", "set i_yaw = 80",
    "set d_yaw = 0", "set f_yaw = 120", "set level_limit = 55",
    "profile 2", "profile 3", "rateprofile 1", "set rateprofile_name = -",
    "set rates_type = ACTUAL", "set roll_rc_rate = 7",
    "set pitch_rc_rate = 7", "set yaw_rc_rate = 7",
    "set roll_expo = 0", "set pitch_expo = 0", "set yaw_expo = 0",
    "set roll_srate = 67", "set pitch_srate = 67", "set yaw_srate = 67",
    "set throttle_limit_type = OFF", "set throttle_limit_percent = 100",
    "rateprofile 2", "rateprofile 3", "profile 0", "rateprofile 0", "save",
}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def usb_identity(port: str) -> dict[str, str]:
    tty = Path(port).resolve().name
    device = (Path("/sys/class/tty") / tty / "device").resolve()
    for parent in (device, *device.parents):
        if (parent / "idVendor").is_file() and (parent / "idProduct").is_file():
            return {
                key: (parent / field).read_text(encoding="utf-8").strip()
                for key, field in (
                    ("vid", "idVendor"), ("pid", "idProduct"),
                    ("serial", "serial"), ("product", "product"),
                )
            }
    raise RuntimeError("USB identity unavailable in sysfs")


def read_prompt(connection: Any, timeout: float = 5.0) -> bytes:
    deadline = time.monotonic() + timeout
    data = bytearray()
    while time.monotonic() < deadline:
        chunk = connection.read(256)
        if chunk:
            data.extend(chunk)
            if PROMPT.search(data):
                return bytes(data)
    raise TimeoutError("Betaflight CLI prompt not detected")


def cli_command(connection: Any, text: str, timeout: float = 8.0) -> str:
    connection.write(text.encode("ascii") + b"\n")
    connection.flush()
    response = read_prompt(connection, timeout).decode("utf-8", errors="replace")
    known = KNOWN_ERRORS.get(text)
    errors = re.findall(r"(?m)^###ERROR[^\r\n]*", response)
    if errors and not (known and all(error.startswith(known) for error in errors)):
        raise RuntimeError(f"CLI error on {text!r}: {errors!r}")
    return response


def capture_cli(connection: Any) -> dict[str, str]:
    # '#' enters CLI only; it does not alter or persist configuration.
    connection.write(b"#\n")
    connection.flush()
    entry = read_prompt(connection).decode("utf-8", errors="replace")
    return {
        "cli-entry": entry,
        "version": cli_command(connection, "version"),
        "dump all": cli_command(connection, "dump all", 40),
        "diff all": cli_command(connection, "diff all", 40),
    }


def semantic(text: str) -> dict[str, Any]:
    values: dict[str, str] = {}
    features: dict[str, str] = {}
    commands: Counter[str] = Counter()
    section = "global"
    selected_profile: str | None = None
    selected_rateprofile: str | None = None
    for raw in text.replace("\r", "").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or line.startswith("//"):
            continue
        if match := re.fullmatch(r"profile\s+(\d+)", line):
            section = f"profile {match.group(1)}"
            selected_profile = match.group(1)
            continue
        if match := re.fullmatch(r"rateprofile\s+(\d+)", line):
            section = f"rateprofile {match.group(1)}"
            selected_rateprofile = match.group(1)
            continue
        if line == "batch start" or line == "save":
            continue
        if line.startswith("set "):
            match = re.fullmatch(r"set\s+([^=\s]+)\s*=\s*(.*?)\s*", line)
            if match:
                values[f"{section}.{match.group(1)}"] = match.group(2)
            continue
        if line.startswith("feature "):
            feature = line.split(None, 1)[1]
            enabled = not feature.startswith("-")
            name = feature[1:] if feature.startswith("-") else feature
            features[f"global.feature:{name}"] = "ON" if enabled else "OFF"
            continue
        commands[line] += 1
    values.update(features)
    values["__selected_profile"] = selected_profile or ""
    values["__selected_rateprofile"] = selected_rateprofile or ""
    return {"values": values, "commands": commands}


def semantic_differences(before: dict[str, Any], after: dict[str, Any]) -> tuple[set[str], Counter[str]]:
    a, b = before["values"], after["values"]
    changed = {key for key in a.keys() | b.keys() if a.get(key) != b.get(key)}
    command_changes = (after["commands"] - before["commands"]) + (
        before["commands"] - after["commands"]
    )
    return changed, command_changes


def validate_identity(version: str, dump: str) -> dict[str, bool]:
    lines = {line.strip() for line in dump.replace("\r", "").splitlines()}
    return {
        "firmware_4_4_3": bool(re.search(r"\b4\.4\.3\b", version)),
        "target_JHEF411": "board_name: JHEF411" in version and "manufacturer_id: JHEF" in version,
        "mcu_id": f"mcu_id {EXPECTED_MCU}" in lines,
        "known_no_config_version": KNOWN_ERRORS["version"] in version,
        "known_no_config_dump": KNOWN_ERRORS["dump all"] in dump,
    }


def validate_cli_file(path: Path, action: str) -> list[str]:
    lines = [
        line.strip() for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]
    allowed = APPLY_ALLOWED if action == "apply" else REVERT_ALLOWED
    if not lines or lines[-1] != "save":
        raise ValueError("CLI file must end in save")
    unauthorized = sorted(set(lines) - allowed)
    if unauthorized:
        raise ValueError(f"CLI allowlist rejection: {unauthorized}")
    if len(lines) != len(set(lines)):
        # Repeated selectors/sets are intentional in Betaflight; allow them,
        # but reject duplicate save and otherwise preserve reviewed sequence.
        if lines.count("save") != 1:
            raise ValueError("CLI must contain exactly one save")
    for line in lines:
        if re.search(r"(?i)\b(defaults|dfu|flash|bl|motor|arm|mmix|resource|timer|dma|serial)\b", line):
            raise ValueError(f"forbidden hardware/arming command: {line}")
    validate_numeric_ranges(lines)
    return lines


def validate_numeric_ranges(lines: list[str]) -> None:
    section = "global"
    for line in lines:
        if match := re.fullmatch(r"profile\s+(\d+)", line):
            section = "profile"
            continue
        if match := re.fullmatch(r"rateprofile\s+(\d+)", line):
            section = "rate"
            continue
        if line.startswith("set "):
            match = re.fullmatch(r"set\s+([^=\s]+)\s*=\s*(\S+)", line)
            if not match:
                raise ValueError(f"malformed setting: {line}")
            key, value = match.groups()
            bounds = (
                (200, 32000) if key == "motor_pwm_rate" else
                (0, 250) if key in PID_FIELDS and key.startswith(("p_", "i_", "d_")) else
                (0, 1000) if key.startswith("f_") else
                PID_FIELDS.get(key) if section == "profile" else
                RATE_FIELDS.get(key) if section == "rate" else None
            )
            if bounds and not bounds[0] <= int(value) <= bounds[1]:
                raise ValueError(f"{key} outside Betaflight 4.4.3 range {bounds}: {value}")
            if key in ("profile_name", "rateprofile_name") and len(value) > 8:
                raise ValueError(f"profile name exceeds eight characters: {value}")


def validate_target_config(config: dict[str, Any], action: str) -> None:
    values = config["values"]
    if action == "apply":
        expected = APPLY_VALUES
    else:
        expected = semantic(BASELINE.read_text(encoding="utf-8"))["values"]
    missing = {k: v for k, v in expected.items() if values.get(k) != v}
    if missing:
        raise RuntimeError(f"configuration does not match {action} target: {missing}")


def verify_allowed_diff(before: dict[str, Any], after: dict[str, Any], action: str) -> None:
    changed, command_changes = semantic_differences(before, after)
    if action == "apply":
        allowed = set(APPLY_VALUES)
    else:
        allowed = set(APPLY_VALUES)
    unexpected = changed - allowed
    if unexpected or command_changes:
        raise RuntimeError(
            f"unexpected semantic diff; keys={sorted(unexpected)}, "
            f"commands={dict(command_changes)}"
        )
    validate_target_config(after, action)


def open_serial(port: str) -> Any:
    import serial  # type: ignore[import-not-found]
    connection = serial.Serial(
        port=None, baudrate=115200, timeout=0.1, write_timeout=2,
        dsrdtr=False, rtscts=False,
    )
    connection.dtr = False
    connection.rts = False
    connection.port = port
    connection.open()
    return connection


def save_unique(path: Path, data: bytes) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "wb") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    return hashlib.sha256(data).hexdigest()


def persist_post_capture(captures: dict[str, str]) -> tuple[str, list[dict[str, str]]]:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    dest = VERIFY_ROOT / f"MD57-FC-004-Post-{stamp}-{time.time_ns()}"
    dest.mkdir(parents=True, exist_ok=False)
    manifest: list[dict[str, str]] = []
    names = {"version": "version-post.txt", "dump all": "dump-all-post.txt",
             "diff all": "diff-all-post.txt"}
    for key, name in names.items():
        raw = captures[key].encode("utf-8")
        digest = save_unique(dest / name, raw)
        side = f"{digest}  {name}\n".encode("ascii")
        save_unique(dest / f"{name}.sha256", side)
        manifest.append({"file": name, "sha256": digest})
    content = "".join(f"{item['sha256']}  {item['file']}\n" for item in manifest).encode("ascii")
    save_unique(dest / "SHA256SUMS", content)
    manifest_hash = hashlib.sha256(content).hexdigest()
    return str(dest), manifest


def save_evidence(payload: dict[str, Any]) -> dict[str, str]:
    LOG_ROOT.mkdir(parents=True, exist_ok=True)
    stem = f"md57-fc004-{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}-{time.time_ns()}"
    raw = (json.dumps(payload, ensure_ascii=False, indent=2) + "\n").encode()
    log = LOG_ROOT / f"{stem}.json"
    digest = save_unique(log, raw)
    sidecar = log.with_suffix(".sha256")
    save_unique(sidecar, f"{digest}  {log.name}\n".encode("ascii"))
    return {"log": str(log), "sha256": digest, "sidecar": str(sidecar)}


def reconnect_and_capture(port: str, timeout: float = 60.0) -> tuple[Any, dict[str, str]]:
    deadline = time.monotonic() + timeout
    last_error = "USB device not re-enumerated"
    while time.monotonic() < deadline:
        connection = None
        try:
            identity = usb_identity(port)
            if (identity["vid"], identity["pid"], identity["serial"]) != EXPECTED_USB:
                raise RuntimeError(f"post-save USB identity changed: {identity}")
            connection = open_serial(port)
            captures = capture_cli(connection)
            return connection, captures
        except Exception as exc:
            last_error = f"{type(exc).__name__}: {exc}"
            if connection is not None:
                connection.close()
            time.sleep(1)
    raise TimeoutError(f"post-save reconnect failed: {last_error}")


def run(args: argparse.Namespace) -> int:
    if not (args.apply and args.confirm_physical_safety and args.confirm_device_identity):
        raise RuntimeError("writes require --apply and both explicit operator confirmations")
    expected_port_identity = usb_identity(args.port)
    if (expected_port_identity["vid"], expected_port_identity["pid"],
        expected_port_identity["serial"]) != EXPECTED_USB:
        raise RuntimeError(f"USB identity mismatch: {expected_port_identity}")
    if args.expected_serial != EXPECTED_USB[2]:
        raise RuntimeError("explicit expected serial must match this project")
    if not BASELINE.is_file() or hashlib.sha256(BASELINE.read_bytes()).hexdigest() != BASELINE_SHA256:
        raise RuntimeError("verified pre-FC004 baseline missing or hash mismatch")

    cli_file = APPLY_FILE if args.action == "apply" else REVERT_FILE
    commands = validate_cli_file(cli_file, args.action)
    baseline_config = semantic(BASELINE.read_text(encoding="utf-8"))
    connection = None
    save_sent = False
    config_started = False
    payload: dict[str, Any] = {
        "revision": "MD57-FC-004", "action": args.action, "started_at_utc": utc_now(),
        "port": args.port, "usb_identity_pre": expected_port_identity,
        "write_authorized": True, "physical_safety_confirmed": True,
        "device_identity_confirmed": True, "baseline_dump_sha256": BASELINE_SHA256,
        "commands_sent": [], "save_sent": False, "post_save_verified": False,
        "motor_or_arm_commands_sent": False,
    }
    try:
        connection = open_serial(args.port)
        pre = capture_cli(connection)
        identity_checks = validate_identity(pre["version"], pre["dump all"])
        payload["identity_checks"] = identity_checks
        if not all(identity_checks.values()):
            raise RuntimeError(f"firmware/target/MCU identity rejected: {identity_checks}")
        pre_config = semantic(pre["dump all"])
        if args.action == "apply":
            if pre_config != baseline_config:
                raise RuntimeError("live configuration differs semantically from verified pre-FC004 backup")
        else:
            verify_allowed_diff(baseline_config, pre_config, "apply")
        payload["pre_dump_sha256"] = hashlib.sha256(pre["dump all"].encode()).hexdigest()
        payload["pre_semantic_matches_expected"] = True

        for line in commands[:-1]:
            config_started = True
            response = cli_command(connection, line)
            payload["commands_sent"].append(line)
            if line.startswith("set ") or line.startswith("feature "):
                # Betaflight echoes valid commands. Any explicit error is rejected
                # by cli_command; record concise response for evidence.
                payload.setdefault("responses", []).append({
                    "command": line, "response": response[-240:],
                })

        # `exit` on Betaflight 4.4.3 reboots with unsaved changes discarded.
        # It is deliberately the only failure path before the commit point.
        connection.write(b"save\n")
        connection.flush()
        save_sent = True
        payload["commands_sent"].append("save")
        payload["save_sent"] = True
        try:
            payload["save_response"] = read_prompt(connection, 3).decode("utf-8", "replace")
        except Exception as exc:
            payload["save_response"] = f"reboot/disconnect: {type(exc).__name__}: {exc}"
        connection.close()
        connection = None

        post_connection, post = reconnect_and_capture(args.port)
        try:
            post_checks = validate_identity(post["version"], post["dump all"])
            if not all(post_checks.values()):
                raise RuntimeError(f"post-save identity mismatch: {post_checks}")
            post_config = semantic(post["dump all"])
            verify_allowed_diff(baseline_config, post_config, args.action)
            if args.action == "apply":
                verify_allowed_diff(pre_config, post_config, "apply")
            payload["post_identity_checks"] = post_checks
            payload["post_dump_sha256"] = hashlib.sha256(post["dump all"].encode()).hexdigest()
            payload["post_save_verified"] = True
            payload["selected_profile"] = post_config["values"].get("__selected_profile")
            payload["selected_rateprofile"] = post_config["values"].get("__selected_rateprofile")
            payload["telemetry_enabled"] = post_config["values"].get("global.feature:TELEMETRY") == "ON"
            payload["blackbox"] = {
                key: post_config["values"].get(f"global.{key}")
                for key in ("blackbox_device", "blackbox_sample_rate", "blackbox_mode")
            }
            payload["failsafe_procedure"] = post_config["values"].get("global.failsafe_procedure")
            payload["post_capture_dir"], payload["post_capture_files"] = persist_post_capture(post)
        finally:
            post_connection.close()
        payload["status"] = "verified"
    except Exception as exc:
        payload["status"] = "failed" if not save_sent else "save_sent_postcheck_failed"
        payload["error"] = f"{type(exc).__name__}: {exc}"
        if connection is not None and not save_sent:
            try:
                connection.write(b"exit\n")
                connection.flush()
                payload["unsaved_abort"] = (
                    "exit sent; Betaflight 4.4.3 source confirms it reboots and discards unsaved changes"
                    if config_started else "exit sent to leave CLI; no configuration writes were attempted"
                )
            except Exception as abort_exc:
                payload["unsaved_abort_error"] = repr(abort_exc)
    finally:
        if connection is not None:
            try:
                connection.close()
            except Exception as exc:
                payload["close_error"] = repr(exc)
        payload["finished_at_utc"] = utc_now()
        evidence = save_evidence(payload)
        print(json.dumps({**evidence, "status": payload.get("status"),
                          "save_sent": payload.get("save_sent"),
                          "post_save_verified": payload.get("post_save_verified", False),
                          "error": payload.get("error")}, ensure_ascii=False, indent=2))
    return 0 if payload.get("status") == "verified" else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--action", choices=("apply", "revert"), required=True)
    parser.add_argument("--port", required=True)
    parser.add_argument("--expected-serial", required=True)
    parser.add_argument("--confirm-physical-safety", action="store_true")
    parser.add_argument("--confirm-device-identity", action="store_true")
    parser.add_argument("--apply", action="store_true",
                        help="mandatory authorization gate for either apply or revert")
    args = parser.parse_args()
    try:
        return run(args)
    except Exception as exc:
        print(json.dumps({"status": "refused_before_write",
                          "error": f"{type(exc).__name__}: {exc}"}, indent=2))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
