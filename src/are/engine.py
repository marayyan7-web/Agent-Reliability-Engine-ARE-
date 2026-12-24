import time
import uuid
from collections.abc import Callable
from typing import Any
from .evaluators import evaluate
from .models import EvaluationCase, EvaluationResult
from .store import ResultStore

class ReliabilityEngine:
    def __init__(self, store: ResultStore | None = None):
        self.store = store or ResultStore()

    def run_case(self, agent: Callable[[Any], Any], case: EvaluationCase) -> EvaluationResult:
        start = time.perf_counter()
        output, error = None, None
        try:
            output = agent(case.input)
            passed, score = evaluate(case.evaluator, output, case.expected)
        except Exception as exc:
            passed, score, error = False, 0.0, f"{type(exc).__name__}: {exc}"
        result = EvaluationResult(
            id=str(uuid.uuid4()), case_name=case.name, passed=passed, score=score,
            output=output, expected=case.expected, error=error,
            duration_ms=(time.perf_counter() - start) * 1000,
            metadata=case.metadata,
        )
        self.store.add(result)
        return result

    def run_suite(self, agent: Callable[[Any], Any], cases: list[EvaluationCase]) -> list[EvaluationResult]:
        return [self.run_case(agent, case) for case in cases]
