import os
from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from backend.retrieval import answer_portfolio
from fastapi.middleware.cors import CORSMiddleware
from backend.vector_store import restore_portfolio_index

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

frontend_origin = os.getenv("FRONTEND_ORIGIN", "http://127.0.0.1:5500")

restore_portfolio_index()
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=[frontend_origin],
    allow_methods=["POST"],
    allow_headers=["Content-Type"],
)
class QuestionRequest(BaseModel):
    question: str

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/ask")
def ask_portfolio(request: QuestionRequest):
    question = request.question.strip()
    if question == "":
        raise HTTPException(status_code=400, detail="Please enter a question.")
    return answer_portfolio(question)

