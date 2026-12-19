# PavanTech Customer Support RAG Chatbot

An end-to-end, locally hosted Retrieval-Augmented Generation (RAG) customer support assistant for **PavanTech** smartphones (**Pavan Lite**, **Pavan X1**, **Pavan X2**, and **Pavan X2 Pro**). Built from scratch in Python without LangChain or LlamaIndex.

---

## Key Features

- **Device-First Disambiguation**: If the user doesn't specify their phone model, the bot asks which of the 4 models they own before answering.
- **Session Device Memory**: Once detected (via fast regex or Ollama LLM fallback) or selected, the active device is remembered for the rest of the conversation.
- **Strict Metadata Filtering**: ChromaDB queries filter by `model == active_device OR model == "all"` so answers only use that device's manual/troubleshooting docs plus company-wide policies (warranty, repair pricing, service centers, FAQ).
- **Grounded Generation & Citations**: Answers are strictly grounded in retrieved chunks with document citations and an anti-hallucination refusal fallback when information is not in the docs.
- **Live RAG Debug Inspector**: Streamlit sidebar displays the active device, retrieved chunks, cosine similarity scores, and source file paths.

---

## Tech Stack

| Component | Technology |
| :--- | :--- |
| **Language** | Python 3.10+ (tested on 3.13) |
| **Embeddings** | `sentence-transformers` (`all-MiniLM-L6-v2`, local) |
| **Vector Store** | `ChromaDB` (persistent local storage in `chroma_db/`) |
| **LLM** | `Ollama` running `llama3.1:8b` locally |
| **UI** | `Streamlit` |
| **CI / Linting** | GitHub Actions (`isort`, `black`, `flake8` max 88 chars) |

---

## Project Structure

```text
├── .github/workflows/
│   └── pr-checks.yml              # PR CI: isort, black, flake8, dataset & syntax checks
├── data/
│   ├── company/                   # Company-wide docs (model: all)
│   │   ├── faq.txt
│   │   ├── repair_pricing.txt
│   │   ├── service_centers.txt
│   │   └── warranty_policy.txt
│   └── devices/                   # Device-specific manuals & troubleshooting
│       ├── pavan_lite_manual.txt
│       ├── pavan_lite_troubleshooting.txt
│       ├── pavan_x1_manual.txt
│       ├── pavan_x1_troubleshooting.txt
│       ├── pavan_x2_manual.txt
│       ├── pavan_x2_troubleshooting.txt
│       ├── pavan_x2_pro_manual.txt
│       └── pavan_x2_pro_troubleshooting.txt
├── scripts/
│   └── generate_docs.py           # Generates the 12 .txt knowledge base files
├── src/
│   ├── __init__.py
│   ├── ingestion.py               # Loads, chunks (500 chars / 100 overlap), embeds, indexes
│   ├── retrieval.py               # Query embedding & ChromaDB metadata-filtered search
│   ├── detector.py                # 2-tier device detection (regex + Ollama fallback)
│   └── generation.py              # Grounded prompt template, citations, guardrail
├── test/
│   ├── __init__.py
│   ├── test_setup.py              # Environment, package & Ollama check
│   ├── test_dataset.py            # Validates all 12 .txt files & frontmatter
│   ├── test_ingestion.py          # Verifies ChromaDB indexing & idempotence
│   ├── test_retrieval.py          # Verifies metadata isolation & retrieval quality
│   ├── test_detector.py           # Tests keyword & LLM fallback device detection
│   ├── test_generation.py         # Tests grounded generation & hallucination refusal
│   └── evaluate.py                # 15-question benchmark suite (--retrieval-only flag)
├── app.py                         # Streamlit chat UI & live RAG debug inspector
├── commands.txt                   # Step-by-step commands to run from scratch
├── pyproject.toml                 # black & isort configuration (line-length = 88)
├── .flake8                        # flake8 configuration (max-line-length = 88)
└── requirements.txt               # Core Python dependencies
```

---

## Quick Start

See [commands.txt](commands.txt) for the full copy-pasteable command sequence.

1. **Create a virtual environment & install dependencies** (install CPU PyTorch first for faster setup):
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install torch --index-url https://download.pytorch.org/whl/cpu
   pip install -r requirements.txt
   ```
2. **Install Ollama & pull the LLM**:
   - Download Ollama from [ollama.com/download](https://ollama.com/download) and start it.
   - Pull the model:
     ```powershell
     ollama pull llama3.1:8b
     ```
3. **Verify environment & ingest the knowledge base**:
   ```powershell
   python test/test_setup.py
   python test/test_dataset.py
   python -m src.ingestion
   ```
4. **Launch the Streamlit app**:
   ```powershell
   streamlit run app.py
   ```

---

## Testing & Evaluation

- **Full 15-question benchmark** (retrieval + metadata isolation + LLM spot-checks):
  ```powershell
  python test/evaluate.py
  ```
- **Fast retrieval & isolation audit** (<1s, skips LLM calls):
  ```powershell
  python test/evaluate.py --retrieval-only
  ```
- **Individual module tests**:
  ```powershell
  python test/test_ingestion.py
  python test/test_retrieval.py
  python test/test_detector.py
  python test/test_generation.py
  ```

---

## Linting & Formatting (PR Checks)

Every PR targeting `develop` or `main` runs `isort`, `black`, and `flake8` (88-character line limit) before dataset and syntax checks:

```powershell
isort --check-only --diff .
black --check --diff .
flake8 .
```
