<div align="center">

# 🛒 Retail Customer Intelligence

### End-to-end customer analytics on 500K+ retail transactions


*Exploratory Data Analysis · Revenue Analysis · RFM Segmentation · Cohort Retention*

</div>

---

## 📖 Overview

Most businesses sit on mountains of transactional data but struggle to turn it into decisions. This project simulates the full workflow of a Data Analyst tasked with answering one question from the CEO:

> *"We have thousands of customers and thousands of transactions — but who are our best customers, are we growing, and are customers actually coming back?"*

Using a real dataset of **541,909 transactions** from a UK-based online gift retailer, this project goes from raw CSV to actionable business recommendations across **9 analytical stages** and **15 charts**.

---

## 🎯 Business Questions Answered

| # | Question | Technique |
|:---:|---|---|
| 1 | What does our data look like — is it trustworthy? | Exploratory Data Analysis |
| 2 | Which countries and products drive our revenue? | Revenue Deep Dive |
| 3 | Is the business growing month over month? | Monthly Trend Analysis |
| 4 | Who are our most and least valuable customers? | RFM Scoring & Segmentation |
| 5 | Do customers come back after their first purchase? | Cohort Retention Analysis |

---

## 📊 Dataset

**Source:** [UCI Machine Learning Repository — Online Retail Dataset](https://archive.ics.uci.edu/ml/datasets/Online+Retail)

| Property | Value |
|---|---|
| Raw records | 541,909 rows |
| Clean records | ~397,000 rows (~75% retained) |
| Unique customers | ~4,300 |
| Time period | December 2010 — December 2011 |
| Geography | 37 countries |
| Business type | UK-based online gift retailer |

<details>
<summary><b>Column Descriptions</b> (click to expand)</summary>

| Column | Type | Description |
|---|---|---|
| `InvoiceNo` | string | Unique transaction ID. Prefix `C` = cancellation |
| `StockCode` | string | Unique product identifier |
| `Description` | string | Product name |
| `Quantity` | int | Units purchased per line item |
| `InvoiceDate` | datetime | Date and time of transaction |
| `UnitPrice` | float | Price per unit in British Pounds (£) |
| `CustomerID` | int | Unique customer identifier |
| `Country` | string | Country of the customer |

</details>

---

## 🗂️ Project Structure

```
retail-customer-intelligence/
│
├── 📓 online_retail_analysis.ipynb    ← Main notebook (all 9 stages)
├── 📄 README.md                       ← This file
├── 📄 requirements.txt                ← Python dependencies
├── 📄 online_retail.csv               ← Raw dataset (see Setup)
│
├── 📁 stages/                         ← Individual stage scripts
│   ├── stage6_monthly_trends.py
│   ├── stage7_revenue_deepdive.py
│   ├── stage8_rfm_analysis.py
│   └── stage9_cohort_analysis.py
│
└── 📁 charts/                         ← All 15 chart outputs (.png)
    ├── chart01_country_revenue.png
    ├── chart02_top_products.png
    ├── chart03_day_of_week.png
    ├── chart04_order_distribution.png
    ├── chart05_monthly_revenue.png
    ├── chart06_monthly_customers.png
    ├── chart07_revenue_vs_customers.png
    ├── chart08_top_customers.png
    ├── chart09_lorenz_curve.png
    ├── chart10_international_revenue.png
    ├── chart11_rfm_segments.png
    ├── chart12_rfm_heatmap.png
    ├── chart13_rfm_scatter.png
    ├── chart14_cohort_retention.png
    └── chart15_avg_retention_curve.png
```

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.9 or higher
- pip

### Steps

**1. Clone the repository**
```bash
git clone https://github.com/pokemon/retail-customer-intelligence.git
cd retail-customer-intelligence
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Download the dataset**

Download `Online Retail.xlsx` from the [UCI Repository](https://archive.ics.uci.edu/ml/datasets/Online+Retail), save it as `online_retail.csv` in the project root.

**4. Launch Jupyter and run**
```bash
jupyter notebook online_retail_analysis.ipynb
```

Run all cells **in order from top to bottom**.

> ⚠️ **Note:** Each stage builds on variables from the previous stage. If you restart the kernel, re-run all cells from Stage 1.

---

## 📈 Project Walkthrough

<details>
<summary><b>Stage 1–2 · Load & Explore</b></summary>

Load the raw dataset and take a structured first look:
- Shape, column names, data types via `df.info()`
- Missing value counts and percentages
- Statistical summary via `df.describe()` to catch suspicious values (negative quantities, zero prices)

**Key finding:** ~25% of rows have no `CustomerID` (guest checkouts). `InvoiceDate` is stored as a string and needs conversion. `Quantity` has a minimum of -80,995 (returns/cancellations).

</details>

<details>
<summary><b>Stage 3 · Data Cleaning</b></summary>

Systematic cleaning with a documented audit trail:

| Step | Action | Reason |
|---|---|---|
| 1 | Remove `InvoiceNo` starting with `C` | Cancellations |
| 2 | Remove `Quantity <= 0` | Returns and data errors |
| 3 | Remove `UnitPrice <= 0` | Invalid pricing entries |
| 4 | Drop rows with null `CustomerID` | Cannot do customer-level analysis |
| 5 | Convert `InvoiceDate` → datetime | Enable date arithmetic |
| 6 | Convert `CustomerID` → integer | IDs stored as floats by default |

Raw data is preserved in `df_raw` throughout. Never overwrite your source.

</details>

<details>
<summary><b>Stage 4 · Feature Engineering</b></summary>

New columns created to power all downstream analysis:

| Feature | Formula / Method | Used In |
|---|---|---|
| `TotalAmount` | `Quantity × UnitPrice` | Revenue calculations |
| `Month` | `.dt.to_period("M")` | GroupBy operations |
| `YearMonth` | Built from year + month strings | Chart x-axes |
| `DayOfWeek` | `.dt.day_name()` | Shopping pattern analysis |
| `Hour` | `.dt.hour` | Time-of-day analysis |
| `CohortMonth` | First purchase month per customer | Cohort retention |

</details>

<details>
<summary><b>Stage 5 · Exploratory Data Analysis</b></summary>

Four charts answering "what does our data look like?":

- **Top 10 Countries by Revenue** — horizontal bar chart
- **Top 10 Products by Quantity Sold** — horizontal bar chart
- **Orders by Day of Week** — bar chart with busiest day highlighted
- **Order Value Distribution** — histogram with median/mean reference lines

</details>

<details>
<summary><b>Stage 6 · Monthly Trend Analysis</b></summary>

Three charts tracking business health over time:

- Monthly revenue trend with fill and peak annotation
- Monthly active customer count
- **Dual-axis chart** combining both metrics using `ax.twinx()`

Month-over-month growth rates calculated with `.pct_change()`.

</details>

<details>
<summary><b>Stage 7 · Revenue Deep Dive</b></summary>

- **Pareto Analysis** — what % of revenue comes from the top 20% of customers?
- **Top 10 Customers** — individual customer revenue bar chart
- **Lorenz Curve** — visualises revenue concentration vs perfect equality
- **International Revenue** — top 10 countries excluding the dominant UK market

</details>

<details>
<summary><b>Stage 8 · RFM Analysis</b></summary>

Every customer is scored on three behavioural dimensions using `pd.qcut()`:

| Metric | Definition | Score 3 = | Score 1 = |
|---|---|---|---|
| **Recency** | Days since last purchase | Bought recently | Bought long ago |
| **Frequency** | Number of distinct orders | Buys often | Rarely buys |
| **Monetary** | Total spend | High spender | Low spender |

Scores are combined into a 3-digit `RFM_Score` (e.g. `"333"` = best possible). Customers are then labelled:

| Segment | Criteria | Marketing Action |
|---|---|---|
| 🏆 Best Customers | R=3, F=3, M=3 | VIP loyalty programme |
| 💚 Loyal Customers | R=3, F=3 | Reward and upsell |
| 🆕 Recent Customers | R=3 | Onboarding discount |
| 💰 High Spenders | M=3 | Premium product offers |
| 🔄 Frequent Buyers | F=3 | Increase basket size |
| ⚠️ At-Risk Customers | R=1, F=1 | Win-back email campaign |
| 📊 Regular Customers | All others | Standard engagement |

Three visualisations: segment bar chart, RFM profile heatmap, and 3D scatter plot.

</details>

<details>
<summary><b>Stage 9 · Cohort Retention Analysis</b></summary>

Customers are grouped by their **first purchase month** (cohort). We then track what percentage of each cohort returned in subsequent months.

Built using:
1. `groupby + min()` to find each customer's first purchase date
2. `CohortIndex` = months since first purchase
3. `pivot_table()` to reshape into a retention matrix
4. Division by cohort size to get retention percentages

**Output:** A retention heatmap and an average retention curve across all cohorts.

</details>

---

## 💡 Key Findings

| Area | Finding | Business Implication |
|---|---|---|
| **Revenue concentration** | Top 20% of customers drive ~80% of revenue | Protecting high-value customers is the #1 priority |
| **Seasonality** | Revenue peaks in November | Pre-Christmas demand — plan inventory and staffing early |
| **Post-peak drop** | Sharpest decline in January | Run January promotions to sustain momentum |
| **Retention cliff** | Biggest customer drop-off: Month 0 → Month 1 | First 30 days after acquisition is the highest-leverage retention window |
| **Geography** | UK dominates; Netherlands, Germany next | Strong European base for international expansion |

---

## 🧠 Technical Concepts Demonstrated

**Data Manipulation**
- Boolean filtering with `isnull()`, `notnull()`, `~`, `&`, `|`
- Method chaining: `groupby → agg → sort_values → head → reset_index`
- `pd.qcut()` for quantile-based binning with `duplicates='drop'`
- `pivot_table()` for reshaping long → wide format
- `pct_change()` for period-over-period growth rates
- `merge()` for joining DataFrames on a shared key

**Feature Engineering**
- Vectorised column creation with NumPy (`np.select`)
- Full `.dt` accessor toolkit for datetime decomposition
- Cohort month extraction via `groupby + transform + min`

**Visualisation**
- Dual-axis charts with `ax.twinx()`
- Heatmaps with raw value annotations and normalised colour scale
- Lorenz curve with shaded concentration area
- Histogram with median/mean reference lines via `ax.axvline()`
- Annotated peak labels with `ax.annotate()` and arrowprops

---

## 🚀 Future Extensions

- [ ] **Churn prediction model** — Logistic Regression or Random Forest trained on RFM features
- [ ] **Interactive dashboard** — rebuild charts in Plotly or deploy with Streamlit
- [ ] **K-Means clustering** — data-driven segmentation as an alternative to manual RFM rules
- [ ] **Market basket analysis** — product association rules using the Apriori algorithm
- [ ] **Customer Lifetime Value (CLV)** — predictive model for long-term customer value

---

## 🔧 Tech Stack

| Library | Version | Purpose |
|---|---|---|
| Python | 3.9+ | Core language |
| Pandas | 1.5+ | Data manipulation and analysis |
| NumPy | 1.23+ | Vectorised numerical operations |
| Matplotlib | 3.6+ | Base plotting and chart customisation |
| Seaborn | 0.12+ | Statistical visualisation and heatmaps |
| Jupyter | 6.5+ | Interactive notebook environment |

---


<div align="center">
<i>If you found this project helpful, consider giving it a ⭐ on GitHub!</i>
</div>
