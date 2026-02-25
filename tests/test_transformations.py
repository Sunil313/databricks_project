
from src.utils.spark_session import get_spark
from src.ingestion.load_data import load_departure_delays
from src.transformations.clean_transform import cast_delay_fields

def test_cast_delay_fields_types():
    spark = get_spark('test')
    df = load_departure_delays(spark, '/databricks-datasets/flights/departuredelays.csv')
    casted = cast_delay_fields(df)
    assert 'distance' in casted.columns and 'delay' in casted.columns
