import json
import typer
from .engine import ReliabilityEngine
from .models import EvaluationCase

app = typer.Typer(help="Agent Reliability Engine command line")

@app.command()
def demo():
    """Run a small local evaluation demo."""
    engine = ReliabilityEngine()
    cases = [
        EvaluationCase(name="echo-pass", input="hello", expected="hello"),
        EvaluationCase(name="echo-fail", input="hello", expected="goodbye"),
    ]
    results = engine.run_suite(lambda x: x, cases)
    typer.echo(json.dumps([r.model_dump(mode="json") for r in results], indent=2))
