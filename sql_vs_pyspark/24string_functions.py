from pyspark.sql import SparkSession
from pyspark.sql.functions import *

# --------------------------------------------
# Create Spark Session
# --------------------------------------------

spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("String Functions")
    .getOrCreate()
)

# --------------------------------------------
# Sample Data
# --------------------------------------------

data = [
    (" Alice ", "bangalore", "987-654-3210"),
    ("Bob", "HYDERABAD", "912-345-6789"),
    ("Charlie", " Chennai ", "888-999-0000")
]

columns = ["name", "city", "phone"]

df = spark.createDataFrame(data, columns)

print("\n========== Original Data ==========")
df.show(truncate=False)

# --------------------------------------------
# 1. upper()
# --------------------------------------------

print("\n========== upper() ==========")

df.select(
    upper(col("city")).alias("CITY")
).show()

# --------------------------------------------
# 2. lower()
# --------------------------------------------

print("\n========== lower() ==========")

df.select(
    lower(col("city")).alias("city")
).show()

# --------------------------------------------
# 3. initcap()
# --------------------------------------------

print("\n========== initcap() ==========")

df.select(
    initcap(col("city")).alias("City")
).show()

# --------------------------------------------
# 4. trim()
# --------------------------------------------

print("\n========== trim() ==========")

df.select(
    trim(col("name")).alias("name")
).show()

# --------------------------------------------
# 5. ltrim()
# --------------------------------------------

print("\n========== ltrim() ==========")

df.select(
    ltrim(col("name")).alias("name")
).show()

# --------------------------------------------
# 6. rtrim()
# --------------------------------------------

print("\n========== rtrim() ==========")

df.select(
    rtrim(col("name")).alias("name")
).show()

# --------------------------------------------
# 7. concat()
# --------------------------------------------

print("\n========== concat() ==========")

df.select(
    concat(col("name"), lit(" - "), col("city")).alias("Employee")
).show(truncate=False)

# --------------------------------------------
# 8. concat_ws()
# --------------------------------------------

print("\n========== concat_ws() ==========")

df.select(
    concat_ws("_", trim(col("name")), trim(col("city"))).alias("Employee")
).show(truncate=False)

# --------------------------------------------
# 9. length()
# --------------------------------------------

print("\n========== length() ==========")

df.select(
    col("name"),
    length(col("name")).alias("Length")
).show()

# --------------------------------------------
# 10. substring()
# --------------------------------------------

print("\n========== substring() ==========")

df.select(
    col("name"),
    substring(col("name"), 1, 3).alias("First_3_Chars")
).show()

# --------------------------------------------
# 11. regexp_replace()
# --------------------------------------------

print("\n========== regexp_replace() ==========")

df.select(
    col("phone"),
    regexp_replace(col("phone"), "-", "").alias("Clean_Phone")
).show(truncate=False)

# --------------------------------------------
# 12. split()
# --------------------------------------------

print("\n========== split() ==========")

full_name_data = [
    ("Alice Smith",),
    ("Bob Johnson",),
    ("Charlie Brown",)
]

name_df = spark.createDataFrame(full_name_data, ["full_name"])

name_df.select(
    col("full_name"),
    split(col("full_name"), " ").alias("Split_Name")
).show(truncate=False)

# --------------------------------------------
# 13. explode()
# --------------------------------------------

print("\n========== explode() ==========")

name_df.select(
    explode(split(col("full_name"), " ")).alias("Word")
).show()

# --------------------------------------------
# Stop Spark
# --------------------------------------------

spark.stop()