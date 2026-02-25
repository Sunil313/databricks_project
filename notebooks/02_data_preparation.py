# Databricks notebook source
# COMMAND ----------
# Preparation: cast types and write Silver Delta

from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.getActiveSession() or SparkSession.builder.getOrCreate()

silver_base = 'dbfs:/tmp/delta/silver'

# Read Bronze
bronze_delays = spark.table('bronze_departure_delays')
bronze_airports = spark.table('bronze_airports_na')

# Clean & cast
from pyspark.sql.types import LongType
silver_delays = (
    bronze_delays
    .withColumn('distance', col('distance').cast(LongType()))
    .withColumn('delay', col('delay').cast(LongType()))
)

# Join relevant airports (present in delays)
orig = silver_delays.select(col('origin').alias('iata')).distinct()
dest = silver_delays.select(col('destination').alias('iata')).distinct()
use_iata = orig.unionByName(dest).distinct()

silver_airports = (
    bronze_airports.select('IATA','City','State','Country')
    .join(use_iata, on='IATA', how='inner')
)

# Write Silver as Delta
(
    silver_delays.write.mode('overwrite').format('delta').save(f"{silver_base}/delays")
)
(
    silver_airports.write.mode('overwrite').format('delta').save(f"{silver_base}/airports")
)

spark.sql(f"CREATE TABLE IF NOT EXISTS silver_delays USING DELTA LOCATION '{silver_base}/delays'")
spark.sql(f"CREATE TABLE IF NOT EXISTS silver_airports USING DELTA LOCATION '{silver_base}/airports'")

print('Silver tables created.')
