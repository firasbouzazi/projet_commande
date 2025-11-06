"""Extract table and column metadata from databases."""
from sqlalchemy import inspect
from src.executor.db_connectors import DBConnector


class SchemaLoader:
    def __init__(self, config: dict):
        self.config = config
    
    def load_schema(self, source_name: str, source_config: dict) -> list:
        connector = DBConnector(source_config)
        inspector = inspect(connector.engine)
        
        schemas = []
        for table_name in inspector.get_table_names():
            columns = []
            for col in inspector.get_columns(table_name):
                columns.append({
                    "name": col["name"],
                    "type": str(col["type"])
                })
            
            schemas.append({
                "table_name": table_name,
                "columns": columns,
                "source": source_name
            })
        
        return schemas
