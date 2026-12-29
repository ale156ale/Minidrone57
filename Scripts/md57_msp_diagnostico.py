#!/usr/bin/env python3
"""Diagnóstico MSPv1 somente leitura, sem CLI, save, reset ou erase."""
from __future__ import annotations

import hashlib
import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path

import serial

ROOT = Path(__file__).resolve().parents[1]
LOG_ROOT = ROOT / "Logs" / "USB"
PORT = "/dev/serial/by-id/usb-Betaflight_Betaflight_STM32F411_0x8000000-if00"
EXPECTED = ("0483", "5740", "0x8000000")
COMMANDS = (
    (1, "MSP_API_VERSION"),
    (2, "MSP_FC_VARIANT"),
    (3, "MSP_FC_VERSION"),
    (4, "MSP_BOARD_INFO"),
    (101, "MSP_STATUS"),
    (70, "MSP_DATAFLASH_SUMMARY"),
)


def usb_identity() -> dict:
    link = Path(PORT)
    if not link.exists():
        raise RuntimeError(f"by-id ausente: {PORT}")
    port = str(link.resolve())
    tty = Path(port).name
    dev = (Path("/sys/class/tty") / tty / "device").resolve()
    for parent in (dev, *dev.parents):
        vid, pid = parent / "idVendor", parent / "idProduct"
        if vid.is_file() and pid.is_file():
            serial_file = parent / "serial"
            result = {
                "port": port,
                "vid": vid.read_text().strip(),
                "pid": pid.read_text().strip(),
                "serial": serial_file.read_text().strip()
                if serial_file.is_file() else "",
            }
            if tuple(result[k] for k in ("vid", "pid", "serial")) != EXPECTED:
                raise RuntimeError(f"identidade USB divergiu: {result}")
            return result
    raise RuntimeError("identidade USB não resolvida pelo sysfs")


def frame_request(command: int, payload: bytes = b"") -> bytes:
    check = len(payload) ^ command
    for byte in payload:
        check ^= byte
    return b"$M<" + bytes((len(payload), command)) + payload + bytes((check,))


def read_frame(conn, timeout: float) -> tuple[bytes | None, bytes]:
    deadline = time.monotonic() + timeout
    buf = bytearray()
    while time.monotonic() < deadline:
        chunk = conn.read(64)
        if not chunk:
            continue
        buf.extend(chunk)
        while True:
            marker = buf.find(b"$M")
            if marker < 0:
                if len(buf) > 2:
                    del buf[:-2]
                break
            if marker:
                del buf[:marker]
            if len(buf) < 3:
                break
            if buf[2] not in (ord(">"), ord("!")):
                del buf[0]
                continue
            if len(buf) < 6:
                break
            size = buf[3]
            end = 6 + size
            if len(buf) < end:
                break
            frame = bytes(buf[:end])
            del buf[:end]
            return frame, bytes(buf)
    return None, bytes(buf)


def query(conn, command: int) -> dict:
    tx = frame_request(command)
    record = {
        "command": command,
        "command_hex": f"0x{command:02x}",
        "tx_hex": tx.hex(" "),
    }
    conn.reset_input_buffer()
    conn.write(tx)
    conn.flush()
    frame, trailing = read_frame(conn, 2.0)
    record["rx_hex"] = frame.hex(" ") if frame else ""
    record["trailing_hex"] = trailing.hex(" ")
    if frame is None:
        record.update(status="timeout", payload_hex="")
        return record
    size = frame[3]
    body = frame[3:-1]
    check = 0
    for byte in body:
        check ^= byte
    record.update(
        direction=chr(frame[2]),
        payload_size=size,
        response_command=body[1] if len(body) > 1 else None,
        payload_hex=body[2:].hex(" ") if len(body) > 2 else "",
        checksum_valid=(check == frame[-1]),
        status=("error" if frame[2] == ord("!") else
                "success" if check == frame[-1] and body[1] == command
                else "invalid"),
    )
    return record


def main() -> None:
    identity = usb_identity()
    conn = serial.Serial(
        port=None, baudrate=115200, timeout=0.05, write_timeout=2,
        dsrdtr=False, rtscts=False,
    )
    conn.dtr = False
    conn.rts = False
    conn.port = identity["port"]
    conn.open()
    try:
        # Sem "exit", prompt CLI, controle de modem ou qualquer MSP de escrita.
        records = [query(conn, code) for code, _ in COMMANDS]
    finally:
        conn.close()

    named = [
        {"name": name, **record}
        for (code, name), record in zip(COMMANDS, records)
    ]
    payload = {
        "captured_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "usb": identity,
        "baud": 115200,
        "session": "MSPv1-only; no CLI; read-only allowlist",
        "commands": named,
        "all_success": all(x["status"] == "success" for x in named),
        "erase_72_sent": False,
        "write_commands_sent": False,
    }
    LOG_ROOT.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")
    raw = (json.dumps(payload, ensure_ascii=False, indent=2) + "\n").encode()
    base = LOG_ROOT / f"msp-dataflash-{stamp}-{time.time_ns()}"
    for suffix in range(100):
        path = base.with_name(base.name + f"-{suffix:02d}.json")
        try:
            fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
            break
        except FileExistsError:
            continue
    else:
        raise FileExistsError("não foi possível criar evidência exclusiva")
    with os.fdopen(fd, "wb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    digest = hashlib.sha256(raw).hexdigest()
    sidecar = path.with_suffix(".sha256")
    sidecar.write_text(f"{digest}  {path.name}\n", encoding="ascii")
    print(json.dumps({
        "evidence": str(path), "sha256": digest,
        "commands": [
            {"name": item["name"], "tx_hex": item["tx_hex"],
             "rx_hex": item["rx_hex"], "status": item["status"]}
            for item in named
        ],
        "all_success": payload["all_success"],
    }, ensure_ascii=False, indent=2))
    if not payload["all_success"]:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
