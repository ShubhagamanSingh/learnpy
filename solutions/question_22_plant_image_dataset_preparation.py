"""Question 22: Prepare healthy/diseased plant-leaf images.

Pipeline:
1. Organize source images under class folders (healthy/ and diseased/).
2. Validate each format and decode every image to catch corruption.
3. Convert to RGB and resize consistently.
4. Detect exact duplicates with a SHA-256 hash of normalized pixel bytes.
5. Split into train/validation/test folders with a fixed seed.
6. Normalize pixel values to [0, 1] when loading arrays for a model.
7. Apply augmentation only to training data (not validation/test) to avoid
   biased evaluation. The example creates a horizontal-flip augmentation.

For real experiments, group images from the same plant in one split to prevent
data leakage. Class balance should also be checked before training.
"""

import argparse
import hashlib
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps, UnidentifiedImageError


SUPPORTED = {".jpg", ".jpeg", ".png", ".bmp"}


def normalized_image(path: Path, size: tuple[int, int]) -> Image.Image:
    with Image.open(path) as source:
        source.load()  # force decoding so corrupted files fail here
        rgb = source.convert("RGB")
        return ImageOps.fit(rgb, size, method=Image.Resampling.LANCZOS)


def pixel_hash(image: Image.Image) -> str:
    return hashlib.sha256(image.tobytes()).hexdigest()


def prepare_dataset(
    source_root: Path,
    output_root: Path,
    size: tuple[int, int] = (224, 224),
    seed: int = 42,
) -> None:
    random.seed(seed)
    seen_hashes: set[str] = set()
    prepared: list[tuple[str, Path, Image.Image]] = []
    skipped = 0

    for class_dir in sorted(path for path in source_root.iterdir() if path.is_dir()):
        for path in sorted(class_dir.rglob("*")):
            if path.suffix.lower() not in SUPPORTED:
                continue
            try:
                image = normalized_image(path, size)
                digest = pixel_hash(image)
                if digest in seen_hashes:
                    print(f"Duplicate skipped: {path}")
                    skipped += 1
                    continue
                seen_hashes.add(digest)
                prepared.append((class_dir.name, path, image.copy()))
            except (OSError, ValueError, UnidentifiedImageError) as error:
                print(f"Invalid image skipped: {path} ({error})")
                skipped += 1

    random.shuffle(prepared)
    total = len(prepared)
    train_end = int(total * 0.70)
    validation_end = train_end + int(total * 0.15)

    for index, (class_name, source_path, image) in enumerate(prepared):
        split = "train" if index < train_end else "validation" if index < validation_end else "test"
        destination = output_root / split / class_name
        destination.mkdir(parents=True, exist_ok=True)
        output_path = destination / f"{source_path.stem}.jpg"
        image.save(output_path, "JPEG", quality=95)

        if split == "train":
            flipped = ImageOps.mirror(image)
            flipped.save(destination / f"{source_path.stem}_flip.jpg", "JPEG", quality=95)

    print(f"Prepared {total} unique images; skipped {skipped} invalid/duplicate files.")
    if prepared:
        sample_array = np.asarray(prepared[0][2], dtype=np.float32) / 255.0
        print(f"Normalized sample range: {sample_array.min():.1f} to {sample_array.max():.1f}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Root containing class folders")
    parser.add_argument("output", type=Path, nargs="?", default=Path("prepared_leaves"))
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    prepare_dataset(args.source, args.output)
