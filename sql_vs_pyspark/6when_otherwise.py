from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when

spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("When Demo")
    .getOrCreate()
)

data = [
    (101, "Alice", 50000),
    (102, "Bob", 70000),
    (103, "Charlie", 65000),
    (104, "David", 45000)
]

columns = ["emp_id", "name", "salary"]

df = spark.createDataFrame(data, columns)
df2 = df.withColumn(
    "Salary_Category",
    when(col("salary") > 60000, "High Salary").otherwise("Normal Salary")
)

df2.show()
spark.stop()