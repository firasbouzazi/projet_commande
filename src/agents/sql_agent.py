"""SQL generation agent."""
from langchain_ollama import ChatOllama


class SQLAgent:
    def __init__(self, config: dict):
        self.config = config
        self.llm = ChatOllama(
            model=config["llm"]["model"],
            base_url=config["llm"]["base_url"],
            temperature=config["llm"]["temperature"]
        )
        self.prompt = self._load_prompt()
    
    def _load_prompt(self) -> str:
        with open("config/agent_prompts/sql_agent.txt", "r") as f:
            return f.read()
    
    def run(self, intent: dict, schemas: list) -> dict:
        sql_queries = {}
        max_rows = self.config["execution"]["max_rows"]
        
        # Group schemas by source
        schemas_by_source = {}
        for schema in schemas:
            source = schema.get("source", "unknown")
            if source not in schemas_by_source:
                schemas_by_source[source] = []
            schemas_by_source[source].append(schema)
        
        # Generate SQL per source
        for source, source_schemas in schemas_by_source.items():
            # Get dialect from first schema
            dialect = source_schemas[0].get("dialect", "postgresql")
            
            # Format schema info
            schema_text = self._format_schemas(source_schemas)
            
            prompt = self.prompt.format(
                intent=intent,
                schema=schema_text,
                dialect=dialect,
                max_rows=max_rows
            )
            
            response = self.llm.invoke(prompt)
            sql = response.content if hasattr(response, 'content') else str(response)
            
            # Clean up SQL (remove markdown, extra text)
            sql = self._clean_sql(sql)
            
            sql_queries[source] = {
                "sql": sql,
                "dialect": dialect
            }
        
        return sql_queries
    
    def _format_schemas(self, schemas: list) -> str:
        """Format schema information for prompt."""
        schema_parts = []
        for schema in schemas:
            table = schema.get("table", "unknown")
            text = schema.get("text", "")
            schema_parts.append(f"{table}: {text}")
        return "\n".join(schema_parts)
    
    def _clean_sql(self, sql: str) -> str:
        """Clean SQL query from markdown and extra text."""
        import re
        
        # Remove markdown code blocks
        sql = re.sub(r'```sql\s*', '', sql)
        sql = re.sub(r'```\s*', '', sql)
        
        # Remove common LLM preambles
        sql = re.sub(r'^Here is.*?:\s*', '', sql, flags=re.IGNORECASE)
        sql = re.sub(r'^Note:.*$', '', sql, flags=re.MULTILINE | re.IGNORECASE)
        sql = re.sub(r'^I\'ve assumed.*$', '', sql, flags=re.MULTILINE | re.IGNORECASE)
        
        # Extract just the SQL statement (look for SELECT...;)
        select_match = re.search(r'(SELECT\s+.*?;)', sql, re.IGNORECASE | re.DOTALL)
        if select_match:
            return select_match.group(1).strip()
        
        # Fallback: clean line by line
        lines = sql.strip().split('\n')
        sql_lines = []
        for line in lines:
            line = line.strip()
            # Skip comments and explanations
            if line and not line.startswith('--') and not line.startswith('#') and not line.lower().startswith('note'):
                sql_lines.append(line)
        
        return ' '.join(sql_lines).strip()
