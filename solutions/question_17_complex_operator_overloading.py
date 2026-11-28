"""Question 17: Add ComplexNumber objects by overloading the + operator."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ComplexNumber:
    real: float
    imaginary: float

    def __add__(self, other: object) -> "ComplexNumber":
        if not isinstance(other, ComplexNumber):
            return NotImplemented
        return ComplexNumber(
            self.real + other.real,
            self.imaginary + other.imaginary,
        )

    def __str__(self) -> str:
        sign = "+" if self.imaginary >= 0 else "-"
        return f"{self.real:g} {sign} {abs(self.imaginary):g}i"


if __name__ == "__main__":
    c1 = ComplexNumber(4, 5)
    c2 = ComplexNumber(2, -3)
    c3 = c1 + c2
    print(f"({c1}) + ({c2}) = {c3}")
