from pyspark.sql import SparkSession
from pyspark.sql.functions import col
spark=(
    SparkSession.builder
    .master("local[*]")
    .appName("col() function")
    .getOrCreate()
)

data = [("Alice", 25), ("Bob", 30), ("Charlie", 35)]
columns = ["name", "age"]
df=spark.createDataFrame(data,columns)
df.select("name", (col("age") + 20)).show()
#df.show()