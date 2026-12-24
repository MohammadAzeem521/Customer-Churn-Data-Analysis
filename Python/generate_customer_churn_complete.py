"""
CUSTOMER CHURN DATASET GENERATOR
================================
Creates 1,000,000 synthetic customer records for a portfolio project.

Output file:
    customer_churn_data.csv

Install dependencies:
    python -m pip install numpy pandas

Run:
    python generate_customer_churn.py

Notes:
- Churn rate is exactly 18.7% when N_ROWS is 1,000,000.
- Churn risk is deliberately higher for the requested customer groups.
- ChurnDate is populated only for churned customers and falls in 2026.
- August has the highest assigned churn probability.
- TenureMonths is the completed calendar-month difference between
  JoinDate and the event date (ChurnDate for churned customers,
  2026-12-31 for active customers).
- TotalCharges is an estimate: MonthlyCharges * TenureMonths.
"""

import numpy as np
import pandas as pd


# ============================================================
# 1. SETTINGS
# ============================================================

N_ROWS = 1_000_000
TARGET_CHURN_RATE = 0.187
RANDOM_SEED = 42
AS_OF_DATE = pd.Timestamp("2026-12-31")
OUTPUT_FILE = "customer_churn_data.csv"

rng = np.random.default_rng(RANDOM_SEED)


# ============================================================
# 2. HELPER FUNCTION: SUBTRACT CALENDAR MONTHS
#    Uses pandas datetime conversion; does not use PeriodIndex.
# ============================================================

def subtract_months_vectorized(dates, months):
    dates = pd.DatetimeIndex(dates)
    months = np.asarray(months, dtype=np.int32)

    total_months = dates.year.to_numpy() * 12 + (
        dates.month.to_numpy() - 1
    ) - months

    target_year = total_months // 12
    target_month = (total_months % 12) + 1

    first_day_of_target_month = pd.to_datetime({
        "year": target_year,
        "month": target_month,
        "day": np.ones(len(months), dtype=np.int8)
    })

    days_in_target_month = (
        first_day_of_target_month.dt.days_in_month.to_numpy()
    )

    target_day = np.minimum(
        dates.day.to_numpy(),
        days_in_target_month
    )

    return pd.to_datetime({
        "year": target_year,
        "month": target_month,
        "day": target_day
    })


# ============================================================
# 3. CUSTOMER PROFILE
# ============================================================

customer_id = np.array(
    [f"CUST{i:07d}" for i in range(1, N_ROWS + 1)],
    dtype=object
)

gender = rng.choice(
    ["Male", "Female", "Other"],
    size=N_ROWS,
    p=[0.51, 0.47, 0.02]
)

age = rng.integers(18, 76, size=N_ROWS)

age_group = np.select(
    [
        age <= 25,
        age <= 35,
        age <= 45,
        age <= 55
    ],
    [
        "18-25",
        "26-35",
        "36-45",
        "46-55"
    ],
    default="56+"
)

region = rng.choice(
    ["North", "West", "South", "East", "Central"],
    size=N_ROWS,
    p=[0.24, 0.21, 0.20, 0.17, 0.18]
)

customer_segment = rng.choice(
    ["Consumer", "Small Business", "Corporate", "Family"],
    size=N_ROWS,
    p=[0.48, 0.20, 0.17, 0.15]
)

subscription_plan = rng.choice(
    ["Basic", "Standard", "Premium", "Family", "Enterprise"],
    size=N_ROWS,
    p=[0.32, 0.28, 0.17, 0.15, 0.08]
)

contract_type = rng.choice(
    ["Month-to-Month", "One Year", "Two Year"],
    size=N_ROWS,
    p=[0.55, 0.27, 0.18]
)

payment_method = rng.choice(
    [
        "UPI",
        "Credit Card",
        "Debit Card",
        "Net Banking",
        "Bank Transfer",
        "Wallet"
    ],
    size=N_ROWS,
    p=[0.32, 0.22, 0.18, 0.12, 0.10, 0.06]
)


# ============================================================
# 4. MONTHLY CHARGES, SUPPORT TICKETS AND USAGE
# ============================================================

plan_price_ranges = {
    "Basic": (399, 899),
    "Standard": (799, 1499),
    "Premium": (1399, 2499),
    "Family": (1699, 2999),
    "Enterprise": (2999, 7999)
}

monthly_charges = np.empty(N_ROWS, dtype=np.float32)

for plan, (low_price, high_price) in plan_price_ranges.items():
    plan_mask = subscription_plan == plan
    monthly_charges[plan_mask] = rng.integers(
        low_price,
        high_price + 1,
        size=plan_mask.sum()
    )

ticket_lambda = (
    1.7
    + (monthly_charges > 1800) * 0.45
    + (subscription_plan == "Enterprise") * 0.25
)

