"""Export the competition image from the full-size artwork master.

Reads artwork_master.png (1600x1600) from this script's directory, downscales
it to the 1024x1024 the competition allows, and writes the result as JPEG
bytes into a file named entry.png in the same directory. JPEG is used because
the photographic-style panels compress far below the 1 MiB gate that way,
while the rules accept either PNG or JPEG bytes under the entry.png name.
"""

from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
MASTER_PATH = HERE / "artwork_master.png"
ENTRY_PATH = HERE / "entry.png"

TARGET_SIZE = (1024, 1024)
BYTE_BUDGET = 1_000_000  # safety margin under the 1,048,576-byte hard limit
START_QUALITY = 90
MIN_QUALITY = 40
QUALITY_STEP = 5


def export_entry() -> tuple[int, int]:
    """Write entry.png and return (byte size, quality used)."""
    if not MASTER_PATH.is_file():
        raise SystemExit(
            f"artwork master not found: {MASTER_PATH} "
            "(place artwork_master.png next to this script)"
        )
    with Image.open(MASTER_PATH) as master:
        image = master.convert("RGB").resize(TARGET_SIZE, Image.LANCZOS)

    quality = START_QUALITY
    while True:
        image.save(ENTRY_PATH, format="JPEG", quality=quality)
        size = ENTRY_PATH.stat().st_size
        if size <= BYTE_BUDGET:
            return size, quality
        if quality <= MIN_QUALITY:
            raise SystemExit(
                f"entry.png is still {size} bytes at quality {MIN_QUALITY}; "
                "cannot fit the competition size limit"
            )
        quality -= QUALITY_STEP


def main() -> None:
    size, quality = export_entry()
    print(f"entry.png written: {size} bytes at JPEG quality {quality}")


if __name__ == "__main__":
    main()
