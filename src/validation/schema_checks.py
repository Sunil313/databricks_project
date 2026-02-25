
from pyspark.sql import DataFrame

def assert_columns_exist(df: DataFrame, columns: list[str]) -> None:
    missing = [c for c in columns if c not in df.columns]
    if missing:
        raise AssertionError(f"Missing columns: {missing}")
