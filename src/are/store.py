import json
import sqlite3
from pathlib import Path
from typing import Any
from .models import EvaluationResult

class ResultStore:
    def __init__(self, path: str = "are.db"):
        self.path = str(path)
        Path(self.path).parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as conn:
            conn.execute('''CREATE TABLE IF NOT EXISTS results (
                id TEXT PRIMARY KEY, case_name TEXT NOT NULL, passed INTEGER NOT NULL,
                score REAL NOT NULL, output TEXT, expected TEXT, error TEXT,
                duration_ms REAL NOT NULL, created_at TEXT NOT NULL, metadata TEXT NOT NULL
            )''')

    def _connect(self):
        return sqlite3.connect(self.path)

    @staticmethod
    def _dump(value: Any) -> str:
        return json.dumps(value, default=str)

    def add(self, result: EvaluationResult) -> None:
        with self._connect() as conn:
            conn.execute(
                "INSERT OR REPLACE INTO results VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (result.id, result.case_name, int(result.passed), result.score,
                 self._dump(result.output), self._dump(result.expected), result.error,
                 result.duration_ms, result.created_at.isoformat(), self._dump(result.metadata))
            )

    def list(self, limit: int = 100) -> list[dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT id, case_name, passed, score, output, expected, error, duration_ms, created_at, metadata "
                "FROM results ORDER BY created_at DESC LIMIT ?", (limit,)
            ).fetchall()
        keys = ["id", "case_name", "passed", "score", "output", "expected", "error",
                "duration_ms", "created_at", "metadata"]
        items = [dict(zip(keys, row)) for row in rows]
        for item in items:
            item["passed"] = bool(item["passed"])
            for key in ("output", "expected", "metadata"):
                item[key] = json.loads(item[key]) if item[key] else None
        return items