support_tickets = np.clip(
    rng.poisson(ticket_lambda),
    0,
    15
).astype(np.int16)

usage_hours = np.clip(
    rng.gamma(shape=3.0, scale=18.0, size=N_ROWS),
    1,
    250
).round(1).astype(np.float32)


# ============================================================
# 5. TENURE
# ============================================================

tenure_months = rng.integers(
    1,
    121,
    size=N_ROWS,
    dtype=np.int16
)


# ============================================================
# 6. CHURN RISK MODEL
#    Higher score = higher chance of churn.
# ============================================================

risk_score = np.zeros(N_ROWS, dtype=np.float32)

# Contract risk
risk_score += (contract_type == "Month-to-Month") * 1.25
risk_score += (contract_type == "One Year") * 0.35

# Subscription plan risk
risk_score += (subscription_plan == "Basic") * 0.65
risk_score += (subscription_plan == "Standard") * 0.15
risk_score -= (subscription_plan == "Enterprise") * 0.25

# Low tenure risk
risk_score += (tenure_months <= 3) * 1.00
risk_score += (
    (tenure_months >= 4) & (tenure_months <= 6)
) * 0.65
risk_score += (
    (tenure_months >= 7) & (tenure_months <= 12)
) * 0.30
risk_score -= (tenure_months >= 36) * 0.20

# Age risk
risk_score += (age_group == "18-25") * 0.45

# Region risk
risk_score += (region == "North") * 0.35

# Higher charges risk
charge_75th_percentile = np.percentile(monthly_charges, 75)
risk_score += (
    monthly_charges >= charge_75th_percentile
) * 0.30

# More than five support tickets
risk_score += (support_tickets > 5) * 0.75

# Lower usage risk
risk_score += (usage_hours < 25) * 0.25

# Random variation makes the synthetic population less deterministic.
risk_score += rng.gumbel(
    loc=0.0,
    scale=0.85,
    size=N_ROWS
)

# Select exactly 18.7% highest-risk customers.
n_churned = int(round(N_ROWS * TARGET_CHURN_RATE))

churn_indices = np.argpartition(
    risk_score,
    N_ROWS - n_churned
)[N_ROWS - n_churned:]

churn = np.full(N_ROWS, "No", dtype=object)
churn[churn_indices] = "Yes"

is_churned = churn == "Yes"


# ============================================================
# 7. CHURN DATES IN 2026
#    August is deliberately assigned the highest probability.
# ============================================================

churn_month_numbers = np.arange(1, 13)

month_probabilities = np.array([
    0.045,  # January
    0.050,  # February
    0.060,  # March
    0.070,  # April
    0.080,  # May
    0.090,  # June
    0.110,  # July
    0.180,  # August - peak
    0.110,  # September
    0.080,  # October
    0.065,  # November
    0.060   # December
], dtype=float)

month_probabilities = (
    month_probabilities / month_probabilities.sum()
)

churn_month = rng.choice(
    churn_month_numbers,
    size=n_churned,
    p=month_probabilities
)

# IMPORTANT: Use pd.to_datetime instead of pd.PeriodIndex.
churn_month_start = pd.to_datetime({
    "year": np.full(n_churned, 2026, dtype=np.int16),
    "month": churn_month,
    "day": np.ones(n_churned, dtype=np.int8)
})

days_in_churn_month = (
    churn_month_start.dt.days_in_month.to_numpy()
)

churn_day = rng.integers(
    1,
    days_in_churn_month + 1
)

churn_dates = pd.to_datetime({
    "year": np.full(n_churned, 2026, dtype=np.int16),
    "month": churn_month,
    "day": churn_day
})


# ============================================================
# 8. EVENT DATE AND JOIN DATE
#    Event date = churn date for churned customers.
#    Event date = 2026-12-31 for active customers.
# ============================================================

event_dates = np.full(
    N_ROWS,
    np.datetime64(AS_OF_DATE),
    dtype="datetime64[ns]"
)

event_dates[churn_indices] = churn_dates.to_numpy()

join_dates = subtract_months_vectorized(
    event_dates,
    tenure_months
)


# ============================================================
# 9. CHURN REASONS
#    Active customers keep blank ChurnDate and ChurnReason.
# ============================================================

reason_names = [
    "High Monthly Charges",
    "Poor Customer Support",
    "Lack of Usage",
    "Found a Better Alternative",
    "Service Issues",
    "Contract Expired",
    "Other"
]

reason_probabilities = [
    0.28,
    0.18,
    0.16,
    0.12,
    0.10,
    0.08,
    0.08
]

churn_reasons = np.full(N_ROWS, "", dtype=object)

churn_reasons[is_churned] = rng.choice(
    reason_names,
    size=n_churned,
    p=reason_probabilities
)

