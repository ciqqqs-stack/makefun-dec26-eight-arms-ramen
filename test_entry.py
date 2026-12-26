#!/usr/bin/env python3
"""Tests for the Eight Arms, One Ramen Pot entry. Standard library only."""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from main import png_dimensions  # noqa: E402


class TestEntry(unittest.TestCase):
    def test_entry_is_1024_square_png(self):
        self.assertEqual(png_dimensions(HERE / "entry.png"), (1024, 1024))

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
