"""Question 15: Employee base class with Manager and Developer subclasses.

The base class stores state shared by every employee. Each subclass adds one
role-specific attribute and overrides details(). super().details() reuses the
base implementation instead of duplicating the common formatting.
"""


class Employee:
    def __init__(self, name: str, salary: float) -> None:
        self.name = name
        self.salary = salary

    def details(self) -> str:
        return f"Name: {self.name}, Salary: Rs. {self.salary:,.2f}"


class Manager(Employee):
    def __init__(self, name: str, salary: float, team_size: int) -> None:
        super().__init__(name, salary)
        self.team_size = team_size

    def details(self) -> str:
        return f"Manager - {super().details()}, Team size: {self.team_size}"


class Developer(Employee):
    def __init__(self, name: str, salary: float, programming_language: str) -> None:
        super().__init__(name, salary)
        self.programming_language = programming_language

    def details(self) -> str:
        return (
            f"Developer - {super().details()}, "
            f"Primary language: {self.programming_language}"
        )


if __name__ == "__main__":
    employees: list[Employee] = [
        Manager("Meera", 95000, 8),
        Developer("Rohan", 80000, "Python"),
    ]
    for employee in employees:
        print(employee.details())
