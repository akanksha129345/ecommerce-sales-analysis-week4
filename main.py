"""
Week 4: E-commerce Sales Analysis
Pipeline: load -> validate -> clean -> analyze -> visualize -> report.
Run from the project folder with: python main.py
"""

from pathlib import Path
import sys
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "sales_data.csv"
CHART_DIR = BASE_DIR / "visualizations"
REPORT_DIR = BASE_DIR / "report"
REQUIRED_COLUMNS = ["Date", "Product", "Quantity", "Unit_Price", "Total_Sales"]


def load_data(file_path: Path) -> pd.DataFrame:
    """Load the CSV and check that all required columns are present."""
    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}\n"
            "Make sure sales_data.csv is inside the data folder."
        )
    data = pd.read_csv(file_path)
    missing_columns = [col for col in REQUIRED_COLUMNS if col not in data.columns]
    if missing_columns:
        raise ValueError(f"CSV is missing required columns: {missing_columns}")
    if data.empty:
        raise ValueError("The dataset is empty. Please add sales records.")
    return data


def clean_data(data: pd.DataFrame) -> pd.DataFrame:
    """Clean missing values, convert types, and remove duplicate records."""
    cleaned = data.copy()
    cleaned["Date"] = pd.to_datetime(cleaned["Date"], errors="coerce")
    for col in ["Quantity", "Unit_Price", "Total_Sales"]:
        cleaned[col] = pd.to_numeric(cleaned[col], errors="coerce")

    # Fill missing product names with the most common product.
    if cleaned["Product"].notna().any():
        cleaned["Product"] = cleaned["Product"].fillna(cleaned["Product"].mode()[0])
    else:
        raise ValueError("Product column has no valid values.")

    # Fill missing numeric values with column medians.
    for col in ["Quantity", "Unit_Price"]:
        if cleaned[col].notna().any():
            cleaned[col] = cleaned[col].fillna(cleaned[col].median())
        else:
            raise ValueError(f"{col} column has no valid numeric values.")

    # Recalculate missing or invalid sales values from quantity x unit price.
    calculated_sales = cleaned["Quantity"] * cleaned["Unit_Price"]
    cleaned["Total_Sales"] = cleaned["Total_Sales"].fillna(calculated_sales)

    # Use the most common valid date for missing/invalid dates.
    if cleaned["Date"].notna().any():
        common_date = cleaned["Date"].mode()[0]
        cleaned["Date"] = cleaned["Date"].fillna(common_date)
    else:
        raise ValueError("Date column has no valid dates.")

    cleaned = cleaned.drop_duplicates().reset_index(drop=True)
    cleaned["Quantity"] = cleaned["Quantity"].round().astype(int)
    cleaned["Total_Sales"] = cleaned["Total_Sales"].round(2)
    return cleaned


def analyze_data(data: pd.DataFrame):
    """Calculate summary metrics and grouped sales information."""
    total_revenue = data["Total_Sales"].sum()
    average_sale = data["Total_Sales"].mean()
    total_units = data["Quantity"].sum()
    highest_sale = data["Total_Sales"].max()
    lowest_sale = data["Total_Sales"].min()

    product_summary = (
        data.groupby("Product", as_index=False)
        .agg(Units_Sold=("Quantity", "sum"), Revenue=("Total_Sales", "sum"))
        .sort_values("Revenue", ascending=False)
    )
    monthly_summary = data.assign(
        Month=data["Date"].dt.to_period("M").astype(str)
    ).groupby("Month", as_index=False)["Total_Sales"].sum()

    return {
        "total_revenue": total_revenue,
        "average_sale": average_sale,
        "total_units": total_units,
        "highest_sale": highest_sale,
        "lowest_sale": lowest_sale,
        "product_summary": product_summary,
        "monthly_summary": monthly_summary,
    }


def create_charts(data: pd.DataFrame, results: dict):
    """Create three clearly labelled charts and save them as PNG files."""
    CHART_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Bar chart: revenue by product.
    products = results["product_summary"]
    plt.figure(figsize=(10, 6))
    plt.bar(products["Product"], products["Revenue"])
    plt.title("Sales Revenue by Product")
    plt.xlabel("Product")
    plt.ylabel("Revenue")
    plt.xticks(rotation=20, ha="right")
    plt.grid(axis="y", alpha=0.25)
    plt.tight_layout()
    plt.savefig(CHART_DIR / "sales_by_product.png", dpi=150)
    plt.close()

    # 2. Line chart: monthly revenue trend.
    monthly = results["monthly_summary"]
    plt.figure(figsize=(9, 5))
    plt.plot(monthly["Month"], monthly["Total_Sales"], marker="o")
    plt.title("Monthly Sales Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(CHART_DIR / "monthly_sales_trend.png", dpi=150)
    plt.close()

    # 3. Pie chart: share of revenue by product.
    plt.figure(figsize=(8, 7))
    plt.pie(
        products["Revenue"],
        labels=products["Product"],
        autopct="%1.1f%%",
        startangle=90
    )
    plt.title("Revenue Distribution by Product")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "revenue_distribution.png", dpi=150)
    plt.close()


