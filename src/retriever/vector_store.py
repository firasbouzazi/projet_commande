"""Vector store wrapper for Chroma."""
import chromadb
from src.retriever.embedder import Embedder


class VectorStore:
    def __init__(self, config: dict):
        self.config = config
        self.embedder = Embedder(config["embedding"]["model"])
        self.client = chromadb.PersistentClient(
            path=config["vector_store"]["persist_directory"]
        )
        self.collection = self.client.get_or_create_collection(
            name=config["vector_store"]["collection_name"]
        )
    
    def add_documents(self, documents: list):
        texts = [doc["text"] for doc in documents]
        embeddings = self.embedder.embed_batch(texts)
        
        self.collection.add(
            embeddings=embeddings,
            documents=texts,
            metadatas=[doc["metadata"] for doc in documents],
            ids=[f"{doc['metadata']['source']}_{doc['metadata']['table']}" for doc in documents]
        )
    
    def search(self, query: str, k: int = 5) -> list:
        query_embedding = self.embedder.embed(query)
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=k
        )
        
        if not results["documents"] or not results["documents"][0]:
            return []
        
        return [
            {
                "text": doc,
                "source": meta.get("source", "unknown"),
                "table": meta.get("table", "unknown"),
                "dialect": meta.get("dialect", "postgresql")
            }
            for doc, meta in zip(results["documents"][0], results["metadatas"][0])
        ]
