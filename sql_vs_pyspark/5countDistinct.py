from pyspark.sql.functions import countDistinct
from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("When Demo")
    .getOrCreate()
)

data = [
(101,"Alice","HR","F",50000),
(102,"Bob","IT","M",70000),
(103,"Charlie","Finance","M",65000),
(104,"David","IT","M",80000),
(105,"Emma","HR","F",55000)
]

columns = ["emp_id", "name", "dept", "gender", "salary"]

df = spark.createDataFrame(data, columns)


df.select(
    countDistinct("dept").alias("unique_departments")   #count distinct departments
).show()