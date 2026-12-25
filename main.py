"""Still Waiting for Dinner: a guilty beagle entry for make.fun.

The picture: a beagle sits bolt upright at a formal Christmas table,
napkin tucked in, paws neatly beside an empty plate, doing its best
patient-and-innocent face -- while the picked-clean turkey, spilled
gravy, cranberry pawprints, the drumstick bone behind its ear and the
cranberry on its nose tell the real story.

This program copies the bundled picture to /output/entry.png, where
the harness and the gate scorer expect to find it, after checking the
file really is a JPEG within the gate's size limit.
"""

import shutil
from pathlib import Path

SOURCE = Path(__file__).with_name("entry.jpg")
TARGET = Path("/output/entry.png")
MAX_BYTES = 1_048_576  # the gate's 1 MiB cap


def check_jpeg(path: Path) -> int:
    """Return the byte size, refusing anything that is not a whole JPEG."""
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise SystemExit(f"{path.name} is {len(data)} bytes, over the 1 MiB gate")
    if not data.startswith(b"\xff\xd8") or not data.endswith(b"\xff\xd9"):
        raise SystemExit(f"{path.name} is not a complete JPEG (bad SOI/EOI markers)")
    return len(data)


def main() -> None:
    size = check_jpeg(SOURCE)
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    written = check_jpeg(TARGET)
    assert written == size, "copy changed size on the way to /output"
    print(f"wrote {TARGET} ({written} bytes, JPEG, within the 1 MiB gate)")


if __name__ == "__main__":
    main()
