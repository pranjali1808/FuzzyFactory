CREATE DATABASE fuzzy_factory;
USE fuzzy_factory;
CREATE TABLE sales_data (
order_id INT,
website_session_id INT,
order_date DATETIME,
session_date DATETIME,
utm_source VARCHAR(50),
utm_campaign VARCHAR(50),
device_type VARCHAR(50),
product_id INT,
items_purchased INT,
item_price FLOAT,
product_name VARCHAR(100),
revenue FLOAT,
year INT,
month INT
);
LOAD DATA LOCAL INFILE 'C:\Users\Pranjali\Desktop\FuzzyFactory\data\processed\fuzzy_sales_dataset.csv'
INTO TABLE sales_data
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;
SET GLOBAL local_infile = 1;

SELECT COUNT(*) FROM sales_data;
# 1) Marketing Channel Performance---Business question: Which marketing channel drives the most revenue?
SELECT
utm_source,
COUNT(DISTINCT website_session_id) AS sessions,
COUNT(DISTINCT order_id) AS orders,
SUM(revenue) AS total_revenue
FROM sales_data
GROUP BY utm_source
ORDER BY total_revenue DESC;

# 2) Conversion Funnel Analysis--Business question: How many users convert from session → order?

SELECT
COUNT(DISTINCT website_session_id) AS total_sessions,
COUNT(DISTINCT order_id) AS total_orders,
COUNT(DISTINCT order_id) /
COUNT(DISTINCT website_session_id) AS conversion_rate
FROM sales_data;

# 3) Device Performance Analysis--Business question: Do mobile users convert worse than desktop users?

SELECT
device_type,
COUNT(DISTINCT website_session_id) AS sessions,
COUNT(DISTINCT order_id) AS orders,
COUNT(DISTINCT order_id) /
COUNT(DISTINCT website_session_id) AS conversion_rate,
SUM(revenue) AS total_revenue
FROM sales_data
GROUP BY device_type;

# 4) Product Performance--Business question: Which teddy bears sell the most?

SELECT
product_name,
SUM(items_purchased) AS units_sold,
SUM(revenue) AS total_revenue,
AVG(item_price) AS avg_price
FROM sales_data
GROUP BY product_name
ORDER BY total_revenue DESC;


# 5) Monthly Revenue Trend--Business question: Is revenue growing over time?
SELECT
year,
month,
SUM(revenue) AS monthly_revenue,
COUNT(DISTINCT order_id) AS orders
FROM sales_data
GROUP BY year, month
ORDER BY year, month;

# 6) Revenue per Session--Business question: How much money does each visit generate?
SELECT
SUM(revenue) /
COUNT(DISTINCT website_session_id) AS revenue_per_session
FROM sales_data;