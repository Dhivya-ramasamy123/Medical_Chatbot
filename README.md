# 🩺 AI-Powered Medical Chatbot

> A Retrieval-Augmented Generation (RAG) based medical question-answering chatbot built with LangChain, FAISS, HuggingFace Embeddings, Groq LLaMA 3.1, and Flask.

## Overview

The **AI-Powered Medical Chatbot** is a domain-specific question-answering system that answers natural-language medical queries using information retrieved from the *Gale Encyclopedia of Medicine (2nd Edition)*. 

Unlike general-purpose LLMs that may hallucinate medical information, this system uses the **RAG (Retrieval-Augmented Generation)** paradigm — it first retrieves the most relevant passage from a trusted medical knowledge base, then passes it as grounding context to the LLM before generating a response. This significantly reduces hallucination and improves factual accuracy.

**Key Highlights:**
- 🔍 Semantic retrieval from a peer-reviewed medical encyclopaedia
- 🤖 LLaMA 3.1 8B Instant via Groq's ultra-low-latency LPU
- 💬 Session-based multi-turn conversation history
- 🎨 Modern glassmorphism web UI built with Flask + Jinja2
- 🔒 Secure API key management via environment variables
- 📋 Structured logging and rich exception tracing

---

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    OFFLINE INGESTION PIPELINE               │
│                                                             │
│  PDF (Gale Encyclopedia)                                    │
│       │                                                     │
│       ▼                                                     │
│  PyPDFLoader ──► RecursiveCharacterTextSplitter             │
│  (LangChain)      chunk_size=500, chunk_overlap=50          │
│       │                                                     │
│       ▼                                                     │
│  HuggingFace Embeddings                                     │
│  (all-MiniLM-L6-v2 → 384-dim vectors)                      │
│       │                                                     │
│       ▼                                                     │
│  FAISS Index ──► vectorstores/db_faiss/                     │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                    ONLINE INFERENCE PIPELINE                │
│                                                             │
│  User Query (Flask POST)                                    │
│       │                                                     │
│       ▼                                                     │
│  HuggingFace Embeddings (same model)                        │
│       │                                                     │
│       ▼                                                     │
│  FAISS Retriever (k=1 nearest chunk)                        │
│       │                                                     │
│       ▼                                                     │
│  Custom PromptTemplate                                      │
│  (system role + retrieved context + user question)          │
│       │                                                     │
│       ▼                                                     │
│  ChatGroq — LLaMA 3.1 8B Instant                           │
│  (temperature=0.3, max_tokens=256)                          │
│       │                                                     │
│       ▼                                                     │
│  Flask Response → Jinja2 Template → Chat UI                 │
└─────────────────────────────────────────────────────────────┘
```

---

## Project Structure

```
Medical_Chatbot/
│
├── app/
│   ├── __init__.py
│   ├── application.py              # Flask app: routes, session, UI rendering
│   │
│   ├── Config/
│   │   ├── __init__.py
│   │   └── config.py               # Centralised constants & environment variables
│   │
│   ├── components/
│   │   ├── __init__.py
│   │   ├── pdf_loader.py           # PDF loading & text chunking
│   │   ├── embeddings.py           # HuggingFace embedding model loader
│   │   ├── vector_store.py         # FAISS index: build, save, load
│   │   ├── llm.py                  # ChatGroq LLM initialisation
│   │   ├── retriever.py            # RAG chain: prompt + RetrievalQA
│   │   └── data_loader.py          # Offline ingestion pipeline entry point
│   │
│   ├── common/
│   │   ├── __init__.py
│   │   ├── logger.py               # Date-stamped rotating file logger
│   │   └── custom_exception.py     # Rich exception with file/line tracing
│   │
│   └── templates/
│       └── index.html              # Jinja2 chat UI (glassmorphism design)
│
├── data/
│   └── The_GALE_ENCYCLOPEDIA_of_MEDICINE_SECOND.pdf
│
├── vectorstores/
│   └── db_faiss/
│       ├── index.faiss             # Pre-built FAISS vector index
│       └── index.pkl               # Docstore mapping (chunk → metadata)
│
├── requirements.txt
├── setup.py
└── README.md
```

---

## Tech Stack

| Category | Technology | Version |
|---|---|---|
| Web Framework | Flask | 2.x |
| AI Orchestration | LangChain | latest |
| Embeddings | sentence-transformers (all-MiniLM-L6-v2) | latest |
| Vector Store | FAISS (faiss-cpu) | latest |
| LLM Provider | Groq — LLaMA 3.1 8B Instant | latest |
| PDF Parsing | PyPDFLoader (pypdf) | latest |
| Config Management | python-dotenv | latest |
| Packaging | setuptools | latest |
| Runtime | Python | 3.12+ |
| Frontend | HTML5, CSS3, Jinja2 | — |

---

## Prerequisites

Before setting up the project, ensure you have the following:

- **Python 3.10 or higher** installed
- **pip** package manager
- A **HuggingFace account** with an API token → [Get one here](https://huggingface.co/settings/tokens)
- A **Groq API key** (free tier available) → [Get one here](https://console.groq.com/keys)
- **Git** for cloning the repository

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Dhivya-ramasamy123/Medical_Chatbot.git
cd Medical_Chatbot
```

