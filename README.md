# RAG PDF Chatbot

Ask questions about any PDF using AI — powered by FastAPI, LangChain, ChromaDB, and Groq LLM.

## Tech Stack
- **Backend:** FastAPI, Python
- **AI/RAG:** LangChain, ChromaDB, HuggingFace Embeddings
- **LLM:** Groq (LLaMA 3.3 70B)
- **Frontend:** HTML, CSS, JavaScript

## How It Works
1. Upload any PDF
2. PDF is split into chunks and stored as vectors in ChromaDB
3. Ask a question — similar chunks are retrieved and sent to Groq LLM
4. AI answers based on your PDF content only

## Setup

```bash
git clone https://github.com/AnjaliSreenadh/rag-pdf-chatbot
cd rag-pdf-chatbot
python -m venv env
env\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file:
GROQ_API_KEY=your_groq_api_key_here
Run the app:

```bash
uvicorn main:app --reload
```

Visit `http://127.0.0.1:8000`

## Project Structure

```
rag-pdf-chatbot/
├── main.py          # FastAPI app and endpoints
├── rag.py           # RAG pipeline logic
├── requirements.txt # Dependencies
├── frontend/
│   └── index.html   # Chat UI
└── .env             # API keys (not committed)
```