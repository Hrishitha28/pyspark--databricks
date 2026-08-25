from pyspark.sql import SparkSession
from pyspark.sql.types import *

spark=(
    SparkSession.builder    
    .master("local[*]")
    .appName("Custom Schema")
    .getOrCreate()
)
schema = StructType([
    StructField("emp_id", IntegerType(), True),
    StructField("name", StringType(), True),
    StructField("dept", StringType(), True),
    StructField("salary", IntegerType(), True)
])

df = spark.read.csv(
    "employee.csv",
    header=True,
    schema=schema
).show()