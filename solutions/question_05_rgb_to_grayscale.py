"""Question 5: RGB versus grayscale and conversion with Pillow.

An RGB image stores three intensity values per pixel: red, green, and blue.
This supports color but requires more storage and computation. A grayscale
image stores one luminance value per pixel, so it represents brightness only.
Pillow's convert("L") applies a luminance-weighted conversion rather than a
simple arithmetic average, because human vision is more sensitive to green
than to blue.
"""

import argparse
from pathlib import Path

from PIL import Image


def convert_to_grayscale(input_path: Path, output_path: Path) -> None:
    with Image.open(input_path) as source:
        rgb_image = source.convert("RGB")
        grayscale_image = rgb_image.convert("L")
        grayscale_image.save(output_path)

    print(f"Input mode: RGB")
    print(f"Output mode: L (grayscale)")
    print(f"Saved: {output_path.resolve()}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path, nargs="?", default=Path("grayscale.png"))
    return parser.parse_args()


if __name__ == "__main__":
    arguments = parse_args()
    convert_to_grayscale(arguments.input, arguments.output)
