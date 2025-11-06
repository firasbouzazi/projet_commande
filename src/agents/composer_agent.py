"""Result composition agent."""
from langchain_ollama import ChatOllama


class ComposerAgent:
    def __init__(self, config: dict):
        self.config = config
        self.llm = ChatOllama(
            model=config["llm"]["model"],
            base_url=config["llm"]["base_url"],
            temperature=0.3
        )
        self.prompt = self._load_prompt()
    
    def _load_prompt(self) -> str:
        with open("config/agent_prompts/composer_agent.txt", "r") as f:
            return f.read()
    
    def run(self, query: str, results: dict, sql_queries: dict) -> str:
        sources = list(sql_queries.keys())
        
        # Format results for prompt
        results_summary = self._format_results(results)
        
        prompt = self.prompt.format(
            query=query,
            results=results_summary,
            sources=", ".join(sources)
        )
        
        response = self.llm.invoke(prompt)
        return response.content if hasattr(response, 'content') else str(response)
    
    def _format_results(self, results: dict) -> str:
        """Format results into readable text."""
        formatted = []
        
        for source, data in results.items():
            if source == "federated":
                continue
            
            if isinstance(data, dict) and "error" in data:
                formatted.append(f"{source}: Error - {data['error']}")
            elif hasattr(data, 'to_dict'):  # DataFrame
                row_count = len(data)
                if row_count > 0:
                    formatted.append(f"{source}: {row_count} rows returned")
                    # Show first few rows as text
                    formatted.append(data.head(5).to_string())
                else:
                    formatted.append(f"{source}: No data found")
            else:
                formatted.append(f"{source}: {str(data)}")
        
        return "\n\n".join(formatted)
