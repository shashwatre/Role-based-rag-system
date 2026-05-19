"""
Quick integration test for the retrieval module.
Run from the backend/ directory:
    python test_retrieval.py
"""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from retrieval.service import add_chunks, retrieve

# ── 1. Add some test chunks with specific roles ──────────────────
print("=== Adding Role-Specific Chunks ===")
add_chunks(
    chunks=["The backend API key is 'secret-123'. Keep it safe."],
    filename="backend_secrets.txt",
    allowed_roles=["backend_dev"]
)

add_chunks(
    chunks=["The HR payroll link is 'https://payroll.corp'. Restricted access."],
    filename="hr_secrets.txt",
    allowed_roles=["hr"]
)

# ── 2. Test strict RBAC ──────────────────────────────────────────
print("\n=== Test: backend_dev searching for HR secrets ===")
results = retrieve("What is the payroll link?", role="backend_dev", top_k=3)
has_hr_secret = any("payroll" in r['chunk_text'].lower() for r in results)
if not has_hr_secret:
    print("  [OK] HR secret not found for backend_dev (Access Denied)")
else:
    print("  [ERROR] backend_dev saw HR secret!")

print("\n=== Test: hr searching for HR secrets ===")
results = retrieve("What is the payroll link?", role="hr", top_k=3)
has_hr_secret = any("payroll" in r['chunk_text'].lower() for r in results)
if has_hr_secret:
    print("  [OK] HR secret found for hr (Access Granted)")
else:
    print("  [ERROR] hr could not see HR secret!")

print("\n=== Test: hr searching for backend secrets ===")
results = retrieve("What is the backend API key?", role="hr", top_k=3)
has_backend_secret = any("backend api key" in r['chunk_text'].lower() for r in results)
if not has_backend_secret:
    print("  [OK] Backend secret not found for hr (Access Denied)")
else:
    print("  [ERROR] hr saw backend secret!")

print("\n=== Test: backend_dev searching for backend secrets ===")
results = retrieve("What is the backend API key?", role="backend_dev", top_k=3)
has_backend_secret = any("backend api key" in r['chunk_text'].lower() for r in results)
if has_backend_secret:
    print("  [OK] Backend secret found for backend_dev (Access Granted)")
else:
    print("  [ERROR] backend_dev could not see backend secret!")

print("\nRetrieval test complete!")
