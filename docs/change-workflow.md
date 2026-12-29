> **Audience**: People directing, implementing, and reviewing AI-assisted changes.
> **Source of truth for**: A contract-driven workflow for a bounded change.

# Working through a change

Consider the illustrative reporting-tool request: add an option to show
categories with no matching rows. The implementation looks small, but the
meaning of "empty" affects behavior, tests, and the user guide.

## Establish the existing contract

Read the relevant behavior description, implementation, tests, and prior
decisions. Identify what the change must preserve. Before creating a new path,
check whether an existing mechanism already supports part of the task.

For this example, clarify whether the option uses a supplied category list,
how empty categories appear, and what happens when the option is omitted.
Resolve choices that materially affect the result with the person requesting
the change. Keep unrelated behavior outside the change.

## Make acceptance concrete

Write a short behavior specification or update the existing one. For a small
change, a focused section may be sufficient. Include normal cases, relevant
edge cases, compatibility, and how errors should be reported.

An illustrative acceptance table might be:

| Situation | Expected behavior |
|---|---|
| Option omitted | Preserve the existing category-selection behavior |
| Option enabled and category list supplied | Include listed categories with no matching rows |
| Option enabled but required list missing | Report the missing input clearly |

The actual expected results belong to the project. This table illustrates the
questions to settle, not a required design for reporting tools.

## Connect the contract to verification

Translate the changed behaviors into checks that would fail without the
intended change. Include the case that protects existing behavior. Use the
project's existing test mechanisms, with additional tests proportionate to the
change.

For an existing feature, preserve established contracts while extending them.
A newly written specification and matching tests can still describe a
regression if earlier requirements were overlooked.

Check that each new test can fail. Run it against the code before the change
and confirm that it fails, then confirm that it passes afterward. A test that
passes both times checks nothing about the change. Tests should exercise the
behavior; a test that only searches the output for a keyword can pass without
the feature working. When a task comes with a reference solution, apply it and
run the tests before using it to judge other work.

## Implement and update related material

Use existing naming and error-handling conventions. Follow the relevant
[file-dependency records](repo-management/file-dependencies.md) to identify
related tests, documentation, and derived outputs. Record significant design
decisions with their reasons and the alternatives considered.

## Verify the requested outcome

Run the relevant checks and inspect the feature through its actual entry
point. For the reporting option, a helper test alone does not establish that
the user-facing path passes the option correctly.

Read the user guide from the reader's perspective as well. A passing test does
not establish that someone can discover and use the feature. State what was
checked, what changed, and what remains unresolved. If required validation is
blocked, explain the gap instead of presenting it as completed work.
[Verifying agent work](verifying-agent-work.md) lists common ways reported work
falls short and the evidence that catches each one.
