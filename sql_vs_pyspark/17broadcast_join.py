from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("Joins")
    .getOrCreate()
)

emp_data = [
    (101,"Alice",1),
    (102,"Bob",2),
    (103,"Charlie",1)
]

emp_columns = ["emp_id", "name", "dept_id"]

emp_df = spark.createDataFrame(emp_data, emp_columns)

dept_data = [
    (1,"HR"),
    (2,"IT")
]

dept_columns = ["dept_id", "department"]

dept_df = spark.createDataFrame(dept_data, dept_columns)

df= emp_df.join(
    broadcast(dept_df),  #broadcast join is used when one of the dataframes is small enough to fit in memory.
    "dept_id",           #It sends a copy of the small dataframe to all the worker nodes, allowing for a more 
    "inner"              #efficient join operation. 
    
).show()


#spark.sql.autoBroadcastJoinThreshold----checks automatically if the dataframe is small enough to fit 
# in memory and if it is, it will broadcast the dataframe to all the worker nodes for a more efficient
# join operation. The default value is 10MB. If you want to disable this feature, you can set it to -1.