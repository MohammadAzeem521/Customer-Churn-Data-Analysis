## 🧰 Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data Cleaning, Data Preparation and EDA |
| MySQL / SQL | Database Management, Data Validation and Business Analysis |
| Microsoft Excel | Data Validation, Summary Analysis and Reporting |
| Microsoft Power BI | Interactive Dashboard, DAX Measures and Data Visualization |

### Project Workflow

Dataset Preparation → Python Analysis → MySQL & SQL Business Analysis → Excel Reporting → Power BI Dashboard
## 📊 Power BI Dashboard — Detailed Visual Analysis

The Power BI dashboard contains 15 analytical visuals designed to evaluate customer churn, subscription performance, customer demographics, support interactions, billing patterns, and monthly churn trends.

Each visual provides a different business perspective and helps identify customer segments that require further investigation.

---

### Figure 01 — KPI Cards

![KPI Cards](images/Figure_01_kpi_cards.png)

**Purpose:** Provides a high-level overview of the customer base and overall churn performance.

**Key Metrics:**
- Total Customers
- Active Customers
- Churned Customers
- Overall Churn Rate

**Business Interpretation:**

The KPI cards provide an immediate snapshot of customer retention performance and help management understand the scale of customer churn.

---

### Figure 02 — Churn Reason Analysis

![Churn Reason](images/Figure_02_churn_reason.png)

**Visual:** Donut Chart

**Purpose:** Analyzes the reported reasons customers discontinued their subscriptions.

**Business Interpretation:**

This visual helps identify frequently reported churn reasons and highlights areas such as pricing, service experience, and subscription value that may require further investigation.

The analysis should consider only customers with valid churn-reason records.

---

### Figure 03 — Churn by Contract Type

![Contract Type](images/Figure_03_contract_type.png)

**Visual:** Bar Chart

**Purpose:** Compares customer churn across different contract types.

**Key Finding:**

- Month-to-Month: 26.51%
- One Year: 10.51%
- Two Year: 7.14%

**Business Interpretation:**

Month-to-Month customers show the highest observed churn rate. Contract flexibility, renewal behavior, and customer value perception are important areas to investigate.

---

### Figure 04 — Churn by Subscription Plan

![Subscription Plan](images/Figure_04_subscription_plan.png)

**Visual:** Bar Chart

**Purpose:** Evaluates customer churn across subscription plans.

**Key Finding:**

- Basic: 25.30%
- Family: 16.85%
- Standard: 15.50%
- Premium: 15.17%
- Enterprise: 14.51%

**Business Interpretation:**

The Basic plan has the highest observed churn rate. Further analysis could examine whether subscription features, pricing, and customer expectations are aligned.

---

### Figure 05 — Churn by Customer Tenure

![Customer Tenure](images/Figure_05_tenure.png)

**Visual:** Column Chart

**Purpose:** Examines churn patterns across different customer relationship durations.

**Key Finding:**

The 0–6 months tenure group has the highest reported churn rate at 41.69%.

**Business Interpretation:**

Early-tenure customers represent an important retention segment. Businesses could investigate onboarding quality, initial customer experience, and early engagement.

---

### Figure 06 — Churn by Age Group

![Age Group](images/Figure_06_age_group.png)

**Visual:** Bar Chart

**Purpose:** Compares customer churn across age segments.

**Key Finding:**

The 18–25 age group shows the highest reported churn rate at 26.85%.

**Business Interpretation:**

Age-based differences may indicate varying customer needs and subscription preferences. Further analysis is required before developing segment-specific strategies.

---

### Figure 07 — Churn by Region

![Region](images/Figure_07_region.png)

**Visual:** Column Chart

**Purpose:** Identifies regional differences in customer churn.

**Key Finding:**

The North region has the highest reported churn rate at 23.88%.

**Business Interpretation:**

Regional churn differences can help identify areas for further investigation into customer experience, service quality, and subscription preferences.

---

### Figure 08 — Churn by Support Ticket Groups

![Support Ticket Groups](images/Figure_08_support_ticket_groups.png)

**Visual:** Column Chart

**Purpose:** Evaluates churn across grouped customer support-ticket volumes.

**Business Interpretation:**

Customers with higher support-ticket volumes show elevated churn patterns in the reported analysis.

This may indicate unresolved customer issues or repeated service interactions.

