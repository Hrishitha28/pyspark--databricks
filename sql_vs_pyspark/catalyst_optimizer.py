from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("Catalyst Optimizer")
    .getOrCreate()
)

data = [
    (101, "Alice", "HR", 50000),
    (102, "Bob", "IT", 70000),
    (103, "Charlie", "Finance", 65000)
]

columns = ["emp_id", "name", "dept", "salary"]

df = spark.createDataFrame(data, columns)

result = (
    df.filter(col("salary") > 50000)
      .select("name", "salary")
)

result.show()

print("\nExecution Plan:\n")
result.explain(True)

spark.stop()