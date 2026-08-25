from pyspark.sql import SparkSession
spark=(
    SparkSession.builder
    .master("local[*]")
    .appName("Lazy Evaluation")
    .getOrCreate()
)

data = [("Alice", 25), ("Bob", 30), ("Charlie", 35)]
columns = ["name", "age"]
df=spark.createDataFrame(data, columns)

df=df.select("name").show()
spark.stop()