Businesses could investigate first-contact resolution and support quality.

---

### Figure 09 — Churn by Ticket Count

![Ticket Count](images/Figure_09_ticket_count.png)

**Visual:** Chart by Individual Ticket Count

**Purpose:** Examines how churn varies with the number of support tickets raised by customers.

**Business Interpretation:**

Analyzing individual ticket counts provides additional detail beyond grouped support-ticket categories.

It helps identify ticket-volume levels associated with higher observed churn.

Very small customer groups should be interpreted carefully.

---

### Figure 10 — Average Monthly Charges

![Average Monthly Charges](images/Figure_10_avg_monthly_charges.png)

**Visual:** Average Monthly Charges Analysis

**Purpose:** Examines average monthly subscription charges across customer churn categories or segments.

**Business Interpretation:**

Monthly charges provide a billing perspective on customer behavior.

Comparing average charges can help investigate whether pricing differences are associated with customer churn.

Average charges alone do not establish that price causes churn.

---

### Figure 11 — Churn by Monthly Charge Band

![Monthly Charge Band](images/Figure_11_charge_band.png)

**Visual:** Charge Band Analysis

**Purpose:** Groups customers into monthly charge ranges to compare churn patterns.

**Key Finding:**

Reported churn rates include:

- 0–500: 25.18%
- 501–1000: 22.94%
- 1001–1500: 15.42%
- 1501–2000: 13.34%
- 2000+: 16.73%

**Business Interpretation:**

The lower monthly-charge bands show higher observed churn than the middle charge bands.

The relationship is not strictly linear and requires further investigation.

---

### Figure 12 — Churn by Usage Band

![Usage Band](images/Figure_12_usage_band.png)

**Visual:** Usage Band Analysis

**Purpose:** Compares customer churn across different usage-hour groups.

**Key Finding:**

The 0–20 usage-hour group has a reported churn rate of 22.73%.

**Business Interpretation:**

Lower usage may indicate limited customer engagement.

Businesses could investigate product adoption, customer activation, and usage patterns to understand the relationship with churn.

---

### Figure 13 — Monthly Churned Customers

![Monthly Churned Customers](images/Figure_13_monthly_churned.png)

**Visual:** Monthly Trend Chart

**Purpose:** Tracks the number of churned customers across months in 2026.

**Key Finding:**

August 2026 recorded the highest reported monthly churn count of 33,529 customers.

**Business Interpretation:**

The August spike should be investigated for date consistency, duplicate events, and synthetic data-generation patterns before drawing operational conclusions.

---

### Figure 14 — Monthly Churn Rate

![Monthly Churn Rate](images/Figure_14_monthly_churn_rate.png)

**Visual:** Monthly Churn Rate Trend

**Purpose:** Examines the monthly churn-rate pattern over time.

**Business Interpretation:**

Monthly churn rates can help monitor changes in customer retention performance.

However, monthly comparisons must use a consistent definition of the customers at risk of churning. A changing monthly customer denominator can make direct comparisons misleading.

---

### Figure 15 — Complete Power BI Dashboard

![Full Customer Churn Dashboard](images/Figure_15_full_dashboard.png)

**Purpose:** Presents the complete customer churn analytics dashboard in a single view.

The dashboard combines customer KPIs, subscription analysis, customer segmentation, support-ticket patterns, billing analysis, usage patterns, and monthly churn trends.

**Business Value:**

The complete dashboard enables stakeholders to explore different customer segments, identify churn patterns, and prioritize areas for further investigation.

---

## 🎛️ Dashboard Filters & Interactivity

The dashboard includes interactive slicers for customer segmentation.

- Region
- Subscription Plan
- Contract Type
- Gender

These filters allow users to explore customer churn patterns across selected segments and compare different customer groups.

---

## 💡 Overall Dashboard Takeaways

The dashboard highlights several areas that deserve further investigation:

1. Early-tenure customers show higher observed churn.
2. Month-to-Month contracts have higher churn than longer contracts.
3. The Basic subscription plan has the highest reported plan-level churn.
4. The North region shows higher observed churn.
5. Repeated support interactions are associated with elevated churn.
6. Lower usage and billing patterns provide additional segmentation opportunities.
7. The August 2026 monthly churn spike requires validation.

**Note:** These findings are descriptive patterns from a synthetic dataset. They do not establish causation or represent verified real-world company performance.
