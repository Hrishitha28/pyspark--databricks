from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("withColumn Demo")
    .getOrCreate()
)

data = [
    (101, "Alice", 50000),
    (102, "Bob", 70000),
    (103, "Charlie", 65000)
]

columns = ["emp_id", "name", "salary"]

df = spark.createDataFrame(data, columns)

#df.show()
df2 = df.withColumn(
    "bonus",
    col("salary") + 5000
)

df2.show()
spark.stop()


##examples
#df = df.withColumn("salary", col("salary").cast("double"))--------Convert data types

#from pyspark.sql.functions import upper
#df = df.withColumn("name", upper(col("name")))------Clean text

#df = df.withColumn("is_active", lit(True))----create flags