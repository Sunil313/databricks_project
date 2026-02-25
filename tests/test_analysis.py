
from src.utils.spark_session import get_spark
from src.ingestion.load_data import load_departure_delays
from src.transformations.clean_transform import cast_delay_fields
from src.analysis.delay_analysis import avg_delay_by_route

def test_avg_delay_by_route_runs():
    spark = get_spark('test')
    df = load_departure_delays(spark, '/databricks-datasets/flights/departuredelays.csv')
    df = cast_delay_fields(df)
    out = avg_delay_by_route(df)
    assert {'origin','destination','avg_delay_minutes'}.issubset(out.columns)
