# 🤖 WebRAG - Intelligent Web Q&A System

Ask questions about any website using AI + RAG (Retrieval Augmented Generation)

## 🛠️ Tech Stack
- **FastAPI** - REST API backend
- **LangChain** - RAG pipeline
- **ChromaDB** - Vector database
- **OpenAI** - Embeddings + LLM
- **BeautifulSoup** - Web scraping

## 🚀 Setup & Run

### Step 1: Clone / Open in VS Code
```bash
cd webrag
```

### Step 2: Create virtual environment
```bash
python -m venv venv

# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate
```

### Step 3: Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Add your OpenAI API Key
```bash
# Copy .env.example to .env
cp .env.example .env

# Open .env and add your key:
OPENAI_API_KEY=sk-your-key-here
```

### Step 5: Run the server
```bash
python -m uvicorn app.main:app --reload
```

### Step 6: Open browser
```
http://localhost:8000
```

## 📖 How to Use
1. Enter any website URL (e.g. https://en.wikipedia.org/wiki/Python)
2. Click **"Load Website"** — waits while it scrapes + stores
3. Type your question
4. Click **"Ask"** — AI answers from that website!

## 📁 Project Structure
```
webrag/
├── app/
│   ├── main.py        ← FastAPI routes
│   ├── ingestion.py   ← Scraping + chunking
│   ├── embeddings.py  ← ChromaDB vector storage
│   └── retriever.py   ← Search + LLM answer
├── frontend/
│   └── index.html     ← UI
├── data/
│   └── chroma_db/     ← Auto-created vector DB
├── .env.example
├── requirements.txt
└── README.md
```

## 🔑 Get OpenAI API Key
1. Go to https://platform.openai.com
2. Sign up / Login
3. Go to API Keys → Create new key
4. Paste in your `.env` file
