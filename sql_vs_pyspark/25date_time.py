from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("Date Time Functions")
    .getOrCreate()
)

# --------------------------------------------
# Sample Data
# --------------------------------------------

data = [
    (101, "Alice", "2024-01-15"),
    (102, "Bob", "2023-07-10"),
    (103, "Charlie", "2022-12-25")
]

columns = ["emp_id", "name", "join_date"]

df = spark.createDataFrame(data, columns)

# Convert String to Date
df = df.withColumn(
    "join_date",
    to_date(col("join_date"), "yyyy-MM-dd")
)

print("\n========== Original Data ==========")
df.show()

# --------------------------------------------
# 1. current_date()
# --------------------------------------------

print("\n========== current_date() ==========")

df.select(
    current_date().alias("Today's Date")
).show()

# --------------------------------------------
# 2. current_timestamp()
# --------------------------------------------

print("\n========== current_timestamp() ==========")

df.select(
    current_timestamp().alias("Current Timestamp")
).show(truncate=False)

# --------------------------------------------
# 3. year()
# --------------------------------------------

print("\n========== year() ==========")

df.select(
    "name",
    year("join_date").alias("Year")
).show()

# --------------------------------------------
# 4. month()
# --------------------------------------------

print("\n========== month() ==========")

df.select(
    "name",
    month("join_date").alias("Month")
).show()

# --------------------------------------------
# 5. dayofmonth()
# --------------------------------------------

print("\n========== dayofmonth() ==========")

df.select(
    "name",
    dayofmonth("join_date").alias("Day")
).show()

# --------------------------------------------
# 6. date_add()
# --------------------------------------------

print("\n========== date_add() ==========")

df.select(
    "name",
    "join_date",
    date_add("join_date", 30).alias("After 30 Days")
).show()

# --------------------------------------------
# 7. date_sub()
# --------------------------------------------

print("\n========== date_sub() ==========")

df.select(
    "name",
    "join_date",
    date_sub("join_date", 15).alias("15 Days Before")
).show()

# --------------------------------------------
# 8. datediff()
# --------------------------------------------

print("\n========== datediff() ==========")

df.select(
    "name",
    datediff(current_date(), col("join_date")).alias("Days Since Joining")
).show()

# --------------------------------------------
# 9. months_between()
# --------------------------------------------

print("\n========== months_between() ==========")

df.select(
    "name",
    round(months_between(current_date(), col("join_date")), 2).alias("Months")
).show()

# --------------------------------------------
# 10. date_format()
# --------------------------------------------

print("\n========== date_format() ==========")

df.select(
    "name",
    date_format("join_date", "dd-MM-yyyy").alias("Formatted Date")
).show()

# --------------------------------------------
# 11. next_day()
# --------------------------------------------

print("\n========== next_day() ==========")

df.select(
    "name",
    next_day("join_date", "Monday").alias("Next Monday")
).show()

# --------------------------------------------
# 12. last_day()
# --------------------------------------------

print("\n========== last_day() ==========")

df.select(
    "name",
    last_day("join_date").alias("Month End")
).show()

# --------------------------------------------
# 13. add_months()
# --------------------------------------------

print("\n========== add_months() ==========")

df.select(
    "name",
    add_months("join_date", 6).alias("After 6 Months")
).show()

spark.stop()