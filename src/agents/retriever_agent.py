"""Schema retrieval agent using vector search."""
from src.retriever.vector_store import VectorStore


class RetrieverAgent:
    def __init__(self, config: dict):
        self.config = config
        self.vector_store = VectorStore(config)
    
    def run(self, intent: dict) -> list:
        # Build search query from intent
        goal = intent.get('goal', '')
        entities = intent.get('entities', [])
        filters = intent.get('filters', [])
        
        query_parts = [goal] + entities + filters
        query_text = " ".join(query_parts)
        
        # Search for relevant schemas
        results = self.vector_store.search(query_text, k=5)
        
        # Filter out irrelevant results based on entities
        if entities:
            filtered_results = []
            for result in results:
                table_name = result.get('table', '').lower()
                # Check if table name matches any entity
                if any(entity.lower() in table_name for entity in entities):
                    filtered_results.append(result)
            
            # If we filtered too much, return original results
            if filtered_results:
                return filtered_results
        
        return results
