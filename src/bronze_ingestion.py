from pyspark.sql import SparkSession
from pyspark.sql.functions import current_timestamp
import os
os.environ["HADOOP_HOME"] = "C:\\hadoop"
os.environ["SPARK_LOCAL_IP"] = "127.0.0.1"
os.environ["PYSPARK_PYTHON"] = "python"
os.environ["PYSPARK_DRIVER_PYTHON"] = "python"

# ----------------------------
# 1. Spark Session
# ----------------------------
spark = SparkSession.builder \
    .appName("Retail Bronze Layer Ingestion") \
    .config("spark.sql.session.timeZone", "UTC") \
    .getOrCreate()

# ----------------------------
# 2. Input Path (RAW CSV)
# ----------------------------
input_path = r"C:\Users\RISHAB\DATA_LAKEHOUSE\data\raw\raw_retail_data.csv"

# ----------------------------
# 3. Output Path (BRONZE PARQUET)
# ----------------------------
output_path = r"C:\Users\RISHAB\DATA_LAKEHOUSE\output\bronze"
os.makedirs(output_path, exist_ok=True)
# ----------------------------
# 4. Read CSV into Spark
# ----------------------------
df = spark.read.csv(
    input_path,
    header=True,
    inferSchema=True
)

# ----------------------------
# 5. Add ingestion metadata (important for lakehouse)
# ----------------------------
df = df.withColumn("ingestion_timestamp", current_timestamp())

# ----------------------------
# 6. Write to Bronze Layer (Parquet)
# ----------------------------
df.coalesce(1).write.mode("overwrite").parquet(output_path)

# ----------------------------
# 7. Validation
# ----------------------------
print("Bronze ingestion completed successfully!")
print(f"Rows written: {df.count()}")

spark.stop()
