from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("Joins")
    .getOrCreate()
)

emp_data = [
    (101, "Alice", 1),
    (102, "Bob", 2),
    (103, "Charlie", 1),
    (104, "David", 3),
    (105, "Emma", 5)
]

emp_columns = ["emp_id", "name", "dept_id"]

emp_df = spark.createDataFrame(emp_data, emp_columns)

dept_data = [
    (1, "HR"),
    (2, "IT"),
    (3, "Finance"),
    (4, "Marketing")
]

dept_columns = ["dept_id", "department"]

dept_df = spark.createDataFrame(dept_data, dept_columns)

df= emp_df.join(
    dept_df,
    emp_df.dept_id == dept_df.dept_id,
    "left_anti",       #---left_anti join returns only the rows from the left dataframe where the join 
                       #condition is not satisfied. It does not return any columns from the right dataframe.
).show()