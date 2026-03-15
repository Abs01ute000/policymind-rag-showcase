# PolicyMind RAG Showcase

PolicyMind RAG Showcase is a FastAPI-based demo project that demonstrates semantic search, vector retrieval, and grounded answer generation over a knowledge base of formal documents.

The project is built as a practical showcase for document intelligence workflows where the system must:
- index long formal texts,
- retrieve relevant fragments by meaning,
- answer questions with source grounding,
- and present the result in a readable browser interface.

## Why this project matters

This showcase demonstrates practical competence in:

- Retrieval-Augmented Generation (RAG)
- semantic search over long documents
- vector database usage
- multilingual retrieval scenarios
- grounded answering with source fragments
- readable answer visualization for demo and product validation

The same engineering approach can be adapted for LegalTech, policy search, knowledge base assistants, corporate documentation search, internal regulations, and similar domains.

## Core capabilities

- load and index a document knowledge base
- chunk documents into searchable fragments
- generate embeddings
- store vectors in ChromaDB
- retrieve top relevant fragments by semantic similarity
- generate grounded answers from retrieved sources
- show:
  - readable answer
  - retrieved fragments
  - source documents
  - retrieval scores

## Tech stack

- Python 3.11+
- FastAPI
- Uvicorn
- ChromaDB
- sentence-transformers
- PyMuPDF
- Pydantic
- HTML / CSS / JavaScript
- OpenAI Python SDK (optional)

## Recommended setup

Use **PyCharm** with **Python 3.11**.  
It avoids a lot of Windows-specific dependency drama, especially around vector and ML packages.

## Screenshots

### Contractor approval retrieval
![RAG contractor approval](docs/screenshots/01_contractor_approval.png)

### Retention policy retrieval
![RAG retention policy](docs/screenshots/02_retention_policy.png)

### Russian AI Skill Master retrieval
![RAG Russian retrieval](docs/screenshots/03_russian_ai_skill_master.png)

## Project structure

```text
app/
  api/routes/
    ask.py                    # ask question endpoint
    documents.py              # list and reindex knowledge base
  core/config.py              # environment settings
  schemas/
    query.py                  # input models
    response.py               # response models
  services/
    loader.py                 # document loading
    chunker.py                # chunk splitting
    embedder.py               # embeddings model wrapper
    vector_store.py           # ChromaDB integration
    retriever.py              # semantic retrieval
    rag_service.py            # answer orchestration
    openai_service.py         # optional GPT synthesis
  static/
    index.html                # browser UI
    style.css                 # UI styling
    app.js                    # frontend logic
  main.py                     # FastAPI entrypoint

data/
  knowledge_base/             # source documents for indexing
  chroma/                     # vector storage

docs/
  screenshots/                # presentation screenshots
  GITHUB_DESCRIPTION.md       # short GitHub description
  SCREENSHOTS_GUIDE.md        # screenshot usage notes

tests/
  test_health.py              # smoke test
```

## Knowledge base examples

The project can work with:
- internal policies
- procedures
- regulations
- onboarding instructions
- escalation standards
- educational knowledge bases
- Russian and English formal documents

For the demo version, the project was tested on:
- approval policies
- contractor review procedures
- retention regulations
- incident reporting standards
- AI Skill Master product documents in Russian

## How to run

### 1. Open the project in PyCharm
Open the project folder directly.

### 2. Create a Python interpreter
Recommended:
- Python 3.11

### 3. Create and activate virtual environment

PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Create `.env`

```powershell
Copy-Item .env.example .env
```

### 6. Recommended `.env` settings

For multilingual retrieval, especially Russian:

```env
APP_NAME=PolicyMind RAG Showcase
DEBUG=true
KB_DIR=data/knowledge_base
CHROMA_DIR=data/chroma
COLLECTION_NAME=policymind_kb
EMBEDDING_MODEL=sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
RETRIEVAL_TOP_K=3
ENABLE_OPENAI_RAG=false
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4o
```

### 7. Start the app

```bash
uvicorn app.main:app --reload
```

### 8. Open the interfaces

- Browser UI: `http://127.0.0.1:8000/`
- Swagger UI: `http://127.0.0.1:8000/docs`

## Main endpoints

### `GET /health`
Basic health check.

### `GET /documents`
Returns knowledge base file list.

### `POST /reindex`
Rebuilds the vector index from the current knowledge base.

### `POST /ask`
Accepts a question and returns:
- grounded answer
- retrieved fragments
- source documents
- total fragments count

## Demo flow for presentation

1. Open `/`
2. Show the current knowledge base
3. Run `Reindex Knowledge Base`
4. Ask a question
5. Show:
   - readable answer
   - retrieved fragments
   - scores
   - source documents
6. Open `/docs` briefly to show the API layer

## Example questions

### English
- `What are the mandatory approval steps before accepting a contractor?`
- `How long should signed contracts be retained?`
- `What is the escalation path for a severe incident?`

### Russian
- `За что начисляется XP и какие есть риски у системы геймификации?`
- `Какие роли есть в AI Skill Master и чем они отличаются?`
- `Что должен уметь пользователь после трека Spring Boot?`
- `Как устроен онбординг в первые 7 дней?`

## What already works well

- semantic retrieval over short and medium document bases
- grounded answering with source fragments
- multilingual retrieval with multilingual embeddings
- readable demo UI
- practical showcase for RAG workflows
- Russian and English question support when the embedding model is multilingual

## Current limitations

- no advanced reranking yet
- chunking can still be improved for cleaner fragment boundaries
- some low-score fragments may still appear in the tail of results
- answer formatting is functional, but still technical rather than fully product-polished
- large-scale enterprise indexing is outside the scope of this demo

## Optional OpenAI answer synthesis

You can enable OpenAI-based answer synthesis in `.env`:

```env
ENABLE_OPENAI_RAG=true
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4o
```

This is optional. The project already works in local grounded-summary mode without OpenAI.

## What this project proves

This project demonstrates:

- vector retrieval
- semantic search
- knowledge base indexing
- grounded answer generation
- multilingual RAG setup
- practical browser-based demo of a document intelligence assistant

Together with a document parser/OCR project, this showcase forms a strong foundation for LegalTech-style MVPs involving document intake, retrieval, and answer generation.
