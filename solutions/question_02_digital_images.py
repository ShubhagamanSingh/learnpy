"""Question 2: Digital-image concepts demonstrated with a tiny RGB image.

A digital image is a rectangular grid of picture elements, or pixels. Each
pixel stores one or more numeric channel values. Resolution is the grid size
(width x height); more pixels usually preserve more spatial detail. In RGB,
three channels store red, green, and blue intensity, normally from 0 to 255.
A grayscale image has one intensity channel: 0 is black and 255 is white.

The program creates a 3 x 2 image, prints its resolution and channel values,
and converts it to grayscale. Pillow is required.
"""

from PIL import Image


def demonstrate_pixels() -> None:
    image = Image.new("RGB", (3, 2))
    pixels = image.load()
    pixels[0, 0] = (255, 0, 0)      # red
    pixels[1, 0] = (0, 255, 0)      # green
    pixels[2, 0] = (0, 0, 255)      # blue
    pixels[0, 1] = (255, 255, 255)  # white
    pixels[1, 1] = (128, 128, 128)  # gray
    pixels[2, 1] = (0, 0, 0)        # black

    print(f"Resolution: {image.width} x {image.height} pixels")
    print(f"Color mode: {image.mode}; channels: {image.getbands()}")
    for y in range(image.height):
        for x in range(image.width):
            print(f"Pixel ({x}, {y}) = {image.getpixel((x, y))}")

    grayscale = image.convert("L")
    print(f"Grayscale mode: {grayscale.mode}; channels: {grayscale.getbands()}")
    print("Grayscale pixel values:", list(grayscale.getdata()))


if __name__ == "__main__":
    demonstrate_pixels()
