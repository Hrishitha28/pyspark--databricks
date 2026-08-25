from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("Partition Example")
    .getOrCreate()
)

data = [
    (101, "Alice"),
    (102, "Bob"),
    (103, "Charlie"),
    (104, "David")
]

df = spark.createDataFrame(data, ["id", "name"])

print("Original Partitions:")
print(df.rdd.getNumPartitions())

df2 = df.repartition(4)

print("After Repartition:")
print(df2.rdd.getNumPartitions())

df3 = df2.coalesce(2)

print("After Coalesce:")
print(df3.rdd.getNumPartitions())

spark.stop()