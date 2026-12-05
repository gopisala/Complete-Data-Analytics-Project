-- SMART CITY 311 OPERATIONS & CIVIC SERVICE INTELLIGENCE
-- STEP 5: SQL ANALYSIS
-- Dataset: nyc_311_cleaned_data.csv
-- Database: smart_city_311.db
--
-- Run this script with SQLite after the Python cleaning step.
-- It creates the 311_complaints table and runs the project analyses.

-- ------------------------------------------------------------
-- STEP 7.1 - CREATE SQLITE DATABASE AND LOAD CLEANED DATA
-- ------------------------------------------------------------
-- The Python loading code for this step is:
--
-- import sqlite3
-- import pandas as pd
--
-- clean_df = pd.read_csv("nyc_311_cleaned_data.csv")
-- conn = sqlite3.connect("smart_city_311.db")
-- clean_df.to_sql(
--     "311_complaints",
--     conn,
--     if_exists="replace",
--     index=False
-- )
--
-- Then run the SQL queries below in the smart_city_311.db database.

-- ------------------------------------------------------------
-- STEP 7.2 - COMPLAINTS BY BOROUGH
-- ------------------------------------------------------------
SELECT
    borough,
    COUNT(*) AS total_complaints
FROM "311_complaints"
WHERE borough IS NOT NULL
GROUP BY borough
ORDER BY total_complaints DESC;


-- ------------------------------------------------------------
-- STEP 7.3 - TOP 10 COMPLAINT TYPES
-- ------------------------------------------------------------
SELECT
    complaint_type,
    COUNT(*) AS total_complaints
FROM "311_complaints"
WHERE complaint_type IS NOT NULL
GROUP BY complaint_type
ORDER BY total_complaints DESC
LIMIT 10;


-- ------------------------------------------------------------
-- STEP 7.4 - AGENCY-WISE COMPLAINT ANALYSIS
-- ------------------------------------------------------------
SELECT
    agency,
    COUNT(*) AS total_complaints
FROM "311_complaints"
WHERE agency IS NOT NULL
GROUP BY agency
ORDER BY total_complaints DESC;


-- ------------------------------------------------------------
-- STEP 7.5 - COMPLAINT STATUS ANALYSIS
-- ------------------------------------------------------------
SELECT
    status,
    COUNT(*) AS total_complaints
FROM "311_complaints"
WHERE status IS NOT NULL
GROUP BY status
ORDER BY total_complaints DESC;


-- ------------------------------------------------------------
-- STEP 7.6 - AVERAGE RESOLUTION TIME BY AGENCY
-- ------------------------------------------------------------
SELECT
    agency,
    ROUND(AVG(resolution_hours), 2) AS avg_resolution_hours,
    COUNT(resolution_hours) AS records_with_resolution_time
FROM "311_complaints"
WHERE agency IS NOT NULL
  AND resolution_hours IS NOT NULL
  AND resolution_hours >= 0
GROUP BY agency
ORDER BY avg_resolution_hours DESC;


-- ------------------------------------------------------------
-- STEP 7.7 - AGENCY RESOLUTION DATA COVERAGE
-- ------------------------------------------------------------
SELECT
    agency,
    COUNT(*) AS total_complaints,
    COUNT(resolution_hours) AS complaints_with_resolution_time,
    ROUND(
        100.0 * COUNT(resolution_hours) / COUNT(*),
        2
    ) AS resolution_data_coverage_percent
FROM "311_complaints"
WHERE agency IS NOT NULL
GROUP BY agency
ORDER BY resolution_data_coverage_percent DESC;


-- ------------------------------------------------------------
-- OPTIONAL VALIDATION - CHECK LOADED TABLE
-- ------------------------------------------------------------
SELECT COUNT(*) AS total_rows
FROM "311_complaints";

-- View a sample of records:
SELECT *
FROM "311_complaints"
LIMIT 10;
