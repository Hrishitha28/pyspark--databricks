from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("Parquet Test")
    .getOrCreate()
)

data = [
    (101, "Alice"),
    (102, "Bob")
]

columns = ["id", "name"]

df = spark.createDataFrame(data, columns)

print("Before write")

df.write.mode("overwrite").parquet("test_parquet")

print("After write")

spark.stop()