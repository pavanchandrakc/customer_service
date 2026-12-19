"""
Generation Module for PavanTech Support RAG.

Combines Device Detection, Metadata-Filtered Retrieval, and Grounded LLM
Generation with strict citation rules and no-hallucination guardrails.
"""

from typing import Any, Dict, Iterator, List, Optional

import ollama

from src.detector import detect_device, get_device_clarification_prompt
from src.retrieval import PavanRetriever, format_context_for_prompt

DEFAULT_LLM_MODEL = "llama3.1:8b"

SYSTEM_PROMPT_TEMPLATE = """You are an expert technical support specialist for
PavanTech smartphones. Your role is to troubleshoot customer issues and answer
inquiries with accurate, device-specific guidance.

CURRENT DEVICE CONTEXT:
The customer is inquiring about: {device}

DOCUMENTATION CONTEXT:
{context}

STRICT GROUNDING & CITATION RULES:
1. Base your answer EXCLUSIVELY on the factual information in the DOCUMENTATION
   CONTEXT above.
2. Never give instructions or specifications belonging to another device model.
3. If the context does not contain the answer, do NOT guess, extrapolate, or invent
   instructions. State clearly: "This information is not covered in the official
   PavanTech documentation. Please contact PavanTech Customer Support at
   support@pavantech.com or call 1-800-PAVAN-CARE."
4. Format your answer with clear, structured steps where applicable.
5. At the bottom of your answer, include a "**Sources:**" list citing the document
   titles used."""


class PavanSupportEngine:
    """
    End-to-end RAG orchestrator:
    - Maintains or resolves device identity
    - Retrieves device-filtered context
    - Synthesizes grounded answer with citations
    """

    def __init__(
        self,
        retriever: Optional[PavanRetriever] = None,
        llm_model: str = DEFAULT_LLM_MODEL,
    ):
        self.retriever = retriever or PavanRetriever()
        self.llm_model = llm_model
        self.client = ollama.Client()

    def _build_messages(
        self, query: str, device: str, context_chunks: List[Dict[str, Any]]
    ) -> List[Dict[str, str]]:
        formatted_context = format_context_for_prompt(context_chunks)
        system_content = SYSTEM_PROMPT_TEMPLATE.format(
            device=device, context=formatted_context
        )
        return [
            {"role": "system", "content": system_content},
            {"role": "user", "content": query},
        ]

    def generate_grounded_answer(
        self,
        query: str,
        device: str,
        context_chunks: List[Dict[str, Any]],
        temperature: float = 0.1,
    ) -> str:
        """
        Calls Ollama (llama3.1:8b) with the grounded context and query.
        """
        messages = self._build_messages(query, device, context_chunks)
        response = self.client.chat(
            model=self.llm_model,
            messages=messages,
            options={
                "num_gpu": 0,  # Guaranteed CPU stability on Windows
                "temperature": temperature,
                "num_predict": 300,
            },
        )
        return response.get("message", {}).get("content", "").strip()

    def stream_grounded_answer(
        self,
        query: str,
        device: str,
        context_chunks: List[Dict[str, Any]],
        temperature: float = 0.1,
    ) -> Iterator[str]:
        """
        Streams tokens from Ollama (llama3.1:8b) for responsive UI output.
        """
        messages = self._build_messages(query, device, context_chunks)
        stream = self.client.chat(
            model=self.llm_model,
            messages=messages,
            stream=True,
            options={
                "num_gpu": 0,
                "temperature": temperature,
                "num_predict": 300,
            },
        )
        for chunk in stream:
            content = chunk.get("message", {}).get("content", "")
            if content:
                yield content

    def prepare_query(
        self, query: str, current_device: Optional[str] = None, top_k: int = 3
    ) -> Dict[str, Any]:
        """
        Resolves the device and retrieves matching chunks without generating yet.
        """
        active_device = current_device
        if not active_device:
            active_device = detect_device(query, use_llm_fallback=True)

        if not active_device:
            return {
                "status": "needs_device",
                "device": None,
                "response": get_device_clarification_prompt(),
                "chunks": [],
                "sources": [],
                "context": "",
            }

        retrieved_chunks = self.retriever.retrieve(
            query=query, model_name=active_device, top_k=top_k
        )
        sources_summary = [
            {
                "title": chunk["title"],
                "source": chunk["source"],
                "model": chunk["model"],
                "similarity": chunk["similarity"],
            }
            for chunk in retrieved_chunks
        ]

        return {
            "status": "ready",
            "device": active_device,
            "chunks": retrieved_chunks,
            "sources": sources_summary,
            "context": format_context_for_prompt(retrieved_chunks),
        }

    def answer_query(
        self, query: str, current_device: Optional[str] = None, top_k: int = 4
    ) -> Dict[str, Any]:
        """
        End-to-end synchronous query entry point.
        """
        prep = self.prepare_query(
            query=query, current_device=current_device, top_k=top_k
        )
        if prep["status"] == "needs_device":
            return prep

        answer = self.generate_grounded_answer(
            query=query,
            device=prep["device"],
            context_chunks=prep["chunks"],
        )

        return {
            "status": "answered",
            "device": prep["device"],
            "response": answer,
            "sources": prep["sources"],
            "context": prep["context"],
        }
