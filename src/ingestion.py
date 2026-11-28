"""
Ingestion Pipeline for PavanTech Knowledge Base.

Loads .txt documents, parses YAML metadata headers, chunks text
with controlled overlap, generates embeddings via sentence-transformers,
and stores vectors + metadata into persistent ChromaDB.
"""

import os
import re
import glob
from typing import List, Dict, Any
import chromadb
from sentence_transformers import SentenceTransformer

# ----------------- CONFIGURATION & CONSTANTS -----------------
# Embedding model: all-MiniLM-L6-v2 produces 384-dimensional vectors.
# Max sequence length is 256 wordpiece tokens (~800-1000 characters).
# Chunk size choice: ~500 characters (~80-100 words).
# Overlap: ~100 characters (~15-20 words).
# Reason: Keeps each technical step self-contained while preventing boundary
# cuts and staying well within the embedding model's optimal 256-token window.
DEFAULT_CHUNK_SIZE = 500
DEFAULT_CHUNK_OVERLAP = 100
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"
CHROMA_PERSIST_DIR = "chroma_db"
COLLECTION_NAME = "pavantech_docs"


def parse_frontmatter(file_path: str):
    """
    Extracts YAML-style frontmatter and body from a .txt document.
    """
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", content, re.DOTALL)
    if not match:
        return {}, content
    
    fm_text, body = match.groups()
    metadata = {}
    for line in fm_text.strip().split("\n"):
        if ":" in line:
            key, val = line.split(":", 1)
            metadata[key.strip()] = val.strip()
    return metadata, body.strip()


def chunk_text(
    text: str,
    chunk_size: int = DEFAULT_CHUNK_SIZE,
    chunk_overlap: int = DEFAULT_CHUNK_OVERLAP
) -> List[str]:
    """
    Chunks text with overlap while preserving paragraph and sentence boundaries.
    """
    # Split primarily on double newlines (paragraphs)
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    
    chunks = []
    current_chunk = ""
    
    for para in paragraphs:
        if not current_chunk:
            current_chunk = para
        elif len(current_chunk) + len(para) + 2 <= chunk_size:
            current_chunk += "\n\n" + para
        else:
            chunks.append(current_chunk)
            # Create overlap from end of previous chunk
            if chunk_overlap > 0 and len(current_chunk) > chunk_overlap:
                overlap_text = current_chunk[-chunk_overlap:]
                # Try to start cleanly after a space or newline if possible
                first_space = overlap_text.find(" ")
                if first_space != -1 and first_space < len(overlap_text) - 1:
                    overlap_text = overlap_text[first_space + 1:]
                current_chunk = overlap_text + "\n\n" + para
            else:
                current_chunk = para

    if current_chunk:
        chunks.append(current_chunk)
        
    return chunks


def load_and_process_documents(data_dir: str = "data") -> List[Dict[str, Any]]:
    """
    Discovers all .txt files under data/devices and data/company,
    extracts metadata, and splits into chunk records.
    """
    search_pattern = os.path.join(data_dir, "**", "*.txt")
    file_paths = glob.glob(search_pattern, recursive=True)
    
    if not file_paths:
        raise FileNotFoundError(f"No .txt documents found in {data_dir}/")
        
    all_chunks = []
    
    for file_path in sorted(file_paths):
        rel_path = os.path.relpath(file_path, ".").replace("\\", "/")
        metadata, body = parse_frontmatter(file_path)
        
        brand = metadata.get("brand", "PavanTech")
        model = metadata.get("model", "all")
        doc_type = metadata.get("doc_type", "general")
        title = metadata.get("title", os.path.basename(file_path))
        
        chunks = chunk_text(body)
        base_name = os.path.splitext(os.path.basename(file_path))[0]
        
        for idx, chunk_content in enumerate(chunks):
            # Prepend contextual header to reinforce device specificity during embedding
            contextual_text = f"[{brand} | Model: {model} | Doc: {title}]\n{chunk_content}"
            
            chunk_record = {
                "id": f"{base_name}_chunk_{idx}",
                "text": contextual_text,
                "raw_content": chunk_content,
                "metadata": {
                    "brand": brand,
                    "model": model,
                    "doc_type": doc_type,
                    "title": title,
                    "source": rel_path,
                    "chunk_index": idx
                }
            }
            all_chunks.append(chunk_record)
            
    return all_chunks


def ingest(
    data_dir: str = "data",
    db_path: str = CHROMA_PERSIST_DIR,
    collection_name: str = COLLECTION_NAME
):
    """
    Main ingestion execution:
    1. Loads and chunks documents.
    2. Computes embeddings using SentenceTransformer.
    3. Re-creates ChromaDB collection for clean re-runnability.
    4. Inserts chunk vectors and metadata.
    """
    print("=" * 60)
    print("PavanTech Support RAG - Knowledge Base Ingestion")
    print("=" * 60)
    
    # 1. Process files
    print(f"[1/4] Scanning '{data_dir}/' and creating chunks...")
    chunks = load_and_process_documents(data_dir)
    print(f"      Total Chunks Created: {len(chunks)}")
    
    # 2. Load Embedding Model
    print(f"[2/4] Loading embedding model '{EMBEDDING_MODEL_NAME}'...")
    embedder = SentenceTransformer(EMBEDDING_MODEL_NAME)
    
    # 3. Compute Embeddings
    print(f"[3/4] Generating embeddings for {len(chunks)} chunks...")
    texts_to_embed = [c["text"] for c in chunks]
    embeddings = embedder.encode(texts_to_embed, show_progress_bar=True, normalize_embeddings=True)
    
    # 4. Store in ChromaDB
    print(f"[4/4] Storing in ChromaDB at '{db_path}'...")
    client = chromadb.PersistentClient(path=db_path)
    
    # Ensure re-runnability: delete collection if already exists
    existing_collections = [col.name for col in client.list_collections()]
    if collection_name in existing_collections:
        print(f"      Found existing collection '{collection_name}'. Resetting for clean index...")
        client.delete_collection(name=collection_name)
        
    collection = client.create_collection(
        name=collection_name,
        metadata={"hnsw:space": "cosine"}
    )
    
    # Insert in batches
    batch_size = 100
    for i in range(0, len(chunks), batch_size):
        batch = chunks[i : i + batch_size]
        collection.add(
            ids=[item["id"] for item in batch],
            embeddings=embeddings[i : i + batch_size].tolist(),
            documents=[item["raw_content"] for item in batch],
            metadatas=[item["metadata"] for item in batch]
        )
        
    print("=" * 60)
    print(f"INGESTION COMPLETE! Indexed {collection.count()} chunks into collection '{collection_name}'.")
    print("=" * 60)
    return collection.count()


if __name__ == "__main__":
    ingest()
