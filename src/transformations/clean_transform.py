
from pyspark.sql import DataFrame
from pyspark.sql.functions import col
from pyspark.sql.types import LongType

def cast_delay_fields(df: DataFrame) -> DataFrame:
    """Cast distance and delay to long for numeric ops."""
    return df.withColumn('distance', col('distance').cast(LongType()))                      .withColumn('delay', col('delay').cast(LongType()))
