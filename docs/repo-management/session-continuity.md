> **Audience**: People returning to work or handing it to another contributor.
> **Source of truth for**: Session context, handoff contents, and durable decision capture.

# Preserve context between sessions

Suppose a contributor stops after adding the reporting option's behavior
description and tests. The implementation is unfinished. A useful handoff lets
the next contributor resume from that point without mistaking the draft for a
completed feature.

## Make the working context recognizable

Give terminal sessions, branches, and separate checkouts names that describe
their project or task. Before a consequential operation, confirm the repository,
branch, and intended destination. Keep unrelated work separate where practical.

Names help orientation; they do not prove that the loaded context or working
directory is correct. The handoff should identify those explicitly when they
matter.

## Leave a compact handoff

| Include | Illustrative content |
|---|---|
| Goal and scope | Add the empty-category option while preserving the default behavior |
| Working location | Repository, branch, and relevant checkout |
| Completed work | Behavior description updated and linked tests added |
| Verification | Which checks ran, their outcomes, and what remains untested |
| Unfinished work | Entry-point integration and user-guide update |
| Decisions | A link to the accepted behavior and its rationale |
| Next action | Connect the option through the actual user-facing path |
| Operational state | Relevant running tasks and how their owner should handle them |

Link to durable artifacts rather than reproducing the entire conversation.
Keep credentials and unnecessary personal or confidential data out of handoffs.
Respect the project's rules for storing and sharing operational information.

## Promote durable knowledge to its home

A handoff describes current work. Accepted behavior belongs in the relevant
contract; decision rationale belongs in design history; a reusable debugging
lesson belongs in maintenance notes or the
[pitfall catalog](learning-from-mistakes.md).

Before resuming, compare the handoff with the current repository and relevant
running tasks. Branches may have advanced, checks may have completed, and another
contributor may have changed the plan. Update the handoff when its account no
longer matches the work.
