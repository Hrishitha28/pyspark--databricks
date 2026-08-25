from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("Lag Lead")
    .getOrCreate()
)

data = [
    (101, "Jan", 50000),
    (101, "Feb", 52000),
    (101, "Mar", 55000),
    (102, "Jan", 60000),
    (102, "Feb", 63000),
    (102, "Mar", 62000)
]

columns = ["emp_id", "month", "salary"]

df = spark.createDataFrame(data, columns)

window_spec = Window.partitionBy("emp_id").orderBy("month")

result = (
    df
    .withColumn("previous_salary", lag("salary", 1).over(window_spec))   #lag function is used to access the value of a column from a previous row within the same window partition. It allows you to retrieve the value of a column from a specified number of rows before the current row.
    .withColumn("next_salary", lead("salary", 1).over(window_spec))      #lead function is used to access the value of a column from a subsequent row within the same window partition. It allows you to retrieve the value of a column from a specified number of rows after the current row.
)

result.show()

spark.stop()