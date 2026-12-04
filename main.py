#!/usr/bin/env python3
"""Entry point for the news-image-20261204 submission.

Copies the pre-rendered poster (entry.png, produced by image generation
and resized/quantized locally to 1024x1024) into the output directory
expected by the grader, verifying the file is a genuine 1024x1024 PNG
first -- magic bytes, IHDR dimensions and colour layout, and a proper
IEND trailer.

Only the standard library is used. No arguments are needed:

    MAKEFUN_OUTPUT_DIR=/some/dir python3 main.py

When MAKEFUN_OUTPUT_DIR is unset (or empty) the output goes to /output.
"""

import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
POSTER_NAME = "entry.png"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
IEND_TAIL = b"\x00\x00\x00\x00IEND\xaeB`\x82"
# IHDR colour types we accept: 2 = truecolour RGB, 6 = RGBA, 3 = palette.
ACCEPTED_COLOUR_TYPES = (2, 3, 6)


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def check_png_header(blob, src):
    """Reject anything that is not a real PNG with a valid IHDR chunk."""
    if len(blob) < 33:
        fail(f"{src}: file is {len(blob)} bytes, too short to be a PNG")
    if blob[:8] != PNG_MAGIC:
        fail(f"{src}: does not start with the PNG magic bytes")
    length, ctype = struct.unpack(">I4s", blob[8:16])
    if ctype != b"IHDR":
        fail(f"{src}: first chunk is {ctype!r}, expected IHDR")
    if length != 13:
        fail(f"{src}: IHDR chunk length is {length}, expected 13")
    width, height, depth, colour = struct.unpack(">IIBB", blob[16:26])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        fail(f"{src}: poster is {width}x{height}, expected "
             f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}")
    if depth != 8:
        fail(f"{src}: bit depth is {depth}, expected 8")
    if colour not in ACCEPTED_COLOUR_TYPES:
        fail(f"{src}: colour type {colour} is not RGB, palette or RGBA")
    if not blob.endswith(IEND_TAIL):
        fail(f"{src}: missing the IEND trailer, file looks truncated")


def place_poster():
    src = os.path.join(HERE, POSTER_NAME)
    if not os.path.isfile(src):
        fail(f"poster not found next to this script: {src}")

    try:
        with open(src, "rb") as fh:
            blob = fh.read()
    except OSError as exc:
        fail(f"cannot read poster {src}: {exc}")
    check_png_header(blob, src)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        fail(f"cannot create output directory {out_dir}: {exc}")
    dst = os.path.join(out_dir, POSTER_NAME)
    try:
        with open(dst, "wb") as fh:
            fh.write(blob)
        os.chmod(dst, 0o644)
    except OSError as exc:
        fail(f"cannot write poster to {dst}: {exc}")

    try:
        with open(dst, "rb") as fh:
            placed = fh.read()
    except OSError as exc:
        fail(f"cannot re-read written poster {dst}: {exc}")
    if placed != blob:
        fail(f"written poster {dst} differs from the source poster")
    if oct(os.stat(dst).st_mode & 0o777) != "0o644":
        fail(f"written poster {dst} does not have mode 0644")

    print(f"placed {POSTER_NAME} ({len(blob)} bytes) -> {dst}")


if __name__ == "__main__":
    place_poster()
