# Architecture

`EvaluationCase` describes an input, expected output, evaluator, and metadata.
`ReliabilityEngine` invokes a callable agent, evaluates its output, measures duration,
captures exceptions, and persists an `EvaluationResult` through `ResultStore`.
The FastAPI layer exposes a deliberately restricted echo demonstration endpoint.
The CLI provides a local demonstration.

The current storage implementation uses SQLite. The interfaces are intentionally small
so later releases can introduce SQLAlchemy/PostgreSQL, async execution, adapters, tracing,
and multi-tenant authorization without changing the evaluation model.