def create_report(data: pd.DataFrame, results: dict):
    """Write a Markdown report with metrics, charts, and plain-language insights."""
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    top_product = results["product_summary"].iloc[0]
    best_month = results["monthly_summary"].sort_values(
        "Total_Sales", ascending=False
    ).iloc[0]

    report = f"""# E-commerce Sales Analysis Report

## 1. Project Overview
This project analyzes e-commerce sales records using Python, Pandas, and Matplotlib.

## 2. Dataset and Cleaning
- Rows after cleaning: **{len(data)}**
- Columns: **{len(data.columns)}**
- Missing cells after cleaning: **{int(data.isna().sum().sum())}**
- Duplicate rows after cleaning: **{int(data.duplicated().sum())}**

Missing product names were filled with the most common product. Missing numeric values were filled using medians, missing sales values were recalculated, and invalid dates were filled using the most common valid date. Exact duplicate rows were removed.

## 3. Key Metrics
- **Total revenue:** ₹{results['total_revenue']:,.2f}
- **Average sale:** ₹{results['average_sale']:,.2f}
- **Highest sale:** ₹{results['highest_sale']:,.2f}
- **Lowest sale:** ₹{results['lowest_sale']:,.2f}
- **Total units sold:** {results['total_units']}

## 4. Visualizations

### Sales revenue by product
![Sales by product](../visualizations/sales_by_product.png)

### Monthly sales trend
![Monthly sales trend](../visualizations/monthly_sales_trend.png)

### Revenue distribution
![Revenue distribution](../visualizations/revenue_distribution.png)

## 5. Insights
1. **Top product:** {top_product['Product']} generated the highest revenue (₹{top_product['Revenue']:,.2f}).
2. **Best month:** {best_month['Month']} had the highest recorded monthly revenue (₹{best_month['Total_Sales']:,.2f}).
3. Product revenue differs across categories, so stock planning should consider both units sold and revenue.
4. The monthly line chart helps identify changes in sales over time. More months of data would be needed to confirm a long-term trend.

## 6. Conclusion
The project demonstrates a complete data analysis workflow: loading, validation, cleaning, analysis, visualization, and report creation. The charts make it easier to compare products and understand monthly sales patterns.
"""
    (REPORT_DIR / "project_report.md").write_text(report, encoding="utf-8")


def main():
    try:
        print("=" * 58)
        print("             E-COMMERCE SALES ANALYSIS")
        print("=" * 58)
        raw_data = load_data(DATA_FILE)
        print(f"\nRows loaded: {len(raw_data)}")
        print(f"Missing cells before cleaning: {int(raw_data.isna().sum().sum())}")
        print(f"Duplicate rows before cleaning: {int(raw_data.duplicated().sum())}")

        cleaned = clean_data(raw_data)
        print(f"Rows after cleaning: {len(cleaned)}")
        print(f"Missing cells after cleaning: {int(cleaned.isna().sum().sum())}")

        results = analyze_data(cleaned)
        print("\nSALES SUMMARY")
        print(f"Total revenue: ₹{results['total_revenue']:,.2f}")
        print(f"Average sale: ₹{results['average_sale']:,.2f}")
        print(f"Highest sale: ₹{results['highest_sale']:,.2f}")
        print(f"Lowest sale: ₹{results['lowest_sale']:,.2f}")
        print(f"Total units sold: {results['total_units']}")
        print("\nProduct-wise summary:")
        print(results["product_summary"].to_string(index=False))

        cleaned.to_csv(DATA_FILE.parent / "cleaned_sales_data.csv", index=False)
        create_charts(cleaned, results)
        create_report(cleaned, results)

        print("\nCreated files:")
        print("- data/cleaned_sales_data.csv")
        print("- visualizations/sales_by_product.png")
        print("- visualizations/monthly_sales_trend.png")
        print("- visualizations/revenue_distribution.png")
        print("- report/project_report.md")
        print("\nAnalysis completed successfully!")

    except (FileNotFoundError, ValueError, pd.errors.ParserError) as error:
        print(f"\nInput/data error: {error}")
        sys.exit(1)
    except Exception as error:
        print(f"\nUnexpected error: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
