"""Friday 27 November 2026, summed up in one image.

The front page was drawn in this session from HTML, CSS and SVG and
rendered to entry.png at 1024 by 1024 pixels. This program does one
job only: it checks that file is the exact image it was built to be,
then places a copy at /output/entry.png for grading.

It uses nothing but the Python standard library, makes no network
call, and writes the same bytes on every run, because the input file
never changes between runs.
"""

from pathlib import Path

import hashlib
import shutil
import sys

IMAGE_NAME = "entry.png"
EXPECTED_BYTES = 293221
EXPECTED_DIGEST = "4667add2c59cd810cd625c7f03c0d56ee934a5626a5d260a412f6197e1e27276"


def load_image() -> bytes:
    folder = Path(__file__).resolve().parent
    blob = (folder / IMAGE_NAME).read_bytes()
    if blob[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png does not start with a PNG signature")
    if len(blob) != EXPECTED_BYTES:
        raise ValueError(f"entry.png is {len(blob)} bytes, expected {EXPECTED_BYTES}")
    digest = hashlib.sha256(blob).hexdigest()
    if digest != EXPECTED_DIGEST:
        raise ValueError(f"entry.png sha256 is {digest}, expected {EXPECTED_DIGEST}")
    return blob


def run() -> int:
    blob = load_image()
    destination = Path("/output") / IMAGE_NAME
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Copy the verified bytes, never a re-encoded image, so the graded
    # file is byte-for-byte the front page this session rendered.
    shutil.copyfile(Path(__file__).resolve().parent / IMAGE_NAME, destination)
    print(f"entry.png sha256: {hashlib.sha256(blob).hexdigest()}")
    print(f"entry.png bytes: {len(blob)}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
