from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .master("local[*]") \
    .appName("Pivot Example") \
    .getOrCreate()

data = [
    ("Alice","Jan",100),
    ("Alice","Feb",120),
    ("Alice","Mar",130),
    ("Bob","Jan",90),
    ("Bob","Feb",95),
    ("Bob","Mar",110)
]

columns=["Employee","Month","Sales"]

df = spark.createDataFrame(data,columns)

pivot_df = (
    df.groupBy("Employee")
      .pivot("Month")
      .sum("Sales")
)

pivot_df.show()

spark.stop()