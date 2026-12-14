#!/usr/bin/env python3
"""Loaf Achieved: a flour-dusted robot's first sourdough.

Writes the finished entry image to the output directory. The artwork is
shipped as ``entry.png`` beside this file (1024x1024, under 1 MiB), so the
program only needs the Python standard library: it validates the PNG
header and dimensions, then copies the bytes to ``<output>/entry.png``.
The output directory itself is never removed; only the target file is
written, which keeps the program safe when the output path is a mount
point, as it is in the grader.
"""

import os
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # 1 MiB gate limit
MAX_DIMENSION = 1024


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Return (width, height) from a PNG IHDR chunk, or raise ValueError."""
    if len(data) < 24 or not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry asset is not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("entry asset has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    data = source.read_bytes()

    width, height = png_dimensions(data)
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError(f"entry image is {width}x{height}, over the 1024 limit")
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry image is {len(data)} bytes, over the 1 MiB limit")

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.png"
    target.write_bytes(data)
    print(f"wrote {target} ({width}x{height}, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
