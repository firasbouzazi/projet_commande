"""DuckDB federated query engine."""
import duckdb
import pandas as pd


class DuckDBEngine:
    def __init__(self):
        self.conn = duckdb.connect(":memory:")
    
    def register_dataframe(self, name: str, df: pd.DataFrame):
        self.conn.register(name, df)
    
    def execute_join(self, sql: str) -> pd.DataFrame:
        return self.conn.execute(sql).fetchdf()
    
    def close(self):
        self.conn.close()
