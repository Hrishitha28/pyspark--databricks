import os

PYTHON_PATH = r"C:\Users\hrish\AppData\Local\Programs\Python\Python311\python.exe"

os.environ["PYSPARK_PYTHON"] = PYTHON_PATH
os.environ["PYSPARK_DRIVER_PYTHON"] = PYTHON_PATH
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Practice") \
    .master("local[*]") \
    .getOrCreate()

data = [
    ("Alice", 34, "HR", 50000, None),
    ("Bob", 45, "Finance", 60000, "1234567890"),
    ("Charlie", 29, "IT", 70000, "2345678901")
]

columns = ["name", "age", "dept", "salary", "phone"]

df = spark.createDataFrame(data, columns)

df.show()