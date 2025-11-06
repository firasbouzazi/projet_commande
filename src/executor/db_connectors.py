"""Database connectors using SQLAlchemy."""
from sqlalchemy import create_engine
import pandas as pd


class DBConnector:
    def __init__(self, source_config: dict):
        self.config = source_config
        self.engine = self._create_engine()
    
    def _create_engine(self):
        db_type = self.config["type"]
        user = self.config["username"]
        password = self.config["password"]
        host = self.config["host"]
        port = self.config["port"]
        database = self.config["database"]
        
        # Normalize database type
        if db_type in ["postgresql", "postgres"]:
            url = f"postgresql://{user}:{password}@{host}:{port}/{database}"
        elif db_type == "mysql":
            url = f"mysql+pymysql://{user}:{password}@{host}:{port}/{database}"
        else:
            raise ValueError(f"Unsupported database type: {db_type}")
        
        return create_engine(url)
    
    def execute_query(self, sql: str) -> pd.DataFrame:
        with self.engine.connect() as conn:
            return pd.read_sql(sql, conn)
