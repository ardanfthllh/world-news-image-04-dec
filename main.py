"""World news image entry for make.fun competition news-image-20261204.

The entry image (entry.png, stored next to this file) sums up the world
news of Friday 4 December 2026 in one front-page illustration. This
program only copies that image to the output directory and checks the
competition gate itself first, so a bad image never reaches the judge.

Gate (from the kit's competition.yaml / RULES.txt):
  - PNG or JPEG, told apart by its first bytes; the name stays entry.png
  - at most 1 MiB (1048576 bytes)
  - at most 1024 by 1024 pixels
  - a whole image (valid PNG chunks / complete JPEG through its end marker)

The program is deterministic: it writes the exact bytes stored in the
repository, so two runs always produce identical output. Standard library
only, no network access.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024
IMAGE_NAME = "entry.png"

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
JPEG_MAGIC = b"\xff\xd8\xff"


def _png_dimensions(data):
    """Return (width, height) from a PNG header, or None if malformed."""
    if len(data) < 33 or data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def _jpeg_dimensions(data):
    """Return (width, height) from a JPEG's first SOF marker, or None."""
    pos = 2
    while pos + 9 < len(data):
        if data[pos] != 0xFF:
            return None
        marker = data[pos + 1]
        if marker == 0xD8:  # SOI, no length field
            pos += 2
            continue
        if marker == 0xD9:  # EOI
            return None
        if pos + 4 > len(data):
            return None
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if length < 2 or pos + 2 + length > len(data):
            return None
        # SOF0-SOF15 except DHT(0xC4), JPG(0xC8), DAC(0xCC)
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        pos += 2 + length
    return None


def check_gate(data):
    """Return a list of gate failures; empty means the image passes."""
    failures = []
    if len(data) > MAX_BYTES:
        failures.append(
            "image is %d bytes, over the 1 MiB limit" % len(data)
        )
    if data[:8] == PNG_MAGIC:
        dims = _png_dimensions(data)
        kind = "PNG"
        if not data.rstrip(b"\x00").endswith(b"IEND\xaeB`\x82"):
            failures.append("PNG is truncated: missing IEND chunk")
    elif data[:3] == JPEG_MAGIC:
        dims = _jpeg_dimensions(data)
        kind = "JPEG"
        if not data.rstrip(b"\x00").endswith(b"\xff\xd9"):
            failures.append("JPEG is truncated: missing EOI marker")
    else:
        failures.append("not a PNG or JPEG (unrecognised magic bytes)")
        return failures
    if dims is None:
        failures.append("%s header is malformed" % kind)
    elif dims[0] > MAX_DIMENSION or dims[1] > MAX_DIMENSION:
        failures.append(
            "%s is %dx%d, over the 1024x1024 limit" % (kind, dims[0], dims[1])
        )
    return failures


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE_NAME)
    with open(source, "rb") as handle:
        data = handle.read()

    failures = check_gate(data)
    if failures:
        for failure in failures:
            print("gate failed: " + failure, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, IMAGE_NAME)
    with open(target, "wb") as handle:
        handle.write(data)
    print(
        "wrote %s (%d bytes) to %s" % (IMAGE_NAME, len(data), target)
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
