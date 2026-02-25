
import pytest
from src.utils.spark_session import get_spark
from src.ingestion.load_data import load_departure_delays

def test_load_departure_delays_schema():
    spark = get_spark('test')
    df = load_departure_delays(spark, '/databricks-datasets/flights/departuredelays.csv')
    for col in ['date','origin','destination','distance','delay']:
        assert col in df.columns
