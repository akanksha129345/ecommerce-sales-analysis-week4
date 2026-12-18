# Project Documentation

## 1. Project Overview
The E-commerce Sales Analysis project studies sales records to understand revenue, product performance, and changes in sales over time.

## 2. Objectives
- Load sales data from a CSV file.
- Find and handle missing or invalid values.
- Remove duplicate records.
- Calculate useful sales metrics.
- Display findings using at least two chart types.
- Create a written report with meaningful insights.

## 3. Tools and Libraries
- Python 3.10+
- Pandas: data loading, cleaning, grouping, and calculations.
- Matplotlib: chart creation.
- pathlib: safe file and folder paths.

## 4. Code Structure
- `load_data()`: checks the dataset and required columns, then loads the CSV.
- `clean_data()`: converts data types, fills missing values, and removes duplicates.
- `analyze_data()`: calculates totals, averages, and product/month summaries.
- `create_charts()`: creates bar, line, and pie charts.
- `create_report()`: writes the report and insights.
- `main()`: runs the full workflow and handles errors.

## 5. Data Cleaning
- Missing product names: filled with the most common product.
- Missing quantity and unit price: filled with the median.
- Missing total sales: recalculated as quantity multiplied by unit price.
- Missing/invalid dates: filled with the most common valid date.
- Duplicate rows: removed.

These are simple demonstration choices. For a real business dataset, confirm the correct business rule before filling missing values.

## 6. Visualizations
1. Bar chart: compares revenue by product.
2. Line chart: shows monthly revenue changes.
3. Pie chart: shows each product's share of total revenue.

## 7. Insights
The generated report identifies the highest-revenue product and the month with the highest sales. It also explains how product revenue and monthly sales patterns can support stock and business planning.

## 8. Testing and Validation
| Test | Expected result |
|---|---|
| Run with the included CSV | Analysis completes |
| Remove the CSV temporarily | Clear file-not-found message |
| Remove a required column | Clear validation error |
| Include blank cells | Cleaning step handles supported missing values |
| Run the project again | Charts and report are regenerated |

## 9. Screenshots
Add your own screenshots after running the project:
- Screenshot 1: project files in VS Code.
- Screenshot 2: successful terminal output.
- Screenshot 3: bar chart.
- Screenshot 4: line chart.
- Screenshot 5: pie chart.
- Screenshot 6: report opened in a text or Markdown editor.

Do not insert screenshots that you have not personally captured.

## 10. Conclusion
This project demonstrates the complete data analysis pipeline: load, validate, clean, analyze, visualize, and communicate results. It uses three chart types and a written report to make the results easier to understand.
