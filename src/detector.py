"""
Device Detection Module for PavanTech Support.

Implements a 2-tier detection pipeline:
1. Fast regex / keyword matcher (0ms, 0 tokens)
2. LLM fallback using Ollama (llama3.1:8b) for colloquial or indirect mentions
3. Standardized clarification message when the device is unknown
"""

import re
from typing import Optional
import ollama

# Canonical list of supported devices
SUPPORTED_MODELS = [
    "Pavan Lite",
    "Pavan X1",
    "Pavan X2",
    "Pavan X2 Pro"
]

# Ordered with X2 Pro checked before X2 to prevent partial matching
REGEX_PATTERNS = [
    (re.compile(r"\b(pavan\s+)?x2\s*pro\b", re.IGNORECASE), "Pavan X2 Pro"),
    (re.compile(r"\b(pavan\s+)?x2\b(?!\s*pro)", re.IGNORECASE), "Pavan X2"),
    (re.compile(r"\b(pavan\s+)?x1\b", re.IGNORECASE), "Pavan X1"),
    (re.compile(r"\b(pavan\s+)?lite\b", re.IGNORECASE), "Pavan Lite"),
]


def detect_device_keyword(text: str) -> Optional[str]:
    """
    Tier 1: Fast regex-based keyword detection.
    Returns canonical model name or None if not found.
    """
    if not text:
        return None
    for pattern, canonical_name in REGEX_PATTERNS:
        if pattern.search(text):
            return canonical_name
    return None


def detect_device_llm(
    text: str,
    model_name: str = "llama3.1:8b"
) -> Optional[str]:
    """
    Tier 2: LLM fallback for ambiguous or conversational mentions
    (e.g., 'the flagship with 120W charging' or 'the budget edition').
    Uses num_gpu=0 to guarantee stability across environments.
    """
    prompt = f"""You are a device model classifier for PavanTech phones.
The 4 possible models are:
- Pavan Lite (budget, 18W charging, 60Hz LCD)
- Pavan X1 (mid-range, 33W FastCharge, 90Hz AMOLED)
- Pavan X2 (flagship, 67W TurboCharge, 120Hz AMOLED)
- Pavan X2 Pro (top luxury flagship, 120W HyperCharge, 50W wireless, 144Hz LTPO)

User message: "{text}"

Task:
Identify which PavanTech phone model the user is referring to.
If the user specifies or clearly implies one of the 4 models, reply ONLY with that exact model name.
If the user does NOT mention or clearly describe any specific model, reply ONLY with: UNKNOWN

Your response must be exactly one of:
Pavan Lite
Pavan X1
Pavan X2
Pavan X2 Pro
UNKNOWN"""

    try:
        client = ollama.Client()
        response = client.generate(
            model=model_name,
            prompt=prompt,
            options={
                "num_gpu": 0,         # Force CPU inference to prevent CUDA initialization crash
                "temperature": 0.0,
                "num_predict": 15
            }
        )
        answer = response.get("response", "").strip()
        
        # Check Pavan X2 Pro FIRST so substring "Pavan X2" doesn't prematurely trigger
        if "x2 pro" in answer.lower():
            return "Pavan X2 Pro"
        for candidate in ["Pavan X2 Pro", "Pavan X2", "Pavan X1", "Pavan Lite"]:
            if candidate.lower() in answer.lower():
                return candidate
        return None
    except Exception as e:
        print(f"[Detector] Warning: LLM detection failed: {e}")
        return None


def detect_device(
    text: str,
    use_llm_fallback: bool = True,
    llm_model: str = "llama3.1:8b"
) -> Optional[str]:
    """
    Full detection pipeline:
    1. Check regex/keyword match (instant).
    2. If no match and use_llm_fallback is True, invoke LLM classifier.
    3. Return canonical model name, or None.
    """
    # Tier 1: Keyword
    match = detect_device_keyword(text)
    if match:
        return match
        
    # Tier 2: LLM Fallback
    if use_llm_fallback:
        return detect_device_llm(text, model_name=llm_model)
        
    return None


def get_device_clarification_prompt() -> str:
    """
    Returns the required prompt asking the user which of the 4 devices they own.
    Rule: Never give a generic answer when the device is unknown!
    """
    return (
        "To give you the exact steps for your phone, could you please specify which PavanTech model you are using?\n\n"
        "Options:\n"
        "1. **Pavan Lite** (Value edition, 18W charging)\n"
        "2. **Pavan X1** (Mid-range, 33W FastCharge)\n"
        "3. **Pavan X2** (Flagship, 67W TurboCharge, IP68)\n"
        "4. **Pavan X2 Pro** (Luxury flagship, 120W HyperCharge, 50W Wireless)\n\n"
        "Please reply with your model name."
    )
