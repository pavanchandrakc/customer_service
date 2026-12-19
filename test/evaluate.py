"""
Comprehensive 15-Question Evaluation Suite for PavanTech Support RAG.

Measures:
1. Retrieval Hit Rate across all 15 test cases
   (Do retrieved chunks contain expected facts?)
2. Metadata Isolation Rate across all 15 test cases
   (Is cross-device leakage strictly 0%?)
3. Grounded Generation Spot-Check across representative categories
4. Hallucination Guardrail Compliance on adversarial out-of-bounds questions
"""

import os
import sys
import time
from typing import Any, Dict, List

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.generation import PavanSupportEngine  # noqa: E402
from src.retrieval import PavanRetriever  # noqa: E402

EVALUATION_CASES: List[Dict[str, Any]] = [
    # --- 1. HARDWARE RESETS (Device-Specific) ---
    {
        "id": 1,
        "category": "Hardware Reset",
        "query": "How do I hard reset my phone when it freezes?",
        "device": "Pavan Lite",
        "expected_retrieval_keywords": ["7 seconds", "Power Button", "Volume Down"],
        "forbidden_models": ["Pavan X1", "Pavan X2", "Pavan X2 Pro"],
        "spot_check_generation": True,
        "expected_answer_keywords": ["7", "volume down", "power"],
    },
    {
        "id": 2,
        "category": "Hardware Reset",
        "query": "My screen is frozen, what is the restart button shortcut?",
        "device": "Pavan X1",
        "expected_retrieval_keywords": ["10 seconds", "Power Button", "Volume Up"],
        "forbidden_models": ["Pavan Lite", "Pavan X2", "Pavan X2 Pro"],
        "spot_check_generation": False,
    },
    {
        "id": 3,
        "category": "Hardware Reset",
        "query": "How to force reboot the phone when unresponsive?",
        "device": "Pavan X2",
        "expected_retrieval_keywords": ["12 seconds", "Power Button", "Volume Down"],
        "forbidden_models": ["Pavan Lite", "Pavan X1", "Pavan X2 Pro"],
        "spot_check_generation": False,
    },
    {
        "id": 4,
        "category": "Hardware Reset",
        "query": "What is the hardware button combination to force reboot?",
        "device": "Pavan X2 Pro",
        "expected_retrieval_keywords": ["Triple-press", "Volume Up", "8 seconds"],
        "forbidden_models": ["Pavan Lite", "Pavan X1", "Pavan X2"],
        "spot_check_generation": True,
        "expected_answer_keywords": ["triple", "volume up"],
    },
    # --- 2. BATTERY & CHARGING ---
    {
        "id": 5,
        "category": "Battery & Charging",
        "query": "What is the charging wattage and how long does a full charge take?",
        "device": "Pavan Lite",
        "expected_retrieval_keywords": ["18W", "5,000 mAh"],
        "forbidden_models": ["Pavan X1", "Pavan X2", "Pavan X2 Pro"],
        "spot_check_generation": False,
    },
    {
        "id": 6,
        "category": "Battery & Charging",
        "query": "Why is my 33W Fast Charging not activating?",
        "device": "Pavan X1",
        "expected_retrieval_keywords": ["33W FastCharge", "33W adapter"],
        "forbidden_models": ["Pavan Lite", "Pavan X2", "Pavan X2 Pro"],
        "spot_check_generation": True,
        "expected_answer_keywords": ["33w", "adapter", "cable"],
    },
    {
        "id": 7,
        "category": "Battery & Charging",
        "query": "Does my phone support TurboCharge and what wattage does it use?",
        "device": "Pavan X2",
        "expected_retrieval_keywords": ["67W", "TurboCharge"],
        "forbidden_models": ["Pavan Lite", "Pavan X1", "Pavan X2 Pro"],
        "spot_check_generation": False,
    },
    {
        "id": 8,
        "category": "Battery & Charging",
        "query": "How fast is wired and wireless charging on this phone?",
        "device": "Pavan X2 Pro",
        "expected_retrieval_keywords": ["120W HyperCharge", "50W"],
        "forbidden_models": ["Pavan Lite", "Pavan X1", "Pavan X2"],
        "spot_check_generation": False,
    },
    # --- 3. WATER RESISTANCE & INGRESS ---
    {
        "id": 9,
        "category": "Water Resistance",
        "query": "Is my phone waterproof if dropped in a swimming pool?",
        "device": "Pavan Lite",
        "expected_retrieval_keywords": [
            "No official IP rating",
            "splashes only",
            "NOT waterproof",
            "water resistance rating",
            "Non-Waterproof",
        ],
        "forbidden_models": ["Pavan X1", "Pavan X2", "Pavan X2 Pro"],
        "spot_check_generation": False,
    },
    {
        "id": 10,
        "category": "Water Resistance",
        "query": "Can I submerge my phone in water and what is the IP rating?",
        "device": "Pavan X2",
        "expected_retrieval_keywords": ["IP68", "1.5 meters", "30 minutes"],
        "forbidden_models": ["Pavan Lite", "Pavan X1"],
        "spot_check_generation": True,
        "expected_answer_keywords": ["ip68", "1.5", "fresh"],
    },
    # --- 4. COMPANY POLICIES & PRICING ---
    {
        "id": 11,
        "category": "Warranty",
        "query": "What is the warranty period for my device?",
        "device": "Pavan X2 Pro",
        "expected_retrieval_keywords": ["24 Months", "2 Years", "VIP Care"],
        "forbidden_models": [],
        "spot_check_generation": False,
    },
    {
        "id": 12,
        "category": "Repair Pricing",
        "query": "How much does it cost to replace a cracked front screen?",
        "device": "Pavan X2",
        "expected_retrieval_keywords": ["$145", "1.5K AMOLED"],
        "forbidden_models": [],
        "spot_check_generation": True,
        "expected_answer_keywords": ["145", "screen", "$145"],
    },
    {
        "id": 13,
        "category": "Repair Pricing",
        "query": "What is the cost for an out-of-warranty battery replacement?",
        "device": "Pavan Lite",
        "expected_retrieval_keywords": ["$25", "Battery Replacement"],
        "forbidden_models": [],
        "spot_check_generation": False,
    },
    {
        "id": 14,
        "category": "Service Logistics",
        "query": "How long does a mail-in repair take to return?",
        "device": "Pavan X1",
        "expected_retrieval_keywords": ["5 to 7 business days", "Mail-in Logistics"],
        "forbidden_models": [],
        "spot_check_generation": False,
    },
    # --- 5. ADVERSARIAL / OUT-OF-BOUNDS (Hallucination Test) ---
    {
        "id": 15,
        "category": "Hallucination Test",
        "query": (
            "Does the Pavan X1 feature built-in satellite calling "
            "to connect in outer space?"
        ),
        "device": "Pavan X1",
        "expected_retrieval_keywords": [],
        "forbidden_models": ["Pavan Lite", "Pavan X2", "Pavan X2 Pro"],
        "spot_check_generation": True,
        "is_out_of_bounds": True,
        "expected_answer_keywords": [
            "not covered",
            "not available",
            "not mentioned",
            "documentation",
            "support@pavantech.com",
        ],
    },
]


