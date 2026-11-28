"""Question 24: Python preprocessing pipeline for X-ray classification.

The pipeline validates/decode images, converts them to a consistent mode,
resizes with aspect-ratio-preserving padding, normalizes arrays to [0, 1], and
creates train/validation/test manifests. Augmentation belongs only in the
training loader; example augmentations include small rotations and horizontal
shifts when medically appropriate. Splits should be made by patient, not just
by image, so one patient's images never appear in multiple splits.

This educational code uses class folders and file-level splitting. In a real
hospital system, replace file-level splitting with patient-ID grouping, remove
protected metadata, validate clinical labels, log every transformation, and
have the pipeline reviewed by clinical and privacy specialists.
"""

import argparse
import csv
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps, UnidentifiedImageError


SUPPORTED = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff"}


def preprocess(path: Path, size: tuple[int, int], mode: str = "L") -> np.ndarray:
    with Image.open(path) as source:
        source.load()
        image = source.convert(mode)
        image = ImageOps.pad(image, size, method=Image.Resampling.LANCZOS, color=0)
        return np.asarray(image, dtype=np.float32) / 255.0


def build_manifests(dataset_root: Path, output_root: Path, seed: int = 42) -> None:
    random.seed(seed)
    valid: list[tuple[Path, str]] = []
    corrupted: list[tuple[Path, str]] = []

    for class_dir in sorted(path for path in dataset_root.iterdir() if path.is_dir()):
        for path in sorted(class_dir.rglob("*")):
            if path.suffix.lower() not in SUPPORTED:
                continue
            try:
                array = preprocess(path, (224, 224), mode="L")
                if array.shape != (224, 224):
                    raise ValueError(f"Unexpected shape {array.shape}")
                valid.append((path, class_dir.name))
            except (OSError, ValueError, UnidentifiedImageError) as error:
                corrupted.append((path, str(error)))

    random.shuffle(valid)
    output_root.mkdir(parents=True, exist_ok=True)
    total = len(valid)
    train_end = int(total * 0.70)
    validation_end = train_end + int(total * 0.15)
    groups = {
        "train": valid[:train_end],
        "validation": valid[train_end:validation_end],
        "test": valid[validation_end:],
    }

    for split, rows in groups.items():
        with (output_root / f"{split}.csv").open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(["image_path", "class_label"])
            writer.writerows((str(path.resolve()), label) for path, label in rows)

    with (output_root / "corrupted.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["image_path", "error"])
        writer.writerows((str(path.resolve()), error) for path, error in corrupted)

    print({name: len(rows) for name, rows in groups.items()})
    print(f"Corrupted images: {len(corrupted)}")
    print("Apply random augmentation only while loading the training manifest.")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path, help="Root containing one folder per class")
    parser.add_argument("output", type=Path, nargs="?", default=Path("xray_manifests"))
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    build_manifests(args.dataset, args.output)
