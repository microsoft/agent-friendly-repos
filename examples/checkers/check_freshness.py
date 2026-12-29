"""List results whose recorded input fingerprints no longer match the inputs.

Illustrative example for the agent-friendly-repos handbook. Standard library only.

Each result has a provenance file (JSON) recording the SHA-256 of every input:
  {"result": "results/accuracy.json",
   "inputs": {"data/samples.csv": "<sha256>", "prompts/label.txt": "<sha256>"}}
Paths are relative to the root directory, which defaults to the current
directory and can be set with --root.

Usage: python check_freshness.py [--root DIR] provenance/*.json
"""
import hashlib
import json
import sys
from pathlib import Path


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def stale_inputs(provenance_path: str, root: str = ".") -> list[str]:
    record = json.loads(Path(provenance_path).read_text(encoding="utf-8"))
    problems = []
    for name, recorded in record["inputs"].items():
        current = Path(root) / name
        if not current.exists():
            problems.append(f"{record['result']}: input {name} is missing")
        elif sha256(current) != recorded:
            problems.append(f"{record['result']}: input {name} changed since the result was produced")
    return problems


def main(argv: list[str]) -> int:
    root = "."
    if argv[:1] == ["--root"]:
        root, argv = argv[1], argv[2:]
    problems = [p for path in argv for p in stale_inputs(path, root)]
    for problem in problems:
        print(problem)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
