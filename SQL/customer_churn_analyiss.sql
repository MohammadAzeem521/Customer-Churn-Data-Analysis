/*
PROJECT: CUSTOMER CHURN ANALYSIS
ROLE: DATA ANALYST
DATABASE: customer_churn_analysis
TABLE: customer_churn

PURPOSE:
Create/select the database, verify the existing dataset, validate record counts,
and answer business questions using SQL.

DATA NOTE:
This project uses a synthetic/simulated customer dataset.
The analysis is descriptive and does not prove causation.

SAFETY:
This script does not DROP, DELETE, UPDATE, or INSERT records.
*/

-- =========================================================
-- 1. DATABASE SETUP
-- =========================================================

-- Business Question: Does the project database exist?
CREATE DATABASE IF NOT EXISTS customer_churn_analysis;

-- Select the project database.
USE customer_churn_analysis;

-- Business Question: Which tables are available in this database?
SHOW TABLES;

-- Business Question: What columns and data types exist in the customer table?
DESCRIBE customer_churn;

-- =========================================================
-- 2. DATA VALIDATION
-- =========================================================

-- Business Question: How many customer records are available?
SELECT COUNT(*) AS Total_Records
FROM customer_churn;

-- Business Question: Are there any duplicate CustomerID values?
SELECT
    COUNT(*) AS Total_Rows,
    COUNT(DISTINCT CustomerID) AS Unique_Customer_IDs,
    COUNT(*) - COUNT(DISTINCT CustomerID) AS Duplicate_Customer_ID_Count
FROM customer_churn;

-- Business Question: Are there missing values in key analytical columns?
SELECT
    SUM(CASE WHEN CustomerID IS NULL THEN 1 ELSE 0 END) AS Missing_CustomerID,
    SUM(CASE WHEN Churn IS NULL THEN 1 ELSE 0 END) AS Missing_Churn,
    SUM(CASE WHEN ContractType IS NULL THEN 1 ELSE 0 END) AS Missing_ContractType,
    SUM(CASE WHEN MonthlyCharges IS NULL THEN 1 ELSE 0 END) AS Missing_MonthlyCharges,
    SUM(CASE WHEN TenureMonths IS NULL THEN 1 ELSE 0 END) AS Missing_TenureMonths
FROM customer_churn;

-- =========================================================
-- 3. OVERALL CUSTOMER CHURN
-- =========================================================

-- Business Question: What is the overall customer churn rate?
SELECT
    Churn,
    COUNT(*) AS Customer_Count,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM customer_churn), 2)
        AS Customer_Percentage
FROM customer_churn
GROUP BY Churn;

