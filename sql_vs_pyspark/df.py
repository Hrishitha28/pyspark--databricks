from pyspark.sql import SparkSession
spark=(
    SparkSession.builder   #"Creates a builder object to configure Spark"
    .master("local[*]")    #"local → Run on your laptop * → Use all available CPU cores."
    .appName("Test")        #"Sets the name of the application to 'Test'"
    .getOrCreate()          #-"Creates a SparkSession if it doesn't exist, otherwise returns the existing one"
)


print("spary=k version:", spark.version)  #"Prints the version of Spark being used"
spark.stop()  #"Stops the SparkSession, releasing resources"