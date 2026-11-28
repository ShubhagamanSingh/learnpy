"""Question 9: Abstract classes, ABC, and @abstractmethod.

An abstract class defines a common contract and may provide shared behavior,
but it is not intended to be instantiated directly. ABC marks a class as an
abstract base class. @abstractmethod marks operations that concrete subclasses
must implement. Python prevents instantiation until all abstract methods have
implementations, which catches incomplete designs early.
"""

from abc import ABC, abstractmethod
from math import pi


class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        """Return the shape's area."""

    def describe(self) -> str:
        return f"{type(self).__name__} area = {self.area():.2f}"


class Circle(Shape):
    def __init__(self, radius: float) -> None:
        self.radius = radius

    def area(self) -> float:
        return pi * self.radius**2


class Rectangle(Shape):
    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height


if __name__ == "__main__":
    shapes: list[Shape] = [Circle(2.5), Rectangle(4, 6)]
    for shape in shapes:
        print(shape.describe())
    # Shape() would raise TypeError because area() is abstract.
