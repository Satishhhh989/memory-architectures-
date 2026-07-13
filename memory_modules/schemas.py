from pydantic import BaseModel, Field
from typing import Any, Dict, List, Optional
from datetime import datetime
import uuid

class MemoryItem(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    user_id: str
    session_id: str
    content: str
    role: str = Field(..., description="Role of the speaker: user, assistant, system")
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    metadata: Dict[str, Any] = Field(default_factory=dict)

class RetrievalQuery(BaseModel):
    user_id: str
    session_id: Optional[str] = None
    query: str
    top_k: int = 5
    metadata_filter: Optional[Dict[str, Any]] = None

class MemorySummary(BaseModel):
    user_id: str
    summary_text: str
    start_time: datetime
    end_time: datetime
