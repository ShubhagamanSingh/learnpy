"""Question 12: Open, inspect, resize, rotate, grayscale, and save an image.

The operations are generated from the same source image to keep their meanings
clear. The processed output combines resizing to 300 x 300, rotating by 90
degrees, and converting to grayscale before saving.
"""

import argparse
from pathlib import Path

from PIL import Image


def manipulate_image(input_path: Path, output_path: Path) -> None:
    with Image.open(input_path) as source:
        print(f"Original dimensions: {source.width} x {source.height}")
        image = source.convert("RGB")
        image = image.resize((300, 300))
        image = image.rotate(90, expand=True)
        image = image.convert("L")
        image.save(output_path)
    print(f"Processed image saved to {output_path.resolve()}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path, nargs="?", default=Path("processed_q12.png"))
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    manipulate_image(args.input, args.output)
