# Conversation Buffer Memory

The `ConversationBufferMemory` is the most basic memory architecture. It acts as a baseline for the LLM Memory Systems Research Lab.

## Architecture Concept
This module stores every message in chronological order. When retrieving memory for an LLM prompt, it returns the last `K` messages of the conversation. It perfectly preserves the exact phrasing and ordering of recent dialogue.

## Tradeoffs

### Pros
- **Zero Information Loss (Locally)**: The exact text is retrieved without compression or summarization artifacts.
- **Latency**: O(1) latency for retrieving the tail of the conversation list.
- **Simplicity**: Trivial to implement, highly predictable.

### Cons
- **Context Window Exhaustion**: Since there is no compression, long conversations quickly exceed maximum LLM context limits.
- **No Semantic Search**: Cannot retrieve a relevant fact mentioned 100 turns ago unless the entire history is passed to the model.
- **Storage Cost**: Scales linearly O(N) with the number of messages.

## Example Usage

See `examples/run_buffer.py` for a working implementation.
