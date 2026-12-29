> **Audience**: Maintainers introducing these practices to an existing repository.
> **Source of truth for**: A small, task-based starting exercise.

# Getting started

Choose a bounded change that someone already needs. For example, a small CSV
reporting tool needs an option to show categories that have no matching rows.
This is an illustrative task used throughout the handbook.

Before changing the repository's organization, ask a contributor or assistant
to locate the component, its expected behavior, the relevant tests, and the
user-facing explanation. Record which answers were easy to find and which
required guesses. This gives the team a concrete starting point.

## Build a short route to the answers

Create or improve the repository's entry point so it links to the project's
development commands, component overview, and relevant conventions. Keep
details in their authoritative documents. The
[structure guide](repository-structure.md) describes the responsibilities of
those documents.

For the reporting task, the route might be:

| Question | Useful destination |
|---|---|
| Where does report generation live? | Component overview with a link to the implementation |
| What does an empty category mean? | Behavior contract with an example |
| Which checks cover it? | Tests linked to the behavior contract |
| What else changes with the option? | File-dependency record linking behavior, tests, and user guide |

Use existing documents where they already answer the question. A small project
may need only a README and a short development guide.

## Try the task and inspect the result

Follow the [change workflow](change-workflow.md). During review, inspect both
the change and the route the contributor used to understand it. A useful
outcome is a correct, verified change accompanied by an explanation the next
contributor can follow.

Record remaining uncertainty and any missing context. Treat one successful
task as an example, not evidence that the repository supports every task or
assistant equally well.

## Ask for a restatement and a thin first result

Before the assistant starts, ask it to restate the task and list its
independent parts. A wrong restatement costs one exchange to correct; a wrong
implementation costs much more.

For work with several steps, ask for a minimal version of every step before
any step is polished. A rough end-to-end result shows where the real problems
are. [Verifying agent work](verifying-agent-work.md) describes how to confirm
that each reported step was actually done.

## Expand where the work justifies it

Use the [adoption checklist](adoption-checklist.md) to choose the next gap.
If related files drift, add a dependency record. If the same mistake recurs,
add a lesson with a regression check. If sessions lose context, improve the
handoff. These maintenance practices are introduced in the
[repository-management notes](repo-management/README.md).
