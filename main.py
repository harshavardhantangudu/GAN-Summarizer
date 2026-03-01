from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from transformers import pipeline
from database import engine, SessionLocal
from models import Summary
from sqlalchemy.orm import Session
import models
import warnings

warnings.filterwarnings("ignore")

app = FastAPI()

# Create tables using correct Base from models
models.Base.metadata.create_all(bind=engine)

# Load summarization model
summarizer = pipeline("summarization", model="t5-small")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


class TextInput(BaseModel):
    text: str


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/summarize")
def summarize(data: TextInput):
    text = data.text[:1000]

    result = summarizer(text, max_length=150, min_length=40, do_sample=False)
    summary_text = result[0]['summary_text']

    db: Session = SessionLocal()
    new_entry = Summary(
        original_text=text,
        generated_summary=summary_text
    )
    db.add(new_entry)
    db.commit()
    db.close()

    return {"summary": summary_text}