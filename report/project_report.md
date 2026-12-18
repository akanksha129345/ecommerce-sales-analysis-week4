# E-commerce Sales Analysis Report

## 1. Project Overview
This project analyzes e-commerce sales records using Python, Pandas, and Matplotlib.

## 2. Dataset and Cleaning
- Rows after cleaning: **98**
- Columns: **5**
- Missing cells after cleaning: **0**
- Duplicate rows after cleaning: **0**

Missing product names were filled with the most common product. Missing numeric values were filled using medians, missing sales values were recalculated, and invalid dates were filled using the most common valid date. Exact duplicate rows were removed.

## 3. Key Metrics
- **Total revenue:** ₹350,205.00
- **Average sale:** ₹3,573.52
- **Highest sale:** ₹11,992.00
- **Lowest sale:** ₹449.00
- **Total units sold:** 397

## 4. Visualizations

### Sales revenue by product
![Sales by product](../visualizations/sales_by_product.png)

### Monthly sales trend
![Monthly sales trend](../visualizations/monthly_sales_trend.png)

### Revenue distribution
![Revenue distribution](../visualizations/revenue_distribution.png)

## 5. Insights
1. **Top product:** Headphones generated the highest revenue (₹146,899.00).
2. **Best month:** 2026-03 had the highest recorded monthly revenue (₹128,315.00).
3. Product revenue differs across categories, so stock planning should consider both units sold and revenue.
4. The monthly line chart helps identify changes in sales over time. More months of data would be needed to confirm a long-term trend.

## 6. Conclusion
The project demonstrates a complete data analysis workflow: loading, validation, cleaning, analysis, visualization, and report creation. The charts make it easier to compare products and understand monthly sales patterns.
