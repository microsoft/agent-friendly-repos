> **Audience**: Maintainers organizing context for human and AI contributors.
> **Source of truth for**: Documentation responsibilities, navigation, and authority.

# Repository structure

Suppose the reporting tool's README, development guide, and assistant
instructions each explain what an empty category means. An edit changes one
explanation and leaves the others behind. A contributor now has competing
answers to the same question.

Give that behavior one authoritative home. Other documents should link to it
and explain why it matters for their readers.

## Give each document a job

The names below are examples. Preserve useful project conventions rather than
renaming files solely to match this table.

| Document | Responsibility |
|---|---|
| README | Purpose, audience, and paths into the project |
| Assistant entry point | Short, tool-appropriate orientation and links to development guidance |
| Development guide | Verified setup, build, test, and review procedures |
| Component overview | Responsibilities, relationships, and links to implementation and contracts |
| Behavior specification | Inputs, outputs, failure handling, compatibility, and acceptance examples |
| Design history | Decisions, reasons, alternatives considered, and when they apply |
| Plans | Proposed work, open questions, and incomplete changes |
| Cookbook or maintenance notes | Operational problems, diagnosis, and ways to recognize recurrence |

An assistant entry point should contain information needed across tasks and
links to more specific guidance. Tool-specific discovery and instruction
precedence vary; verify the behavior of the tools the project supports.
Where scoped instructions are available, keep component-specific rules near
the relevant area rather than loading them for unrelated work.

This handbook describes those mechanisms without distributing active assistant
instruction files or runnable skills.

## Make authority and status visible

A document's opening should say who it serves and what topic it owns. Mark
proposals, accepted decisions, historical notes, and generated content clearly.
A plan to change behavior should not silently override the current contract.

When documents disagree, investigate the contract, implementation, tests, and
relevant decisions together. Record the resolution and its implications.
Existing code is evidence of current behavior; a specification describes the
intended behavior. A disagreement requires attention to both.

## Organize for retrieval

Use recognizable component and task names in headings. Link directly to the
page or section needed for the task. Add an index when a collection becomes
hard to navigate, and retire stale instructions when their replacement is
accepted.

For a multi-project repository, give each project a clear entry point and
ownership boundary. Shared practices can live at the repository level while
project-specific commands and contracts stay with the project.

Keep the structure proportionate to the work. The
[starting exercise](getting-started.md) can reveal whether a missing document,
a missing link, or an outdated explanation is the actual obstacle.
