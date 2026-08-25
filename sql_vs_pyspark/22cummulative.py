from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("Running Total")
    .getOrCreate()
)

data = [
    (101,"Jan",50000),
    (101,"Feb",52000),
    (101,"Mar",55000),
    (102,"Jan",60000),
    (102,"Feb",63000),
    (102,"Mar",62000)
]

columns=["emp_id","month","salary"]

df=spark.createDataFrame(data,columns)

window_spec = (
    Window
    .partitionBy("emp_id")
    .orderBy("month")
    .rowsBetween(Window.unboundedPreceding, Window.currentRow)  #This line defines a window specification that partitions the data by the "emp_id" column, orders it by the "month" column, and considers all rows from the beginning of the partition up to the current row. This allows for calculating cumulative functions like running totals over the specified range of rows.
)

result = df.withColumn(
    "running_salary",
    sum("salary").over(window_spec)
)

result.show()

spark.stop()