import asyncio
from memory_modules.buffer import ConversationBufferMemory
from memory_modules.schemas import MemoryItem, RetrievalQuery

async def main():
    print("--- Testing Conversation Buffer Memory ---")
    memory = ConversationBufferMemory()
    
    # Store some messages
    messages = [
        "Hi, my name is Satish.",
        "I am building an AI memory research lab.",
        "It will compare vector databases with knowledge graphs.",
        "What was my name again?"
    ]
    
    for msg in messages:
        item = MemoryItem(
            user_id="satish_123",
            session_id="session_alpha",
            content=msg,
            role="user"
        )
        await memory.store(item)
        print(f"Stored: {msg}")
        
    print("\n--- Retrieving last 2 messages ---")
    query = RetrievalQuery(
        user_id="satish_123",
        session_id="session_alpha",
        query="",
        top_k=2
    )
    
    results = await memory.retrieve(query)
    for res in results:
        print(f"Retrieved: {res.content}")

if __name__ == "__main__":
    asyncio.run(main())
