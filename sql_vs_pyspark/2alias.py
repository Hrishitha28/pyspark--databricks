from pyspark.sql import SparkSession
from pyspark.sql.functions import col
spark=(
    SparkSession.builder
    .master("local[*]")
    .appName("Alias Example")
    .getOrCreate()
)
data = [("Alice", 25), ("Bob", 30), ("Charlie", 35)]
columns = ["name", "age"]
df = spark.createDataFrame(data, columns)
df.select(
    col("name").alias("employee_name"),
    col("age").alias("employee_age")
).show()