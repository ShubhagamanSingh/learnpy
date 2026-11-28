"""Question 28: Robustly process a directory containing hundreds of images.

Only supported extensions are considered. Each candidate is fully decoded to
detect corruption, converted to RGB, resized to exactly 224 x 224, and saved as
JPEG. Errors are isolated per file, so one bad image does not stop the batch.
The final counters make success and failure visible.
"""

import argparse
from pathlib import Path

from PIL import Image, ImageOps, UnidentifiedImageError


SUPPORTED = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff"}


def process_folder(input_dir: Path, output_dir: Path) -> tuple[int, int]:
    output_dir.mkdir(parents=True, exist_ok=True)
    successful = 0
    failed = 0

    for path in sorted(input_dir.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in SUPPORTED:
            continue
        try:
            with Image.open(path) as source:
                source.load()
                image = source.convert("RGB")
                image = ImageOps.fit(image, (224, 224), method=Image.Resampling.LANCZOS)
                relative = path.relative_to(input_dir).with_suffix(".jpg")
                destination = output_dir / relative
                destination.parent.mkdir(parents=True, exist_ok=True)
                image.save(destination, "JPEG", quality=92)
            successful += 1
        except (OSError, ValueError, UnidentifiedImageError) as error:
            failed += 1
            print(f"Failed: {path} ({error})")

    print(f"Successfully processed: {successful}")
    print(f"Failed/corrupted: {failed}")
    return successful, failed


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_dir", type=Path)
    parser.add_argument("output_dir", type=Path)
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    process_folder(args.input_dir, args.output_dir)
