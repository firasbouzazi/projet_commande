"""Build vector index from schema metadata."""
import json
from src.retriever.embedder import Embedder
from src.retriever.vector_store import VectorStore
from src.utils.schema_loader import SchemaLoader


class IndexBuilder:
    def __init__(self, config: dict):
        self.config = config
        self.embedder = Embedder(config["embedding"]["model"])
        self.vector_store = VectorStore(config)
        self.schema_loader = SchemaLoader(config)
    
    def build_index(self, sources: dict):
        documents = []
        
        for source_name, source_config in sources.items():
            schemas = self.schema_loader.load_schema(source_name, source_config)
            
            for table_schema in schemas:
                doc_text = self._schema_to_text(table_schema)
                # Normalize dialect name
                dialect = source_config["type"]
                if dialect == "postgresql":
                    dialect = "postgres"
                
                documents.append({
                    "text": doc_text,
                    "metadata": {
                        "source": source_name,
                        "table": table_schema["table_name"],
                        "dialect": dialect
                    },
                    "schema": table_schema
                })
        
        self.vector_store.add_documents(documents)
    
    def _schema_to_text(self, schema: dict) -> str:
        """Convert schema to searchable text with rich context."""
        table = schema["table_name"]
        columns = schema["columns"]
        
        # Create detailed description
        col_descriptions = []
        for c in columns:
            col_descriptions.append(f"{c['name']} ({c['type']})")
        
        columns_text = ", ".join(col_descriptions)
        
        # Add semantic keywords for better retrieval
        keywords = []
        table_lower = table.lower()
        
        if "customer" in table_lower:
            keywords.append("customer information, client data, user details")
        if "order" in table_lower:
            keywords.append("orders, purchases, transactions, sales")
        if "product" in table_lower:
            keywords.append("products, items, catalog, inventory")
        if "segment" in table_lower:
            keywords.append("segmentation, classification, categories, premium, standard")
        
        keywords_text = ". ".join(keywords) if keywords else ""
        
        return f"Table: {table}. Columns: {columns_text}. {keywords_text}"
