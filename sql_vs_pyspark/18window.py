from pyspark.sql import SparkSession
from pyspark.sql.window import *
from pyspark.sql.functions import *

spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("withColumn Demo")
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
window_spec = Window.partitionBy("dept")
#df.show()
df2 = df.withColumn(
    "dept_avg_salary",
    avg("salary").over(window_spec)      #window_spec is a window specification that defines the partitioning 
                                         #and ordering of the data for the window function.
)

df2.show()
spark.stop()


