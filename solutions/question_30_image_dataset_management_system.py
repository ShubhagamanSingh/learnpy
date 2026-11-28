"""Question 30: Image Dataset Management System architecture and prototype.

Architecture
============
Presentation layer:
    Tkinter supplies folder selectors, a Run button, progress text, and summary
    labels. The long-running scan starts in a background thread so the window
    remains responsive.

Application/service layer:
    ImageDatasetManager coordinates discovery, multithreaded processing,
    metadata collection, preprocessing, CSV export, and EDA. This class is the
    system's reusable API; the GUI is only one possible front end.

Worker layer:
    ThreadPoolExecutor runs independent image tasks concurrently. This is a
    good fit because image reading and writing include I/O waits and Pillow's
    native operations may release the GIL. Each future returns one ImageRecord,
    so failures remain isolated.

Data layer:
    pathlib discovers files, Pillow validates and preprocesses images, pandas
    stores metadata and performs EDA, csv output makes the result portable.

Python concepts/modules from Units III and IV
==============================================
Classes and objects model the manager and image records. Encapsulation keeps
the stages behind clear methods. Exception handling records corrupted files
without stopping the batch. Multithreading improves throughput. File handling
and pathlib traverse folders. Pillow performs image processing. pandas creates
and explores the dataset. Tkinter implements the GUI. The dataclass decorator
reduces boilerplate for record objects.

Run with the GUI:
    python question_30_image_dataset_management_system.py
Run from the command line:
    python question_30_image_dataset_management_system.py --source images --output result
"""

from __future__ import annotations

import argparse
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Callable

import pandas as pd
from PIL import Image, ImageOps, UnidentifiedImageError


SUPPORTED = {".jpg", ".jpeg", ".png", ".bmp", ".gif", ".tif", ".tiff", ".webp"}


@dataclass
class ImageRecord:
    image_name: str
    class_name: str
    source_path: str
    width: int | None
    height: int | None
    image_format: str | None
    file_size_bytes: int
    corrupted: bool
    error: str = ""


class ImageDatasetManager:
    def __init__(
        self,
        source_root: Path,
        output_root: Path,
        size: tuple[int, int] = (224, 224),
        workers: int = 8,
        progress: Callable[[str], None] | None = None,
    ) -> None:
        self.source_root = source_root.resolve()
        self.output_root = output_root.resolve()
        self.size = size
        self.workers = workers
        self.progress = progress or print

    def discover(self) -> list[Path]:
        """Return supported image paths from all nested folders."""
        return sorted(
            path
            for path in self.source_root.rglob("*")
            if path.is_file() and path.suffix.lower() in SUPPORTED
        )

    def class_for(self, path: Path) -> str:
        """Use the first folder below the root as the class label."""
        relative = path.relative_to(self.source_root)
        return relative.parts[0] if len(relative.parts) > 1 else "unclassified"

    def process_one(self, path: Path) -> ImageRecord:
        """Read metadata, validate, preprocess, and save one image."""
        class_name = self.class_for(path)
        file_size = path.stat().st_size
        try:
            with Image.open(path) as source:
                source.load()  # decode now; catches many truncated/corrupt images
                width, height = source.size
                image_format = source.format or path.suffix.lstrip(".").upper()
                processed = ImageOps.fit(
                    source.convert("RGB"),
                    self.size,
                    method=Image.Resampling.LANCZOS,
                )

            relative = path.relative_to(self.source_root).with_suffix(".jpg")
            destination = self.output_root / "processed" / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            processed.save(destination, "JPEG", quality=92)
            return ImageRecord(
                path.name,
                class_name,
                str(path),
                width,
                height,
                image_format,
                file_size,
                False,
            )
        except (OSError, ValueError, UnidentifiedImageError) as error:
            return ImageRecord(
                path.name,
                class_name,
                str(path),
                None,
                None,
                None,
                file_size,
                True,
                f"{type(error).__name__}: {error}",
            )

    def run(self) -> tuple[pd.DataFrame, dict[str, object]]:
        """Execute the full pipeline and return metadata plus EDA summary."""
        paths = self.discover()
        self.progress(f"Discovered {len(paths)} supported files")
        records: list[ImageRecord] = []

        with ThreadPoolExecutor(max_workers=self.workers) as executor:
            future_to_path = {executor.submit(self.process_one, path): path for path in paths}
            for completed, future in enumerate(as_completed(future_to_path), start=1):
                records.append(future.result())
                if completed % 25 == 0 or completed == len(paths):
                    self.progress(f"Processed {completed}/{len(paths)}")

        columns = [field.name for field in ImageRecord.__dataclass_fields__.values()]
        frame = pd.DataFrame((asdict(record) for record in records), columns=columns)
        self.output_root.mkdir(parents=True, exist_ok=True)
        csv_path = self.output_root / "image_dataset.csv"
        frame.to_csv(csv_path, index=False)

        valid = frame.loc[~frame["corrupted"]] if not frame.empty else frame
        summary: dict[str, object] = {
            "total_images": len(frame),
            "classes": int(frame["class_name"].nunique()) if not frame.empty else 0,
            "formats": sorted(valid["image_format"].dropna().unique().tolist()) if not valid.empty else [],
            "corrupted_images": int(frame["corrupted"].sum()) if not frame.empty else 0,
            "average_width": round(float(valid["width"].mean()), 2) if not valid.empty else 0,
            "average_height": round(float(valid["height"].mean()), 2) if not valid.empty else 0,
            "csv_path": str(csv_path),
        }

        self.progress(f"CSV saved to {csv_path}")
        self.progress(f"Summary: {summary}")
        return frame, summary


