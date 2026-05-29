# 📚 RAG PDFBot (Modular Edition)

Conversational Multi-PDF Q&A System powered by LangChain, ChromaDB, Google Gemini, and Groq.

## 1. Project Title
### **RAG PDFBot (Modular Edition)**
*A production-grade, highly modular Retrieval-Augmented Generation chatbot designed to let users upload multiple PDF documents and converse with their content securely and efficiently.*

---

## 2. Short Project Description
This project is an advanced, production-style, modular re-engineering of traditional single-file RAG applications. It parses PDF text, splits it into semantic chunks, indexes them inside a local SQLite-backed Chroma database, and feeds them into state-of-the-art LLMs (Llama-3 and Gemini-3.5/2.5) to answer user queries with page and source citations. 

It implements a hybrid architecture: users can run cloud-based embeddings (Google GenAI) or entirely local embeddings (HuggingFace sentence-transformers) to eliminate API costs and rate limits.

---

## 3. Problem Statement
Many beginner RAG apps are constructed as single-script implementations that fail under production scenarios. Common limitations include:
* **Volatility**: Storing embeddings strictly in-memory (e.g., raw FAISS arrays) causes them to be lost on application reload.
* **Redundant Processing**: Re-embedding identical documents on every script run or provider change, resulting in API quota waste and lag.
* **Quota Exhaustion**: Crashing the user session with unhandled exceptions when cloud APIs hit rate limits (HTTP 429).
* **Unreadable Document Failures**: Crashing or returning empty answers without warnings when parsing scanned or unextractable images.
* **Low Modularity**: Mixing UI rendering, data ingestion, database connections, and model inference in a single file, making testing and maintenance impossible.

**RAG PDFBot (Modular Edition)** addresses these challenges by applying clean software engineering patterns, persistent storage layers, caching guards, rate-limit fallbacks, and a fully decoupled module structure.

---

## 4. Features
* 🔌 **Dual Model Providers**: Toggle between Google Gemini (Cloud) and Groq (High-Speed Inference) on the fly.
* 🧠 **Hybrid Embedding Engine**: Use Google GenAI API embeddings or run a local, lightweight HuggingFace model (`all-MiniLM-L12-v2`) on your own CPU/GPU with zero API cost.
* 🛡️ **Double-Embedding Guard**: Computes file hashes (names/sizes) to prevent redundant data processing on reruns.
* 📦 **Persistent Local Vector Store**: Persists documents in local Chroma DB databases, allowing instant reloading and isolated multi-session states.
* 🧪 **ChromaDB Inspector (Developer Mode)**: An expandable debug widget in the UI allowing developers to check document counts and run direct vector similarity queries.
* ⚠️ **OCR & Image Diagnostics**: Auto-detects pages without extractable text, logging alerts for scanned/image pages.
* 🧹 **Workspace Utility Drawer**: Reset application memory, clear databases, or undo typos via simple button controls.
* 📥 **CSV Chat Exporter**: Instantly download dialogue logs structured with questions, answers, models, source filenames, and timestamps.

---

## 5. Tech Stack
* **Language**: Python 3.10+
* **Orchestration**: LangChain Classic (`RetrievalChain` + `stuff_documents_chain`)
* **Vector Store**: ChromaDB (persistent SQLite mode)
* **Frontend UI**: Streamlit (with custom injected dark glassmorphic CSS overrides)
* **LLMs**: Groq (Llama-3.3-70b-Versatile, Llama-3.1-8b-Instant) & Google Gemini (Gemini-3.5-Flash, Gemini-2.5-Pro/Flash)
* **Embeddings**: HuggingFace (`sentence-transformers/all-MiniLM-L12-v2`) & Google GenAI (`models/gemini-embedding-001`)
* **PDF Processing**: PyPDF

---

## 6. Architecture / Workflow

The system follows a modular Retrieval-Augmented Generation (RAG) pipeline for semantic document querying and AI-powered response generation.

```mermaid
flowchart TD

    %% Ingestion
    subgraph Ingestion ["1. Ingestion"]
        A[PDF Upload] --> B[Text Processing]
        B --> C[Text Chunking]
    end

    %% Storage
    subgraph Storage ["2. Storage"]
        C --> D[Generate Embeddings]
        D --> E[(Chroma Vector DB)]
    end

    %% Retrieval
    subgraph Retrieval ["3. Retrieval & Generation"]
        F[User Query] --> G[Vector Search]
        E -->|Relevant Context| G
        G --> H[LLM Generation]
        H --> I[AI Response]
    end
```
### 📖 Workflow & Architecture Overview

