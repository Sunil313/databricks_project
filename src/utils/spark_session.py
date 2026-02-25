
from pyspark.sql import SparkSession

def get_spark(app_name: str = 'DatabricksPySparkProject') -> SparkSession:
    """Create a SparkSession with Delta Lake enabled (useful outside Databricks)."""
    builder = (SparkSession.builder.appName(app_name)
               .config('spark.sql.extensions', 'io.delta.sql.DeltaSparkSessionExtension')
               .config('spark.sql.catalog.spark_catalog', 'org.apache.spark.sql.delta.catalog.DeltaCatalog'))
    return builder.getOrCreate()
