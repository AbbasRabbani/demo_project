from fastapi import FastAPI, HTTPException
from app.models import QueryRequest, QueryResponse
from app.agent import run_agent

app = FastAPI(title="Agentic Analytics Demo", version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/query", response_model=QueryResponse)
def query(request: QueryRequest):
    try:
        return run_agent(request.question, request.dataset, request.max_steps)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
