#!/usr/bin/env python3
"""Tests for the Eight Arms, One Ramen Pot entry. Standard library only."""
import os
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from main import MAX_ENTRY_BYTES, parse_png_header, png_dimensions  # noqa: E402


def fake_header(width=1024, height=1024, chunk=b"IHDR", length=13,
                signature=b"\x89PNG\r\n\x1a\n"):
    return (signature + struct.pack(">I", length) + chunk
            + struct.pack(">II", width, height))


class TestEntry(unittest.TestCase):
    def test_entry_is_1024_square_png(self):
        self.assertEqual(png_dimensions(HERE / "entry.png"), (1024, 1024))
        self.assertLessEqual((HERE / "entry.png").stat().st_size,
                             MAX_ENTRY_BYTES)

    def test_parse_png_header_accepts_valid_header(self):
        self.assertEqual(parse_png_header(fake_header()), (1024, 1024))
        self.assertEqual(parse_png_header(fake_header(64, 32)), (64, 32))

    def test_parse_png_header_rejects_bad_files_clearly(self):
        cases = [
            (b"\x89PNG", "truncated"),
            (fake_header(signature=b"GIF89a.."), "not a PNG"),
            (fake_header(chunk=b"IDAT"), "no valid IHDR"),
            (fake_header(length=12), "no valid IHDR"),
            (fake_header(width=0), "zero dimensions"),
        ]
        for header, fragment in cases:
            with self.subTest(fragment=fragment):
                with self.assertRaisesRegex(ValueError, fragment):
                    parse_png_header(header)

    def test_png_dimensions_rejects_empty_and_oversized(self):
        with tempfile.TemporaryDirectory() as tmp:
            empty = Path(tmp) / "empty.png"
            empty.write_bytes(b"")
            with self.assertRaisesRegex(ValueError, "empty"):
                png_dimensions(empty)
            oversized = Path(tmp) / "big.png"
            oversized.write_bytes(
                fake_header() + b"\0" * MAX_ENTRY_BYTES)
            with self.assertRaisesRegex(ValueError, "over the .* cap"):
                png_dimensions(oversized)

    def test_main_copies_to_output_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            # Run from elsewhere, exactly as the harness does.
            result = subprocess.run(
                [sys.executable, "-P", "-s", str(HERE / "main.py")],
                cwd="/", env=env, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            copied = Path(tmp) / "entry.png"
            self.assertTrue(copied.is_file())
            self.assertEqual(png_dimensions(copied), (1024, 1024))
            self.assertEqual(copied.read_bytes(),
                             (HERE / "entry.png").read_bytes())
            self.assertIn("1024x1024", result.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
