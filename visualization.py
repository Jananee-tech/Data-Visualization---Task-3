"""Generate five business visualizations from the cleaned Superstore dataset."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import seaborn as sns

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "orders_clean.csv"
CHART_DIR = ROOT / "charts"
REPORT_DIR = ROOT / "reports"
CHART_DIR.mkdir(exist_ok=True)
REPORT_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid", context="notebook", palette="deep")
plt.rcParams.update({
    "figure.figsize": (11, 6),
    "axes.titlesize": 16,
    "axes.titleweight": "bold",
    "axes.labelsize": 11,
    "savefig.dpi": 180,
    "figure.facecolor": "white",
})

def money_axis(axis):
    axis.yaxis.set_major_formatter(mtick.StrMethodFormatter("${x:,.0f}"))

def save(fig, filename):
    fig.tight_layout()
    fig.savefig(CHART_DIR / filename, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: charts/{filename}")

def main():
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}. Place orders_clean.csv inside data/."
        )

    df = pd.read_csv(DATA_PATH)
    required = {"Category", "Sub-Category", "Region", "Sales", "Profit",
                "Order Date"}
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")

    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
    df["Profit"] = pd.to_numeric(df["Profit"], errors="coerce")
    df = df.dropna(subset=["Order Date", "Sales", "Profit"])

    # 1. Sales by category
    category_sales = df.groupby("Category")["Sales"].sum().sort_values()
    fig, ax = plt.subplots()
    bars = ax.barh(category_sales.index, category_sales.values)
    ax.set(title="Total Sales by Product Category",
           xlabel="Sales", ylabel="Category")
    money_axis(ax)
    ax.bar_label(bars, labels=[f"${v:,.0f}" for v in category_sales.values],
                 padding=4, fontsize=9)
    save(fig, "01_sales_by_category.png")

    # 2. Monthly sales trend
    monthly_sales = (df.set_index("Order Date")["Sales"]
                       .resample("MS").sum())
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(monthly_sales.index, monthly_sales.values,
            marker="o", linewidth=2, markersize=3)
    ax.fill_between(monthly_sales.index, monthly_sales.values, alpha=0.12)
    ax.set(title="Monthly Sales Trend", xlabel="Order month", ylabel="Sales")
    money_axis(ax)
    ax.tick_params(axis="x", rotation=45)
    save(fig, "02_monthly_sales_trend.png")

    # 3. Profit by category
    category_profit = (df.groupby("Category")["Profit"].sum()
                         .sort_values(ascending=False))
    fig, ax = plt.subplots()
    bars = ax.bar(category_profit.index, category_profit.values)
    ax.axhline(0, linewidth=0.9)
    ax.set(title="Total Profit by Product Category",
           xlabel="Category", ylabel="Profit")
    money_axis(ax)
    ax.bar_label(bars, labels=[f"${v:,.0f}" for v in category_profit.values],
                 padding=4, fontsize=9)
    save(fig, "03_profit_by_category.png")

    # 4. Sales by region
    region_sales = df.groupby("Region")["Sales"].sum().sort_values()
    fig, ax = plt.subplots()
    bars = ax.barh(region_sales.index, region_sales.values)
    ax.set(title="Total Sales by Region", xlabel="Sales", ylabel="Region")
    money_axis(ax)
    ax.bar_label(bars, labels=[f"${v:,.0f}" for v in region_sales.values],
                 padding=4, fontsize=9)
    save(fig, "04_sales_by_region.png")

    # 5. Top 10 sub-categories by sales
    top_subcats = (df.groupby("Sub-Category")["Sales"].sum()
                     .nlargest(10).sort_values())
    fig, ax = plt.subplots(figsize=(11, 7))
    bars = ax.barh(top_subcats.index, top_subcats.values)
    ax.set(title="Top 10 Sub-Categories by Sales",
           xlabel="Sales", ylabel="Sub-category")
    money_axis(ax)
    ax.bar_label(bars, labels=[f"${v:,.0f}" for v in top_subcats.values],
                 padding=4, fontsize=8)
    save(fig, "05_top_10_subcategories.png")

    # Export supporting summary tables.
    summary = pd.DataFrame({
        "Category": category_sales.index,
        "Total Sales": category_sales.values
    }).merge(category_profit.rename("Total Profit"),
             left_on="Category", right_index=True)
    summary.to_csv(REPORT_DIR / "category_performance.csv", index=False)
    region_sales.rename("Total Sales").to_csv(
        REPORT_DIR / "regional_sales.csv", header=True
    )
    monthly_sales.rename("Total Sales").to_csv(
        REPORT_DIR / "monthly_sales.csv", header=True
    )

    best_category = category_sales.idxmax()
    best_profit_category = category_profit.idxmax()
    best_region = region_sales.idxmax()
    best_subcategory = top_subcats.idxmax()
    insights = [
        "# Key Findings",
        "",
        f"- Highest-sales category: **{best_category}** "
        f"(${category_sales.max():,.2f}).",
        f"- Highest-profit category: **{best_profit_category}** "
        f"(${category_profit.max():,.2f}).",
        f"- Highest-sales region: **{best_region}** "
        f"(${region_sales.max():,.2f}).",
        f"- Top sub-category by sales: **{best_subcategory}** "
        f"(${top_subcats.max():,.2f}).",
        f"- Highest-sales month: **{monthly_sales.idxmax():%B %Y}** "
        f"(${monthly_sales.max():,.2f}).",
        "",
        "These findings describe this dataset only; they should not be "
        "interpreted as causal relationships.",
    ]
    (REPORT_DIR / "key_findings.md").write_text("\n".join(insights) + "\n")
    print(f"\nRows analyzed: {len(df):,}")
    print(f"Total sales: ${df['Sales'].sum():,.2f}")
    print(f"Total profit: ${df['Profit'].sum():,.2f}")
    print("All charts and summary reports generated successfully.")

if __name__ == "__main__":
    main()
