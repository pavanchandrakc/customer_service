"""
Generation Module for PavanTech Support RAG.

Combines Device Detection, Metadata-Filtered Retrieval, and Grounded LLM
Generation with strict citation rules and no-hallucination guardrails.
"""

from typing import Dict, Any, Optional, List
import ollama
from src.retrieval import PavanRetriever, format_context_for_prompt
from src.detector import detect_device, get_device_clarification_prompt

DEFAULT_LLM_MODEL = "llama3.1:8b"

SYSTEM_PROMPT_TEMPLATE = """You are an expert technical support specialist for PavanTech smartphones.
Your role is to troubleshoot customer issues and answer inquiries with accurate, device-specific guidance.

CURRENT DEVICE CONTEXT:
The customer is inquiring about: {device}

DOCUMENTATION CONTEXT:
{context}

STRICT GROUNDING & CITATION RULES:
1. Base your answer EXCLUSIVELY on the factual information in the DOCUMENTATION CONTEXT above.
2. Never give instructions or specifications belonging to another device model.
3. If the context does not contain the answer, do NOT guess, extrapolate, or invent instructions.
   State clearly: "This information is not covered in the official PavanTech documentation. Please contact PavanTech Customer Support at support@pavantech.com or call 1-800-PAVAN-CARE."
4. Format your answer with clear, structured steps where applicable.
5. At the bottom of your answer, include a "**Sources:**" list citing the document titles used."""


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
        llm_model: str = DEFAULT_LLM_MODEL
    ):
        self.retriever = retriever or PavanRetriever()
        self.llm_model = llm_model
        self.client = ollama.Client()

    def generate_grounded_answer(
        self,
        query: str,
        device: str,
        context_chunks: List[Dict[str, Any]],
        temperature: float = 0.1
    ) -> str:
        """
        Calls Ollama (llama3.1:8b) with the grounded context and query.
        """
        formatted_context = format_context_for_prompt(context_chunks)
        
        system_content = SYSTEM_PROMPT_TEMPLATE.format(
            device=device,
            context=formatted_context
        )
        
        messages = [
            {"role": "system", "content": system_content},
            {"role": "user", "content": query}
        ]
        
        response = self.client.chat(
            model=self.llm_model,
            messages=messages,
            options={
                "num_gpu": 0,           # Guaranteed CPU stability on Windows
                "temperature": temperature,
                "num_predict": 400
            }
        )
        
        return response.get("message", {}).get("content", "").strip()

    def answer_query(
        self,
        query: str,
        current_device: Optional[str] = None,
        top_k: int = 4
    ) -> Dict[str, Any]:
        """
        Main query entry point for user interaction.
        
        Workflow:
        1. Resolve device:
           - Use current_device if already known in conversation.
           - Else detect device from the query text.
           - If still unknown -> return clarification prompt (DO NOT answer generically).
        2. Retrieve metadata-filtered chunks (model == device OR model == 'all').
        3. Generate grounded answer citing retrieved sources.
        """
        # Step 1: Device Resolution
        active_device = current_device
        if not active_device:
            active_device = detect_device(query, use_llm_fallback=True)
            
        if not active_device:
            return {
                "status": "needs_device",
                "device": None,
                "response": get_device_clarification_prompt(),
                "sources": [],
                "context": ""
            }
            
        # Step 2: Retrieval with device metadata filter
        retrieved_chunks = self.retriever.retrieve(
            query=query,
            model_name=active_device,
            top_k=top_k
        )
        
        # Step 3: Grounded LLM Generation
        answer = self.generate_grounded_answer(
            query=query,
            device=active_device,
            context_chunks=retrieved_chunks
        )
        
        # Format sources summary for caller / UI
        sources_summary = [
            {
                "title": chunk["title"],
                "source": chunk["source"],
                "model": chunk["model"],
                "similarity": chunk["similarity"]
            }
            for chunk in retrieved_chunks
        ]
        
        return {
            "status": "answered",
            "device": active_device,
            "response": answer,
            "sources": sources_summary,
            "context": format_context_for_prompt(retrieved_chunks)
        }
