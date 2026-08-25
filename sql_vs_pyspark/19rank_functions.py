from pyspark.sql import SparkSession
from pyspark.sql.window import *
from pyspark.sql.functions import *

spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("rank functions") 
    .getOrCreate()
)

data = [
    (101, "Alice", "HR", 50000),
    (102, "Bob", "IT", 70000),
    (103, "Charlie", "HR", 55000),
    (104, "David", "IT", 80000),
    (105, "Emma", "Finance", 65000)
]

columns = ["emp_id", "name", "dept", "salary"]

df = spark.createDataFrame(data, columns)
window_spec = Window.partitionBy("dept").orderBy(col("salary").desc())

df2 = (
    df.withColumn("rank", rank().over(window_spec))
      .withColumn("dense_rank", dense_rank().over(window_spec))
      .withColumn("row_number", row_number().over(window_spec))
)

df2.show()