# Databricks notebook source
# COMMAND ----------
# Analysis: build Gold aggregations and examples

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, avg, collect_set, sort_array

spark = SparkSession.getActiveSession() or SparkSession.builder.getOrCreate()

gold_base = 'dbfs:/tmp/delta/gold'

# Read Silver
s_delays = spark.table('silver_delays')
s_airports = spark.table('silver_airports')

# Gold example 1: average delay by route
avg_delay_by_route = (
    s_delays.groupBy('origin','destination')
    .agg(avg('delay').alias('avg_delay_minutes'))
)

# Gold example 2: unique sorted delays by route for a sample filter
route_delay_set = (
    s_delays.filter((col('origin')=='SEA') & (col('destination')=='SFO'))
    .groupBy('origin','destination')
    .agg(sort_array(collect_set(col('delay'))).alias('sorted_unique_delays'))
)

# Persist Gold
(
    avg_delay_by_route.write.mode('overwrite').format('delta').save(f"{gold_base}/avg_delay_by_route")
)
(
    route_delay_set.write.mode('overwrite').format('delta').save(f"{gold_base}/route_delay_set")
)

spark.sql(f"CREATE TABLE IF NOT EXISTS gold_avg_delay_by_route USING DELTA LOCATION '{gold_base}/avg_delay_by_route'")
spark.sql(f"CREATE TABLE IF NOT EXISTS gold_route_delay_set USING DELTA LOCATION '{gold_base}/route_delay_set'")

print('Gold tables created.')
