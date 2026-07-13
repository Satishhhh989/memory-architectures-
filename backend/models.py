from sqlalchemy import Column, String, DateTime, JSON
from sqlalchemy.sql import func
from backend.database import Base

class MemoryRecord(Base):
    """
    SQLAlchemy model for persistent metadata storage of all memories.
    While specific modules might use Qdrant or Neo4j, this acts as the 
    ground truth and relational store for memory metadata.
    """
    __tablename__ = "memories"

    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, index=True, nullable=False)
    session_id = Column(String, index=True, nullable=False)
    content = Column(String, nullable=False)
    role = Column(String, nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    metadata_ = Column("metadata", JSON, default={})
