from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("First Last")
    .getOrCreate()
)

data = [
    (101, "Alice",   "HR",      50000),
    (102, "Bob",     "IT",      70000),
    (103, "Charlie", "HR",      55000),
    (104, "David",   "IT",      80000),
    (105, "Emma",    "Finance", 65000)
]

columns = ["emp_id", "name", "dept", "salary"]

df = spark.createDataFrame(data, columns)

window_spec = (
    Window
    .partitionBy("dept")
    .orderBy(col("salary").desc())
    .rowsBetween(Window.unboundedPreceding, Window.unboundedFollowing)  #This line defines a window specification that partitions the data by the "dept" column, orders it by the "salary" column in descending order, and considers all rows within each partition (from the first to the last row). This allows for calculating aggregate functions like first and last over the entire partition.
       #without this last() often returns the current row's value, not the last value in the entire partition.
)


result = (
    df
    .withColumn("highest_salary", first("salary").over(window_spec))
    .withColumn("lowest_salary", last("salary").over(window_spec))
)

result.show()

spark.stop()