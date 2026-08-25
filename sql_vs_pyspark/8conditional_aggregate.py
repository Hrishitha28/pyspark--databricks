from pyspark.sql.functions import *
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

#Conditional Aggregation
df1=df.groupBy("dept").agg(
    sum(
        when(col("salary") > 60000, 1)
        .otherwise(0)
    ).alias("salary_gt_60k")
).show()

#using gender
df2=df.groupBy("dept").agg(
    sum(
        when(col("gender")=="M",1)
        .otherwise(0)
    ).alias("male_count"),

    sum(
        when(col("gender")=="F",1)
        .otherwise(0)
    ).alias("female_count")
).show()