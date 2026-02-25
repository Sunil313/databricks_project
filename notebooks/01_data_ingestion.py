# Databricks notebook source
# COMMAND ----------
# Ingestion: read public datasets and write Bronze Delta

from pyspark.sql import SparkSession
from pyspark.sql.functions import col
from delta.tables import DeltaTable
import yaml

spark = SparkSession.getActiveSession() or SparkSession.builder.getOrCreate()

# Load configs
with open('/Workspace/Repos/configs/paths.yaml', 'r') as f:
    cfg = yaml.safe_load(f)

# Fallback if running locally (no Workspace mount)
if not cfg:
    cfg = {
        'datasets': {
            'delays_csv': '/databricks-datasets/flights/departuredelays.csv',
            'airports_tsv': '/databricks-datasets/flights/airport-codes-na.txt'
        },
        'delta': {
            'bronze_dbfs': 'dbfs:/tmp/delta/bronze',
            'silver_dbfs': 'dbfs:/tmp/delta/silver',
            'gold_dbfs': 'dbfs:/tmp/delta/gold'
        }
    }

bronze = cfg['delta']['bronze_dbfs']

# Read
delays_raw = spark.read.options(header=True).csv(cfg['datasets']['delays_csv'])
airports_raw = spark.read.options(header=True, inferSchema=True, sep='	').csv(cfg['datasets']['airports_tsv'])

# Write to Bronze as Delta
(
    delays_raw.write.mode('overwrite')
    .format('delta')
    .save(f"{bronze}/departure_delays")
)
(
    airports_raw.write.mode('overwrite')
    .format('delta')
    .save(f"{bronze}/airports_na")
)

spark.sql(f"CREATE TABLE IF NOT EXISTS bronze_departure_delays USING DELTA LOCATION '{bronze}/departure_delays'")
spark.sql(f"CREATE TABLE IF NOT EXISTS bronze_airports_na USING DELTA LOCATION '{bronze}/airports_na'")

print('Bronze tables created.')
