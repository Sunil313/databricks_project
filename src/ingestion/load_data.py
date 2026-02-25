
from pyspark.sql import DataFrame, SparkSession

def load_departure_delays(spark: SparkSession, csv_path: str) -> DataFrame:
    """Load departure delays CSV with header preserved."""
    return spark.read.options(header=True).csv(csv_path)

def load_airports_na(spark: SparkSession, tsv_path: str) -> DataFrame:
    """Load airport codes TSV with schema inference."""
    return spark.read.options(header=True, inferSchema=True, sep='	').csv(tsv_path)
