"""
Step 4 Test Script: Retrieval Quality & Metadata Filter Verification.

Runs sample customer queries with device filters, prints the retrieved chunks
with similarity scores, and asserts that no cross-device contamination occurs.
"""

import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.retrieval import PavanRetriever, format_context_for_prompt  # noqa: E402


def run_retrieval_tests():
    print("=" * 70)
    print("Testing Step 4: Retrieval Function with Metadata Filtering")
    print("=" * 70)

    retriever = PavanRetriever()

    test_cases = [
        {
            "description": "Case 1: Hard reset instructions for Pavan Lite",
            "query": "How do I hard reset my phone when the screen freezes?",
            "device": "Pavan Lite",
            "expected_keyword": "7 seconds",
            "forbidden_device": "Pavan X2 Pro",
        },
        {
            "description": "Case 2: Hard reset instructions for Pavan X2 Pro",
            "query": "How do I perform a hardware reset when completely frozen?",
            "device": "Pavan X2 Pro",
            "expected_keyword": "Triple-press",
            "forbidden_device": "Pavan Lite",
        },
        {
            "description": "Case 3: Charging speed issues for Pavan X1",
            "query": "Why is my 33W fast charge not activating?",
            "device": "Pavan X1",
            "expected_keyword": "33W FastCharge",
            "forbidden_device": "Pavan Lite",
        },
        {
            "description": "Case 4: Repair cost query for Pavan X2",
            "query": "How much does it cost to replace a cracked front screen?",
            "device": "Pavan X2",
            "expected_keyword": "$145",
            "forbidden_device": None,
        },
        {
            "description": "Case 5: Company-wide policy retrieval for Pavan Lite",
            "query": "Is liquid damage covered under the standard warranty?",
            "device": "Pavan Lite",
            "expected_keyword": "warranty",
            "forbidden_device": "Pavan X2",
        },
    ]

    all_passed = True

    for idx, tc in enumerate(test_cases, start=1):
        print(f"\n[{idx}/5] {tc['description']}")
        print(f"      Query:  '{tc['query']}'")
        print(f"      Filter: model == '{tc['device']}' OR model == 'all'")

        results = retriever.retrieve(
            query=tc["query"], model_name=tc["device"], top_k=3
        )
        assert len(results) > 0, f"No chunks returned for {tc['device']}"

        print("      Retrieved Chunks:")
        for r in results:
            print(
                f"        -> [Similarity: {r['similarity']:.4f}] "
                f"[{r['model']}] {r['title']}"
            )
            print(f"           Source: {r['source']}")
            preview = r["text"].replace("\n", " ")[:110]
            print(f"           Excerpt: {preview}...")

            # Metadata filter validation:
            # Every retrieved chunk MUST be either the target device OR 'all'
            if r["model"] not in [tc["device"], "all"]:
                print(
                    f"      [FAIL] CROSS-CONTAMINATION: Retrieved '{r['model']}' "
                    f"chunk while filtering for '{tc['device']}'!"
                )
                all_passed = False

        # Content verification
        combined_text = " ".join([r["text"] for r in results])
        if tc["expected_keyword"].lower() not in combined_text.lower():
            print(f"      [FAIL] Missing expected keyword: '{tc['expected_keyword']}'")
            all_passed = False
        else:
            print(f"      [PASS] Found expected keyword: '{tc['expected_keyword']}'")

    print("\n" + "=" * 70)
    print("Testing Prompt-Formatted Context Output:")
    print("=" * 70)
    sample_context = format_context_for_prompt(
        retriever.retrieve("Screen replacement price", model_name="Pavan X2", top_k=2)
    )
    print(sample_context[:400] + "\n...")

    print("=" * 70)
    if all_passed:
        print("ALL RETRIEVAL TESTS PASSED! Strict metadata isolation verified.")
        print("Ready for Step 5.")
    else:
        print("Retrieval test failures detected.")
    print("=" * 70)
    return all_passed


if __name__ == "__main__":
    run_retrieval_tests()
