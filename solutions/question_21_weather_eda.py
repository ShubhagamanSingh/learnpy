"""Question 21: Create a 30-day weather CSV and perform EDA.

The Pearson correlation coefficient summarizes the linear relationship between
temperature and humidity: values near -1 indicate a negative relationship,
near +1 a positive relationship, and near 0 little linear relationship.
Temperature outliers are detected with the IQR rule (below Q1 - 1.5*IQR or
above Q3 + 1.5*IQR).
"""

import argparse
from datetime import date, timedelta
from pathlib import Path

import pandas as pd


def create_dataset(csv_path: Path) -> None:
    conditions = ["Sunny", "Cloudy", "Rainy", "Sunny", "Partly Cloudy"]
    rows: list[dict[str, object]] = []
    start = date(2026, 7, 1)
    for index in range(30):
        temperature = 27 + (index % 8) * 0.9 - (index % 3) * 0.4
        if index == 24:
            temperature = 44.0  # deliberate candidate outlier
        humidity = 82 - (temperature - 27) * 2.2 + (index % 4)
        rainfall = 0 if index % 5 in (0, 1) else round((index * 3.7) % 28, 1)
        rows.append(
            {
                "Date": (start + timedelta(days=index)).isoformat(),
                "Temperature": round(temperature, 1),
                "Humidity": round(humidity, 1),
                "Rainfall": rainfall,
                "Wind_Speed": round(6 + (index * 1.7) % 18, 1),
                "Weather_Condition": conditions[index % len(conditions)],
            }
        )
    pd.DataFrame(rows).to_csv(csv_path, index=False)


def analyze(csv_path: Path) -> None:
    weather = pd.read_csv(csv_path, parse_dates=["Date"])
    temperature = weather["Temperature"]
    print(f"Mean temperature: {temperature.mean():.2f}")
    print(f"Median temperature: {temperature.median():.2f}")
    print(f"Minimum temperature: {temperature.min():.2f}")
    print(f"Maximum temperature: {temperature.max():.2f}")

    wettest = weather.loc[weather["Rainfall"].idxmax()]
    print(f"Wettest day: {wettest['Date'].date()} ({wettest['Rainfall']} mm)")

    correlation = weather["Temperature"].corr(weather["Humidity"])
    print(f"Temperature-humidity Pearson correlation: {correlation:.3f}")
    print(f"Most common condition: {weather['Weather_Condition'].mode().iloc[0]}")

    q1, q3 = temperature.quantile([0.25, 0.75])
    iqr = q3 - q1
    lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    outliers = weather.loc[(temperature < lower) | (temperature > upper), ["Date", "Temperature"]]
    print(f"\nIQR limits: {lower:.2f} to {upper:.2f}")
    print("Possible temperature outliers:")
    print(outliers if not outliers.empty else "None")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=Path("weather_30_days.csv"))
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    create_dataset(args.csv)
    print(f"Created {args.csv} with 30 daily records.\n")
    analyze(args.csv)
