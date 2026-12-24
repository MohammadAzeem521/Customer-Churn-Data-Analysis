
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("customer_churn_data.csv")

# 1. Churn by Contract Type
print("\nChurn by Contract Type:")

contract_churn = (
    df.groupby("ContractType")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .sort_values(ascending=False)
)

print(contract_churn)

# 2. Churn by Subscription Plan
print("\nChurn by Subscription Plan:")

plan_churn = (
    df.groupby("SubscriptionPlan")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .sort_values(ascending=False)
)

print(plan_churn)

# 3. Churn by Age Group
print("\nChurn by Age Group:")

age_churn = (
    df.groupby("AgeGroup")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .sort_values(ascending=False)
)

print(age_churn)

# 4. Churn by Region
print("\nChurn by Region:")

region_churn = (
    df.groupby("Region")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .sort_values(ascending=False)
)

print(region_churn)

# 5. Monthly Churn Trend

df["ChurnDate"] = pd.to_datetime(df["ChurnDate"])

churned_customers = df[df["Churn"] == "Yes"].copy()

churned_customers["ChurnMonth"] = (
    churned_customers["ChurnDate"].dt.to_period("M")
)

monthly_churn = (
    churned_customers.groupby("ChurnMonth")
    .size()
)

print("\nMonthly Churn Customers:")
print(monthly_churn)

import matplotlib.pyplot as plt

monthly_churn.index = monthly_churn.index.astype(str)

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_churn.index,
    monthly_churn.values,
    marker="o",
    linewidth=2
)

plt.title("Monthly Customer Churn Trend - 2026")
plt.xlabel("Month")
plt.ylabel("Number of Churned Customers")
plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()
plt.savefig("monthly_churn_trend.png", dpi=300)
plt.show()
# 6. Monthly Churn Rate Analysis

df["JoinDate"] = pd.to_datetime(df["JoinDate"])
df["ChurnDate"] = pd.to_datetime(df["ChurnDate"])

months = pd.date_range("2026-01-01", "2026-12-01", freq="MS")

monthly_rates = []

for month in months:

    month_end = month + pd.offsets.MonthEnd(0)

    eligible_customers = df[
        df["JoinDate"] <= month_end
    ]

    churned_customers = eligible_customers[
        (eligible_customers["Churn"] == "Yes") &
        (eligible_customers["ChurnDate"] >= month) &
        (eligible_customers["ChurnDate"] <= month_end)
    ]

    churn_rate = (
        len(churned_customers) / len(eligible_customers)
    ) * 100

    monthly_rates.append({
        "Month": month.strftime("%b"),
        "Customers": len(eligible_customers),
        "Churned": len(churned_customers),
        "ChurnRate": round(churn_rate, 2)
    })

monthly_analysis = pd.DataFrame(monthly_rates)

print("\nMonthly Churn Rate:")
print(monthly_analysis.to_string(index=False))

monthly_analysis.to_csv(
    "monthly_churn_rate.csv",
    index=False
)
# 7. Support Tickets vs Churn Analysis

support_churn = (
    df.groupby("SupportTickets")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="ChurnRate")
)

print("\nSupport Tickets vs Churn Rate:")
print(support_churn.to_string(index=False))

# 8. Monthly Charges vs Churn Analysis

df["ChargeGroup"] = pd.cut(
    df["MonthlyCharges"],
    bins=[0, 500, 1000, 1500, 2000, float("inf")],
    labels=["0-500", "501-1000", "1001-1500",
            "1501-2000", "2000+"]
)

