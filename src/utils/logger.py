"""Centralized structured logging."""
import logging
import json
from datetime import datetime


class QueryLogger:
    def __init__(self, config: dict):
        self.config = config
        self.logger = logging.getLogger("federated_rag")
        self.logger.setLevel(getattr(logging, config["logging"]["level"]))
        
        handler = logging.FileHandler(config["logging"]["file"])
        handler.setFormatter(logging.Formatter('%(message)s'))
        self.logger.addHandler(handler)
    
    def log_query(self, query: str, sql_queries: dict, results: dict, latency_ms: float):
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "query": query,
            "sql_queries": sql_queries,
            "sources": list(sql_queries.keys()),
            "latency_ms": latency_ms,
            "success": "error" not in str(results)
        }
        
        if self.config["logging"]["mask_sensitive"]:
            log_entry = self._mask_sensitive(log_entry)
        
        self.logger.info(json.dumps(log_entry))
    
    def _mask_sensitive(self, log_entry: dict) -> dict:
        # Mask sensitive column names
        sensitive_keywords = ["password", "email", "phone", "address", "ssn"]
        # Implementation placeholder
        return log_entry
