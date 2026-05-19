"""
Ollama LLM client.
Handles communication with the local Ollama API.
"""
import httpx
import json
from typing import Optional
from core.config import OLLAMA_BASE_URL, OLLAMA_MODEL

class OllamaClient:
    def __init__(self):
        self.base_url = f"{OLLAMA_BASE_URL}/api/generate"
        self.model = OLLAMA_MODEL

    async def generate(self, prompt: str) -> str:
        """
        Send a prompt to Ollama and return the generated text.
        """
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,  # Keep it simple for MVP, can upgrade to streaming later
            "options": {
                "temperature": 0.0  # Keep responses deterministic for RAG
            }
        }

        try:
            async with httpx.AsyncClient(timeout=180.0) as client:
                print(f"[llm] Requesting Ollama ({self.model})...")
                response = await client.post(self.base_url, json=payload)
                response.raise_for_status()
                
                data = response.json()
                return data.get("response", "").strip()

        except httpx.ConnectError:
            print("[llm] Error: Could not connect to Ollama.")
            return "Error: AI service is currently offline."
        except httpx.TimeoutException:
            print("[llm] Error: Request to Ollama timed out.")
            return "Error: AI service timed out."
        except httpx.HTTPStatusError as e:
            print(f"[llm] Error: Ollama returned status {e.response.status_code}")
            return f"Error: AI service returned an error (Status {e.response.status_code})."
        except Exception as e:
            print(f"[llm] Unexpected error ({type(e).__name__}): {str(e)}")
            return f"Error: An unexpected error occurred ({type(e).__name__})."

llm_client = OllamaClient()
