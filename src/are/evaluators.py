import json
import re
from typing import Any, Callable

Evaluator = Callable[[Any, Any], tuple[bool, float]]

def exact_match(actual: Any, expected: Any) -> tuple[bool, float]:
    ok = actual == expected
    return ok, 1.0 if ok else 0.0

def contains(actual: Any, expected: Any) -> tuple[bool, float]:
    ok = str(expected) in str(actual)
    return ok, 1.0 if ok else 0.0

def regex_match(actual: Any, expected: Any) -> tuple[bool, float]:
    ok = re.search(str(expected), str(actual)) is not None
    return ok, 1.0 if ok else 0.0

def json_valid(actual: Any, expected: Any = None) -> tuple[bool, float]:
    try:
        if isinstance(actual, str):
            json.loads(actual)
        elif not isinstance(actual, (dict, list)):
            return False, 0.0
        return True, 1.0
    except (ValueError, TypeError):
        return False, 0.0

EVALUATORS: dict[str, Evaluator] = {
    "exact_match": exact_match,
    "contains": contains,
    "regex": regex_match,
    "json_valid": json_valid,
}

def evaluate(name: str, actual: Any, expected: Any) -> tuple[bool, float]:
    try:
        evaluator = EVALUATORS[name]
    except KeyError as exc:
        raise ValueError(f"Unknown evaluator: {name}") from exc
    return evaluator(actual, expected)
