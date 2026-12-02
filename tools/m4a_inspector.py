#!/usr/bin/env python3
"""
Pure-Python ISO BMFF (.m4a / .mp4 / .mov) container inspector for iPhone Voice Memos.
Reads `ftyp` brand and `mvhd` duration directly from binary atoms with zero external
dependencies (no ffmpeg or ffprobe required).

Usage:
  python3 tools/m4a_inspector.py path/to/recording.m4a
"""

from __future__ import annotations

import argparse
import json
import math
import struct
import sys
from pathlib import Path
from typing import BinaryIO


def read_atoms(f: BinaryIO, start: int, end: int) -> list[tuple[str, int, int]]:
    atoms: list[tuple[str, int, int]] = []
    pos = start
    while pos + 8 <= end:
        f.seek(pos)
        header = f.read(8)
        if len(header) < 8:
            break
        size, atom_type_bytes = struct.unpack(">I4s", header)
        header_len = 8
        if size == 1:
            ext = f.read(8)
            if len(ext) < 8:
                break
            size = struct.unpack(">Q", ext)[0]
            header_len = 16
        elif size == 0:
            size = end - pos
        if size < header_len or pos + size > end:
            break
        atom_type = atom_type_bytes.decode("latin-1", errors="replace")
        atoms.append((atom_type, pos + header_len, pos + size))
        pos += size
    return atoms


def inspect_m4a(path: Path) -> dict[str, object]:
    file_size = path.stat().st_size
    major_brand = "unknown"
    compatible_brands: list[str] = []
    duration_seconds: float | None = None
    timescale: int | None = None

    with path.open("rb") as f:
        top_atoms = read_atoms(f, 0, file_size)
        for atom_type, payload_start, payload_end in top_atoms:
            if atom_type == "ftyp" and payload_end - payload_start >= 8:
                f.seek(payload_start)
                brand_data = f.read(payload_end - payload_start)
                major_brand = brand_data[:4].decode("latin-1", errors="replace").strip()
                for i in range(8, len(brand_data) - 3, 4):
                    b = brand_data[i : i + 4].decode("latin-1", errors="replace").strip()
                    if b:
                        compatible_brands.append(b)
            elif atom_type == "moov":
                moov_children = read_atoms(f, payload_start, payload_end)
                for child_type, c_start, c_end in moov_children:
                    if child_type == "mvhd" and c_end - c_start >= 20:
                        f.seek(c_start)
                        version = struct.unpack(">B", f.read(1))[0]
                        f.read(3)  # flags
                        if version == 1 and c_end - c_start >= 32:
                            _ctime, _mtime, ts, dur = struct.unpack(">QQIQ", f.read(28))
                        else:
                            _ctime, _mtime, ts, dur = struct.unpack(">IIII", f.read(16))
                        if ts > 0:
                            timescale = ts
                            duration_seconds = round(dur / ts, 3)

    billed_minutes = math.ceil(duration_seconds / 60) if duration_seconds else None
    estimated_kbps = (
        round((file_size * 8) / (duration_seconds * 1000), 1)
        if duration_seconds and duration_seconds > 0
        else None
    )

    return {
        "file": path.name,
        "sizeBytes": file_size,
        "sizeMB": round(file_size / (1024 * 1024), 2),
        "majorBrand": major_brand,
        "compatibleBrands": compatible_brands,
        "timescale": timescale,
        "durationSeconds": duration_seconds,
        "roundedMinutes": billed_minutes,
        "estimatedBitrateKbps": estimated_kbps,
        "likelyLosslessALAC": bool(estimated_kbps and estimated_kbps > 350),
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Inspect iPhone .m4a / .mp4 / .mov voice memo container metadata without ffmpeg."
    )
    parser.add_argument("file", type=Path, help="Path to .m4a, .mp4, or .mov audio file")
    args = parser.parse_args()

    if not args.file.is_file():
        print(f"Error: file not found: {args.file}", file=sys.stderr)
        return 1

    info = inspect_m4a(args.file)
    print(json.dumps(info, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
