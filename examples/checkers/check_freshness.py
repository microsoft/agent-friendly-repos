"""List results whose recorded input fingerprints no longer match the inputs.

Illustrative example for the agent-friendly-repos handbook. Standard library only.

Each result has a provenance file (JSON) recording the SHA-256 of every input:
  {"result": "results/accuracy.json",
   "inputs": {"data/samples.csv": "<sha256>", "prompts/label.txt": "<sha256>"}}
Paths are relative to the provenance file's directory.

Usage: python check_freshness.py provenance/*.json
"""
import hashlib
import json
import sys
from pathlib import Path


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def stale_inputs(provenance_path: str) -> list[str]:
    path = Path(provenance_path)
    record = json.loads(path.read_text(encoding="utf-8"))
    problems = []
    for name, recorded in record["inputs"].items():
        current = path.parent / name
        if not current.exists():
            problems.append(f"{record['result']}: input {name} is missing")
        elif sha256(current) != recorded:
            problems.append(f"{record['result']}: input {name} changed since the result was produced")
    return problems


def main(paths: list[str]) -> int:
    problems = [p for path in paths for p in stale_inputs(path)]
    for problem in problems:
        print(problem)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
