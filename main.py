# main.py
from fastapi import FastAPI
from pydantic import BaseModel
from model import run_multi_agent_pipeline
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="AI Content Reviewer API")

# Allow CORS for Streamlit frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ContentData(BaseModel):
    title: str
    script: str
    reference: str = ""
    tags: str = ""
    description: str = ""

@app.post("/review")
def review_content(data: ContentData):
    results = run_multi_agent_pipeline(data.dict())
    return results

@app.get("/")
def read_root():
    return {"message": "AI Content Reviewer API is running!"}
