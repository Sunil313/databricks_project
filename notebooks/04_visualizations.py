# Databricks notebook source
# COMMAND ----------
# Visual overview (simple display)

from pyspark.sql import SparkSession
spark = SparkSession.getActiveSession() or SparkSession.builder.getOrCreate()

try:
    df = spark.table('gold_avg_delay_by_route').orderBy('avg_delay_minutes', ascending=False).limit(20)
    print('Top 20 routes by avg delay (mins):')
    df.show(truncate=False)
except Exception as e:
    print('Ensure previous notebooks ran successfully. Error:', e)
