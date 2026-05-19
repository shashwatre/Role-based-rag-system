"""
End-to-End RAG Integration Test.
Verifies: retrieval -> prompting -> Ollama generation.
Run from the backend/ directory:
    python test_rag.py
"""
import sys
import os
import asyncio

# Ensure parent directory is in path
sys.path.insert(0, os.path.dirname(__file__))

from chat.service import get_chat_response
from retrieval.service import add_chunks

async def run_test():
    # ── 1. Preparation: Add role-specific chunks ──────────────────
    print("=== [Setup] Adding test data ===")
    add_chunks(
        chunks=["The company safe code is 8899. Do not share."],
        filename="security_ops.txt",
        allowed_roles=["manager"]
    )
    
    add_chunks(
        chunks=["Our standard lunch break is 1 hour between 12pm and 2pm."],
        filename="employee_handbook.txt",
        allowed_roles=["backend_dev", "frontend_dev", "qa", "sales", "hr", "manager"]
    )

    # ── 2. Test RAG: Allowed Access ──────────────────────────────
    print("\n=== [Test] Manager asking for safe code (Access Granted) ===")
    response = await get_chat_response("What is the company safe code?", role="manager")
    print(f"AI Answer: {response.answer}")
    print(f"Sources: {[s.doc_title for s in response.sources]}")

    # ── 3. Test RAG: Disallowed Access ───────────────────────────
    print("\n=== [Test] HR asking for safe code (Access Denied) ===")
    response = await get_chat_response("What is the company safe code?", role="hr")
    print(f"AI Answer: {response.answer}")
    print(f"Sources: {[s.doc_title for s in response.sources]}")

    # ── 4. Test RAG: General Knowledge ───────────────────────────
    print("\n=== [Test] Dev asking about lunch break (Access Granted) ===")
    response = await get_chat_response("How long is the lunch break?", role="backend_dev")
    print(f"AI Answer: {response.answer}")
    print(f"Sources: {[s.doc_title for s in response.sources]}")

if __name__ == "__main__":
    try:
        asyncio.run(run_test())
    except KeyboardInterrupt:
        pass
    except Exception as e:
        print(f"\n❌ Test failed: {str(e)}")
