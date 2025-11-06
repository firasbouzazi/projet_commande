"""Intent analysis agent."""
import json
from langchain_ollama import ChatOllama
from langchain.prompts import PromptTemplate


class IntentAgent:
    def __init__(self, config: dict):
        self.config = config
        self.llm = ChatOllama(
            model=config["llm"]["model"],
            base_url=config["llm"]["base_url"],
            temperature=config["llm"]["temperature"]
        )
        self.prompt = self._load_prompt()
    
    def _load_prompt(self) -> str:
        with open("config/agent_prompts/intent_agent.txt", "r") as f:
            return f.read()
    
    def run(self, query: str) -> dict:
        prompt = self.prompt.format(query=query)
        response = self.llm.invoke(prompt)
        
        try:
            content = response.content if hasattr(response, 'content') else str(response)
            
            # Try to extract JSON from response (in case LLM adds extra text)
            import re
            json_match = re.search(r'\{.*\}', content, re.DOTALL)
            if json_match:
                content = json_match.group(0)
            
            intent = json.loads(content)
            
            # Validate required fields
            if not intent.get("goal"):
                intent["goal"] = f"process query: {query}"
            if not intent.get("entities"):
                intent["entities"] = self._extract_keywords(query)
            if not intent.get("output_format"):
                intent["output_format"] = "table"
            
            return intent
            
        except (json.JSONDecodeError, AttributeError) as e:
            # Fallback: extract basic intent from query
            return {
                "goal": f"process query: {query}",
                "entities": self._extract_keywords(query),
                "filters": [],
                "output_format": "table"
            }
    
    def _extract_keywords(self, query: str) -> list:
        """Extract potential entity keywords from query."""
        keywords = []
        common_entities = [
            "customer", "customers", "order", "orders", "product", "products",
            "segment", "segments", "premium", "standard", "basic",
            "revenue", "sales", "amount", "region", "country"
        ]
        
        query_lower = query.lower()
        for entity in common_entities:
            if entity in query_lower:
                keywords.append(entity)
        
        return keywords if keywords else ["data"]
