from pyspark.sql.functions import broadcast

result = employee_df.join(  #broadcast join is used to optimize the join operation by broadcasting the smaller DataFrame (dept_df) to all worker nodes, reducing data shuffling and improving performance.
    broadcast(dept_df),
    "dept_id"
)