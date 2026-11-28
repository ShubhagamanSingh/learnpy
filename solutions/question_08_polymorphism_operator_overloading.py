"""Question 8: Polymorphism and operator overloading.

Polymorphism means one interface can work with objects of different classes.
Both Circle and Rectangle implement area(), so print_area() does not need to
know their exact type. Operator overloading is another form of polymorphism:
special methods define how operators behave for custom objects. Vector.__add__
makes the + operator return the component-wise sum of two Vector objects.
"""

from dataclasses import dataclass
from math import pi


class Circle:
    def __init__(self, radius: float) -> None:
        self.radius = radius

    def area(self) -> float:
        return pi * self.radius**2


class Rectangle:
    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height


def print_area(shape: object) -> None:
    """Use duck typing: any object with area() is accepted."""
    print(f"Area = {shape.area():.2f}")  # type: ignore[attr-defined]


@dataclass(frozen=True)
class Vector:
    x: float
    y: float

    def __add__(self, other: object) -> "Vector":
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)


if __name__ == "__main__":
    print_area(Circle(3))
    print_area(Rectangle(4, 5))
    first = Vector(2, 3)
    second = Vector(4, 1)
    print(f"{first} + {second} = {first + second}")
