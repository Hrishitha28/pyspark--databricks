from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("OrderBy Demo")
    .getOrCreate()
)

data = [
    (101, "Alice", "HR", 50000),
    (102, "Bob", "IT", 70000),
    (103, "Charlie", "Finance", 65000),
    (104, "David", "IT", 80000),
    (105, "Emma", "HR", 55000)
]

columns = ["emp_id","name","dept","salary"]

df = spark.createDataFrame(data, columns)

df.orderBy(col("salary").desc()).show()

#df.orderBy("name").show()

#multiple cols
#    df.orderBy(
#    col("dept"),
#    col("salary").desc()
#   ).show()

#  df.sort("salary") ==== df.orderBy("salary") (both are same )