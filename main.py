#!/usr/bin/env python3
"""Sofa Fluff Denial — entry program.

Writes the single original 1024x1024 image ``entry.png`` (a golden
retriever sitting proudly amid exploded sofa cushion fluff, pretending
it never touched the cushion) to ``/output/entry.png``.

The image is shipped in this repository and copied byte-for-byte, so
every run produces an identical file: same bytes, same dimensions,
same size, every time. No network, no randomness, no generated content
at run time.
"""

import hashlib
import os
import shutil
import struct
import sys

SOURCE_NAME = "entry.png"
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1_048_576


def _image_size(path):
    """Return (width, height) from a PNG or JPEG header (stdlib only)."""
    with open(path, "rb") as fh:
        head = fh.read(32)
        if head[:8] == b"\x89PNG\r\n\x1a\n":
            width, height = struct.unpack(">II", head[16:24])
            return width, height
        if head[:2] == b"\xff\xd8":
            fh.seek(2)
            while True:
                marker = fh.read(2)
                if len(marker) < 2 or marker[0] != 0xFF:
                    break
                code = marker[1]
                if code in (0xC0, 0xC1, 0xC2):
                    fh.read(2)  # segment length
                    fh.read(1)  # sample precision
                    height, width = struct.unpack(">HH", fh.read(4))
                    return width, height
                length = struct.unpack(">H", fh.read(2))[0]
                fh.seek(length - 2, 1)
    raise ValueError("not a PNG or JPEG image")


def _script_dir():
    return os.path.dirname(os.path.abspath(__file__))


def main():
    source = os.path.join(_script_dir(), SOURCE_NAME)
    if not os.path.isfile(source):
        print(f"error: {SOURCE_NAME} not found next to main.py", file=sys.stderr)
        return 1

    # Gate self-check: refuse to emit an image the sealed scorer would
    # reject, instead of silently writing an invalid entry.
    try:
        width, height = _image_size(source)
    except (OSError, ValueError) as exc:
        print(f"error: cannot read image header of {SOURCE_NAME}: {exc}",
              file=sys.stderr)
        return 1
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print(f"error: {SOURCE_NAME} is {width}x{height}, "
              f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}", file=sys.stderr)
        return 1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(source, OUTPUT_PATH)

    size = os.path.getsize(OUTPUT_PATH)
    with open(OUTPUT_PATH, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    with open(source, "rb") as fh:
        source_digest = hashlib.sha256(fh.read()).hexdigest()

    if size > MAX_BYTES:
        print(f"error: output is {size} bytes, over the 1 MiB cap", file=sys.stderr)
        return 1
    if digest != source_digest:
        print("error: output bytes differ from shipped entry.png", file=sys.stderr)
        return 1
    out_width, out_height = _image_size(OUTPUT_PATH)
    if (out_width, out_height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print(f"error: output is {out_width}x{out_height}, "
              f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}", file=sys.stderr)
        return 1

    print(f"wrote {OUTPUT_PATH} ({size} bytes, "
          f"{out_width}x{out_height}, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
