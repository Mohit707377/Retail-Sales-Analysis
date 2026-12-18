# Retail Sales & Profitability Analysis

## Business problem
Analyse sales, profit, product performance and regional trends for a fictional retail business.

## Dataset
- CSV: `data/dataset.csv`
- Excel: `data/dataset.xlsx`
- Rows: 1,000 | Columns: 12
- **Data disclaimer:** Synthetic dataset created for portfolio practice. It is not real company, customer or employee data.

## Tools
Excel | SQL | Python (Pandas, Matplotlib) | Power BI

## Business questions
1. Which region generates the highest sales?
2. Which category contributes the most profit?
3. What are the monthly sales trends?
4. Which products sell the most units?

## KPIs
- Total Sales
- Total Profit
- Order Count
- Units Sold
- Profit Margin

## Power BI visuals
- Monthly sales trend line chart
- Sales by region bar chart
- Profit by category
- Top products table
- Slicers for date, region and category

## How to use
1. Open the Excel workbook and inspect data types, blanks and duplicates.
2. Import `data/dataset.csv` into SQL as a table named `project_data`; run `sql/analysis.sql`.
3. Install dependencies with `pip install -r requirements.txt`.
4. Run `python python/analysis.py`.
5. Import the CSV into Power BI Desktop and follow `powerbi/dashboard_guide.md`.
6. Save your `.pbix` and screenshots in this repository before publishing.

## Repository contents
`data/` datasets | `sql/` analysis queries | `python/` analysis script | `powerbi/` dashboard instructions
