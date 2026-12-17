#!/usr/bin/env python3
"""Brewed to Perfection: A Sleepy Owl Barista's First Latte Art.

Writes one 1024x1024 image to /output/entry.png: a tiny, sleepy owl
barista in a cozy morning cafe apron, one eye half-shut, feathers
ruffled, tongue tip out in concentration, carefully pouring steamed
milk from a small pitcher into a big ceramic mug whose latte surface
reveals a hilariously crooked, lopsided foam heart (one huge lobe,
one tiny squished lobe, point bent sideways).

The artwork (owl.jpg, a JPEG the gate accepts alongside PNG) ships in
this repository; this program copies it verbatim to the output path.
Standard library only, no network, fully deterministic: every run
writes byte-identical output.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "owl.jpg")
MAX_BYTES = 1_048_576  # 1 MiB gate cap


def jpeg_dimensions(data):
    """Return (width, height) from a JPEG's start-of-frame segment."""
    if data[:2] != b"\xff\xd8" or data[-2:] != b"\xff\xd9":
        raise SystemExit("asset is not a whole JPEG (bad SOI/EOI markers)")
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            raise SystemExit(f"corrupt JPEG segment at offset {i}")
        marker = data[i + 1]
        seg_len = int.from_bytes(data[i + 2:i + 4], "big")
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/SOF1/SOF2
            height = int.from_bytes(data[i + 5:i + 7], "big")
            width = int.from_bytes(data[i + 7:i + 9], "big")
            return width, height
        i += 2 + seg_len
    raise SystemExit("no start-of-frame segment found in JPEG")


def main():
    with open(ASSET, "rb") as f:
        data = f.read()
    size = len(data)
    if size > MAX_BYTES:
        raise SystemExit(f"asset too large: {size} bytes > {MAX_BYTES}")
    width, height = jpeg_dimensions(data)
    if (width, height) != (1024, 1024):
        raise SystemExit(f"asset is {width}x{height}, gate requires 1024x1024")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(ASSET, path)
    print(f"wrote {path} ({width}x{height} JPEG, {size} bytes)")


if __name__ == "__main__":
    main()
