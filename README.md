<div align="center">
  
# LLM Memory Systems Research Lab

**Benchmarking Long-Term Memory Architectures for Autonomous AI Agents**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/release/python-3100/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110.0-009688.svg?logo=fastapi)](https://fastapi.tiangolo.com/)

</div>

## Overview

Modern Large Language Models (LLMs) fundamentally lack persistent state. When the context window fills up, they forget. The **LLM Memory Systems Research Lab** is an enterprise-grade benchmarking framework designed to empirically evaluate and compare advanced long-term memory architectures for AI agents.

This repository provides highly modular, production-ready implementations of various memory strategies—ranging from simple conversational buffers to sophisticated Knowledge Graphs and Vector-based semantic retrieval systems.

## Architectures Implemented

- **Conversation Buffer**: Naive chronological storage (Redis/In-Memory).
- **Vector Semantic Memory**: Embedding-based storage using `Qdrant` and `SentenceTransformers`.
- **Knowledge Graph Memory** *(WIP)*: Entity-relationship extraction backed by `Neo4j`.
- **Summarization Memory** *(WIP)*: Rolling context compression using LLM summaries.

## Enterprise Architecture

This project is built for researchers and production AI engineers. It strictly adheres to:
- **Repository Pattern & Dependency Injection**: Ensuring memory layers are entirely decoupled from the business logic.
- **Polyglot Persistence**: Postgres (Metadata), Redis (Cache/Buffer), Qdrant (Vectors), Neo4j (Graphs).
- **Comprehensive Evaluation**: Automated pipelines to measure Retrieval Recall, Precision, and Context Latency.

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Satishhhh989/memory-architectures-.git
   cd memory-architectures-
   ```

2. **Start the Database Infrastructure:**
   ```bash
   docker-compose up -d
   ```

3. **Install Dependencies (Virtual Env Recommended):**
   ```bash
   pip install -e .[dev]
   ```

4. **Run Tests:**
   ```bash
   pytest --cov=memory_modules tests/
   ```

## Usage Example

```python
import asyncio
from memory_modules.buffer import ConversationBufferMemory
from memory_modules.schemas import MemoryItem, RetrievalQuery

async def main():
    memory = ConversationBufferMemory()
    await memory.store(MemoryItem(user_id="user_1", session_id="sesh_A", content="Hello!", role="user"))
    
    query = RetrievalQuery(user_id="user_1", session_id="sesh_A", query="", top_k=5)
    results = await memory.retrieve(query)
    print(results)

if __name__ == "__main__":
    asyncio.run(main())
```

## Research Mission

Our mission is to map out the tradeoffs in computational complexity, financial cost, and retrieval accuracy for AI agent memory systems spanning time horizons from hours to months. 

---
**Authored by Satish**

*Dedicated to advancing open-source AI engineering.*
