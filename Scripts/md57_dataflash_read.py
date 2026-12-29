#!/usr/bin/env python3
"""Leitura MSPv1 da partição Dataflash; nunca envia comandos de escrita."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import struct
import time
from datetime import datetime, timezone
from pathlib import Path

import serial

ROOT = Path(__file__).resolve().parents[1]
PORT = "/dev/serial/by-id/usb-Betaflight_Betaflight_STM32F411_0x8000000-if00"
EXPECTED_USB = ("0483", "5740", "0x8000000")
BLOCK = 128
RETRIES = 2
MSP_API_VERSION, MSP_FC_VARIANT, MSP_FC_VERSION = 1, 2, 3
MSP_BOARD_INFO, MSP_DATAFLASH_SUMMARY, MSP_DATAFLASH_READ = 4, 70, 71


def identify_usb() -> dict:
    link = Path(PORT)
    if not link.exists():
        raise RuntimeError(f"porta by-id ausente: {PORT}")
    port = str(link.resolve())
    dev = (Path("/sys/class/tty") / Path(port).name / "device").resolve()
    for parent in (dev, *dev.parents):
        vid, pid, ser = parent / "idVendor", parent / "idProduct", parent / "serial"
        if vid.is_file() and pid.is_file():
            actual = (vid.read_text().strip(), pid.read_text().strip(),
                      ser.read_text().strip() if ser.is_file() else "")
            if actual != EXPECTED_USB:
                raise RuntimeError(f"identidade USB divergente: {actual}")
            return {"port": port, "vid": actual[0], "pid": actual[1], "serial": actual[2]}
    raise RuntimeError("identidade USB não encontrada no sysfs")


def request_frame(command: int, payload: bytes = b"") -> bytes:
    checksum = len(payload) ^ command
    for b in payload:
        checksum ^= b
    return b"$M<" + bytes((len(payload), command)) + payload + bytes((checksum,))


def receive_frame(conn, timeout: float = 3.0) -> tuple[bytes | None, bytes]:
    end_time = time.monotonic() + timeout
    buf = bytearray()
    while time.monotonic() < end_time:
        chunk = conn.read(256)
        if not chunk:
            continue
        buf.extend(chunk)
        while True:
            at = buf.find(b"$M")
            if at < 0:
                if len(buf) > 2:
                    del buf[:-2]
                break
            if at:
                del buf[:at]
            if len(buf) < 3:
                break
            if buf[2] not in (ord(">"), ord("!")):
                del buf[0]
                continue
            if len(buf) < 6:
                break
            frame_len = 6 + buf[3]
            if len(buf) < frame_len:
                break
            frame = bytes(buf[:frame_len])
            del buf[:frame_len]
            return frame, bytes(buf)
    return None, bytes(buf)


def exchange(conn, command: int, payload: bytes = b"", timeout: float = 3.0):
    tx = request_frame(command, payload)
    conn.reset_input_buffer()
    conn.write(tx)
    conn.flush()
    frame, trailing = receive_frame(conn, timeout)
    if frame is None:
        raise TimeoutError(f"MSP {command} timeout; tx={tx.hex()}; partial={trailing.hex()}")
    body = frame[3:-1]  # payload-size, command, data
    checksum = 0
    for byte in body:
        checksum ^= byte
    if frame[2] == ord("!"):
        raise RuntimeError(f"MSP {command} erro FC; rx={frame.hex()}")
    if frame[2] != ord(">") or body[1] != command or checksum != frame[-1]:
        raise RuntimeError(f"MSP {command} resposta inválida; rx={frame.hex()}")
    return tx, frame, body[2:]


def connect():
    identity = identify_usb()
    conn = serial.Serial(
        port=None, baudrate=115200, timeout=0.001, write_timeout=2,
        dsrdtr=False, rtscts=False,
    )
    conn.dtr = False
    conn.rts = False
    conn.port = identity["port"]
    conn.open()
    return identity, conn


def get_summary(conn) -> tuple[dict, list[dict]]:
    audit = []
    identity_data = {}
    for cmd in (MSP_API_VERSION, MSP_FC_VARIANT, MSP_FC_VERSION, MSP_BOARD_INFO):
        tx, rx, data = exchange(conn, cmd)
        audit.append({"command": cmd, "tx_hex": tx.hex(), "rx_hex": rx.hex()})
        identity_data[cmd] = data
    if identity_data[MSP_FC_VARIANT] != b"BTFL":
        raise RuntimeError("MSP_FC_VARIANT não confirmou Betaflight")
    version = identity_data[MSP_FC_VERSION]
    board = identity_data[MSP_BOARD_INFO]
    if version[:3] != bytes((4, 4, 3)) or board[:4] != b"S411":
        raise RuntimeError("firmware/board MSP divergente da identidade esperada")
    tx, rx, data = exchange(conn, MSP_DATAFLASH_SUMMARY)
    audit.append({"command": MSP_DATAFLASH_SUMMARY, "tx_hex": tx.hex(), "rx_hex": rx.hex()})
    if len(data) != 13:
        raise RuntimeError(f"MSP_DATAFLASH_SUMMARY payload inesperado: {data.hex()}")
    flags = data[0]
    sectors, total, used = struct.unpack_from("<III", data, 1)
    summary = {
        "flags": flags, "ready": bool(flags & 1), "supported": bool(flags & 2),
        "sectors": sectors, "total_bytes": total, "used_bytes": used,
    }
    if not summary["ready"] or not summary["supported"] or not total or used > total:
        raise RuntimeError(f"Dataflash não pronta/suportada ou resumo inválido: {summary}")
    return summary, audit


def read_block(conn, address: int, count: int) -> tuple[bytes, dict]:
    # MSP_DATAFLASH_READ modern request: uint32 address, uint16 length,
    # uint8 allowCompression. Disable compression for byte-exact raw capture.
    request = struct.pack("<IHB", address, count, 0)
    tx, rx, data = exchange(conn, MSP_DATAFLASH_READ, request, timeout=2.0)
    if len(data) < 7:
        raise RuntimeError(f"read reply curta em 0x{address:08x}: {data.hex()}")
    returned_address, returned_size, compression = struct.unpack_from("<IHB", data)
    if returned_address != address:
        raise RuntimeError(f"endereço retornado 0x{returned_address:08x}, esperado 0x{address:08x}")
    if compression != 0:
        raise RuntimeError(f"firmware comprimiu apesar de allowCompression=0: {compression}")
    chunk = data[7:]
    if returned_size != len(chunk) or returned_size != count:
        raise RuntimeError(
            f"tamanho inválido em 0x{address:08x}: campo={returned_size}, "
            f"payload={len(chunk)}, solicitado={count}"
        )
    return chunk, {"address": address, "size": count, "tx_hex": tx.hex(), "rx_hex": rx.hex()}


def extract(conn, size: int, destination: Path, label: str) -> dict:
    digest = hashlib.sha256()
    count = 0
    attempts = 0
    with destination.open("xb") as out:
        address = 0
        while address < size:
            amount = min(BLOCK, size - address)
            for attempt in range(RETRIES + 1):
                try:
                    chunk, _audit = read_block(conn, address, amount)
                    break
                except (TimeoutError, RuntimeError, OSError, serial.SerialException):
                    attempts += 1
                    if attempt == RETRIES:
                        raise
                    time.sleep(0.05 * (attempt + 1))
            out.write(chunk)
            digest.update(chunk)
            count += len(chunk)
            address += len(chunk)
            if address % (BLOCK * 4096) == 0 or address == size:
                out.flush()
                os.fsync(out.fileno())
                print(f"{label}: {address}/{size} bytes")
    if count != size:
        raise RuntimeError(f"extração incompleta: {count}/{size}")
    return {"path": str(destination), "bytes": count, "sha256": digest.hexdigest(),
            "retry_count": attempts}


def safe_copy(src: Path, dst: Path) -> str:
    dst.parent.mkdir(parents=True, exist_ok=True)
    with src.open("rb") as r, dst.open("xb") as w:
        shutil.copyfileobj(r, w, 1024 * 1024)
        w.flush()
        os.fsync(w.fileno())
    source_hash = hashlib.sha256(src.read_bytes()).hexdigest()
    copy_hash = hashlib.sha256(dst.read_bytes()).hexdigest()
    if source_hash != copy_hash:
        raise RuntimeError(f"SHA-256 divergiu na cópia: {dst}")
    return copy_hash


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--probe", action="store_true", help="testa apenas o primeiro bloco")
    parser.add_argument("--extract", action="store_true", help="extrai duas leituras completas")
    args = parser.parse_args()
    if args.probe == args.extract:
        parser.error("use exatamente um entre --probe ou --extract")

    identity, conn = connect()
    try:
        summary, audit = get_summary(conn)
        print(json.dumps({"identity": identity, "summary": summary, "msp_frames": audit},
                         ensure_ascii=False, indent=2))
        if args.probe:
            chunk, detail = read_block(conn, 0, BLOCK)
            print(json.dumps({"probe_address": 0, "probe_bytes": len(chunk),
                              "probe_hex": chunk.hex(), "frame": detail}, indent=2))
            return

        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        local_dir = ROOT / "Testes" / "Blackbox" / f"MD57-BB-003-{stamp}"
        shared_dir = Path.home() / "Minidrone57-Windows" / "Backup Flash Externa" / f"MD57-BB-003-{stamp}"
        local_dir.mkdir(parents=True, exist_ok=False)
        shared_dir.mkdir(parents=True, exist_ok=False)
        local_a = local_dir / f"MD57-Flash-Externa-{stamp}-Leitura01.BBL"
        local_b = local_dir / f"MD57-Flash-Externa-{stamp}-Leitura02.BBL"
        first = extract(conn, summary["total_bytes"], local_a, "Leitura01")
        second = extract(conn, summary["total_bytes"], local_b, "Leitura02")
    finally:
        conn.close()

    equal = first["sha256"] == second["sha256"]
    report = {
        "captured_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "usb": identity, "summary": summary, "msp_summary_frames": audit,
        "read_1": first, "read_2": second, "integrity_equal": equal,
        "protocol": "MSPv1 command 71, block 128, no compression, address verified",
        "write_commands_sent": False, "erase_72_sent": False, "save_sent": False,
    }
    if not equal:
        raise RuntimeError(f"leituras divergentes: {first['sha256']} != {second['sha256']}")
    report_path = local_dir / "Relatorio-Extracao.json"
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if first["bytes"] == summary["total_bytes"] == summary["used_bytes"]:
        local_primary = local_dir / f"MD57-Flash-Externa-{stamp}.BBL"
        shutil.copyfile(local_a, local_primary)
        shared_primary = shared_dir / f"MD57-Flash-Externa-{stamp}.BBL"
        shared_hash = safe_copy(local_primary, shared_primary)
        sidecar = shared_primary.with_suffix(".sha256")
        sidecar.write_text(f"{shared_hash}  {shared_primary.name}\n", encoding="ascii")
        report["primary_file"] = str(shared_primary)
        report["primary_sha256"] = shared_hash
        report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
