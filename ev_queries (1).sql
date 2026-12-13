-- EV Market Performance & Insights : SQL operations
-- Author: Vaidehi Maltare
-- Table: ev_market_train (imported from the EV dataset CSV)
-- Note: if a column name differs in your table, change it here to match.

CREATE DATABASE IF NOT EXISTS ev_project;
USE ev_project;

-- 1. Check the data was loaded
SELECT COUNT(*) AS total_rows FROM ev_market_train;
SELECT * FROM ev_market_train LIMIT 10;

-- 2. Total sales by vehicle category
SELECT category, SUM(annual_sales_units) AS total_sales
FROM ev_market_train
GROUP BY category
ORDER BY total_sales DESC;

-- 3. Top 10 manufacturers by sales
SELECT manufacturer, SUM(annual_sales_units) AS total_sales
FROM ev_market_train
GROUP BY manufacturer
ORDER BY total_sales DESC
LIMIT 10;

-- 4. Battery type share
SELECT battery_type, SUM(annual_sales_units) AS total_sales
FROM ev_market_train
GROUP BY battery_type
ORDER BY total_sales DESC;

-- 5. Sales by manufacturing country
SELECT manufacturing_country, SUM(annual_sales_units) AS total_sales
FROM ev_market_train
GROUP BY manufacturing_country
ORDER BY total_sales DESC;

-- 6. Average range and customer rating by category
SELECT category,
       ROUND(AVG(range_km), 1) AS avg_range_km,
       ROUND(AVG(customer_rating), 2) AS avg_rating
FROM ev_market_train
GROUP BY category
ORDER BY avg_range_km DESC;

-- 7. Sales by market region
SELECT market_region, SUM(annual_sales_units) AS total_sales
FROM ev_market_train
GROUP BY market_region
ORDER BY total_sales DESC;

-- 8. Range efficiency (km per kWh) by category
SELECT category,
       ROUND(AVG(range_km) / AVG(battery_capacity_kwh), 2) AS range_per_kwh
FROM ev_market_train
GROUP BY category
ORDER BY range_per_kwh DESC;
