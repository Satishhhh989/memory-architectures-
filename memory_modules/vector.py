import json
import uuid
from typing import List, Optional, Any, Dict
from datetime import datetime

from qdrant_client import QdrantClient
from qdrant_client.http.models import Distance, VectorParams, PointStruct, Filter, FieldCondition, MatchValue
from sentence_transformers import SentenceTransformer

from memory_modules.base import BaseMemory
from memory_modules.schemas import MemoryItem, RetrievalQuery, MemorySummary
from backend.config import settings

class VectorDatabaseMemory(BaseMemory):
    """
    Advanced memory architecture using Qdrant for vector storage and 
    SentenceTransformers for semantic embeddings.
    
    Performance Note:
    - Storage scales O(N), but vector DBs handle millions of records efficiently.
    - Retrieval latency is very low due to HNSW index (O(log N)).
    - Highly scalable for long-term memory spanning months.
    """
    
    def __init__(self, collection_name: str = "memories"):
        self.collection_name = collection_name
        self.client = QdrantClient(url=settings.QDRANT_URL)
        self.embedder = SentenceTransformer(settings.EMBEDDING_MODEL_NAME)
        
        # Ensure collection exists
        collections = self.client.get_collections().collections
        if not any(c.name == self.collection_name for c in collections):
            vector_size = self.embedder.get_sentence_embedding_dimension()
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE),
            )
            
    async def store(self, item: MemoryItem) -> None:
        vector = self.embedder.encode(item.content).tolist()
        payload = item.model_dump()
        # Convert datetime to string for JSON serialization
        payload["timestamp"] = payload["timestamp"].isoformat()
        
        # Qdrant requires UUID or integer ID. MemoryItem.id is a UUID string.
        point = PointStruct(
            id=str(uuid.UUID(item.id)), 
            vector=vector, 
            payload=payload
        )
        self.client.upsert(
            collection_name=self.collection_name,
            points=[point]
        )
        
    async def retrieve(self, query: RetrievalQuery) -> List[MemoryItem]:
        query_vector = self.embedder.encode(query.query).tolist()
        
        # Filter by user and session if provided
        must_conditions = [
            FieldCondition(key="user_id", match=MatchValue(value=query.user_id))
        ]
        if query.session_id:
            must_conditions.append(
                FieldCondition(key="session_id", match=MatchValue(value=query.session_id))
            )
            
        search_filter = Filter(must=must_conditions)
        
        search_result = self.client.search(
            collection_name=self.collection_name,
            query_vector=query_vector,
            query_filter=search_filter,
            limit=query.top_k
        )
        
        items = []
        for hit in search_result:
            payload = hit.payload
            if payload:
                # Reconstruct timestamp
                if "timestamp" in payload and isinstance(payload["timestamp"], str):
                    payload["timestamp"] = datetime.fromisoformat(payload["timestamp"])
                items.append(MemoryItem(**payload))
        return items
        
    async def delete(self, memory_id: str) -> bool:
        res = self.client.delete(
            collection_name=self.collection_name,
            points_selector=[str(uuid.UUID(memory_id))]
        )
        return res.status == "completed"
        
    async def update(self, memory_id: str, updated_content: str, metadata: Optional[Dict[str, Any]] = None) -> bool:
        # For a vector DB, update usually means re-embedding
        # Find existing payload first
        records, _ = self.client.scroll(
            collection_name=self.collection_name,
            scroll_filter=Filter(must=[FieldCondition(key="id", match=MatchValue(value=memory_id))]),
            limit=1
        )
        
        if not records:
            return False
            
        payload = records[0].payload
        payload["content"] = updated_content
        if metadata:
            payload["metadata"].update(metadata)
            
        vector = self.embedder.encode(updated_content).tolist()
        
        point = PointStruct(
            id=str(uuid.UUID(memory_id)), 
            vector=vector, 
            payload=payload
        )
        self.client.upsert(collection_name=self.collection_name, points=[point])
        return True
        
    async def summarize(self, user_id: str, session_id: Optional[str] = None) -> MemorySummary:
        raise NotImplementedError("Vector databases do not natively summarize.")
        
    async def compress(self, user_id: str) -> bool:
        # Compression in vector space could mean clustering and replacing points with centroids
        raise NotImplementedError("Vector compression requires cluster-and-replace logic.")
        
    async def forget(self, user_id: str, before_timestamp: Any) -> int:
        raise NotImplementedError("Vector forgetting via timestamp filtering not fully implemented in this baseline.")
        
    async def rank(self, items: List[MemoryItem], query: str) -> List[MemoryItem]:
        # Qdrant search already returns ranked results
        return items
        
    async def merge(self, memory_ids: List[str]) -> MemoryItem:
        raise NotImplementedError("Vector merge not supported.")
        
    async def cluster(self, user_id: str) -> Dict[str, List[MemoryItem]]:
        raise NotImplementedError("Vector clustering requires offline K-Means on embeddings.")
        
    async def search(self, query: str, filters: Optional[Dict[str, Any]] = None) -> List[MemoryItem]:
        # Simple semantic search wrapper
        q = RetrievalQuery(user_id="", query=query, top_k=10) # Overload retrieve for generic search
        return await self.retrieve(q)
