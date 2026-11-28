"""Question 20: Prepare a 30-record retail sales dataset and perform EDA.

Sales is calculated as Price * Quantity * (1 - Discount). Product, category,
and region questions are answered with groupby sums so repeated transactions
are aggregated. "Low sales" means products whose total sales fall at or below
the first quartile of product totals; the definition is printed explicitly.
"""

import argparse
from datetime import date, timedelta
from pathlib import Path

import pandas as pd


PRODUCTS = [
    ("P001", "Laptop", "Electronics", 65000),
    ("P002", "Headphones", "Electronics", 2500),
    ("P003", "Office Chair", "Furniture", 8500),
    ("P004", "Desk", "Furniture", 12000),
    ("P005", "Notebook Pack", "Stationery", 450),
    ("P006", "Printer", "Electronics", 18000),
]
REGIONS = ["North", "South", "East", "West"]


def create_dataset(csv_path: Path) -> None:
    rows: list[dict[str, object]] = []
    start = date(2026, 1, 1)
    for index in range(30):
        product_id, name, category, price = PRODUCTS[index % len(PRODUCTS)]
        quantity = 1 + (index * 3) % 8
        discount = [0.00, 0.05, 0.10, 0.15][index % 4]
        rows.append(
            {
                "Product_ID": product_id,
                "Product_Name": name,
                "Category": category,
                "Price": price,
                "Quantity": quantity,
                "Discount": discount,
                "Sales": round(price * quantity * (1 - discount), 2),
                "Region": REGIONS[index % len(REGIONS)],
                "Date": (start + timedelta(days=index)).isoformat(),
            }
        )
    pd.DataFrame(rows).to_csv(csv_path, index=False)


def analyze(csv_path: Path) -> None:
    sales = pd.read_csv(csv_path, parse_dates=["Date"])
    product_sales = sales.groupby("Product_Name")["Sales"].sum().sort_values(ascending=False)
    category_sales = sales.groupby("Category")["Sales"].sum().sort_values(ascending=False)
    region_sales = sales.groupby("Region")["Sales"].sum().sort_values(ascending=False)

    print(f"Highest-sales product: {product_sales.index[0]} (Rs. {product_sales.iloc[0]:,.2f})")
    print(f"Highest-revenue category: {category_sales.index[0]} (Rs. {category_sales.iloc[0]:,.2f})")
    print(f"Highest-sales region: {region_sales.index[0]} (Rs. {region_sales.iloc[0]:,.2f})")
    print(f"Average product price: Rs. {sales['Price'].mean():,.2f}")
    print("\nMissing values:")
    print(sales.isna().sum())
    print(f"Duplicate rows: {sales.duplicated().sum()}")

    low_threshold = product_sales.quantile(0.25)
    print(f"\nLow-sales threshold (first quartile): Rs. {low_threshold:,.2f}")
    print(product_sales[product_sales <= low_threshold])


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=Path("sales_dataset.csv"))
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    create_dataset(args.csv)
    print(f"Created {args.csv} with 30 records.\n")
    analyze(args.csv)