class DatasetManagerGUI:
    def __init__(self) -> None:
        import tkinter as tk
        from tkinter import filedialog, messagebox, ttk

        self.tk = tk
        self.filedialog = filedialog
        self.messagebox = messagebox
        self.root = tk.Tk()
        self.root.title("Image Dataset Management System")
        self.source = tk.StringVar()
        self.output = tk.StringVar()
        self.status = tk.StringVar(value="Select the source and output folders.")

        frame = ttk.Frame(self.root, padding=16)
        frame.grid(row=0, column=0, sticky="nsew")
        ttk.Label(frame, text="Image root").grid(row=0, column=0, sticky="w")
        ttk.Entry(frame, textvariable=self.source, width=58).grid(row=0, column=1, padx=6, pady=5)
        ttk.Button(frame, text="Browse", command=self.choose_source).grid(row=0, column=2)

        ttk.Label(frame, text="Output folder").grid(row=1, column=0, sticky="w")
        ttk.Entry(frame, textvariable=self.output, width=58).grid(row=1, column=1, padx=6, pady=5)
        ttk.Button(frame, text="Browse", command=self.choose_output).grid(row=1, column=2)

        self.run_button = ttk.Button(frame, text="Build Dataset", command=self.start)
        self.run_button.grid(row=2, column=1, pady=10)
        ttk.Label(frame, textvariable=self.status, wraplength=540).grid(
            row=3, column=0, columnspan=3, sticky="w"
        )

    def choose_source(self) -> None:
        selected = self.filedialog.askdirectory(title="Select image dataset root")
        if selected:
            self.source.set(selected)

    def choose_output(self) -> None:
        selected = self.filedialog.askdirectory(title="Select output folder")
        if selected:
            self.output.set(selected)

    def update_status(self, text: str) -> None:
        self.root.after(0, self.status.set, text)

    def start(self) -> None:
        source = Path(self.source.get())
        output = Path(self.output.get())
        if not source.is_dir() or not self.output.get():
            self.messagebox.showerror("Invalid folders", "Choose a valid source and output folder.")
            return
        self.run_button.state(["disabled"])
        thread = threading.Thread(target=self.execute, args=(source, output), daemon=True)
        thread.start()

    def execute(self, source: Path, output: Path) -> None:
        try:
            _, summary = ImageDatasetManager(
                source, output, progress=self.update_status
            ).run()
        except Exception as error:  # report unexpected GUI task errors without crashing Tk
            self.root.after(0, self.messagebox.showerror, "Processing failed", str(error))
        else:
            message = (
                f"Total images: {summary['total_images']}\n"
                f"Classes: {summary['classes']}\n"
                f"Formats: {', '.join(summary['formats'])}\n"
                f"Corrupted: {summary['corrupted_images']}\n"
                f"CSV: {summary['csv_path']}"
            )
            self.root.after(0, self.messagebox.showinfo, "Dataset complete", message)
        finally:
            self.root.after(0, self.run_button.state, ["!disabled"])

    def run(self) -> None:
        self.root.mainloop()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--workers", type=int, default=8)
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    if args.source and args.output:
        ImageDatasetManager(args.source, args.output, workers=args.workers).run()
    elif args.source or args.output:
        raise SystemExit("Use --source and --output together, or omit both to open the GUI.")
    else:
        DatasetManagerGUI().run()