churn_date_output = np.full(
    N_ROWS,
    np.datetime64("NaT"),
    dtype="datetime64[ns]"
)

churn_date_output[churn_indices] = churn_dates.to_numpy()


# ============================================================
# 10. TOTAL CHARGES
# ============================================================

total_charges = (
    monthly_charges * tenure_months
).round(2)


# ============================================================
# 11. CREATE FINAL DATAFRAME
# ============================================================

df = pd.DataFrame({
    "CustomerID": customer_id,
    "Gender": gender,
    "Age": age,
    "AgeGroup": age_group,
    "Region": region,
    "CustomerSegment": customer_segment,
    "SubscriptionPlan": subscription_plan,
    "ContractType": contract_type,
    "PaymentMethod": payment_method,
    "JoinDate": pd.DatetimeIndex(join_dates).strftime("%Y-%m-%d"),
    "TenureMonths": tenure_months,
    "MonthlyCharges": monthly_charges.round(2),
    "TotalCharges": total_charges,
    "SupportTickets": support_tickets,
    "UsageHours": usage_hours,
    "Churn": churn,
    "ChurnDate": pd.Series(churn_date_output).dt.strftime("%Y-%m-%d"),
    "ChurnReason": churn_reasons
})


# ============================================================
# 12. DATA QUALITY VALIDATION
# ============================================================

assert len(df) == N_ROWS, "Unexpected row count."
assert df["CustomerID"].is_unique, "CustomerID values are not unique."
assert set(df["Churn"].unique()).issubset({"Yes", "No"})

active_mask = df["Churn"].eq("No")
churned_mask = df["Churn"].eq("Yes")

assert df.loc[active_mask, "ChurnDate"].isna().all()
assert df.loc[active_mask, "ChurnReason"].eq("").all()
assert df.loc[churned_mask, "ChurnDate"].notna().all()
assert df.loc[churned_mask, "ChurnReason"].ne("").all()

churn_date_check = pd.to_datetime(
    df.loc[churned_mask, "ChurnDate"]
)
assert churn_date_check.dt.year.eq(2026).all()

# Check completed calendar-month tenure consistency.
event_date_check = pd.Series(
    pd.to_datetime(event_dates)
)
join_date_check = pd.Series(
    pd.to_datetime(join_dates)
)

calculated_tenure = (
    (event_date_check.dt.year - join_date_check.dt.year) * 12
    + event_date_check.dt.month
    - join_date_check.dt.month
)

assert np.array_equal(
    calculated_tenure.to_numpy(),
    tenure_months
), "JoinDate and TenureMonths are inconsistent."


# ============================================================
# 13. SAVE CSV
# ============================================================

df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8"
)


# ============================================================
# 14. PRINT SUMMARY
# ============================================================

overall_churn_rate = df["Churn"].eq("Yes").mean() * 100

print("\n" + "=" * 55)
print("CUSTOMER CHURN DATASET GENERATED SUCCESSFULLY")
print("=" * 55)

print(f"Total rows:          {len(df):,}")
print(f"Total columns:       {len(df.columns)}")
print(f"Churned customers:   {churned_mask.sum():,}")
print(f"Active customers:    {active_mask.sum():,}")
print(f"Overall churn rate:  {overall_churn_rate:.2f}%")

print("\nCHURN RATE BY CONTRACT TYPE")
contract_summary = (
    df.groupby("ContractType")["Churn"]
      .apply(lambda values: values.eq("Yes").mean() * 100)
      .sort_values(ascending=False)
      .round(2)
)
print(contract_summary.to_string())

print("\nCHURN RATE BY SUBSCRIPTION PLAN")
plan_summary = (
    df.groupby("SubscriptionPlan")["Churn"]
      .apply(lambda values: values.eq("Yes").mean() * 100)
      .sort_values(ascending=False)
      .round(2)
)
print(plan_summary.to_string())

print("\nCHURNED CUSTOMERS BY MONTH IN 2026")
monthly_summary = (
    pd.to_datetime(df.loc[churned_mask, "ChurnDate"])
      .dt.month
      .value_counts()
      .sort_index()
)
print(monthly_summary.to_string())

print("\nDATA QUALITY CHECKS")
print(
    "Active customers with ChurnDate:",
    df.loc[active_mask, "ChurnDate"].notna().sum()
)
print(
    "Active customers with ChurnReason:",
    df.loc[active_mask, "ChurnReason"].ne("").sum()
)
print(
    "Churned customers missing ChurnDate:",
    df.loc[churned_mask, "ChurnDate"].isna().sum()
)
print("Duplicate CustomerIDs:", df["CustomerID"].duplicated().sum())
print("Tenure/date consistency: PASSED")

print(f"\nCSV saved as: {OUTPUT_FILE}")
print("=" * 55)
