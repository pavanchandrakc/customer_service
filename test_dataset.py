"""
Step 2 Verification: Validates that all dataset files exist as .txt,
contain proper metadata headers, and have non-empty bodies.
"""

import os
import re

EXPECTED_FILES = [
    # Device-specific docs
    ("data/devices/pavan_lite_manual.txt", "Pavan Lite", "specs_manual"),
    ("data/devices/pavan_lite_troubleshooting.txt", "Pavan Lite", "troubleshooting"),
    ("data/devices/pavan_x1_manual.txt", "Pavan X1", "specs_manual"),
    ("data/devices/pavan_x1_troubleshooting.txt", "Pavan X1", "troubleshooting"),
    ("data/devices/pavan_x2_manual.txt", "Pavan X2", "specs_manual"),
    ("data/devices/pavan_x2_troubleshooting.txt", "Pavan X2", "troubleshooting"),
    ("data/devices/pavan_x2_pro_manual.txt", "Pavan X2 Pro", "specs_manual"),
    ("data/devices/pavan_x2_pro_troubleshooting.txt", "Pavan X2 Pro", "troubleshooting"),
    # Company-wide docs
    ("data/company/warranty_policy.txt", "all", "warranty"),
    ("data/company/repair_pricing.txt", "all", "repair_pricing"),
    ("data/company/service_centers.txt", "all", "service_centers"),
    ("data/company/faq.txt", "all", "faq"),
]

def parse_frontmatter(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", content, re.DOTALL)
    if not match:
        return None, content
    
    fm_text, body = match.groups()
    metadata = {}
    for line in fm_text.strip().split("\n"):
        if ":" in line:
            key, val = line.split(":", 1)
            metadata[key.strip()] = val.strip()
    return metadata, body

def validate_dataset():
    print("=" * 60)
    print("PavanTech Knowledge Base - Step 2 Dataset Validation (.txt)")
    print("=" * 60)
    
    all_passed = True
    for file_path, exp_model, exp_doc_type in EXPECTED_FILES:
        if not os.path.exists(file_path):
            print(f"[FAIL] Missing file: {file_path}")
            all_passed = False
            continue
        
        metadata, body = parse_frontmatter(file_path)
        if not metadata:
            print(f"[FAIL] Missing metadata header: {file_path}")
            all_passed = False
            continue
        
        # Check metadata fields
        brand = metadata.get("brand")
        model = metadata.get("model")
        doc_type = metadata.get("doc_type")
        title = metadata.get("title")
        
        errors = []
        if brand != "PavanTech":
            errors.append(f"brand='{brand}' (expected 'PavanTech')")
        if model != exp_model:
            errors.append(f"model='{model}' (expected '{exp_model}')")
        if doc_type != exp_doc_type:
            errors.append(f"doc_type='{doc_type}' (expected '{exp_doc_type}')")
        if not title:
            errors.append("missing title")
        if len(body.strip()) < 100:
            errors.append("body too short (<100 chars)")
            
        if errors:
            print(f"[FAIL] {file_path}: {', '.join(errors)}")
            all_passed = False
        else:
            print(f"[OK]   {file_path:<45} | model={model:<12} | doc_type={doc_type}")

    print("=" * 60)
    if all_passed:
        print("ALL 12 .TXT DOCUMENTS VALIDATED SUCCESSFULLY! Ready for Step 3.")
    else:
        print("Validation errors detected.")
    print("=" * 60)
    return all_passed

if __name__ == "__main__":
    validate_dataset()
