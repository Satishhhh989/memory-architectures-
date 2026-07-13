from typing import List, Optional, Any, Dict
from datetime import datetime
from memory_modules.base import BaseMemory
from memory_modules.schemas import MemoryItem, RetrievalQuery, MemorySummary

class ConversationBufferMemory(BaseMemory):
    """
    A simple memory architecture that stores all messages in chronological order.
    Retrieval simply returns the most recent K messages.
    
    Performance Note: 
    - Storage scales linearly O(N).
    - Retrieval is O(1) if fetching the tail, but context window fills up quickly.
    - Not suitable for long-term memory spanning months without a forgetting mechanism.
    """
    
    def __init__(self):
        # In a production system, this would be backed by Redis or PostgreSQL.
        # For the architecture baseline, we use an in-memory dictionary grouped by user:session.
        self.storage: Dict[str, List[MemoryItem]] = {}
        
    async def store(self, item: MemoryItem) -> None:
        key = f"{item.user_id}:{item.session_id}"
        if key not in self.storage:
            self.storage[key] = []
        self.storage[key].append(item)
        
    async def retrieve(self, query: RetrievalQuery) -> List[MemoryItem]:
        key = f"{query.user_id}:{query.session_id}"
        session_memory = self.storage.get(key, [])
        return session_memory[-query.top_k:] if query.top_k > 0 else session_memory
        
    async def delete(self, memory_id: str) -> bool:
        for items in self.storage.values():
            for i, item in enumerate(items):
                if item.id == memory_id:
                    del items[i]
                    return True
        return False
        
    async def update(self, memory_id: str, updated_content: str, metadata: Optional[Dict[str, Any]] = None) -> bool:
        for items in self.storage.values():
            for item in items:
                if item.id == memory_id:
                    item.content = updated_content
                    if metadata:
                        item.metadata.update(metadata)
                    return True
        return False
        
    async def summarize(self, user_id: str, session_id: Optional[str] = None) -> MemorySummary:
        return MemorySummary(
            user_id=user_id,
            summary_text="Summarization not natively supported by basic Buffer Memory.",
            start_time=datetime.utcnow(),
            end_time=datetime.utcnow()
        )
        
    async def compress(self, user_id: str) -> bool:
        return False
        
    async def forget(self, user_id: str, before_timestamp: Any) -> int:
        count = 0
        for key, items in self.storage.items():
            if key.startswith(f"{user_id}:"):
                new_items = [item for item in items if item.timestamp >= before_timestamp]
                count += len(items) - len(new_items)
                self.storage[key] = new_items
        return count
        
    async def rank(self, items: List[MemoryItem], query: str) -> List[MemoryItem]:
        return sorted(items, key=lambda x: x.timestamp)
        
    async def merge(self, memory_ids: List[str]) -> MemoryItem:
        raise NotImplementedError("Buffer memory does not support merging.")
        
    async def cluster(self, user_id: str) -> Dict[str, List[MemoryItem]]:
        raise NotImplementedError("Buffer memory does not support clustering.")
        
    async def search(self, query: str, filters: Optional[Dict[str, Any]] = None) -> List[MemoryItem]:
        results = []
        for items in self.storage.values():
            for item in items:
                if query.lower() in item.content.lower():
                    results.append(item)
        return results