charge_churn = (
    df.groupby("ChargeGroup", observed=True)["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="ChurnRate")
)

print("\nMonthly Charges vs Churn Rate:")
print(charge_churn.to_string(index=False))

# 9. Usage Hours vs Churn Analysis

df["UsageGroup"] = pd.cut(
    df["UsageHours"],
    bins=[0, 20, 40, 60, 80, 100, float("inf")],
    labels=["0-20", "21-40", "41-60",
            "61-80", "81-100", "100+"]
)

usage_churn = (
    df.groupby("UsageGroup", observed=True)["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="ChurnRate")
)

print("\nUsage Hours vs Churn Rate:")
print(usage_churn.to_string(index=False))

# 10. Customer Churn EDA Summary

total_customers = len(df)

churned = (df["Churn"] == "Yes").sum()
active = (df["Churn"] == "No").sum()

overall_churn_rate = (churned / total_customers) * 100

highest_contract = contract_churn.idxmax()
highest_plan = plan_churn.idxmax()
highest_age_group = age_churn.idxmax()
highest_region = region_churn.idxmax()

summary = f"""
CUSTOMER CHURN ANALYSIS REPORT
================================

Total Customers: {total_customers:,}
Active Customers: {active:,}
Churned Customers: {churned:,}
Overall Churn Rate: {overall_churn_rate:.2f}%

HIGHEST CHURN CATEGORIES
------------------------
Contract Type: {highest_contract}
Subscription Plan: {highest_plan}
Age Group: {highest_age_group}
Region: {highest_region}

Monthly Churn Peak: August 2026
"""

print(summary)

with open("churn_eda_summary.txt", "w") as file:
    file.write(summary)


# ============================================
# 11. FOUR PROFESSIONAL CHURN VISUALIZATIONS
# ============================================

import seaborn as sns
import os

# Charts folder automatically create hoga
os.makedirs("charts", exist_ok=True)

# Professional chart theme
sns.set_theme(style="whitegrid", palette="viridis")


# Support Ticket Groups
df["SupportTicketGroup"] = pd.cut(
    df["SupportTickets"],
    bins=[-np.inf, 1, 3, 5, np.inf],
    labels=["0-1 Tickets", "2-3 Tickets", "4-5 Tickets", "6+ Tickets"]
)

# Tenure Groups
df["TenureGroup"] = pd.cut(
    df["TenureMonths"],
    bins=[-np.inf, 6, 12, 24, 48, np.inf],
    labels=[
        "0-6 Months",
        "7-12 Months",
        "13-24 Months",
        "25-48 Months",
        "49+ Months"
    ]
)


def create_churn_chart(category, title, filename):

    chart_data = (
        df.groupby(category, observed=True)["Churn"]
        .apply(lambda x: (x == "Yes").mean() * 100)
        .reset_index(name="ChurnRate")
        .dropna()
    )

    plt.figure(figsize=(10, 6))

    ax = sns.barplot(
        data=chart_data,
        x=category,
        y="ChurnRate",
        hue=category,
        palette="viridis",
        legend=False
    )

    # Percentage labels
    for container in ax.containers:
        ax.bar_label(
            container,
            fmt="%.2f%%",
            padding=5,
            fontsize=10,
            fontweight="bold"
        )

    plt.title(title, fontsize=15, fontweight="bold")
    plt.xlabel("")
    plt.ylabel("Churn Rate (%)")
    plt.xticks(rotation=15)

    plt.ylim(0, chart_data["ChurnRate"].max() * 1.20)

    plt.tight_layout()

    # Save chart as separate PNG
    plt.savefig(
        f"charts/{filename}",
        dpi=300,
        bbox_inches="tight"
    )

    print(f"Chart saved: charts/{filename}")

    # Display chart
    plt.show()

    plt.close()


# Chart 1: Contract Type
create_churn_chart(
    "ContractType",
    "Customer Churn Rate by Contract Type",
    "01_contract_type.png"
)

# Chart 2: Subscription Plan
create_churn_chart(
    "SubscriptionPlan",
    "Customer Churn Rate by Subscription Plan",
    "02_subscription_plan.png"
)

# Chart 3: Support Tickets
create_churn_chart(
    "SupportTicketGroup",
    "Customer Churn Rate by Support Tickets",
    "03_support_tickets.png"
)

# Chart 4: Customer Tenure
create_churn_chart(
    "TenureGroup",
    "Customer Churn Rate by Tenure",
    "04_tenure_group.png"
)


print("\n====================================")
print("ALL 4 CHARTS CREATED SUCCESSFULLY!")
print("Check the charts folder.")
print("====================================")
