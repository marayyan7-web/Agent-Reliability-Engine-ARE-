from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from .engine import ReliabilityEngine
from .models import EvaluationCase
from .store import ResultStore

app = FastAPI(title="Agent Reliability Engine", version="0.2.0")
store = ResultStore()
engine = ReliabilityEngine(store)

class RunRequest(BaseModel):
    case: EvaluationCase
    agent: str = "echo"

def demo_agent(value):
    return value

@app.get("/health")
def health():
    return {"status": "ok", "service": "are", "version": "0.2.0"}

@app.post("/api/v1/evaluations")
def run_evaluation(request: RunRequest):
    if request.agent != "echo":
        raise HTTPException(status_code=400, detail="Only the built-in echo demo agent is enabled.")
    return engine.run_case(demo_agent, request.case).model_dump(mode="json")

@app.get("/api/v1/results")
def get_results(limit: int = Query(default=100, ge=1, le=500)):
    return store.list(limit)
