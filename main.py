#!/usr/bin/env python3
"""Entry: grandpa napping through his surprise birthday.

Copies the pre-drawn 1024x1024 JPEG beside this file to
/output/entry.png (the gate accepts PNG or JPEG bytes there).
Stdlib only.
"""
import os


def find_source():
    """Locate entry.jpg beside this file, falling back to the cwd."""
    here = os.path.dirname(os.path.abspath(__file__))
    for candidate in (os.path.join(here, "entry.jpg"),
                      os.path.join(os.getcwd(), "entry.jpg"),
                      "entry.jpg"):
        if os.path.isfile(candidate):
            return candidate
    raise FileNotFoundError("entry.jpg not found beside main.py or in cwd")


def jpeg_dimensions(data):
    """Return (width, height) from the JPEG SOF marker, stdlib only."""
    i = 2  # skip SOI (FF D8), already verified by the caller
    while i + 9 < len(data):
        if data[i] != 0xFF:
            raise ValueError(f"entry.jpg: expected marker at offset {i}")
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2 carry the frame size
            height = int.from_bytes(data[i + 5:i + 7], "big")
            width = int.from_bytes(data[i + 7:i + 9], "big")
            return width, height
        if marker == 0xDA:  # start of scan: no SOF found before image data
            break
        seg_len = int.from_bytes(data[i + 2:i + 4], "big")
        if seg_len < 2:
            raise ValueError("entry.jpg: corrupt JPEG segment length")
        i += 2 + seg_len
    raise ValueError("entry.jpg: no JPEG SOF marker found, cannot verify size")


def main():
    src = find_source()
    with open(src, "rb") as fh:
        data = fh.read()
    # Verify whole-JPEG framing and the 1 MiB gate before writing.
    if len(data) < 4 or not (data[:2] == b"\xff\xd8" and data[-2:] == b"\xff\xd9"):
        raise ValueError(
            f"entry.jpg at {src} is not a complete JPEG "
            f"({len(data)} bytes, missing SOI/EOI markers)")
    if len(data) > 1_048_576:
        raise ValueError(f"entry.jpg is {len(data)} bytes, over the 1 MiB gate")
    width, height = jpeg_dimensions(data)
    if (width, height) != (1024, 1024):
        raise ValueError(
            f"entry.jpg is {width}x{height}, gate requires exactly 1024x1024")
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.png.tmp"
    with open(tmp, "wb") as fh:
        fh.write(data)
    os.replace(tmp, "/output/entry.png")
    print(f"wrote /output/entry.png ({len(data)} bytes JPEG, 1024x1024)")


if __name__ == "__main__":
    main()
