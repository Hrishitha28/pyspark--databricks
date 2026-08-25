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
df1=df.filter(df.age>30)
df2=df1.select("name")
df2.show()
spark.stop()
