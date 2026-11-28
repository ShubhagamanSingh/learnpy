"""Question 29: Generate 50 customer records and perform complete EDA.

High-value customers are defined as records at or above the 75th percentile of
Purchase_Amount. The script saves three plots: purchase amount by category,
average purchase amount by city, and a correlation heatmap for numerical
variables. Matplotlib's non-interactive backend makes the program work in a
terminal or automated environment.
"""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def create_dataset(csv_path: Path) -> None:
    cities = ["Delhi", "Mumbai", "Bengaluru", "Kolkata", "Chennai"]
    # Electronics appears twice in the cycle, creating a clear most-popular category.
    category_cycle = ["Electronics", "Electronics", "Clothing", "Books", "Home", "Sports"]
    payments = ["UPI", "Card", "Cash", "Net Banking"]
    genders = ["F", "M", "Non-binary"]
    rows = []
    for index in range(1, 51):
        amount = 750 + (index * 1379) % 28000
        rating = round(2.5 + (index % 6) * 0.5, 1)
        rows.append(
            {
                "Customer_ID": f"C{index:03d}",
                "Age": 18 + (index * 7) % 48,
                "Gender": genders[index % len(genders)],
                "City": cities[index % len(cities)],
                "Product_Category": category_cycle[index % len(category_cycle)],
                "Purchase_Amount": amount,
                "Number_of_Orders": 1 + (index * 3) % 15,
                "Rating": rating,
                "Payment_Method": payments[index % len(payments)],
                "Customer_Satisfaction": "High" if rating >= 4 else "Medium" if rating >= 3 else "Low",
            }
        )
    rows[9]["Rating"] = None
    pd.DataFrame(rows).to_csv(csv_path, index=False)


def analyze(csv_path: Path, plots_dir: Path) -> None:
    customers = pd.read_csv(csv_path)
    print("Dataset information:")
    customers.info()
    print("\nMissing values:")
    print(customers.isna().sum())
    print(f"Duplicate rows: {customers.duplicated().sum()}")
    print("\nDescriptive statistics:")
    print(customers.describe(include="all"))

    popular = customers["Product_Category"].mode().iloc[0]
    city_average = customers.groupby("City")["Purchase_Amount"].mean().sort_values(ascending=False)
    print(f"\nMost popular category: {popular}")
    print(f"Highest-average city: {city_average.index[0]} (Rs. {city_average.iloc[0]:,.2f})")
    print(f"Average customer rating: {customers['Rating'].mean():.2f}")

    threshold = customers["Purchase_Amount"].quantile(0.75)
    high_value = customers.loc[
        customers["Purchase_Amount"] >= threshold,
        ["Customer_ID", "Purchase_Amount"],
    ].sort_values("Purchase_Amount", ascending=False)
    print(f"\nHigh-value threshold: Rs. {threshold:,.2f}")
    print(high_value)

    numeric = customers.select_dtypes(include="number")
    correlations = numeric.corr()
    print("\nNumerical correlations:")
    print(correlations.round(3))

    plots_dir.mkdir(parents=True, exist_ok=True)
    customers.groupby("Product_Category")["Purchase_Amount"].sum().sort_values().plot.barh()
    plt.title("Purchase Amount by Product Category")
    plt.tight_layout()
    plt.savefig(plots_dir / "category_purchases.png")
    plt.close()

    city_average.sort_values().plot.barh(color="teal")
    plt.title("Average Purchase Amount by City")
    plt.tight_layout()
    plt.savefig(plots_dir / "city_average.png")
    plt.close()

    figure, axis = plt.subplots(figsize=(8, 6))
    image = axis.imshow(correlations, cmap="coolwarm", vmin=-1, vmax=1)
    axis.set_xticks(range(len(correlations.columns)), correlations.columns, rotation=45, ha="right")
    axis.set_yticks(range(len(correlations.index)), correlations.index)
    figure.colorbar(image, ax=axis, label="Correlation")
    axis.set_title("Correlation Heatmap")
    figure.tight_layout()
    figure.savefig(plots_dir / "correlation_heatmap.png")
    plt.close(figure)
    print(f"\nSaved three plots in {plots_dir.resolve()}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=Path("customer_purchases.csv"))
    parser.add_argument("--plots", type=Path, default=Path("customer_eda_plots"))
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    create_dataset(args.csv)
    analyze(args.csv, args.plots)
