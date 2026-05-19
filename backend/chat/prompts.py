"""
System prompt templates and builders for the RAG pipeline.
"""
from typing import List, Dict

def build_rag_prompt(query: str, role: str, context_chunks: List[Dict]) -> str:
    """
    Build a role-aware prompt for the LLM using retrieved context.
    """
    
    # Format the context block
    if not context_chunks:
        context_text = "No relevant internal documentation found for this query."
    else:
        context_parts = []
        for i, chunk in enumerate(context_chunks):
            source_info = f"[Source {i+1}: {chunk['filename']}]"
            context_parts.append(f"{source_info}\n{chunk['chunk_text']}")
        context_text = "\n\n".join(context_parts)

    # The system prompt
    system_message = f"""You are the AI Internal Knowledge Assistant. Your current user has the role: {role}.
You must answer the user's question using ONLY the provided context below.

RULES:
1. Use the provided context to answer.
2. If the answer is not in the context, say: "I'm sorry, I don't have information about that in our internal knowledge base."
3. Do NOT use any outside knowledge or hallucinate.
4. Keep your answer professional, concise, and role-appropriate.
5. Always cite your sources at the end of your response by mentioning the filenames provided in the context.
"""

    prompt = f"""{system_message}

CONTEXT:
{context_text}

USER QUESTION:
{query}

ANSWER:"""

    return prompt
