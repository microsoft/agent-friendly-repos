"""Fail when a number in prose does not appear in the results manifest.

Illustrative example for the agent-friendly-repos handbook. Standard library only.

The manifest is a JSON object whose leaf values include the published numbers.
The allowlist is a JSON object mapping a literal token to the reason it is
allowed (for example {"2026": "year"}).
A statistic-shaped token is a percentage (94%, 94.1%) or a decimal (0.83).
Percentages match a manifest value equal to the number or to the number / 100.

Usage: python check_results_claims.py results.json allowlist.json DOC.md [DOC.md ...]
"""
import json
import re
import sys
from pathlib import Path

STATISTIC = re.compile(r"(?<![\w.])(\d+(?:\.\d+)?%|\d+\.\d+)(?!\w|\.\d)")


def manifest_values(node) -> set[float]:
    if isinstance(node, dict):
        return set().union(*(manifest_values(v) for v in node.values())) if node else set()
    if isinstance(node, list):
        return set().union(*(manifest_values(v) for v in node)) if node else set()
    if isinstance(node, (int, float)) and not isinstance(node, bool):
        return {float(node)}
    return set()


def supported(token: str, values: set[float]) -> bool:
    is_percent = token.endswith("%")
    digits = token.rstrip("%")
    number = float(digits)
    tolerance = 0.5 * 10 ** -(len(digits.split(".")[1]) if "." in digits else 0)
    for value in values:
        if abs(value - number) <= tolerance:
            return True
        if is_percent and abs(value * 100 - number) <= tolerance:
            return True
    return False


def unsupported(text: str, values: set[float], allowlist: dict) -> list[str]:
    problems = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        for token in STATISTIC.findall(line):
            if token not in allowlist and not supported(token, values):
                problems.append(f"line {lineno}: {token} is not in the results manifest")
    return problems


def main(argv: list[str]) -> int:
    values = manifest_values(json.loads(Path(argv[0]).read_text(encoding="utf-8")))
    allowlist = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
    failed = False
    for path in argv[2:]:
        for problem in unsupported(Path(path).read_text(encoding="utf-8"), values, allowlist):
            print(f"{path}: {problem}")
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
