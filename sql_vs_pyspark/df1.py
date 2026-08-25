from pyspark.sql import SparkSession
import os

python_path = r"C:\Users\hrish\AppData\Local\Programs\Python\Python311\python.exe"

os.environ["PYSPARK_PYTHON"] = python_path
os.environ["PYSPARK_DRIVER_PYTHON"] = python_path

spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("Test")
    .config("spark.pyspark.python", python_path)
    .config("spark.pyspark.driver.python", python_path)
    .getOrCreate()
)

data = [
    ("Alice",25),
    ("Bob",30),
    ("Charlie",35)
]

columns = ["name","age"]

df = spark.createDataFrame(data, columns)

df.show()
df.printSchema()
spark.stop()