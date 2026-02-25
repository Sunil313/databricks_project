
from pyspark.sql import DataFrame
from pyspark.sql.functions import avg, collect_set, sort_array, col

def avg_delay_by_route(df: DataFrame) -> DataFrame:
    return df.groupBy('origin','destination').agg(avg('delay').alias('avg_delay_minutes'))

def delay_distribution_for_route(df: DataFrame, origin: str, destination: str) -> DataFrame:
    return (df.filter((col('origin')==origin) & (col('destination')==destination))
              .groupBy('origin','destination')
              .agg(sort_array(collect_set(col('delay'))).alias('sorted_unique_delays')))
