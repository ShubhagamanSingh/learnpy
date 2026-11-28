"""Question 14: Student class with percentage and grade calculation.

Marks are stored as a list, making the class work for any number of subjects.
The percentage is the arithmetic mean when each subject has the same maximum
mark. Grade boundaries can be changed in grade() if the institution uses a
different policy.
"""

from dataclasses import dataclass


@dataclass
class Student:
    name: str
    roll_no: str
    marks: list[float]

    def percentage(self) -> float:
        if not self.marks:
            return 0.0
        return sum(self.marks) / len(self.marks)

    def grade(self) -> str:
        score = self.percentage()
        if score >= 90:
            return "A+"
        if score >= 80:
            return "A"
        if score >= 70:
            return "B"
        if score >= 60:
            return "C"
        if score >= 50:
            return "D"
        return "F"

    def display(self) -> None:
        print(f"Name: {self.name}")
        print(f"Roll number: {self.roll_no}")
        print(f"Marks: {self.marks}")
        print(f"Percentage: {self.percentage():.2f}%")
        print(f"Grade: {self.grade()}\n")


if __name__ == "__main__":
    students = [
        Student("Aarav", "S001", [91, 86, 94, 89, 92]),
        Student("Diya", "S002", [78, 82, 75, 80, 77]),
        Student("Kabir", "S003", [62, 58, 66, 70, 64]),
    ]
    for student in students:
        student.display()
