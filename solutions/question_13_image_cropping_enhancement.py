"""Question 13: Crop and enhance an image with Pillow.

Brightness and contrast factors above 1 increase the corresponding property.
The UnsharpMask filter sharpens edges while its radius, percent, and threshold
parameters control the strength and the minimum tonal difference affected.
"""

import argparse
from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter


def enhance_image(
    input_path: Path,
    output_path: Path,
    crop_box: tuple[int, int, int, int] | None = None,
) -> None:
    with Image.open(input_path) as source:
        image = source.convert("RGB")
        if crop_box is None:
            width, height = image.size
            crop_box = (width // 4, height // 4, 3 * width // 4, 3 * height // 4)

        image = image.crop(crop_box)
        image = ImageEnhance.Brightness(image).enhance(1.25)
        image = ImageEnhance.Contrast(image).enhance(1.35)
        image = image.filter(ImageFilter.UnsharpMask(radius=2, percent=150, threshold=3))
        image.save(output_path, quality=95)

    print(f"Final image saved to {output_path.resolve()}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path, nargs="?", default=Path("enhanced_q13.jpg"))
    parser.add_argument("--crop", nargs=4, type=int, metavar=("LEFT", "TOP", "RIGHT", "BOTTOM"))
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    box = tuple(args.crop) if args.crop else None
    enhance_image(args.input, args.output, box)
