"""Async query execution across multiple sources."""
import asyncio
from concurrent.futures import ThreadPoolExecutor
from src.executor.db_connectors import DBConnector
from src.executor.duckdb_engine import DuckDBEngine
from src.utils.config_loader import load_db_sources


class QueryRunner:
    def __init__(self, config: dict):
        self.config = config
        self.db_sources = load_db_sources()
        self.executor = ThreadPoolExecutor(max_workers=5)
    
    def execute_federated(self, sql_queries: dict) -> dict:
        results = {}
        
        # Execute queries in parallel
        futures = {}
        for source, query_info in sql_queries.items():
            source_config = self.db_sources["sources"][source]
            connector = DBConnector(source_config)
            future = self.executor.submit(connector.execute_query, query_info["sql"])
            futures[source] = future
        
        # Collect results
        for source, future in futures.items():
            try:
                results[source] = future.result(timeout=self.config["execution"]["timeout_seconds"])
            except Exception as e:
                results[source] = {"error": str(e)}
        
        # If multiple sources, perform DuckDB join
        if len(results) > 1:
            results["federated"] = self._join_results(results)
        
        return results
    
    def _join_results(self, results: dict) -> dict:
        duckdb_engine = DuckDBEngine()
        
        for source, df in results.items():
            if isinstance(df, dict) and "error" in df:
                continue
            duckdb_engine.register_dataframe(source, df)
        
        # Simple union for MVP (can be enhanced with actual join logic)
        return {"message": "Federated join placeholder"}
