<<<<<<< HEAD
# Week 4: E-commerce Sales Analysis

A beginner-friendly data analysis project using **Python, Pandas, and Matplotlib**.

## Features
- Loads and validates a CSV dataset.
- Cleans missing values and removes duplicate records.
- Calculates sales metrics and product-wise summaries.
- Creates a bar chart, line chart, and pie chart.
- Generates a written Markdown report with insights.

## Project Structure
```text
ecommerce_sales_analysis_week4/
├── main.py
├── README.md
├── requirements.txt
├── data/
│   └── sales_data.csv
├── visualizations/
└── report/
    ├── project_report.md
    └── documentation.md
```

## Setup (Windows PowerShell)
1. Install Python 3.10 or newer.
2. Open PowerShell in this project folder.
3. (Recommended) Create a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
4. Install packages:
   ```powershell
   python -m pip install -r requirements.txt
   ```
5. Run the project:
   ```powershell
   python main.py
   ```

If PowerShell blocks `pip.exe`, use `python -m pip`. If your computer's security policy blocks package installation too, ask your administrator or use an approved Python environment. Do not disable security controls.

## Output
Running `main.py` creates:
- `data/cleaned_sales_data.csv`
- `visualizations/sales_by_product.png`
- `visualizations/monthly_sales_trend.png`
- `visualizations/revenue_distribution.png`
- `report/project_report.md`

## Dataset Note
The included `data/sales_data.csv` is a 100-row practice dataset with the same five-column structure as the Week 3 dataset (`Date`, `Product`, `Quantity`, `Unit_Price`, `Total_Sales`). To analyze your exact Week 3 data, replace this CSV with your original file, keeping the same five column names.

## Screenshots for Submission
After running the program, take your own screenshots of:
1. The project folder in VS Code.
2. The successful PowerShell output.
3. Each generated chart.
4. The generated Markdown report.

## Technical Concepts
- **Pandas:** CSV loading, missing-value handling, duplicate removal, grouping, and summary calculations.
- **Matplotlib:** Bar, line, and pie charts with titles and axis labels.
- **Error handling:** Checks for missing files, missing columns, empty datasets, invalid data, and unexpected errors.
=======
# ecommerce-sales-analysis-week4
>>>>>>> 57f7c59cbf5182d38a66a12f65ec47cbac2c0319
