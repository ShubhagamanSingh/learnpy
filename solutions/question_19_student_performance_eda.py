"""Question 19: Create and analyze a 20-record student-performance CSV.

The script creates a reproducible dataset, deliberately leaves two values
missing so missing-value detection is meaningful, writes the CSV, reads it
back, and performs every requested calculation. "Average marks" is defined as
the mean of Assignment_Score, Midterm_Score, and Final_Score.
"""

import argparse
from pathlib import Path

import pandas as pd


def create_dataset(csv_path: Path) -> None:
    departments = ["CSE", "ECE", "BBA", "CSE", "ME"]
    genders = ["F", "M", "F", "M"]
    records: list[dict[str, object]] = []
    for index in range(1, 21):
        assignment = 55 + (index * 7) % 43
        midterm = 50 + (index * 9) % 48
        final = 52 + (index * 11) % 47
        records.append(
            {
                "Student_ID": f"S{index:03d}",
                "Gender": genders[(index - 1) % len(genders)],
                "Age": 18 + index % 5,
                "Department": departments[(index - 1) % len(departments)],
                "Attendance": 62 + (index * 3) % 38,
                "Assignment_Score": assignment,
                "Midterm_Score": midterm,
                "Final_Score": final,
                "Study_Hours": round(1.5 + (index % 7) * 0.75, 2),
                "Result": "Pass" if final >= 40 else "Fail",
            }
        )

    records[4]["Study_Hours"] = None
    records[12]["Attendance"] = None
    pd.DataFrame(records).to_csv(csv_path, index=False)


def analyze(csv_path: Path) -> None:
    students = pd.read_csv(csv_path)
    score_columns = ["Assignment_Score", "Midterm_Score", "Final_Score"]
    students["Average_Marks"] = students[score_columns].mean(axis=1)

    print("Missing values per column:")
    print(students.isna().sum())
    print(f"\nOverall average marks: {students['Average_Marks'].mean():.2f}")

    highest = students.loc[students["Final_Score"].idxmax()]
    print(
        "Highest final score: "
        f"{highest['Student_ID']} with {highest['Final_Score']:.0f}"
    )

    print("\nAverage marks by department:")
    print(students.groupby("Department")["Average_Marks"].mean().round(2))

    print("\nStudents with attendance below 75%:")
    print(students.loc[students["Attendance"] < 75, ["Student_ID", "Attendance"]])


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=Path("student_performance.csv"))
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    create_dataset(args.csv)
    print(f"Created {args.csv} with 20 records.\n")
    analyze(args.csv)
