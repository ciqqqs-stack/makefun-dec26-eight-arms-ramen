#!/usr/bin/env python3
"""Eight Arms, One Ramen Pot — write the square illustration.

Validates that the bundled entry.png is a 1024x1024 PNG (via its header)
and copies it to $MAKEFUN_OUTPUT_DIR/entry.png (default /output).
Standard library only.
"""
import os
import shutil
import struct
import sys
from pathlib import Path

EXPECTED = (1024, 1024)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
PNG_HEADER_BYTES = 24  # signature + IHDR length/type + width + height
IHDR_DATA_LENGTH = 13
# The bundled illustration is well under 1 MiB; anything far larger is the
# wrong file (e.g. an uncompressed export), so fail loudly instead of
# copying it into the submission output.
MAX_ENTRY_BYTES = 8 * 1024 * 1024


def parse_png_header(header, source="entry.png"):
    """Return (width, height) parsed from raw PNG header bytes.

    Raises ValueError with a specific reason (truncated file, bad
    signature, missing/malformed IHDR, zero dimensions) so a failed run
    says exactly what is wrong with the bundled image.
    """
    if len(header) < PNG_HEADER_BYTES:
        raise ValueError(
            f"{source} is truncated: {len(header)} byte(s), "
            f"a PNG header alone needs {PNG_HEADER_BYTES}")
    if header[:8] != PNG_SIGNATURE:
        raise ValueError(
            f"{source} is not a PNG file (bad signature {header[:8]!r})")
    ihdr_length = struct.unpack(">I", header[8:12])[0]
    if header[12:16] != b"IHDR" or ihdr_length != IHDR_DATA_LENGTH:
        raise ValueError(
            f"{source} has no valid IHDR chunk (first chunk "
            f"{header[12:16]!r}, length {ihdr_length}, "
            f"expected b'IHDR' length {IHDR_DATA_LENGTH})")
    width, height = struct.unpack(">II", header[16:24])
    if width == 0 or height == 0:
        raise ValueError(
            f"{source} declares zero dimensions ({width}x{height})")
    return width, height


def png_dimensions(path):
    """Return (width, height) from a PNG IHDR header, or raise ValueError."""
    size = Path(path).stat().st_size
    if size == 0:
        raise ValueError(f"{path} is empty (0 bytes)")
    if size > MAX_ENTRY_BYTES:
        raise ValueError(
            f"{path} is {size} bytes, over the {MAX_ENTRY_BYTES}-byte "
            f"cap for the bundled illustration")
    with open(path, "rb") as fh:
        header = fh.read(PNG_HEADER_BYTES)
    return parse_png_header(header, source=str(path))


def main():
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        print(f"error: missing {source}", file=sys.stderr)
        return 1
    try:
        width, height = png_dimensions(source)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if (width, height) != EXPECTED:
        print(f"error: entry.png is {width}x{height}, expected 1024x1024",
              file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    # Verify the copy landed complete and still parses as the same image;
    # a short write must fail the run, not ship a corrupt entry.
    source_size = source.stat().st_size
    copied_size = destination.stat().st_size
    if copied_size != source_size:
        print(f"error: copied {copied_size} of {source_size} bytes "
              f"to {destination}", file=sys.stderr)
        return 1
    try:
        copied_dimensions = png_dimensions(destination)
    except (OSError, ValueError) as exc:
        print(f"error: copied file failed validation: {exc}",
              file=sys.stderr)
        return 1
    if copied_dimensions != EXPECTED:
        print(f"error: copied entry.png is "
              f"{copied_dimensions[0]}x{copied_dimensions[1]}, "
              f"expected 1024x1024", file=sys.stderr)
        return 1
    print(f"Wrote {destination} ({width}x{height} PNG, "
          f"{copied_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
