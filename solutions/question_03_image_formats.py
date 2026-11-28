"""Question 3: Compare JPEG, PNG, BMP, and GIF image formats.

JPEG uses lossy compression and is efficient for photographs, but repeated
editing can introduce artifacts and it does not support transparency. PNG uses
lossless compression, preserves sharp edges, and supports alpha transparency,
making it suitable for screenshots, diagrams, and web graphics. BMP is often
uncompressed (or lightly compressed), produces large files, and is mainly used
when simple pixel storage or Windows compatibility matters. GIF uses a palette
of at most 256 colors, supports lossless palette compression and animation, and
works best for small animations or simple graphics rather than photographs.

The table printed by this program makes the comparison explicit.
"""


FORMATS = [
    {
        "format": "JPEG",
        "compression": "Lossy",
        "quality": "Good for photos; artifacts at high compression",
        "transparency_animation": "Neither",
        "best_use": "Photographs and compact web images",
    },
    {
        "format": "PNG",
        "compression": "Lossless",
        "quality": "Exact pixel preservation",
        "transparency_animation": "Alpha transparency",
        "best_use": "Screenshots, logos, diagrams, editing",
    },
    {
        "format": "BMP",
        "compression": "Usually none",
        "quality": "Exact but very large",
        "transparency_animation": "Limited/neither",
        "best_use": "Simple interchange and raw-like storage",
    },
    {
        "format": "GIF",
        "compression": "Lossless palette",
        "quality": "Limited to 256 colors",
        "transparency_animation": "Simple transparency and animation",
        "best_use": "Short animations and simple web graphics",
    },
]


def print_comparison() -> None:
    for item in FORMATS:
        print(f"\n{item['format']}")
        print(f"  Compression: {item['compression']}")
        print(f"  Quality: {item['quality']}")
        print(f"  Special support: {item['transparency_animation']}")
        print(f"  Suitable for: {item['best_use']}")


if __name__ == "__main__":
    print_comparison()
