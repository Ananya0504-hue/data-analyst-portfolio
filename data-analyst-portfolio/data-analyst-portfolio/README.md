# Data Analyst Portfolio — Sales Performance Analysis

**Project structure**
```
data-analyst-portfolio/
├── 1_data/
│   └── sales_data.csv
├── 2_notebooks/
│   └── sales_analysis.ipynb
├── 3_scripts/
│   └── data_cleaning.py
├── 4_reports/
│   └── sales_report.pdf  # optional (placeholder)
├── dashboard/
│   └── powerbi_dashboard.pbix  # optional (placeholder)
├── README.md
└── requirements.txt
```

## Overview
This portfolio project demonstrates typical data analyst workflows:
1. Data cleaning and transformation
2. Exploratory data analysis (EDA)
3. Visualizations and insights
4. (Optional) Power BI dashboard

## How to run
1. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate   # on Windows: venv\Scripts\activate
   pip install -r requirements.txt
   jupyter notebook
   ```
2. Open `2_notebooks/sales_analysis.ipynb` and run cells.

## Power BI
I cannot generate a `.pbix` Power BI file here, but you can create one by:
1. Open Power BI Desktop.
2. Import `1_data/sales_data.csv`.
3. Build visuals: monthly revenue, top products, regional sales map.
4. Save as `dashboard/powerbi_dashboard.pbix` and add to this repo.

## What to include before pushing to GitHub
- Optionally replace `1_data/sales_data.csv` with your real dataset.
- Add `4_reports/sales_report.pdf` exported from notebook or Power BI.
- (Optional) Add `dashboard/powerbi_dashboard.pbix`.

## License
MIT
