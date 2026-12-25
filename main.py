#!/usr/bin/env python3
"""Grandpa Napping Through His Own Birthday Surprise (resubmit).

Copies the bundled artwork (entry.jpg, beside this file) to
/output/entry.png -- the gate accepts a whole PNG or JPEG there,
at most 1 MiB and 1024x1024. Stdlib only, deterministic.
OUTPUT_PATH overrides the destination for local testing.
"""
import os
import shutil
import sys

MAX_BYTES = 1_048_576  # 1 MiB gate cap
MAX_DIM = 1024  # gate cap per side
JPEG_SOI = b"\xff\xd8\xff"
JPEG_EOI = b"\xff\xd9"
# Start-of-frame markers carrying (height, width); excludes DHT/JPG/DAC.
SOF_MARKERS = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
               0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Return (width, height) from the JPEG start-of-frame segment."""
    i = 2  # skip SOI
    while i + 9 < len(data):
        if data[i] != 0xFF:
            raise SystemExit("entry.jpg: malformed JPEG segment")
        marker = data[i + 1]
        if marker in SOF_MARKERS:
            height = int.from_bytes(data[i + 5:i + 7], "big")
            width = int.from_bytes(data[i + 7:i + 9], "big")
            return width, height
        seg_len = int.from_bytes(data[i + 2:i + 4], "big")
        i += 2 + seg_len
    raise SystemExit("entry.jpg: no start-of-frame segment found")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    out = os.environ.get("OUTPUT_PATH", "/output/entry.png")

    with open(src, "rb") as fh:
        data = fh.read()
    if not data.startswith(JPEG_SOI) or not data.endswith(JPEG_EOI):
        raise SystemExit("entry.jpg is not a whole JPEG")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.jpg is {len(data)} bytes, over the 1 MiB gate")
    width, height = jpeg_size(data)
    if width > MAX_DIM or height > MAX_DIM:
        raise SystemExit(f"entry.jpg is {width}x{height}, over the 1024 gate")

    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, out)
    print(f"wrote {out} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
