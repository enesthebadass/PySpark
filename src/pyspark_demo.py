from pyspark.sql import SparkSession
import shutil
import os

output_dir = "/tmp/output_json"
if os.path.exists(output_dir):
    shutil.rmtree(output_dir)

print("--- Spark Session Baslatiliyor ---")
spark = SparkSession.builder \
    .appName("ADE_Spark_Demo") \
    .master("spark://spark-master:7077") \
    .getOrCreate()

print("--- Veri Okunuyor (Extraction) ---")
df = spark.read.csv("/data/sample_data.csv", header=True, inferSchema=True)
df.show()

print("--- Veri Donusturuluyor (Transformation) ---")
# Maasi 5000'den buyuk olanlari filtrele ve departmana gore say
filtered_df = df.filter(df.salary > 5000).groupBy("department").count()
filtered_df.show()

print("--- Veri Kaydediliyor (Loading) ---")
filtered_df.write.json(output_dir)

print("--- Islem Basariyla Tamamlandi ---")
spark.stop()