-- Business Question: What are the total, churned, retained customers and churn rate?
SELECT
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    SUM(CASE WHEN Churn = 'No' THEN 1 ELSE 0 END) AS Retained_Customers,
    ROUND(
        100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS Overall_Churn_Rate_Percent
FROM customer_churn;

-- =========================================================
-- 4. CONTRACT TYPE ANALYSIS
-- =========================================================

-- Business Question: Which contract type has the highest customer churn rate?
SELECT
    ContractType,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS Churn_Rate_Percent
FROM customer_churn
GROUP BY ContractType
ORDER BY Churn_Rate_Percent DESC;

-- =========================================================
-- 5. SUBSCRIPTION PLAN ANALYSIS
-- =========================================================

-- Business Question: Which subscription plan has the highest churn rate?
SELECT
    SubscriptionPlan,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS Churn_Rate_Percent
FROM customer_churn
GROUP BY SubscriptionPlan
ORDER BY Churn_Rate_Percent DESC;

-- =========================================================
-- 6. AGE GROUP ANALYSIS
-- =========================================================

-- Business Question: Which age group is most likely to churn?
SELECT
    AgeGroup,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS Churn_Rate_Percent
FROM customer_churn
GROUP BY AgeGroup
ORDER BY Churn_Rate_Percent DESC;

-- =========================================================
-- 7. REGION ANALYSIS
-- =========================================================

-- Business Question: Which region has the highest customer churn rate?
SELECT
    Region,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS Churn_Rate_Percent
FROM customer_churn
GROUP BY Region
ORDER BY Churn_Rate_Percent DESC;

-- =========================================================
-- 8. CUSTOMER TENURE ANALYSIS
-- =========================================================

-- Business Question: At which tenure stage is customer churn highest?
SELECT
    CASE
        WHEN TenureMonths BETWEEN 0 AND 6 THEN '0-6 Months'
        WHEN TenureMonths BETWEEN 7 AND 12 THEN '7-12 Months'
        WHEN TenureMonths BETWEEN 13 AND 24 THEN '13-24 Months'
        WHEN TenureMonths BETWEEN 25 AND 48 THEN '25-48 Months'
        ELSE '49+ Months'
    END AS Tenure_Group,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS Churn_Rate_Percent
FROM customer_churn
GROUP BY Tenure_Group
ORDER BY
    CASE Tenure_Group
        WHEN '0-6 Months' THEN 1
        WHEN '7-12 Months' THEN 2
        WHEN '13-24 Months' THEN 3
        WHEN '25-48 Months' THEN 4
        ELSE 5
    END;

-- =========================================================
-- 9. CUSTOMER SUPPORT TICKET ANALYSIS
-- =========================================================

-- Business Question: Is a high number of support tickets associated with higher churn?
SELECT
    CASE
        WHEN SupportTickets >= 6 THEN '6+'
        ELSE CAST(SupportTickets AS CHAR)
    END AS Support_Ticket_Group,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS Churn_Rate_Percent
FROM customer_churn
GROUP BY Support_Ticket_Group
ORDER BY
    CASE Support_Ticket_Group
        WHEN '0' THEN 0 WHEN '1' THEN 1 WHEN '2' THEN 2
        WHEN '3' THEN 3 WHEN '4' THEN 4 WHEN '5' THEN 5
        ELSE 6
    END;

-- =========================================================
-- 10. USAGE HOURS ANALYSIS
-- =========================================================

-- Business Question: Do customers with lower usage hours have a higher churn rate?
SELECT
    CASE
        WHEN UsageHours BETWEEN 0 AND 20 THEN '0-20'
        WHEN UsageHours BETWEEN 21 AND 40 THEN '21-40'
        WHEN UsageHours BETWEEN 41 AND 60 THEN '41-60'
        WHEN UsageHours BETWEEN 61 AND 80 THEN '61-80'
        WHEN UsageHours BETWEEN 81 AND 100 THEN '81-100'
        ELSE '100+'
    END AS Usage_Group,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS Churn_Rate_Percent
FROM customer_churn
GROUP BY Usage_Group
ORDER BY
    CASE Usage_Group
        WHEN '0-20' THEN 1 WHEN '21-40' THEN 2
        WHEN '41-60' THEN 3 WHEN '61-80' THEN 4
        WHEN '81-100' THEN 5 ELSE 6
    END;

-- =========================================================
-- 11. CHURN REASON ANALYSIS
-- =========================================================

-- Business Question: What are the most frequently reported reasons for churn?
SELECT
    ChurnReason,
    COUNT(*) AS Churned_Customer_Count,
    ROUND(
        100.0 * COUNT(*) /
        (SELECT COUNT(*) FROM customer_churn WHERE Churn = 'Yes'),
        2
    ) AS Share_Of_Churned_Customers_Percent
FROM customer_churn
WHERE Churn = 'Yes'
GROUP BY ChurnReason
ORDER BY Churned_Customer_Count DESC;

-- =========================================================
-- 12. MONTHLY CHURN TREND
-- =========================================================

-- Business Question: In which month were the most churn events recorded?
-- Note: This groups by month name across all years; it is not a year-month trend.
SELECT
    MONTH(ChurnDate) AS Month_Number,
    MONTHNAME(ChurnDate) AS Churn_Month,
    COUNT(*) AS Churned_Customers
FROM customer_churn
WHERE Churn = 'Yes'
  AND ChurnDate IS NOT NULL
GROUP BY MONTH(ChurnDate), MONTHNAME(ChurnDate)
ORDER BY Month_Number;

-- =========================================================
-- 13. MONTHLY CHARGES SEGMENT ANALYSIS
-- =========================================================

-- Business Question: How does churn vary across monthly charge bands?
SELECT
    CASE
        WHEN MonthlyCharges <= 500 THEN '0-500'
        WHEN MonthlyCharges <= 1000 THEN '501-1000'
        WHEN MonthlyCharges <= 1500 THEN '1001-1500'
        WHEN MonthlyCharges <= 2000 THEN '1501-2000'
        ELSE '2000+'
    END AS Monthly_Charges_Band,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS Churn_Rate_Percent
FROM customer_churn
GROUP BY Monthly_Charges_Band
ORDER BY
    CASE Monthly_Charges_Band
        WHEN '0-500' THEN 1
        WHEN '501-1000' THEN 2
        WHEN '1001-1500' THEN 3
        WHEN '1501-2000' THEN 4
        ELSE 5
    END;

-- =========================================================
-- 14. AVERAGE CHARGES: CHURNED VS RETAINED
-- =========================================================

-- Business Question: How do average monthly and total charges differ
-- between churned and retained customers?
SELECT
    Churn,
    COUNT(*) AS Customer_Count,
    ROUND(AVG(MonthlyCharges), 2) AS Average_Monthly_Charges,
    ROUND(AVG(TotalCharges), 2) AS Average_Total_Charges
FROM customer_churn
GROUP BY Churn
ORDER BY Churn;

-- =========================================================
-- 15. FINAL DATA RECONCILIATION
-- =========================================================

-- Business Question: Do the final customer and churn totals reconcile?
SELECT
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    SUM(CASE WHEN Churn = 'No' THEN 1 ELSE 0 END) AS Retained_Customers,
    ROUND(
        100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS Churn_Rate_Percent
FROM customer_churn;

/*
END OF SQL BUSINESS ANALYSIS

Previously observed results (from the analysis session):
- Total customers: 1,000,000
- Churned customers: 187,000
- Retained customers: 813,000
- Overall churn rate: 18.70%
- Month-to-Month contract churn rate: 26.51%
- Two Year contract churn rate: 7.14%
- Highest age-group churn: 18-25 at 26.85%
- Highest regional churn: North at 23.88%
- Highest early-tenure churn: 0-6 months at 41.69%
- 6+ support tickets group churn rate: 34.98%
- Lowest usage group (0-20 hours) churn rate: 22.73%
- Most common recorded churn reason: High Monthly Charges (28.12%)
- Highest monthly churn count: August (33,529)
- Churn rates by subscription plan should be read from Query 5 output.

Interpretation caution:
These are descriptive associations in a synthetic dataset. They do not establish
that any one factor caused a customer to churn.
*/
