"""
Retrieval Module for PavanTech Knowledge Base.

Embeds user queries and performs semantic search against ChromaDB
with metadata filtering (model == target_model OR model == 'all').
"""

import os
# Ensure offline mode so it uses local cached model immediately without network latency
os.environ.setdefault("HF_HUB_OFFLINE", "1")

from typing import List, Dict, Any, Optional
import chromadb
from sentence_transformers import SentenceTransformer
from src.ingestion import (
    CHROMA_PERSIST_DIR,
    COLLECTION_NAME,
    EMBEDDING_MODEL_NAME
)

# Canonical list of supported devices for validation/normalization
SUPPORTED_MODELS = [
    "Pavan Lite",
    "Pavan X1",
    "Pavan X2",
    "Pavan X2 Pro"
]


class PavanRetriever:
    """
    Handles query embedding and metadata-filtered retrieval from ChromaDB.
    """
    def __init__(
        self,
        db_path: str = CHROMA_PERSIST_DIR,
        collection_name: str = COLLECTION_NAME,
        model_name: str = EMBEDDING_MODEL_NAME
    ):
        self.db_path = db_path
        self.collection_name = collection_name
        self.embedder = SentenceTransformer(model_name)
        self.client = chromadb.PersistentClient(path=db_path)
        self.collection = self.client.get_collection(name=collection_name)

    def normalize_model_name(self, model_name: Optional[str]) -> Optional[str]:
        """
        Normalizes variations like 'x1', 'pavan x1', 'lite' to canonical model names.
        """
        if not model_name:
            return None
        name_clean = model_name.strip().lower()
        if name_clean in ["all", "general", "any"]:
            return "all"
        for canonical in SUPPORTED_MODELS:
            if name_clean == canonical.lower():
                return canonical
            if name_clean in canonical.lower() or canonical.lower() in name_clean:
                if "pro" in name_clean:
                    return "Pavan X2 Pro"
                return canonical
        return model_name

    def retrieve(
        self,
        query: str,
        model_name: Optional[str] = None,
        top_k: int = 4
    ) -> List[Dict[str, Any]]:
        """
        Performs semantic search with optional metadata filtering.
        
        Filter logic:
        - If model_name is specified (e.g. 'Pavan X1'):
          Chroma filter: (model == 'Pavan X1' OR model == 'all')
          This ensures results contain ONLY documents for this phone model
          plus company-wide docs (warranty, repairs, FAQs).
        - If model_name is 'all' or None:
          No model-specific filter is applied.
        """
        # 1. Normalize model name if provided
        canonical_model = self.normalize_model_name(model_name)
        
        # 2. Embed user query
        query_embedding = self.embedder.encode(
            query,
            normalize_embeddings=True
        ).tolist()
        
        # 3. Construct ChromaDB metadata filter
        where_filter = None
        if canonical_model and canonical_model != "all":
            where_filter = {
                "$or": [
                    {"model": canonical_model},
                    {"model": "all"}
                ]
            }
        
        # 4. Query ChromaDB
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            where=where_filter,
            include=["documents", "metadatas", "distances"]
        )
        
        # 5. Format results cleanly
        retrieved_items = []
        if results and results.get("ids") and results["ids"][0]:
            ids = results["ids"][0]
            docs = results["documents"][0]
            metas = results["metadatas"][0]
            distances = results["distances"][0]
            
            for chunk_id, text, meta, dist in zip(ids, docs, metas, distances):
                similarity = max(0.0, 1.0 - dist)
                retrieved_items.append({
                    "id": chunk_id,
                    "text": text,
                    "similarity": round(similarity, 4),
                    "model": meta.get("model"),
                    "brand": meta.get("brand"),
                    "doc_type": meta.get("doc_type"),
                    "title": meta.get("title"),
                    "source": meta.get("source"),
                    "metadata": meta
                })
                
        return retrieved_items


def format_context_for_prompt(retrieved_items: List[Dict[str, Any]]) -> str:
    """
    Helper function to concatenate retrieved chunks into a prompt-ready context string
    with clear citations.
    """
    if not retrieved_items:
        return "No relevant documentation found."
        
    formatted_chunks = []
    for i, item in enumerate(retrieved_items, start=1):
        citation = f"[Source {i}: {item['title']} ({item['source']}) | Model: {item['model']}]"
        formatted_chunks.append(f"{citation}\n{item['text']}")
        
    return "\n\n---\n\n".join(formatted_chunks)
