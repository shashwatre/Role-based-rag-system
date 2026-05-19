"""
Chat service — orchestrates the RAG pipeline.
"""
import time
from typing import List, Dict
from chat.llm import llm_client
from chat.prompts import build_rag_prompt
from chat.schemas import ChatResponse, Source
from retrieval.service import retrieve

async def get_chat_response(query: str, role: str) -> ChatResponse:
    """
    Orchestrate the full RAG flow:
    1. Retrieve relevant chunks (filtered by role)
    2. Build prompt
    3. Call Ollama
    4. Format and return response
    """
    start_time = time.time()
    
    # ── 1. Retrieval ───────────────────────────────────────────
    print(f"[chat] Processing query: '{query}' for role: '{role}'")
    context_chunks = retrieve(query, role, top_k=2)
    print(f"[chat] Retrieved {len(context_chunks)} chunks.")

    # ── 2. Prompt Building ──────────────────────────────────────
    prompt = build_rag_prompt(query, role, context_chunks)

    # ── 3. AI Generation ───────────────────────────────────────
    answer = await llm_client.generate(prompt)
    
    # ── 4. Formatting ──────────────────────────────────────────
    # Extract sources from the retrieved chunks for the API response
    sources = []
    seen_files = set()
    for chunk in context_chunks:
        # Avoid duplicate filenames in the source list if they provide multiple chunks
        if chunk['filename'] not in seen_files:
            sources.append(Source(
                doc_title=chunk['filename'],
                chunk_text=chunk['chunk_text'][:200] + "..."  # Snippet
            ))
            seen_files.add(chunk['filename'])

    duration = time.time() - start_time
    print(f"[chat] Generation complete in {duration:.2f}s")

    return ChatResponse(
        answer=answer,
        sources=sources
    )
