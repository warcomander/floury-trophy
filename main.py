"""Floury Trophy — one square image entry.

Writes the bundled 1024x1024 JPEG to /output/entry.png.
The image shows a tiny earnest kitchen robot dusted in flour and
half asleep at dawn after baking all night, proudly holding up a
hilariously lopsided sourdough loaf that grins wide awake,
wearing the chef hat, in a teal kitchen at sunrise.
"""

import shutil
from pathlib import Path

SOURCE = Path(__file__).with_name("floury-trophy.jpg")
DESTINATION = Path("/output/entry.png")


def main() -> None:
    if not SOURCE.is_file():
        raise FileNotFoundError(f"bundled image missing: {SOURCE}")
    header = SOURCE.read_bytes()[:3]
    if header != b"\xff\xd8\xff":
        raise ValueError(f"bundled image is not a JPEG: {header!r}")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)
    written = DESTINATION.stat().st_size
    expected = SOURCE.stat().st_size
    if written != expected:
        raise IOError(f"short write: {written} of {expected} bytes")
    print(f"wrote {DESTINATION} ({written} bytes)")


if __name__ == "__main__":
    main()
