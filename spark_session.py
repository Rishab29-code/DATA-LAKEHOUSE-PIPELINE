import pyspark
print(pyspark.__version__)

from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("RetailLakehouse") \
    .master("local[*]") \
    .getOrCreate()

print("Spark Session Started")
print(spark.version)