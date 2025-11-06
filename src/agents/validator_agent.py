"""SQL validation agent."""
import sqlglot
from langchain_ollama import ChatOllama


class ValidatorAgent:
    def __init__(self, config: dict):
        self.config = config
        self.llm = ChatOllama(
            model=config["llm"]["model"],
            base_url=config["llm"]["base_url"],
            temperature=0.0
        )
        self.prompt = self._load_prompt()
    
    def _load_prompt(self) -> str:
        with open("config/agent_prompts/validator_agent.txt", "r") as f:
            return f.read()
    
    def run(self, sql_queries: dict, schemas: list) -> dict:
        issues = []
        
        for source, query_info in sql_queries.items():
            sql = query_info["sql"]
            dialect = query_info["dialect"]
            
            # Basic checks
            if not sql.strip().upper().startswith("SELECT"):
                issues.append(f"{source}: Not a SELECT statement")
                continue
            
            if "LIMIT" not in sql.upper():
                issues.append(f"{source}: Missing LIMIT clause")
            
            # Map dialect names for sqlglot
            dialect_map = {
                "postgresql": "postgres",
                "mysql": "mysql"
            }
            sqlglot_dialect = dialect_map.get(dialect, dialect)
            
            # Syntax validation
            try:
                sqlglot.parse_one(sql, dialect=sqlglot_dialect)
            except Exception as e:
                issues.append(f"{source}: Syntax error - {str(e)}")
        
        return {
            "valid": len(issues) == 0,
            "issues": issues
        }