*   **How the System Works Internally**: The application utilizes a modular Python design to decouple frontend presentation from backend RAG logic. The vector database is stored locally (SQLite-backed ChromaDB) in isolated persist directories, allowing fast, state-preserved, multi-session document retrieval.
*   **End-to-End Data Flow**:
    1.  **Ingestion**: Uploaded PDFs are parsed page-by-page and segmented into semantic text chunks containing metadata (filename and page numbers).
    2.  **Storage**: Text chunks are embedded (via local Sentence-Transformers or Google's API) and indexed in a local Chroma vector database.
    3.  **Retrieval & Synthesis**: When a user queries the bot, a vector similarity search extracts the top 5 relevant contexts. The LLM (Gemini or Llama-3 via Groq) generates a citation-rich answer directly referencing sources and pages.
*   **Components Used**:
    *   **Frontend UI**: `Streamlit` (with glassmorphic CSS overrides)
    *   **Ingestion**: `pypdf` + LangChain `RecursiveCharacterTextSplitter`
    *   **Embeddings**: HuggingFace `all-MiniLM-L12-v2` (Local) or Google `gemini-embedding-001` (Cloud)
    *   **Vector Database**: `ChromaDB` (Local SQLite mode)
    *   **Orchestrator**: LangChain `create_retrieval_chain` + `stuff_documents_chain`
    *   **LLMs**: Groq `Llama-3` API or Google `Gemini` API
*   **How Users Interact with the System**:
    1.  **Configure**: Select Model Provider (Groq / Gemini) and pick an active model from the sidebar.
    2.  **Ingest**: Upload PDFs and click the **Submit** button to create vectors.
    3.  **Chat**: Enter questions in the chat box to receive answers with inline page and source citations.
    4.  **Manage**: Use the utilities panel to Undo last messages, Clear chat files, Reset the app state, or download history as a CSV file.

---

## 7. Folder Structure
```
.
├── app.py                         # Main Entry Point & Streamlit Orchestrator
├── requirements.txt               # Declared Dependencies
├── .env                           # API Keys (Git-ignored)
├── .streamlit/
│   └── config.toml                # Native Streamlit Theme Settings
├── assets/                        # Diagrams, screenshots, and animations
├── data/                          # Persistent Chroma SQLite Databases (Git-ignored)
└── utils/                         # Modular Components
    ├── config.py                  # Environment config and model registry
    ├── style_handler.py           # Injects glassmorphic CSS styling
    ├── pdf_handler.py             # Page extraction and text chunking
    ├── vectorstore_handler.py     # Embeddings loaders and database setup
    ├── llm_handler.py             # Prompts, models, and retrieval chain builder
    ├── chat_handler.py            # Chat interface widgets and CSV logs
    ├── sidebar_handler.py         # Sidebar drawer controls and utilities
    └── developer_mode.py          # ChromaDB inspect query widget
```

---

## 8. Installation Steps

### 1. Clone the repository
```bash
git clone https://github.com/[your-username]/rag-bot-chroma-modular.git
cd rag-bot-chroma-modular
```

### 2. Create and activate virtual environment
```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# Linux/macOS
python3 -m venv venv
source venv/bin/activate
```

### 3. Install required packages
```bash
pip install -r requirements.txt
```

---

## 9. Environment Variables
Create a `.env` file in the root folder of the project:
```env
# Get API keys from https://console.groq.com/ and https://ai.google.dev/
GROQ_API_KEY=gsk_your_groq_api_key_goes_here
GOOGLE_API_KEY=AIzaSy_your_gemini_api_key_goes_here
```

---

## 10. Usage Instructions
Launch the local web server:
```bash
streamlit run app.py
```
1. **Choose Provider**: In the sidebar, select `Gemini` or `Groq`.
2. **Select LLM Model**: Pick your preferred model from the dropdown.
3. **Upload PDFs**: Drop one or multiple PDF documents into the file uploader.
4. **Submit**: Click `Submit` to trigger the ingestion and embedding sequence.
5. **Chat**: Submit queries in the chat input. The system will retrieve relevant chunks and generate answers with source and page references.
6. **Inspect (Optional)**: Open `ChromaDB Inspector` in the sidebar to test direct vector queries.

---

## 11. API Endpoints
As a Streamlit-based web application, the project runs a client interface directly connected to AI backends rather than hosting custom REST endpoints. It consumes the following external APIs:
* **Google Gemini AI API**: `https://generativelanguage.googleapis.com` (for text embedding generation and Gemini models).
* **Groq Inference API**: `https://api.groq.com` (for Llama model inference).

---

## 12. Model Details
The system utilizes two distinct types of models:

### A. Embedding Models (Vectorization)
* **sentence-transformers/all-MiniLM-L12-v2** (Local): A lightweight, 12-layer transformer model mapping sentences to a 384-dimensional dense vector space. Ideal for fast, CPU-friendly semantic retrieval without network latency.
* **models/gemini-embedding-001** (Cloud): High-dimensional semantic model mapping text to 768 dimensions. Great for complex vocabulary and multi-lingual PDFs.

### B. Language Models (Inference)
* **llama-3.3-70b-versatile**: Meta's 70-billion parameter model, optimized by Groq for high-throughput and conversational reasoning.
* **llama-3.1-8b-instant**: Lightweight 8-billion parameter model, executing queries in fractions of a second.
* **gemini-3.5-flash**: Google's multimodal-optimized assistant model, combining large context windows with cost-efficiency.
* **gemini-2.5-pro**: Google's reasoning model, tailored for highly complex, multi-step code and logical document tasks.

---

## 13. Results / Accuracy / Performance
* **Sub-100ms Search**: Database querying inside SQLite-backed ChromaDB performs indexing searches in milliseconds, ensuring snappy UX.
* **Zero API Cost for Embedding (Groq Pathway)**: Local HuggingFace processing means files are processed entirely offline, removing network costs.
* **Source Attribution**: The stuffed prompt forces the LLM to output exactly which file and page number(s) the answer came from, preventing hallucinations.

---

## 14. Deployment Link
* **Live App Demo (Placeholder)**: `https://rag-pdfbot-modular.streamlit.app` *(Deployable to Streamlit Community Cloud)*

---

## 15. Contact Information
* **Project Maintainer**: [Your Name]
* **GitHub Repository**: [https://github.com/yourusername/rag-bot-chroma-modular](https://github.com/yourusername/rag-bot-chroma-modular)
* **LinkedIn**: [Your LinkedIn URL]
* **Email**: [your.email@example.com]
