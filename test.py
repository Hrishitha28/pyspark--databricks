from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("Test")
    .getOrCreate()
)

print("Spark Started Successfully!")
print(spark.version)

spark.stop()