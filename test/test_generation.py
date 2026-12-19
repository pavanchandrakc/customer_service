"""
Step 6 Test Script: Grounded Generation & Citation Verification.

Tests end-to-end RAG workflow:
1. Clarification prompt when device is missing
2. Device-specific grounded generation with citations
3. Hallucination guardrail for queries not in documentation
4. Multi-turn device memory persistence
"""

import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.generation import PavanSupportEngine  # noqa: E402


def run_generation_tests():
    print("=" * 70, flush=True)
    print("Testing Step 6: Grounded Generation Pipeline & Citations", flush=True)
    print("=" * 70, flush=True)

    engine = PavanSupportEngine()

    # ------------------ TEST 1: Missing Device Handling ------------------
    print("\n[TEST 1/4] Query with no device specified...", flush=True)
    q1 = "My phone's battery is draining very fast, what can I do?"
    res1 = engine.answer_query(q1, current_device=None)

    print(f"      Query:  '{q1}'", flush=True)
    print(f"      Status: {res1['status']}", flush=True)
    assert (
        res1["status"] == "needs_device"
    ), "Expected status 'needs_device' when model is missing!"
    assert (
        "Pavan Lite" in res1["response"] and "Pavan X2 Pro" in res1["response"]
    ), "Missing clarification options!"
    print(
        "      [PASS] Bot correctly refused to answer generically "
        "and asked for device model.\n",
        flush=True,
    )

    # ------------------ TEST 2: Device-Specific Grounded Generation ------------------
    print("[TEST 2/4] Device-specific troubleshooting with citations...", flush=True)
    q2 = "How do I perform a hard reset on my Pavan Lite when it freezes?"
    res2 = engine.answer_query(q2, current_device=None)

    print(f"      Query:           '{q2}'", flush=True)
    print(f"      Detected Device: {res2['device']}", flush=True)
    print(f"      Status:          {res2['status']}", flush=True)
    print(
        f"      Retrieved Sources: {[s['title'] for s in res2['sources']]}", flush=True
    )
    print("\n--- LLM Response ---")
    print(res2["response"])
    print("--------------------")

    assert res2["status"] == "answered", "Expected status 'answered'"
    assert (
        res2["device"] == "Pavan Lite"
    ), f"Expected 'Pavan Lite', got '{res2['device']}'"
    assert (
        "7 seconds" in res2["response"] or "7 second" in res2["response"]
    ), "Missing '7 seconds' reset step!"
    assert (
        "pavan lite" in res2["response"].lower()
    ), "Response should refer to Pavan Lite!"
    assert (
        "sources" in res2["response"].lower() or len(res2["sources"]) > 0
    ), "Missing citations!"
    print(
        "      [PASS] Pavan Lite grounded answer verified "
        "with accurate steps and citations.\n",
        flush=True,
    )

    # ------------------ TEST 3: Out-of-Bounds Hallucination Guardrail ----------
    print("[TEST 3/4] Out-of-bounds query not present in documentation...", flush=True)
    q3 = (
        "Does the Pavan X1 have satellite phone calling capability "
        "for deep space communication?"
    )
    res3 = engine.answer_query(q3, current_device="Pavan X1")

    print(f"      Query:  '{q3}'", flush=True)
    print("\n--- LLM Response ---")
    print(res3["response"])
    print("--------------------")

    answer_lower = res3["response"].lower()
    guardrail_triggered = any(
        phrase in answer_lower
        for phrase in [
            "not covered",
            "not available",
            "not mentioned",
            "not found",
            "documentation",
            "contact pavantech",
            "support@pavantech.com",
        ]
    )
    assert guardrail_triggered, "LLM failed to trigger hallucination guardrail!"
    print(
        "      [PASS] Hallucination guardrail triggered; "
        "bot refused to invent unverified specs.\n",
        flush=True,
    )

    # ------------------ TEST 4: Session Memory (Follow-up Query) -------------
    print("[TEST 4/4] Follow-up query using stored session device...", flush=True)
    # User's active device is remembered as Pavan X2;
    # user does NOT mention the device in the message
    q4 = "How much will it cost me to replace a cracked front screen?"
    res4 = engine.answer_query(q4, current_device="Pavan X2")

    print(f"      Query:          '{q4}'", flush=True)
    print(f"      Session Device: {res4['device']}", flush=True)
    print("\n--- LLM Response ---")
    print(res4["response"])
    print("--------------------")

    assert "$145" in res4["response"], "Expected $145 screen repair price for Pavan X2!"
    print(
        "      [PASS] Session device remembered; "
        "retrieved accurate $145 Pavan X2 screen replacement.\n",
        flush=True,
    )

    print("=" * 70, flush=True)
    print("ALL GENERATION TESTS PASSED! Ready for Step 7 (Streamlit App).", flush=True)
    print("=" * 70, flush=True)


if __name__ == "__main__":
    run_generation_tests()
