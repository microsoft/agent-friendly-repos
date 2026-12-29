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

When several sessions or people work in one repository at the same time, give
each its own working copy (for example, a separate `git worktree`). An
assistant cleaning up its own changes can otherwise discard someone else's
uncommitted work. If a repository needs different credentials for different
remotes, record which identity pushes where.

## Keep a checkpoint during long work

Long sessions lose detail as their context fills. Keep a short checkpoint file
that the session updates as it works:

| Section | Illustrative content |
|---|---|
| Goal and acceptance criteria | Empty-category option; the three cases in the behavior table |
| Established facts | Options reach the report builder through `cli.py` |
| Decisions and rejected approaches | Rejected inferring categories from data; the list must be supplied |
| Progress | Spec and tests done; entry point in progress |
| Next action | Pass the option from `cli.py` to the report builder |

A new session reads the checkpoint first and continues from it. A script that
records the branch, uncommitted changes, open tasks, and the checkpoint at the
end of a session makes the handoff below quick to produce.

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
