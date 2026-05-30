from dotenv import load_dotenv
load_dotenv()


from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from app.ingestion import ingest_url
from app.retriever import get_answer
import uvicorn

app = FastAPI(title="WebRAG - Intelligent Web Q&A")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="frontend"), name="static")

class URLRequest(BaseModel):
    url: str

class QuestionRequest(BaseModel):
    question: str
    url: str

@app.get("/")
def home():
    return FileResponse("frontend/index.html")

@app.post("/ingest")
def ingest(req: URLRequest):
    try:
        result = ingest_url(req.url)
        return {"status": "success", "message": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/ask")
def ask(req: QuestionRequest):
    try:
        answer = get_answer(req.question, req.url)
        return {"answer": answer}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
