"""Question 25: GUI-based Student Management System using Tkinter.

Tkinter is used because it is Python's standard cross-platform GUI toolkit.
The interface uses a root window, labels, entry widgets, buttons, StringVar
objects for reactive output, and grid geometry management. The Calculate
button validates marks, calculates a percentage, and displays a grade; Clear
resets every field.
"""

import tkinter as tk
from tkinter import messagebox, ttk


def grade_for(percentage: float) -> str:
    if percentage >= 90:
        return "A+"
    if percentage >= 80:
        return "A"
    if percentage >= 70:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 50:
        return "D"
    return "F"


class StudentManagementApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        root.title("Student Management System")
        root.resizable(False, False)

        self.name = tk.StringVar()
        self.roll_number = tk.StringVar()
        self.marks = [tk.StringVar() for _ in range(5)]
        self.percentage = tk.StringVar(value="-")
        self.grade = tk.StringVar(value="-")

        frame = ttk.Frame(root, padding=18)
        frame.grid(row=0, column=0)

        ttk.Label(frame, text="Student name").grid(row=0, column=0, sticky="w", pady=4)
        ttk.Entry(frame, textvariable=self.name, width=30).grid(row=0, column=1, pady=4)
        ttk.Label(frame, text="Roll number").grid(row=1, column=0, sticky="w", pady=4)
        ttk.Entry(frame, textvariable=self.roll_number).grid(row=1, column=1, pady=4)

        for index, mark in enumerate(self.marks, start=1):
            ttk.Label(frame, text=f"Subject {index} marks").grid(
                row=index + 1, column=0, sticky="w", pady=4
            )
            ttk.Entry(frame, textvariable=mark).grid(row=index + 1, column=1, pady=4)

        ttk.Label(frame, text="Percentage").grid(row=7, column=0, sticky="w", pady=4)
        ttk.Label(frame, textvariable=self.percentage).grid(row=7, column=1, sticky="w")
        ttk.Label(frame, text="Grade").grid(row=8, column=0, sticky="w", pady=4)
        ttk.Label(frame, textvariable=self.grade).grid(row=8, column=1, sticky="w")

        ttk.Button(frame, text="Calculate", command=self.calculate).grid(row=9, column=0, pady=12)
        ttk.Button(frame, text="Clear", command=self.clear).grid(row=9, column=1, pady=12)

    def calculate(self) -> None:
        if not self.name.get().strip() or not self.roll_number.get().strip():
            messagebox.showerror("Missing data", "Enter the student name and roll number.")
            return
        try:
            values = [float(mark.get()) for mark in self.marks]
        except ValueError:
            messagebox.showerror("Invalid marks", "Every mark must be numeric.")
            return
        if any(value < 0 or value > 100 for value in values):
            messagebox.showerror("Invalid marks", "Marks must be from 0 to 100.")
            return

        percentage = sum(values) / len(values)
        self.percentage.set(f"{percentage:.2f}%")
        self.grade.set(grade_for(percentage))

    def clear(self) -> None:
        self.name.set("")
        self.roll_number.set("")
        for mark in self.marks:
            mark.set("")
        self.percentage.set("-")
        self.grade.set("-")


if __name__ == "__main__":
    window = tk.Tk()
    StudentManagementApp(window)
    window.mainloop()
