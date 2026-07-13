from abc import ABC, abstractmethod
from typing import List, Optional, Any, Dict
from memory_modules.schemas import MemoryItem, RetrievalQuery, MemorySummary

class BaseMemory(ABC):
    """
    Abstract Base Class defining the standard interface for all memory architectures.
    Every memory module MUST implement these methods.
    """
    
    @abstractmethod
    async def store(self, item: MemoryItem) -> None:
        """Store a new memory item."""
        pass
        
    @abstractmethod
    async def retrieve(self, query: RetrievalQuery) -> List[MemoryItem]:
        """Retrieve memories based on the query."""
        pass
        
    @abstractmethod
    async def delete(self, memory_id: str) -> bool:
        """Delete a specific memory item by ID."""
        pass
        
    @abstractmethod
    async def update(self, memory_id: str, updated_content: str, metadata: Optional[Dict[str, Any]] = None) -> bool:
        """Update an existing memory item."""
        pass
        
    @abstractmethod
    async def summarize(self, user_id: str, session_id: Optional[str] = None) -> MemorySummary:
        """Summarize existing memories."""
        pass
        
    @abstractmethod
    async def compress(self, user_id: str) -> bool:
        """Compress older or less relevant memories to save space/context."""
        pass
        
    @abstractmethod
    async def forget(self, user_id: str, before_timestamp: Any) -> int:
        """Apply forgetting algorithms to remove or decay old memories."""
        pass
        
    @abstractmethod
    async def rank(self, items: List[MemoryItem], query: str) -> List[MemoryItem]:
        """Rank a list of memories based on relevance to a query."""
        pass
        
    @abstractmethod
    async def merge(self, memory_ids: List[str]) -> MemoryItem:
        """Merge multiple related memories into a single consolidated memory."""
        pass
        
    @abstractmethod
    async def cluster(self, user_id: str) -> Dict[str, List[MemoryItem]]:
        """Cluster memories into topics or events."""
        pass
        
    @abstractmethod
    async def search(self, query: str, filters: Optional[Dict[str, Any]] = None) -> List[MemoryItem]:
        """Generic search over all memories."""
        pass
