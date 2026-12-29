"""Fail when a committed generated file differs from a fresh regeneration.

Illustrative example for the agent-friendly-repos handbook. Standard library only.

The manifest is a JSON list of entries:
  [{"output": "docs/reference.md",
    "command": ["python", "tools/make_reference.py", "--out", "{tmp}"],
    "source": "src/options.yml"}]
Each command writes its output to the path substituted for {tmp}. The check
compares that fresh output with the committed file.

Usage: python check_generated_edits.py generated.json
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path


def check(manifest_path: str) -> list[str]:
    root = Path(manifest_path).resolve().parent
    entries = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    problems = []
    for entry in entries:
        committed = root / entry["output"]
        source = entry["source"]
        if not committed.exists():
            problems.append(f"{entry['output']} is missing; regenerate it from {source}.")
            continue
        with tempfile.TemporaryDirectory() as tmpdir:
            fresh = Path(tmpdir) / committed.name
            command = [part.replace("{tmp}", str(fresh)) for part in entry["command"]]
            result = subprocess.run(command, cwd=root, check=False)
            if result.returncode != 0 or not fresh.exists():
                problems.append(
                    f"{entry['output']}: regeneration command failed or wrote no output "
                    f"(exit status {result.returncode})."
                )
            elif fresh.read_bytes() != committed.read_bytes():
                problems.append(
                    f"{entry['output']} differs from a fresh regeneration. "
                    f"This file is generated from {source}; edit that file "
                    f"and regenerate instead of editing the output."
                )
    return problems


def main(argv: list[str]) -> int:
    problems = check(argv[0])
    for problem in problems:
        print(problem)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
