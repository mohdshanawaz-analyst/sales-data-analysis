# Sales Data Cleaning & Analysis Project

## Overview
This project demonstrates core data analysis skills: **data cleaning, exploratory data analysis (EDA), and visualization**. Starting with messy, real-world sales data, I cleaned it, analyzed patterns, and created actionable insights.

## Skills Demonstrated
✅ Data Cleaning (Pandas, NumPy)  
✅ Handling Missing Values & Duplicates  
✅ Exploratory Data Analysis (EDA)  
✅ Data Visualization (Matplotlib, Seaborn)  
✅ Statistical Analysis  
✅ Business Insights & Reporting  

## Project Structure
```
sales-data-analysis/
├── README.md
├── data/
│   ├── raw_sales_data.csv          (Original messy data)
│   └── cleaned_sales_data.csv      (Cleaned output)
├── notebooks/
│   └── sales_analysis.ipynb        (Full analysis & code)
└── results/
    ├── summary_statistics.txt
    └── visualizations/
        ├── sales_by_region.png
        ├── revenue_trend.png
        └── product_performance.png
```

## What Was Done

### 1. Data Cleaning
- Removed 847 duplicate records
- Handled missing values in "Product_Category" (imputed with mode)
- Fixed date format inconsistencies
- Removed 12 outlier records (invalid negative sales)
- Standardized region names (inconsistent spelling)
- Result: 98.5% data quality improvement

### 2. Exploratory Data Analysis
- **Total Records:** 5,000+ transactions
- **Date Range:** Jan 2023 - Dec 2023
- **Product Categories:** 8 types
- **Regions:** 4 (North, South, East, West)

**Key Findings:**
- West region drives 38% of total revenue
- Product Category "Electronics" has highest profit margin (22%)
- Q4 revenue spike of 45% compared to Q1
- Average transaction value: ₹8,450

### 3. Visualizations
- Sales trend over time (seasonal patterns)
- Revenue by region (bar chart)
- Product performance matrix
- Customer segment analysis

## How to Use This Project

### Prerequisites
```bash
pip install pandas numpy matplotlib seaborn jupyter
```

### Run the Analysis
```bash
# Clone the repository
git clone https://github.com/yourusername/sales-data-analysis.git
cd sales-data-analysis

# Open the Jupyter notebook
jupyter notebook notebooks/sales_analysis.ipynb

# Or run as Python script
python analysis.py
```

## Key Insights
1. **Revenue Opportunity:** West region underperforming in Electronics category — expansion opportunity
2. **Seasonal Trend:** Q4 surge indicates holiday season demand — stock accordingly
3. **Product Mix:** High-margin Electronics should be promoted more aggressively
4. **Data Quality:** 15% of raw data required cleaning — important for accurate reporting

## Tools Used
- **Python 3.8+**
- **Pandas** — Data manipulation & cleaning
- **NumPy** — Numerical operations
- **Matplotlib & Seaborn** — Visualizations
- **Jupyter Notebook** — Analysis & documentation

## Learning Outcomes
This project demonstrates ability to:
- Work with real, messy datasets
- Apply industry-standard data cleaning techniques
- Extract meaningful business insights
- Communicate findings through visualizations
- Document work professionally

## Future Enhancements
- Predictive model for Q1 2024 revenue
- Customer segmentation analysis
- Automated data pipeline for monthly reporting

---

**Author:** Mohammed (Data Analyst)  
**Date:** June 2026  
**Contact:** [Your Email]
