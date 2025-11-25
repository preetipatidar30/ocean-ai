# Autonomous QA Agent — Test Case & Selenium Script Generation

**This project is a full implementation scaffold for the assignment "Development of an Autonomous QA Agent for Test Case and Script Generation".**

> NOTE: The original assignment PDF you uploaded is available locally at:
`/mnt/data/Assignment - 1.pdf`
Include this file in your repository as reference (it is already present in the environment).

---

## What this repo contains (scaffold)
- `checkout.html` — sample single-page e-shop checkout
- `support_docs/` — product_specs.md, ui_ux_guide.txt, api_endpoints.json
- `app/` — FastAPI backend (ingestion, RAG helpers, script generation)
- `streamlit_app.py` — Streamlit UI for uploads, building KB, requesting testcases, and generating scripts
- `requirements.txt` — Python dependencies
- `run_backend.sh`, `run_streamlit.sh` — convenience run scripts
- `demo_steps.md` — suggested demo flow for the video

---

## High-level architecture
1. **Streamlit UI** — Upload support docs + checkout.html → Build Knowledge Base → Request Test Cases → Select Test Case → Generate Selenium Script
2. **FastAPI Backend** — Endpoints for ingestion, retrieval, test-case generation, and script generation. Connects to a vector DB (Chroma/FAISS/Qdrant) and an LLM (configurable).
3. **Vector DB + Embeddings** — Text chunks are embedded and stored with metadata.
4. **RAG flow** — Query → retrieve context → LLM prompt → structured test cases or Selenium scripts

---

## Setup (local)

> Python 3.10+ recommended.

```bash
# 1. create virtualenv
python -m venv .venv
source .venv/bin/activate

# 2. install requirements
pip install -r requirements.txt

# 3. run backend (FastAPI)
bash run_backend.sh

# 4. in another terminal, run Streamlit
bash run_streamlit.sh
```

**Files of special interest**
- `app/main.py` — FastAPI app
- `app/ingest.py` — parsers, chunking, embeddings placeholder (implement model of choice)
- `app/generate.py` — RAG + LLM prompt templates for testcases and selenium scripts
- `streamlit_app.py` — UI flows

---

## How to use (quick demo)
1. Start backend and Streamlit.
2. In Streamlit, upload `checkout.html` and the files in `support_docs/`.
3. Click **Build Knowledge Base**.
4. In Agent panel, request: `"Generate all positive and negative test cases for the discount code feature."`
5. Select a produced test case and click **Generate Selenium Script**.
6. Inspect the generated Python Selenium script, copy and run it.

---

## Implementation notes & TODOs
- The code includes placeholder sections where you should plug your preferred embedding model and LLM (OpenAI, local HF, Ollama, etc).
- The vector DB integration is written to be adapter-friendly (Chroma / FAISS).
- The LLM prompts ensure outputs are grounded and require `Grounded_In` metadata.
- **Important**: validate selectors from `checkout.html` — the generator uses the actual HTML to choose IDs and CSS selectors.

---

## References
- Local assignment: `/mnt/data/Assignment - 1.pdf`
