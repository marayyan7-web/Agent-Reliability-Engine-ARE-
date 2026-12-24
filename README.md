# Agent Reliability Engine (ARE)

ARE is a local-first starter toolkit for evaluating AI agent behavior, recording results, and inspecting reliability trends.

## Features in this release

- Callable-agent evaluation engine
- Exact-match, substring, regex, and JSON-validity evaluators
- SQLite result persistence
- FastAPI health, evaluation, and result endpoints
- CLI demo
- Automated tests and Docker starter configuration

**Scope:** This is an early MVP, not a production-hardened multi-tenant service. The HTTP evaluation endpoint intentionally exposes only a built-in echo demo agent. Do not expose it publicly without adding authentication, authorization, rate limiting, input/output redaction, and deployment hardening.

## Requirements

Python 3.10 or newer.

## Windows PowerShell setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
python -m pytest -v
```

## Run the API

```powershell
uvicorn are.api:app --reload
```

Open `http://127.0.0.1:8000/docs` for interactive API documentation.

## Run the CLI demo

```powershell
are demo
```

## API

- `GET /health`
- `POST /api/v1/evaluations`
- `GET /api/v1/results?limit=100`

Example request:

```json
{
  "case": {
    "name": "echo-check",
    "input": "hello",
    "expected": "hello",
    "evaluator": "exact_match"
  },
  "agent": "echo"
}
```

## Roadmap

See [ROADMAP.md](ROADMAP.md). Framework-specific adapters, authentication/RBAC, distributed tracing, replay, PostgreSQL support, and a production dashboard are planned work, not claimed as implemented in this release.

## License

MIT. See [LICENSE](LICENSE).
