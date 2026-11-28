"""Question 23: Basic EDA for an employee dataset.

If no CSV is supplied, the script creates a small example dataset. It then
reports salary and experience averages, department salary means, missing-value
counts, the best performance score, and the Pearson correlation between
experience and salary.
"""

import argparse
from pathlib import Path

import pandas as pd


def create_example(csv_path: Path) -> None:
    rows = []
    departments = ["Engineering", "HR", "Sales", "Finance"]
    genders = ["F", "M", "F", "M", "Non-binary"]
    for index in range(1, 17):
        experience = 1 + (index * 2) % 14
        rows.append(
            {
                "Employee_ID": f"E{index:03d}",
                "Age": 22 + (index * 3) % 30,
                "Gender": genders[index % len(genders)],
                "Department": departments[index % len(departments)],
                "Salary": 32000 + experience * 4200 + (index % 4) * 1500,
                "Experience": experience,
                "Performance_Score": round(2.5 + (index % 6) * 0.45, 2),
                "Working_Hours": 38 + index % 8,
            }
        )
    rows[7]["Working_Hours"] = None
    pd.DataFrame(rows).to_csv(csv_path, index=False)


def analyze(csv_path: Path) -> None:
    employees = pd.read_csv(csv_path)
    print(f"Average salary: Rs. {employees['Salary'].mean():,.2f}")
    department_salary = employees.groupby("Department")["Salary"].mean().sort_values(ascending=False)
    print(
        "Highest average-salary department: "
        f"{department_salary.index[0]} (Rs. {department_salary.iloc[0]:,.2f})"
    )
    print(f"Average experience: {employees['Experience'].mean():.2f} years")
    print("\nMissing values:")
    print(employees.isna().sum())
    top = employees.loc[employees["Performance_Score"].idxmax()]
    print(f"\nHighest performance: {top['Employee_ID']} ({top['Performance_Score']})")
    correlation = employees["Experience"].corr(employees["Salary"])
    print(f"Experience-salary Pearson correlation: {correlation:.3f}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=Path("employee_dataset.csv"))
    parser.add_argument("--use-existing", action="store_true")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    if not args.use_existing:
        create_example(args.csv)
    analyze(args.csv)
