import os
from fastapi import FastAPI, UploadFile, File
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from dotenv import load_dotenv
import shutil

load_dotenv()

from rag import process_pdf, ask_question

app = FastAPI()

app.mount("/static", StaticFiles(directory="frontend"), name="static")

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

class QuestionRequest(BaseModel):
    question: str

@app.get("/")
def home():
    return FileResponse("frontend/index.html")

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    file_path = f"{UPLOAD_DIR}/{file.filename}"
    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    chunks = process_pdf(file_path)
    return {"message": f"PDF processed successfully", "chunks": chunks}

@app.post("/ask")
async def ask(request: QuestionRequest):
    answer = ask_question(request.question)
    return {"answer": answer}