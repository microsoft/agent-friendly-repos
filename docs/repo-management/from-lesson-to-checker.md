> **Audience**: Maintainers deciding how to prevent a mistake from recurring.
> **Source of truth for**: When and how to turn a recorded lesson into an automated check.

# Turn recurring lessons into checks

In an illustrative project, the reporting tool's reference page is generated
from option definitions. The pitfall catalog has an entry: "Do not edit the
generated reference page; change the option definitions and regenerate." The
assistant instructions repeat the rule. Over two months, three separate
changes still edit the page directly. Each time, the next regeneration erases
the fix.

The rule was written down and linked. It was skipped anyway because nothing
stopped the change. A twenty-line check that fails when a generated file
differs from a fresh regeneration would have caught all three.

## Use an escalation ladder

Each step costs more to build and is harder to ignore.

| Step | Form | Suited to |
|---|---|---|
| 1 | Pitfall catalog entry | A first occurrence, or a lesson that needs judgment |
| 2 | Rule in the assistant entry point or scoped instructions | A lesson that applies broadly and is easy to state |
| 3 | Script a contributor can run | A mistake that is mechanical to detect |
| 4 | Check in the test suite or continuous integration | A mistake that recurs after step 3 or is costly when missed |

Move a lesson up the ladder when it recurs after being recorded, especially
when an assistant repeats it across separate sessions. Instructions guide
behavior; checks enforce it.

## Decide whether a check is worth building

A lesson is a good candidate when:

- It has recurred at least once after being written down.
- A program can detect it with few false alarms.
- A miss is costly: lost work, a wrong published number, or a broken contract.

Lessons that need judgment, such as whether an explanation is clear, usually
stay as catalog entries or review checklist items.

## Build small, specific checks

A useful check does one thing, explains its failure in terms of the original
lesson, and points to the fix. For example:

```text
docs/reference.md differs from a fresh regeneration.
This file is generated from src/options.yml. Edit that file and run the
regeneration procedure in docs/development.md.
```

Keep the check close to the lesson: link the catalog entry from the check's
message or help text, and record in the catalog entry that the check exists.

## Example checks

The [example checkers](../../examples/checkers/README.md) are short,
dependency-free illustrations of checks described in this handbook:

| Check | Prevents |
|---|---|
| Spec reference checker | Section and scenario references that point nowhere ([specifications](../specs-that-stand-alone.md)) |
| Generated-file checker | Direct edits to generated files ([generated content](generated-content.md)) |
| Results claim checker | Numbers in prose that are absent from the results manifest ([results and claims](results-and-claims.md)) |
| Freshness checker | Results whose inputs changed after they were produced ([results and claims](results-and-claims.md)) |

Adapt them to the project's conventions, or treat them as specifications for
checks written in the project's own language and test framework.

## Keep the checks honest

A check that always passes protects nothing. When adding one, show that it
fails on an example of the original mistake and passes on correct input.
Review checks when the system changes, and retire ones whose lesson no longer
applies, with a note in the [pitfall catalog](learning-from-mistakes.md).
