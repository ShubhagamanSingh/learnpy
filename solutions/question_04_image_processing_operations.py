"""Question 4: Five basic image-processing operations using Pillow.

Image processing changes or analyzes pixel data. Common operations include:
resizing (change spatial resolution), cropping (select a region), rotation
(change orientation), color conversion (for example RGB to grayscale), and
filtering/enhancement (blur, sharpen, edge detection, brightness, or contrast).

This program performs five operations and saves each result. It does not
overwrite the source image.
"""

import argparse
from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter


def process_image(input_path: Path, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    with Image.open(input_path) as source:
        image = source.convert("RGB")

        image.resize((300, 300)).save(output_dir / "01_resized.jpg")

        width, height = image.size
        crop_box = (width // 4, height // 4, 3 * width // 4, 3 * height // 4)
        image.crop(crop_box).save(output_dir / "02_cropped.jpg")

        image.rotate(45, expand=True).save(output_dir / "03_rotated.jpg")
        image.convert("L").save(output_dir / "04_grayscale.png")

        enhanced = ImageEnhance.Contrast(image).enhance(1.4)
        enhanced.filter(ImageFilter.SHARPEN).save(output_dir / "05_enhanced.jpg")

    print(f"Saved five processed images in: {output_dir.resolve()}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Path to an input image")
    parser.add_argument("--output-dir", type=Path, default=Path("processed_q04"))
    return parser.parse_args()


if __name__ == "__main__":
    arguments = parse_args()
    process_image(arguments.input, arguments.output_dir)
