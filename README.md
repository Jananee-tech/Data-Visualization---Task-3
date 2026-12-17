# CodeAlpha – Data Visualization: Superstore Sales Analysis

**Internship task:** Task 3 – Data Visualization  
**Tools:** Python, Pandas, Matplotlib, Seaborn

## Project overview

This project turns the cleaned Superstore orders dataset from Task 2 into five
business-focused visualizations. The goal is to communicate sales and profit
patterns clearly and support data-driven discussion.

## Visualizations

1. **Sales by category** – compares total sales across product categories.
2. **Monthly sales trend** – shows how sales change over time.
3. **Profit by category** – compares the profit contribution of each category.
4. **Sales by region** – compares sales performance across regions.
5. **Top 10 sub-categories** – identifies the sub-categories with the highest sales.

Generated charts are saved in `charts/`. Supporting summary tables and
automatically calculated findings are saved in `reports/`.

## Project structure

```text
CodeAlpha_DataVisualization/
├── data/
│   └── orders_clean.csv
├── charts/
│   ├── 01_sales_by_category.png
│   ├── 02_monthly_sales_trend.png
│   ├── 03_profit_by_category.png
│   ├── 04_sales_by_region.png
│   └── 05_top_10_subcategories.png
├── reports/
│   ├── category_performance.csv
│   ├── regional_sales.csv
│   ├── monthly_sales.csv
│   └── key_findings.md
├── visualization.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup

Python 3.10 or newer is recommended.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## Run the project

From the project root:

```bash
python3 visualization.py
```

The script reads `data/orders_clean.csv`, creates the five PNG charts in
`charts/`, and writes summary CSV files and key findings into `reports/`.
Running it again regenerates the outputs from the dataset.

## Dataset note

`data/orders_clean.csv` is the cleaned 10,192-row orders file prepared for
the user's separate Task 2 EDA project. The original Task 2 project is not
modified. This repository is a separate Task 3 deliverable.

## GitHub repository

Suggested repository name: `CodeAlpha_DataVisualization`

```bash
git init
git add .
git commit -m "Complete CodeAlpha data visualization task"
git branch -M main
git remote add origin git@github.com:Jananee-tech/CodeAlpha_DataVisualization.git
git push -u origin main
```

## Scope

This is a descriptive visualization project. The charts summarize observed
patterns and do not establish causation.
