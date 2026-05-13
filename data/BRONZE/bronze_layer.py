from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("BronzeLayer") \
    .master("local[*]") \
    .config("spark.hadoop.fs.file.impl", "org.apache.hadoop.fs.LocalFileSystem") \
    .config("spark.hadoop.fs.AbstractFileSystem.file.impl", "org.apache.hadoop.fs.local.LocalFs") \
    .getOrCreate()

# Step 1: Read raw CSV
df = spark.read.option("header", True).csv("./data/raw_retail_data.csv")

# Step 2: Show schema (important for learning)
df.printSchema()

# Step 3: Show sample data
df.show(5)

# Step 4: Save as Bronze (Parquet format)
df.write.mode("overwrite").parquet("file:///C:/Users/RISHAB/DATA_LAKEHOUSE/bronze_retail_data")

print("Bronze layer created successfully")