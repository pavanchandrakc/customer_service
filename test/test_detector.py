"""
Step 5 Test Script: Device Detection Verification.

Tests Tier 1 keyword matching, Tier 2 LLM fallback (Ollama),
and verifies that generic/device-missing queries return None so the bot asks the user.
"""

import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.detector import (  # noqa: E402
    detect_device,
    detect_device_keyword,
    get_device_clarification_prompt,
)


def run_detector_tests():
    print("=" * 65, flush=True)
    print("Testing Step 5: Device Detection Pipeline", flush=True)
    print("=" * 65, flush=True)

    # --- TEST SUITE 1: Fast Regex / Keyword Matching ---
    print("\n[1/3] Testing Tier 1: Regex & Keyword Matching...", flush=True)
    keyword_cases = [
        ("My Pavan X1 screen is flickering", "Pavan X1"),
        ("Phone dropped in water, it is an x2 pro", "Pavan X2 Pro"),
        ("How fast does my x2 charge?", "Pavan X2"),  # Must NOT match X2 Pro
        ("I have a pavan lite with battery drain", "Pavan Lite"),
        ("My X2Pro won't boot", "Pavan X2 Pro"),
    ]

    for text, expected in keyword_cases:
        detected = detect_device_keyword(text)
        print(f"      Input:    '{text}'", flush=True)
        print(f"      Detected: '{detected}' | Expected: '{expected}'", flush=True)
        assert detected == expected, f"Failed keyword detection for '{text}'"
    print("      Tier 1 Keyword Detection: ALL PASSED", flush=True)

    # --- TEST SUITE 2: Generic Queries (Must return None to prompt user) ---
    print("\n[2/3] Testing Missing Device Queries (Must return None)...", flush=True)
    generic_cases = [
        "My phone won't charge",
        "How much does a screen replacement cost?",
    ]

    for text in generic_cases:
        print(f"      Testing generic: '{text}'...", flush=True)
        detected = detect_device(text, use_llm_fallback=True)
        print(f"      -> Detected: {detected} (Expected: None)", flush=True)
        assert detected is None, f"Expected None for generic query, got '{detected}'"
    print("      Missing Device Detection: ALL PASSED", flush=True)

    # --- TEST SUITE 3: Tier 2 LLM Fallback (Ollama) ---
    print("\n[3/3] Testing Tier 2: LLM Fallback (Ollama llama3.1:8b)...", flush=True)
    conversational_cases = [
        (
            "I have the flagship with 120W HyperCharge and wireless power",
            "Pavan X2 Pro",
        ),
        ("I bought the budget phone with 18W charging and 60Hz screen", "Pavan Lite"),
    ]

    for text, expected in conversational_cases:
        print(f"      Testing conversational: '{text}'...", flush=True)
        detected = detect_device(text, use_llm_fallback=True)
        print(f"      -> Detected: '{detected}' | Expected: '{expected}'", flush=True)
        assert detected == expected, f"Failed LLM fallback for '{text}'"
    print("      Tier 2 LLM Fallback Detection: ALL PASSED", flush=True)

    # --- TEST CLARIFICATION PROMPT ---
    prompt = get_device_clarification_prompt()
    assert (
        "Pavan Lite" in prompt
        and "Pavan X1" in prompt
        and "Pavan X2" in prompt
        and "Pavan X2 Pro" in prompt
    )
    print("\nDevice Clarification Prompt Sample:", flush=True)
    print("-" * 50, flush=True)
    print(prompt, flush=True)
    print("-" * 50, flush=True)

    print("=" * 65, flush=True)
    print("ALL DEVICE DETECTION TESTS PASSED! Ready for Step 6.", flush=True)
    print("=" * 65, flush=True)


if __name__ == "__main__":
    run_detector_tests()
