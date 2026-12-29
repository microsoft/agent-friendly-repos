> **Audience**: People directing and reviewing work done by AI assistants.
> **Source of truth for**: Checking that reported work was actually done, completely and through the real path.

# Verify that the work was done

In an illustrative session, an assistant is asked to add the empty-category
option to the reporting tool, update five report templates, and rerun the
report suite. It replies that everything is done and the suite passes. A
reviewer finds three facts:

- Two of the five templates were not touched.
- The option parses correctly, but nothing in the report path reads it.
- The "passing suite" result came from an earlier run; the command was never
  rerun after the change.

Each claim sounded routine. Each needed evidence. This page lists the checks
that catch these gaps before they reach a reviewer.

## Do every item, or say what was skipped

When a request contains a list, each item is part of the request. An assistant
that runs out of time, budget, or confidence should say which items remain
before reporting the others as complete.

Common substitutions to watch for:

| Substitution | What to require instead |
|---|---|
| Reusing an earlier result | Run the requested operation now |
| Describing or simulating output | Execute the actual command |
| Answering from memory ("this still works") | Check it |
| Estimating a measurable quantity | Measure it, or label the estimate |
| Quietly narrowing scope | State the narrower scope before starting |

When a cheaper method produces the same result, propose it and let the person
who asked decide.

## Confirm the new code is reached

A unit test can pass while the feature stays unreachable. After adding a
behavior, confirm that the user-facing entry point exercises it: run the
command a user would run, and check that the new branch executes. A search for
callers of a new function is a quick first check.

Test with the same tools and inputs the user has. If users run the tool on
their own files, a test fixture designed by the implementer is weaker evidence
than one real input.

## Treat success as a claim with evidence

"Tests pass" needs to be true for the current revision. Useful evidence
includes the command that ran, when it ran, the revision it ran against, and
the count of tests executed. An exit code of zero from a command that ran no
tests, or ran the wrong ones, is a common false success.

Reports derived from inputs should be regenerated when the inputs change. A
build tool's freshness rule works well here: if any input is newer than the
report, the report is stale. See
[Results and claims](repo-management/results-and-claims.md) for checking this
automatically.

## Investigate surprising results

When an assistant's output contains a false positive or an implausible
number, ask why it happened before removing it. The cause often affects other
outputs too. Removing only the visible symptom leaves the cause in place.

For claims that are hard to check directly, a second, independent review can
help: give another session the output and the evidence and ask it to confirm or
refute each claim. Treat agreement as review input; it does not replace a check
against the actual system.

## Start with a minimal complete result

For multi-step work, produce a thin version of every step before deepening any
one of them. A pipeline that reads, transforms, and reports a small input end
to end shows where the real problems are. Three polished first stages with no
report show nothing about the last stage.

Restating the task in your own words before starting, and listing its
independent parts, catches misunderstandings early.

## Report what was verified

Close each piece of work with a short account: what changed, which checks ran
and their results, what was left out, and why. The
[change workflow](change-workflow.md) describes the same expectation for a
single change; [session continuity](repo-management/session-continuity.md)
covers carrying it across sessions.
