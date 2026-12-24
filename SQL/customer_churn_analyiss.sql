-- USE customer_churn_analysis;

-- SHOW VARIABLES LIKE 'local_infile';
-- SET GLOBAL local_infile = 1;
-- SHOW GLOBAL VARIABLES LIKE 'local_infile';
-- USE customer_churn_analysis;

-- SHOW TABLES;
-- DESCRIBE customer_churn_data;
-- USE customer_churn_analysis;

-- SET GLOBAL local_infile = 1;
-- SELECT COUNT(*) FROM customer_churn_data;
-- SHOW SESSION VARIABLES LIKE 'local_infile';
-- SELECT @@secure_file_priv;
-- SHOW VARIABLES LIKE 'local_infile';
-- CREATE TABLE customer_churn (
--     CustomerID VARCHAR(20),
--     Gender VARCHAR(20),
--     Age INT,
--     AgeGroup VARCHAR(10),
--     Region VARCHAR(20),
--     CustomerSegment VARCHAR(30),
--     SubscriptionPlan VARCHAR(30),
--     ContractType VARCHAR(30),
--     PaymentMethod VARCHAR(30),
--     JoinDate DATE,
--     TenureMonths INT,
--     MonthlyCharges DECIMAL(10,2),
--     TotalCharges DECIMAL(12,2),
--     SupportTickets INT,
--     UsageHours DECIMAL(10,2),
--     Churn VARCHAR(5),
--     ChurnDate DATE,
--     ChurnReason VARCHAR(50)
-- );
-- SHOW TABLES;

-- DESCRIBE customer_churn;

-- USE customer_churn_analysis;

-- LOAD DATA LOCAL INFILE
-- 'C:/Users/ASUS-/Desktop/customer churn analysis/customer_churn_data.csv'
-- INTO TABLE customer_churn
-- FIELDS TERMINATED BY ','
-- OPTIONALLY ENCLOSED BY '"'
-- LINES TERMINATED BY '\r\n'
-- IGNORE 1 ROWS
-- (
--     CustomerID,
--     Gender,
--     Age,
--     AgeGroup,
--     Region,
--     CustomerSegment,
--     SubscriptionPlan,
--     ContractType,
--     PaymentMethod,
--     @JoinDate,
--     TenureMonths,
--     MonthlyCharges,
--     TotalCharges,
--     SupportTickets,
--     UsageHours,
--     Churn,
--     @ChurnDate,
--     ChurnReason
-- )
-- SET
--     JoinDate = STR_TO_DATE(@JoinDate, '%Y-%m-%d'),
--     ChurnDate = STR_TO_DATE(NULLIF(@ChurnDate, ''), '%Y-%m-%d');
SELECT COUNT(*) AS total_records
FROM customer_churn;