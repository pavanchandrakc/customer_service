"""
Verification script for Step 1 setup.
Run this script to confirm your environment, dependencies, and Ollama connection.
"""

import sys


def check_python():
    print(f"[1/4] Python Version: {sys.version.split()[0]} -> OK")


def check_packages():
    print("[2/4] Checking Python packages...")
    packages = ["sentence_transformers", "chromadb", "ollama", "streamlit"]
    all_ok = True
    for pkg in packages:
        try:
            __import__(pkg)
            print(f"      - {pkg}: Installed")
        except ImportError:
            print(f"      - {pkg}: MISSING (Run: pip install -r requirements.txt)")
            all_ok = False
    return all_ok


def check_ollama():
    print("[3/4] Checking Ollama connection and model...")
    try:
        import ollama

        client = ollama.Client()
        response = client.list()
        # Handle models attribute or dict depending on ollama version
        models = [
            m.model if hasattr(m, "model") else m.get("name", "")
            for m in getattr(response, "models", response)
        ]
        print("      - Ollama Service: Running")
        print(f"      - Available Models: {models}")

        target = "llama3.1:8b"
        # Check if target or target:latest or llama3.1 is in models
        has_model = any(target in m for m in models)
        if has_model:
            print(f"      - Target Model '{target}': Ready!")
            return True
        else:
            print(
                f"      - Target Model '{target}': "
                f"NOT FOUND (Run: ollama pull {target})"
            )
            return False
    except Exception as e:
        print("      - Ollama Service Error: Could not connect to Ollama.")
        print(f"        Details: {e}")
        print("        Please make sure Ollama is installed and running.")
        return False


def check_directories():
    import os

    print("[4/4] Checking folder structure...")
    folders = ["data/devices", "data/company", "src"]
    for folder in folders:
        os.makedirs(folder, exist_ok=True)
        print(f"      - {folder}/: OK")


if __name__ == "__main__":
    print("=" * 50)
    print("NovaTech Support Bot - Step 1 Verification")
    print("=" * 50)
    check_python()
    pkgs_ok = check_packages()
    check_directories()
    ollama_ok = check_ollama()
    print("=" * 50)
    if pkgs_ok and ollama_ok:
        print("ALL CHECKS PASSED! Ready for Step 2.")
    else:
        print("Setup incomplete. Check the notes above.")
    print("=" * 50)
