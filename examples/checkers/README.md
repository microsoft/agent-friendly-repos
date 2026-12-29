> **Audience**: Maintainers adapting automated checks described in the handbook.
> **Source of truth for**: The example checkers, their inputs, and how to run their tests.

# Example checkers

These short scripts illustrate checks described in the handbook. Each uses
only the Python standard library and does one thing. Copy and adapt them, or
treat them as specifications for checks in your project's own tools.
[Turn recurring lessons into checks](../../docs/repo-management/from-lesson-to-checker.md)
explains when a check is worth building.

| Script | Fails when | Handbook page |
|---|---|---|
| `check_spec_refs.py SPEC.md` | A `§4.2` or `S-12` reference has no matching section or scenario | [Specifications](../../docs/specs-that-stand-alone.md) |
| `check_generated_edits.py generated.json` | A committed generated file differs from a fresh regeneration | [Generated content](../../docs/repo-management/generated-content.md) |
| `check_results_claims.py results.json allowlist.json DOC.md` | A percentage or decimal in prose (outside code and URLs) is absent from the results manifest and the allowlist | [Results and claims](../../docs/repo-management/results-and-claims.md) |
| `check_freshness.py [--root DIR] provenance.json` | An input recorded in a result's provenance changed or disappeared | [Results and claims](../../docs/repo-management/results-and-claims.md) |

Each script's opening comment describes its input format. All exit with
status 1 and print one line per problem.

## Tests

Each test shows that its checker fails on an example of the mistake and passes
on correct input:

```text
python -m unittest discover -s examples/checkers/tests
```

## Limits

The checkers are deliberately small. The claim checker recognizes only
percentages and decimals, expects percentages stored as fractions in the
manifest, and compares at the precision written in the text. The reference checker recognizes one numbering style. Adjust the
patterns to your documents before relying on them.

## License

The code in this directory is licensed under the [MIT License](../../LICENSE-CODE).
