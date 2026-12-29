> **Audience**: Maintainers responsible for keeping repository guidance useful.
> **Source of truth for**: Navigation across the repository-management notes.

# Repository-management notes

Repository guidance needs maintenance alongside the software it describes.
These notes address practical questions that arise as people, assistants, and
generated outputs interact.

| Situation | Note |
|---|---|
| A component changed, but related tests or documentation were overlooked | [File dependencies](file-dependencies.md) |
| A generated result is stale, unexplained, or overwritten by the next run | [Generated content](generated-content.md) |
| A corrected mistake appears again in a later change | [Learning from mistakes](learning-from-mistakes.md) |
| A new session cannot tell what was done or what remains open | [Session continuity](session-continuity.md) |
| A published number no longer matches the data, or a result is stale or incomplete | [Results and claims](results-and-claims.md) |
| A recorded lesson keeps being ignored | [From lesson to checker](from-lesson-to-checker.md) |
| Internal work is about to be published | [Public release](public-release.md) |

For the illustrative reporting tool, adding an option starts in the
[change workflow](../change-workflow.md). Dependency records identify the
related guide and tests. If the guide includes generated reference material,
its source and regeneration procedure identify the durable edit. A discovered
failure can become a regression example, and a handoff records unfinished work.

Adopt the notes that answer a current maintenance problem. The
[adoption checklist](../adoption-checklist.md) provides a way to review the
connections without requiring a particular automation system.
