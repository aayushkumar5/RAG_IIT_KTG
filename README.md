# Document RAG Assistant

A FastAPI and React assistant with document-grounded answers and reviewable action drafts.

## Architecture

1. `PdfDocumentLoader` extracts page text.
2. `TextChunker` creates overlapping character chunks.
3. `SentenceEmbedder` produces normalized sentence-transformer embeddings.
4. `FaissVectorStore` persists a cosine-similarity index and JSON metadata.
5. `SemanticRetriever` filters results by relevance score.
6. `RagService` generates a grounded Ollama answer or returns cited passages.
7. `IntentRouter` sends supported action requests to `ActionPlanner`.

Action plans are drafts only. The application does not claim to create external tickets,
calendar events, or leave records without an integration and user confirmation.

## Setup

Place the source PDF at `backend/data/Annual-Report-2024-25.pdf`, or set `PDF_PATH`.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r backend\requirements.txt
python build_faiss_index.py
cd backend
python run_server.py
```

In another terminal:

```powershell
cd frontend
npm install
npm run dev
```

For grounded generation, install Ollama and pull the configured model, for example
`ollama pull gemma3`. Select extractive mode to run without Ollama.

## API

- `GET /health`: PDF and compatible-index readiness.
- `POST /api/assistant/query`: auto-routed RAG, conversation, or action request.
- `GET /api/assistant/config`: supported modes, actions, and default model.

Run backend tests from `backend` with `python -m unittest discover -s tests -v`.
