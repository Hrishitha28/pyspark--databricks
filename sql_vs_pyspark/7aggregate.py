from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when
from pyspark.sql.functions import sum, avg, max, min

spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("When Demo")
    .getOrCreate()
)

data = [
    (101, "Alice", "HR", 50000),
    (102, "Bob", "IT", 70000),
    (103, "Charlie", "Finance", 65000),
    (104, "David", "IT", 80000),
    (105, "Emma", "HR", 55000)
]

columns = ["emp_id", "name", "dept", "salary"]

df = spark.createDataFrame(data, columns)

df.groupBy("dept").show()
df2=df.groupBy("dept").agg(
    sum("salary").alias("total_salary"),
    avg("salary").alias("avg_salary"),
    max("salary").alias("max_salary"),
    min("salary").alias("min_salary")
).show()

#examples
#df.groupBy("dept").count().show()--count