from datetime import datetime, timezone
from typing import Any
from pydantic import BaseModel, Field

def utc_now() -> datetime:
    return datetime.now(timezone.utc)

class EvaluationCase(BaseModel):
    name: str
    input: Any = None
    expected: Any = None
    evaluator: str = "exact_match"
    metadata: dict[str, Any] = Field(default_factory=dict)

class EvaluationResult(BaseModel):
    id: str
    case_name: str
    passed: bool
    score: float
    output: Any = None
    expected: Any = None
    error: str | None = None
    duration_ms: float
    created_at: datetime = Field(default_factory=utc_now)
    metadata: dict[str, Any] = Field(default_factory=dict)
