"""
Step 3 Verification: Ingestion & ChromaDB Index Test.
Tests document parsing, chunk counts, metadata integrity, and re-runnability.
"""

import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import chromadb  # noqa: E402

from src.ingestion import (  # noqa: E402
    CHROMA_PERSIST_DIR,
    COLLECTION_NAME,
    ingest,
)


def run_ingestion_tests():
    print("=" * 60)
    print("Testing Step 3: Ingestion Pipeline & ChromaDB Index")
    print("=" * 60)

    # 1. Run ingestion
    first_count = ingest()
    assert first_count > 0, "No chunks were indexed!"
    print(f"[TEST 1/4] First ingestion run indexed {first_count} chunks: PASSED")

    # 2. Inspect collection in ChromaDB
    client = chromadb.PersistentClient(path=CHROMA_PERSIST_DIR)
    collection = client.get_collection(COLLECTION_NAME)
    assert collection.count() == first_count, "Collection count mismatch!"
    print("[TEST 2/4] ChromaDB persistent storage verified: PASSED")

    # 3. Verify metadata breakdown
    results = collection.get(include=["metadatas"])
    metadatas = results["metadatas"]

    model_counts = {}
    for meta in metadatas:
        model = meta.get("model", "unknown")
        model_counts[model] = model_counts.get(model, 0) + 1
        # Check required fields
        for field in ["brand", "model", "doc_type", "title", "source", "chunk_index"]:
            assert field in meta, f"Missing metadata field '{field}' in chunk!"

    print("[TEST 3/4] Metadata verification by model:")
    for model, count in sorted(model_counts.items()):
        print(f"           - {model:<15}: {count} chunks")

    expected_models = {"Pavan Lite", "Pavan X1", "Pavan X2", "Pavan X2 Pro", "all"}
    assert (
        set(model_counts.keys()) == expected_models
    ), f"Missing models in index: {expected_models - set(model_counts.keys())}"
    print("           Metadata integrity test: PASSED")

    # 4. Test re-runnability (idempotence)
    print("[TEST 4/4] Testing re-runnability (idempotence)...")
    second_count = ingest()
    assert (
        second_count == first_count
    ), f"Re-run count ({second_count}) != original count ({first_count})!"
    final_count = client.get_collection(COLLECTION_NAME).count()
    assert (
        final_count == first_count
    ), f"Duplicate chunks detected! Expected {first_count}, got {final_count}"
    print(f"           Re-runnability test: PASSED (count remains {final_count})")

    print("=" * 60)
    print("ALL INGESTION TESTS PASSED! Ready for Step 4.")
    print("=" * 60)


if __name__ == "__main__":
    run_ingestion_tests()
