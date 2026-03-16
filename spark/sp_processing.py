# ===============================================
# FUZZY FACTORY E-COMMERCE ANALYTICS (SPARK)
# ===============================================

# QUESTIONS ANSWERED
# 1 Website session trends
# 2 Order trends
# 3 Conversion rate by marketing channel
# 4 Revenue by marketing channel
# 5 Revenue per order
# 6 Revenue per session
# 7 Product performance
# 8 Monthly revenue trends

# ===============================================
# IMPORT LIBRARIES
# ===============================================

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.functions import col

# ===============================================
# START SPARK SESSION
# ===============================================

spark = SparkSession.builder \
    .appName("FuzzyFactoryAnalytics") \
    .getOrCreate()

print("Spark session started")

# ===============================================
# LOAD DATASETS
# ===============================================

sessions = spark.read.csv(
"C:/Users/Pranjali/Desktop/FuzzyFactory/data/raw/website_sessions.csv",
header=True,
inferSchema=True
)

orders = spark.read.csv(
"C:/Users/Pranjali/Desktop/FuzzyFactory/data/raw/orders.csv",
header=True,
inferSchema=True
)

order_items = spark.read.csv(
"C:/Users/Pranjali/Desktop/FuzzyFactory/data/raw/order_items.csv",
header=True,
inferSchema=True
)

products = spark.read.csv(
"C:/Users/Pranjali/Desktop/FuzzyFactory/data/raw/products.csv",
header=True,
inferSchema=True
)

print("Datasets loaded")

# ===============================================
# RENAME DATE COLUMNS
# ===============================================

sessions = sessions.withColumnRenamed("created_at","session_date")
orders = orders.withColumnRenamed("created_at","order_date")

# ===============================================
# JOIN TABLES
# ===============================================

sales = orders.alias("o") \
.join(
    sessions.alias("s"),
    col("o.website_session_id") == col("s.website_session_id"),
    "left"
) \
.join(
    order_items.alias("oi"),
    col("o.order_id") == col("oi.order_id"),
    "left"
) \
.join(
    products.alias("p"),
    col("oi.product_id") == col("p.product_id"),
    "left"
)

print("Tables joined")

# ===============================================
# CLEAN SELECT (REMOVE DUPLICATES)
# ===============================================

sales = sales.select(

    col("o.order_id"),
    col("o.website_session_id"),
    col("o.order_date"),

    col("s.session_date"),
    col("s.utm_source"),
    col("s.utm_campaign"),
    col("s.device_type"),

    col("oi.product_id"),

    col("o.items_purchased"),   # correct table

    col("oi.price_usd").alias("item_price"),

    col("p.product_name")

)

print("Clean sales table created")

sales.show(5)

# ===============================================
# CREATE REVENUE COLUMN
# ===============================================

sales = sales.withColumn(
    "revenue",
    col("item_price") * col("items_purchased")
)

# ===============================================
# CREATE DATE FEATURES
# ===============================================

sales = sales.withColumn("year", year("order_date"))
sales = sales.withColumn("month", month("order_date"))
# QUESTION 1 WEBSITE SESSION TREND

sessions_trend = sessions \
.withColumn("year",year("session_date")) \
.withColumn("month",month("session_date")) \
.groupBy("year","month") \
.count() \
.orderBy("year","month")

print("Website Sessions Trend")

sessions_trend.show()

# QUESTION 2- ORDER TREND


orders_trend = orders \
.withColumn("year",year("order_date")) \
.withColumn("month",month("order_date")) \
.groupBy("year","month") \
.count() \
.orderBy("year","month")

print("Orders Trend")

orders_trend.show()


# QUESTION 3- CONVERSION RATE BY MARKETING CHANNEL


sessions_channel = sessions.groupBy("utm_source") \
.agg(count("*").alias("sessions"))

orders_channel = sales.groupBy("utm_source") \
.agg(count_distinct("order_id").alias("orders"))

conversion = sessions_channel.join(
orders_channel,
"utm_source",
"left"
)

conversion = conversion.withColumn(
"conversion_rate",
col("orders") / col("sessions")
)

print("Conversion Rate by Channel")

conversion.show()


# QUESTION 4- REVENUE BY MARKETING CHANNEL


revenue_channel = sales.groupBy("utm_source") \
.agg(sum("revenue").alias("total_revenue")) \
.orderBy(desc("total_revenue"))

print("Revenue by Channel")

revenue_channel.show()


# QUESTION 5- REVENUE PER ORDER


revenue_order = sales.groupBy("order_id") \
.agg(sum("revenue").alias("order_revenue"))

print("Revenue per Order")

revenue_order.show()


# QUESTION 6- REVENUE PER SESSION


revenue_session = sales.groupBy("website_session_id") \
.agg(sum("revenue").alias("session_revenue"))

print("Revenue per Session")

revenue_session.show()


# QUESTION 7- PRODUCT PERFORMANCE


product_performance = sales.groupBy("product_name") \
.agg(
    sum("revenue").alias("product_revenue"),
    sum("items_purchased").alias("units_sold")
) \
.orderBy(desc("product_revenue"))

print("Product Performance")

product_performance.show()


# QUESTION 8- MONTHLY REVENUE TREND

monthly_revenue = sales.groupBy("year","month") \
.agg(sum("revenue").alias("monthly_revenue")) \
.orderBy("year","month")

print("Monthly Revenue Trend")

monthly_revenue.show()


# SAVING FINAL DATASET

# Export final dataset for SQL and Power BI

# Export dataset without Hadoop dependency

pdf = sales.toPandas()

pdf.to_csv(
"C:/Users/Pranjali/Desktop/FuzzyFactory/data/processed/fuzzy_sales_dataset.csv",
index=False
)

print("Dataset exported successfully")
spark.stop()
print("Spark job finished successfully")