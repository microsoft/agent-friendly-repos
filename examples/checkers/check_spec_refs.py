"""Check that section and scenario references in Markdown specifications resolve.

Illustrative example for the agent-friendly-repos handbook. Standard library only.

A reference is either "§<number>" (for example §4.2), which must match a heading
that begins with that number, or a scenario identifier such as "S-12", which
must be defined by a heading or table row that starts with it.

Usage: python check_spec_refs.py SPEC.md [SPEC.md ...]
Exit status 1 lists every unresolved reference.
"""
import re
import sys
from pathlib import Path

HEADING = re.compile(r"^#+\s+(?:§)?(\d+(?:\.\d+)*)\b", re.MULTILINE)
SECTION_REF = re.compile(r"§(\d+(?:\.\d+)*)")
SCENARIO_DEF = re.compile(r"^(?:#+\s+|\|\s*)(S-\d+)\b", re.MULTILINE)
SCENARIO_REF = re.compile(r"\b(S-\d+)\b")


def unresolved(text: str) -> list[str]:
    sections = set(HEADING.findall(text))
    scenarios = set(SCENARIO_DEF.findall(text))
    problems = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        for ref in SECTION_REF.findall(line):
            if ref not in sections:
                problems.append(f"line {lineno}: §{ref} has no matching section heading")
        for ref in SCENARIO_REF.findall(line):
            if ref not in scenarios:
                problems.append(f"line {lineno}: {ref} is not defined")
    return problems


def main(paths: list[str]) -> int:
    failed = False
    for path in paths:
        for problem in unresolved(Path(path).read_text(encoding="utf-8")):
            print(f"{path}: {problem}")
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
