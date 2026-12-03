#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261203.

Copies the bundled front-page image for Thursday 3 December 2026 to
the output directory as entry.png. Python 3, standard library only.
No network, no dynamic code, no environment secrets. The image is a
fixed file in the repository, so every run writes identical bytes.

The bundled file is a JPEG (kept under the entry.png name, as the
competition allows). The program checks its magic bytes, its end
marker, its pixel dimensions from the JPEG frame header, and the
1 MiB size cap before writing, then verifies the written copy is
byte-identical.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BUNDLED = HERE / "entry.png"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024
JPEG_START = b"\xff\xd8\xff"
JPEG_END = b"\xff\xd9"


def empty_directory(directory):
    """Remove every entry inside directory, leaving directory itself."""
    for child in directory.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def jpeg_dimensions(data):
    """Return (width, height) from the first JPEG frame header."""
    pos = 2
    while pos + 9 <= len(data):
        if data[pos] != 0xFF:
            return None
        marker = data[pos + 1]
        if marker == 0xD8 or marker == 0x01 or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        if pos + 4 > len(data):
            return None
        length = (data[pos + 2] << 8) | data[pos + 3]
        if length < 2 or pos + 2 + length > len(data):
            return None
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height = (data[pos + 5] << 8) | data[pos + 6]
            width = (data[pos + 7] << 8) | data[pos + 8]
            return width, height
        pos += 2 + length
    return None


def check_image(data):
    """Check the bundled bytes are a whole JPEG within the limits."""
    if len(data) > MAX_BYTES:
        sys.exit("error: bundled image is %d bytes, over the 1 MiB cap"
                 % len(data))
    if not data.startswith(JPEG_START):
        sys.exit("error: bundled entry.png does not start with JPEG magic")
    if not data.endswith(JPEG_END):
        sys.exit("error: bundled entry.png has no JPEG end marker")
    dims = jpeg_dimensions(data)
    if dims is None:
        sys.exit("error: could not read a JPEG frame header")
    if dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        sys.exit("error: image is %dx%d, over the 1024x1024 limit"
                 % dims)
    return dims


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    empty_directory(out_dir)
    data = BUNDLED.read_bytes()
    dims = check_image(data)
    target = out_dir / "entry.png"
    target.write_bytes(data)
    if target.read_bytes() != data:
        sys.exit("error: written output differs from the bundled image")
    print("wrote %s (%d bytes, %dx%d)"
          % (target, len(data), dims[0], dims[1]))


if __name__ == "__main__":
    main()
