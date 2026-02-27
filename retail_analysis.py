import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("online_retail.csv")

df = df.dropna(subset=["InvoiceNo"])
df = df[df["Quantity"]>0]
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["TotalAmount"] = df["Quantity"] * df["UnitPrice"]
print(df.head())


grouped_data = df.groupby("InvoiceNo")

invoice_date = grouped_data["InvoiceDate"].min()

total_quantity = grouped_data["Quantity"].sum()

total_amount = grouped_data["TotalAmount"].sum()

invoice_summary = pd.concat(
    [invoice_date, total_quantity, total_amount],
    axis=1
).reset_index()


amount_column = invoice_summary["TotalAmount"]

low_limit = amount_column.quantile(0.33)
high_limit = amount_column.quantile(0.66)

print("Low limit:", low_limit)
print("High limit:", high_limit)

segments = []

for amount in amount_column:
    if amount <= low_limit:
        segments.append("Low Value")
    elif amount <= high_limit:
        segments.append("Medium Value")
    else:
        segments.append("High Value")

invoice_summary["Segment"] = segments

print(invoice_summary["Segment"].value_counts())

sns.countplot(data=invoice_summary, x="Segment")
plt.title("Invoice Value Segmentation")
plt.show()

df["Month"] = df["InvoiceDate"].dt.to_period("M")
monthly_invoices = df.groupby("Month")["InvoiceNo"].nunique()
months = []

for date in df["InvoiceDate"]:
    month = date.to_period("M")
    months.append(month)


df["Month"] = months


monthly_count = {}


for month in df["Month"].unique():
    invoices = df[df["Month"] == month]["InvoiceNo"].nunique()
    monthly_count[month] = invoices


monthly_invoices = pd.Series(monthly_count)


print(monthly_invoices)


monthly_invoices.sort_index().plot(kind="line", marker="o")
plt.title("Monthly Active Customers ")
plt.xlabel("Month")
plt.ylabel("Number of Invoices")
plt.show()



last_date = df["InvoiceDate"].max()
print(last_date)


grouped_data = df.groupby("InvoiceNo")


recency_list = []
invoice_list = []

for invoice, data in grouped_data:
    last_purchase_date = data["InvoiceDate"].max()
    recency_days = (last_date - last_purchase_date).days

    invoice_list.append(invoice)
    recency_list.append(recency_days)


frequency_list = grouped_data["InvoiceNo"].count().values


monetary_list = grouped_data["TotalAmount"].sum().values


rfm = pd.DataFrame({
    "InvoiceNo": invoice_list,
    "Recency": recency_list,
    "Frequency": frequency_list,
    "Monetary": monetary_list
})


print(rfm.head())

rfm.columns = ["InvoiceNo", "Recency", "Frequency", "Monetary"]
print(rfm.head())

recency_groups = pd.qcut(rfm["Recency"], 3)

rfm["R_score"] = pd.qcut(rfm["Recency"], 3, labels=[3, 2, 1])

rfm["F_score"] = pd.qcut(rfm["Frequency"], 3, labels=[1, 2, 3])

rfm["M_score"] = pd.qcut(rfm["Monetary"], 3, labels=[1, 2, 3])

print(rfm[["Recency", "Frequency", "Monetary", "R_score", "F_score", "M_score"]].head())

r_score_str = rfm["R_score"].astype(str)
f_score_str = rfm["F_score"].astype(str)
m_score_str = rfm["M_score"].astype(str)


rfm["RFM_Score"] = r_score_str + f_score_str + m_score_str


print(rfm[["R_score", "F_score", "M_score", "RFM_Score"]].head())
def rfm_segment(row):
    if row["RFM_Score"] == "333":
        return "Best Customers"
    elif row["R_score"] == "3":
        return "Recent Customers"
    elif row["F_score"] == "3":
        return "Loyal Customers"
    elif row["M_score"] == "3":
        return "High Value Customers"
    else:
        return "Regular Customers"

rfm["Segment"] = rfm.apply(rfm_segment, axis=1)

print(rfm["Segment"].value_counts())
sns.countplot(data=rfm, x="Segment")
plt.xticks(rotation=45)
plt.title("RFM Customer Segments")
plt.show()

