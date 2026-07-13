import pytest
from datetime import datetime, timedelta
from memory_modules.buffer import ConversationBufferMemory
from memory_modules.schemas import MemoryItem, RetrievalQuery

@pytest.mark.asyncio
async def test_buffer_store_and_retrieve():
    memory = ConversationBufferMemory()
    
    # Store multiple items
    for i in range(10):
        item = MemoryItem(
            user_id="user1", 
            session_id="session1", 
            content=f"Message {i}", 
            role="user"
        )
        await memory.store(item)
        
    # Retrieve last 3
    query = RetrievalQuery(user_id="user1", session_id="session1", query="", top_k=3)
    results = await memory.retrieve(query)
    
    assert len(results) == 3
    assert results[0].content == "Message 7"
    assert results[2].content == "Message 9"

@pytest.mark.asyncio
async def test_buffer_forget():
    memory = ConversationBufferMemory()
    now = datetime.utcnow()
    
    # Store old item
    old_item = MemoryItem(user_id="u1", session_id="s1", content="old", role="user")
    old_item.timestamp = now - timedelta(days=2)
    await memory.store(old_item)
    
    # Store new item
    new_item = MemoryItem(user_id="u1", session_id="s1", content="new", role="user")
    new_item.timestamp = now
    await memory.store(new_item)
    
    # Forget before 1 day ago
    forgotten = await memory.forget("u1", now - timedelta(days=1))
    assert forgotten == 1
    
    query = RetrievalQuery(user_id="u1", session_id="s1", query="", top_k=5)
    results = await memory.retrieve(query)
    assert len(results) == 1
    assert results[0].content == "new"