### 2. Create and Activate a Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate — macOS/Linux
source venv/bin/activate

# Activate — Windows
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -e .
```

> This installs the project as an editable package along with all dependencies listed in `requirements.txt`.

Alternatively, install dependencies directly:

```bash
pip install -r requirements.txt
```

## Running the Application

The FAISS vector index is **pre-built and included** in the repository (`vectorstores/db_faiss/`), so you can launch the app immediately without re-running the ingestion pipeline.

```bash
python -m app.application
```

The server will start at:

```
http://127.0.0.1:5000
```

Open this URL in your browser to start chatting with the medical assistant.

---

## Rebuilding the Vector Index

If you add new PDF files to the `data/` directory or want to rebuild the FAISS index from scratch:

```bash
python -m app.components.data_loader
```

This will:
1. Load all PDFs from the `data/` directory
2. Split text into overlapping chunks (size: 500, overlap: 50)
3. Generate embeddings using `all-MiniLM-L6-v2`
4. Build and save a new FAISS index to `vectorstores/db_faiss/`

> ⚠️ This process may take several minutes depending on the size of your PDF files and your hardware.

---

## How It Works

### Step-by-Step Query Flow

1. **User submits a medical question** via the chat interface
2. **Query is embedded** using the same `all-MiniLM-L6-v2` model used during indexing
3. **FAISS retrieves** the most semantically similar text chunk from the encyclopaedia
4. **A structured prompt** is assembled:
   ```
   You are a Medical assistant. Use the retrieved context to answer.
   If you don't know, say so. Keep answers to 3 sentences maximum.

   Context: [retrieved chunk from Gale Encyclopedia]
   Question: [user's question]
   ```
5. **LLaMA 3.1 8B** (via Groq) generates a concise, grounded response
6. **Response is rendered** in the chat UI and stored in the session

### Conversation History

All messages (user + assistant) are stored in Flask's server-side session for the duration of the browser session. Use the **Clear Chat** button to reset the conversation.

---

## Known Limitations

- **Single chunk retrieval (k=1):** Only the top-1 most similar chunk is retrieved. This may miss complementary context. Increasing `k` in `retriever.py` would improve answer depth.
- **No conversational memory passed to LLM:** While the UI displays history, the LLM only sees the current question + one retrieved chunk — not previous turns.
- **Unpinned dependencies:** `requirements.txt` does not specify version numbers. If you encounter errors, pin versions explicitly.
- **Single knowledge source:** Only the Gale Encyclopedia is indexed. The system has no awareness of other medical guidelines or recent research.

---

## Future Improvements

- [ ] Increase retrieval to `k=3–5` with a cross-encoder re-ranker
- [ ] Add LangChain `ConversationBufferMemory` for true multi-turn reasoning
- [ ] Expand knowledge base with WHO/CDC guidelines and drug databases
- [ ] Add unit and integration tests with `pytest`
- [ ] Containerise with Docker for one-command deployment
- [ ] Implement RAGAS evaluation metrics (faithfulness, relevancy, precision)
- [ ] Add a medical disclaimer modal on first load
- [ ] Pin all dependency versions in `requirements.txt`

---



> It does not provide professional medical advice, diagnosis, or treatment.  
> Always consult a qualified healthcare professional for medical concerns.  
> Never disregard professional medical advice or delay seeking it because of something this chatbot has said.
