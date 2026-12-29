"""Fail when a number in prose does not appear in the results manifest.

Illustrative example for the agent-friendly-repos handbook. Standard library only.

The manifest is a JSON object whose leaf values include the published numbers,
stored as fractions for percentages (0.912 for 91.2%).
The allowlist is a JSON object mapping a literal token to the reason it is
allowed (for example {"3.12": "Python version"}).

A statistic-shaped token is a percentage (94%, 91.2%) or a decimal (0.83),
with an optional leading minus sign. A percentage matches a manifest value
times 100; a decimal matches a manifest value. Both compare at the precision
written in the text. Fenced code blocks, inline code, and URLs are skipped.

Usage: python check_results_claims.py results.json allowlist.json DOC.md [DOC.md ...]
"""
import json
import re
import sys
from pathlib import Path

STATISTIC = re.compile(r"(?<![\w.,])([-\u2212]?\d+(?:\.\d+)?%|[-\u2212]?\d+\.\d+)(?!\w|\.\d)")
INLINE_CODE = re.compile(r"`[^`]*`")
URL = re.compile(r"\bhttps?://\S+")


def manifest_values(node) -> set[float]:
    if isinstance(node, dict):
        node = list(node.values())
    if isinstance(node, list):
        return set().union(set(), *(manifest_values(v) for v in node))
    if isinstance(node, (int, float)) and not isinstance(node, bool):
        return {float(node)}
    return set()


def supported(token: str, values: set[float]) -> bool:
    is_percent = token.endswith("%")
    digits = token.rstrip("%").replace("\u2212", "-")
    number = float(digits)
    decimals = len(digits.split(".")[1]) if "." in digits else 0
    tolerance = 0.5 * 10 ** -decimals
    scale = 100 if is_percent else 1
    return any(abs(value * scale - number) <= tolerance for value in values)


def prose_lines(text: str):
    in_fence = False
    for lineno, line in enumerate(text.splitlines(), start=1):
        if line.lstrip().startswith(("```", "~~~")):
            in_fence = not in_fence
            continue
        if not in_fence:
            yield lineno, URL.sub(" ", INLINE_CODE.sub(" ", line))


def unsupported(text: str, values: set[float], allowlist: dict) -> list[str]:
    problems = []
    for lineno, line in prose_lines(text):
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
