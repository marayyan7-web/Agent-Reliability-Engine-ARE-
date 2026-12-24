from are.engine import ReliabilityEngine
from are.models import EvaluationCase
from are.store import ResultStore

def test_exact_match_passes(tmp_path):
    engine = ReliabilityEngine(ResultStore(str(tmp_path / "test.db")))
    result = engine.run_case(lambda x: x.upper(), EvaluationCase(
        name="uppercase", input="hello", expected="HELLO"
    ))
    assert result.passed is True
    assert result.score == 1.0

def test_agent_exception_is_recorded(tmp_path):
    def broken(_):
        raise RuntimeError("boom")
    engine = ReliabilityEngine(ResultStore(str(tmp_path / "test.db")))
    result = engine.run_case(broken, EvaluationCase(name="broken", input=None))
    assert result.passed is False
    assert "RuntimeError" in result.error

def test_contains_evaluator(tmp_path):
    engine = ReliabilityEngine(ResultStore(str(tmp_path / "test.db")))
    result = engine.run_case(lambda _: "the answer is 42", EvaluationCase(
        name="contains", input=None, expected="42", evaluator="contains"
    ))
    assert result.passed is True
