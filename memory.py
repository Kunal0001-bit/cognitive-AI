import time
import chromadb
from config import MEMORY_PATH

class Memory:
    def __init__(self, path=MEMORY_PATH):
        # Persistent client = memory survives after you close the app
        self.client = chromadb.PersistentClient(path=path)
        
        # We can use multiple collections for different namespaces if needed.
        # For now, one unified collection is fine, but we can store metadata.
        self.collection = self.client.get_or_create_collection(name="cognitive_ai_memory")

    def add(self, text: str, category: str = "general"):
        """Store a new memory with an optional category (e.g. 'preference', 'project')."""
        doc_id = f"mem_{int(time.time() * 1000)}"
        self.collection.add(
            documents=[text], 
            metadatas=[{"category": category, "timestamp": time.time()}],
            ids=[doc_id]
        )

    def recall(self, query: str, n_results: int = 5):
        """Retrieve the most relevant memories for the current query."""
        count = self.collection.count()
        if count == 0:
            return []

        results = self.collection.query(
            query_texts=[query],
            n_results=min(n_results, count)
        )
        return results["documents"][0] if results["documents"] else []

    def delete_memory(self, query: str) -> str:
        """Finds and deletes a memory matching the query closely."""
        count = self.collection.count()
        if count == 0:
            return "No memories to delete."
        
        results = self.collection.query(
            query_texts=[query],
            n_results=1
        )
        
        if results["ids"] and results["ids"][0]:
            doc_id = results["ids"][0][0]
            doc_text = results["documents"][0][0]
            self.collection.delete(ids=[doc_id])
            return f"Deleted memory: '{doc_text}'"
        return "Could not find a matching memory to forget."

    def all_memories(self):
        """Debug helper -- see everything stored so far."""
        data = self.collection.get()
        return data.get("documents", [])
