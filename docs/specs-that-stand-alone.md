> **Audience**: Authors of specifications that people or assistants will implement.
> **Source of truth for**: Testing a specification by independent implementation, and keeping it internally consistent.

# Write specifications that stand alone

Suppose the reporting tool's export format has a written specification, and
the team wants other tools to produce compatible files. The authors read the
spec and find it clear. They also know the implementation, so they fill gaps
without noticing.

An illustrative test: give the specification, without the code, to a fresh
assistant session and ask it to build a working exporter. The rebuild finds
three problems in an afternoon:

- The spec requires an option to write output to a separate directory but
  never names the option. The rebuild invents `--output-dir`.
- One section says a missing `notes` field means "no notes"; an example file
  uses `notes: []` for the same case. The two readings disagree on whether an
  empty list is allowed.
- Reports can include other reports. The spec never says what happens when
  report A includes B and B includes A, so the rebuild loops forever.

None of these would appear in the original project's tests, because its
implementation already made each choice.

## Run a blind rebuild

1. Copy only what an outside implementer would receive: the specification,
   its examples, and any public schemas.
2. Start a new session with no access to the original code, history, or notes.
3. Ask it to implement the specification and to keep an ambiguity log: every
   place it had to guess, every conflict between prose and examples, and the
   choice it made.
4. Run the rebuild against the same acceptance examples as the original.
5. Fix the specification for each logged item. Repeat with a fresh session
   until a round produces no material entries.

Each round should start fresh. A session that saw the previous log has learned
the answers.

| Ambiguity log field | Example |
|---|---|
| Location | Section 4.2, output options |
| Problem | Option required but never named |
| Choice made | Used `--output-dir` |
| Suggested fix | Name the option in the spec and the usage example |

## Compare independent implementations

When two or three implementations exist, run them on the same inputs and
compare the outputs. Each difference is a bug in one implementation or a gap in
the specification. This often finds bugs in the original implementation as
well.

If the format has bindings in more than one language, run all of them on one
shared set of example files, and have each binding read the files the others
wrote. Reading another binding's output catches serialization differences that
comparing printed results misses.

## Keep references valid

Specifications refer to their own sections, numbered rules, and scenario
identifiers. After edits, some references point nowhere. A short check that
every reference resolves can run with the project's other tests; the
[example checkers](../examples/checkers/README.md) include one.

## Specify the hard cases explicitly

Blind rebuilds tend to stumble on the same kinds of questions. Answer them in
the specification before the first rebuild:

- Names of every option, file, and field an implementer must produce.
- Empty, missing, and null values, with an example of each.
- Precedence when two rules apply.
- Termination for anything recursive or cyclic.
- Ordering and rounding of output.

Link the specification's acceptance examples to tests as described in the
[change workflow](change-workflow.md). Record significant changes made because
of a rebuild in the project's design history.