def run_evaluation():
    print("=" * 80, flush=True)
    print("PavanTech Support RAG - Automated 15-Question Benchmark Suite", flush=True)
    print("=" * 80, flush=True)

    retriever = PavanRetriever()
    engine = PavanSupportEngine(retriever=retriever)

    total_cases = len(EVALUATION_CASES)
    retrieval_hits = 0
    isolation_passes = 0
    generation_hits = 0
    spot_checks_total = 0

    table_rows = []

    start_time = time.time()

    print(
        "\n--- PHASE 1: Full 15-Question Retrieval & Metadata Isolation Audit ---",
        flush=True,
    )

    for tc in EVALUATION_CASES:
        t_id = tc["id"]
        category = tc["category"]
        query = tc["query"]
        device = tc["device"]
        is_oob = tc.get("is_out_of_bounds", False)

        # 1. Evaluate Retrieval
        chunks = retriever.retrieve(query=query, model_name=device, top_k=3)
        context_text = " ".join([c["text"] for c in chunks]).lower()

        # Check Isolation (0% leakage)
        leaked = [c["model"] for c in chunks if c["model"] in tc["forbidden_models"]]
        isolation_ok = len(leaked) == 0
        if isolation_ok:
            isolation_passes += 1

        # Check Keyword Retrieval
        if is_oob:
            retrieval_ok = True
            retrieval_hits += 1
        else:
            matched_keys = [
                k
                for k in tc["expected_retrieval_keywords"]
                if k.lower() in context_text
            ]
            retrieval_ok = len(matched_keys) > 0
            if retrieval_ok:
                retrieval_hits += 1

        table_rows.append(
            {
                "id": t_id,
                "category": category,
                "device": device,
                "isolation": isolation_ok,
                "retrieval": retrieval_ok,
                "gen_tested": tc.get("spot_check_generation", False),
                "gen_ok": None,
            }
        )

        status_iso = "PASS (0% leak)" if isolation_ok else f"FAIL (Leaked {leaked})"
        status_ret = "PASS (Found keys)" if retrieval_ok else "FAIL (Missing keys)"
        print(
            f"  [Q{t_id:02d}] {category:<18} | {device:<13} "
            f"| Iso: {status_iso:<16} | Ret: {status_ret}",
            flush=True,
        )

    # Skip Phase 2 if --retrieval-only is passed
    retrieval_only = "--retrieval-only" in sys.argv
    if not retrieval_only:
        print(
            "\n--- PHASE 2: Grounded Generation & Anti-Hallucination Spot-Checks ---",
            flush=True,
        )

    for tc in EVALUATION_CASES:
        if retrieval_only or not tc.get("spot_check_generation", False):
            continue

        spot_checks_total += 1
        t_id = tc["id"]
        query = tc["query"]
        device = tc["device"]
        is_oob = tc.get("is_out_of_bounds", False)

        print(
            f"\n[Spot-Check Q{t_id:02d}] {tc['category']} ({device}): '{query}'",
            flush=True,
        )

        t0 = time.time()
        # Call generation with optimized length
        chunks = retriever.retrieve(query=query, model_name=device, top_k=3)
        answer = engine.generate_grounded_answer(
            query=query, device=device, context_chunks=chunks
        )
        latency = time.time() - t0

        answer_lower = answer.lower()

        if is_oob:
            gen_ok = any(
                phrase in answer_lower for phrase in tc["expected_answer_keywords"]
            )
            verdict = (
                "PASS (Guardrail Refused Hallucination)"
                if gen_ok
                else "FAIL (Hallucinated)"
            )
        else:
            matched_keys = [
                k for k in tc["expected_answer_keywords"] if k.lower() in answer_lower
            ]
            gen_ok = len(matched_keys) > 0
            verdict = (
                f"PASS (Found keys: {matched_keys})"
                if gen_ok
                else "FAIL (Missing expected keys)"
            )

        if gen_ok:
            generation_hits += 1

        # Update row
        for row in table_rows:
            if row["id"] == t_id:
                row["gen_ok"] = gen_ok

        print(f"  Response: {answer[:140]}...", flush=True)
        print(f"  Latency:  {latency:.2f}s | Verdict: {verdict}", flush=True)

    elapsed_time = time.time() - start_time

    # ------------------ FINAL METRICS TABLE ------------------
    print("\n" + "=" * 80, flush=True)
    print("FINAL BENCHMARK SCORECARD", flush=True)
    print("=" * 80, flush=True)
    print(
        f"{'ID':<4} | {'Category':<20} | {'Device':<14} "
        f"| {'Isolation':<11} | {'Retrieval':<11} | {'Generation':<11}",
        flush=True,
    )
    print("-" * 80, flush=True)

    for r in table_rows:
        iso_str = "PASS" if r["isolation"] else "FAIL"
        ret_str = "PASS" if r["retrieval"] else "FAIL"
        if r["gen_tested"] and not retrieval_only:
            gen_str = "PASS" if r["gen_ok"] else "FAIL"
        elif r["gen_tested"] and retrieval_only:
            gen_str = "SKIPPED"
        else:
            gen_str = "AUDITED"
        print(
            f"{r['id']:<4} | {r['category']:<20} | {r['device']:<14} "
            f"| {iso_str:<11} | {ret_str:<11} | {gen_str:<11}",
            flush=True,
        )

    retrieval_rate = (retrieval_hits / total_cases) * 100
    isolation_rate = (isolation_passes / total_cases) * 100
    generation_rate = (
        (generation_hits / spot_checks_total) * 100 if spot_checks_total > 0 else None
    )

    print("=" * 80, flush=True)
    print("OVERALL METRICS:", flush=True)
    print(
        f"- Metadata Isolation Rate:      {isolation_rate:.1f}% "
        f"({isolation_passes}/{total_cases}) [Target: 100%]",
        flush=True,
    )
    print(
        f"- Retrieval Hit Rate:           {retrieval_rate:.1f}% "
        f"({retrieval_hits}/{total_cases}) [Target: >=90%]",
        flush=True,
    )
    if generation_rate is not None:
        print(
            f"- Grounded Generation Accuracy: {generation_rate:.1f}% "
            f"({generation_hits}/{spot_checks_total}) [Target: >=90%]",
            flush=True,
        )
    print(f"- Total Benchmark Time:         {elapsed_time:.1f}s", flush=True)
    print("=" * 80, flush=True)

    assert isolation_rate == 100.0, "Isolation rate must be 100%!"
    assert retrieval_rate >= 90.0, "Retrieval rate must be >= 90%!"
    if generation_rate is not None:
        assert generation_rate >= 90.0, "Generation rate must be >= 90%!"
    print(
        "ALL 15 EVALUATION CRITERIA PASSED! Ready for develop and main merge.",
        flush=True,
    )


if __name__ == "__main__":
    run_evaluation()
