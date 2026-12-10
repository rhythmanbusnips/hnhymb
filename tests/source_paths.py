# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Absolute paths for synthetic source files. No files are created."""

from pathlib import Path

ANCHOR = Path(Path.cwd().anchor)
SRC = ANCHOR / "src"
SRC_URI = SRC.as_uri()
CHECKOUT = ANCHOR / "tmp" / "checkout"
