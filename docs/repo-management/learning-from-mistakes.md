> **Audience**: Teams turning review findings into reusable development guidance.
> **Source of truth for**: Evidence-backed lessons, recurrence checks, and evaluation limits.

# Make corrections available to the next contributor

In a fictional review, an assistant adds the reporting option to a helper but
does not pass it through the user-facing entry point. The helper test passes;
the feature remains unavailable to users.

The immediate fix needs an integration check. The reusable lesson is broader:
when behavior crosses a component boundary, verify the path the user actually
uses. Record both the local fix and that broader recurrence trigger.

## Keep a small pitfall catalog

A pitfall catalog is a maintained list of mistakes worth checking for before
similar work. Give entries stable identifiers so plans, reviews, and tests can
refer to the same lesson.

| Entry field | Purpose |
|---|---|
| Trigger | Identify the kind of change that makes the lesson relevant |
| Observed problem | Describe the failure and its evidence |
| Cause | Explain the supported diagnosis; label uncertainty |
| Contract to preserve | Link the intended behavior and relevant decisions |
| Prevention | Identify what should be read, reused, or checked |
| Regression example | Describe a case that would expose recurrence |
| Status | Separate a proposed correction, an implemented fix, and remaining gaps |

Keep evidence appropriate for the audience. A public lesson can use a newly
written example when the original records cannot be shared. Label the example
as illustrative and avoid implying that it is a published incident report.

## Connect the lesson to the work

Link relevant entries from development guidance or review checklists. During
planning, identify applicable triggers and the checks that preserve the
established contract. A catalog entry becomes useful when the next contributor
encounters it before repeating the mistake.

Review entries as the system changes. A resolved implementation bug may still
need a regression check. An obsolete entry can retain its historical context
while being removed from the active checklist.

When an entry recurs after it was recorded, consider turning it into an
automated check. [From lesson to checker](from-lesson-to-checker.md) describes
the steps from catalog entry to continuous-integration gate.

## Generalize the lesson

A fix that works for the example at hand may not work for the next one. Before
accepting a lesson, ask whether it depends on one data set, one repository, or
one set of inputs. Rules tuned to a single collection, or hard-coded lists of
cases, often fail on the next collection. Test the lesson on a different
example before recording it as general.

Record experiments that failed as well as those that succeeded. A failed
approach, with the reason it failed, saves the next contributor from trying it
again.

## Evaluate improvements with evidence

For generated findings, retain the review criteria and reasons behind accepted,
rejected, uncertain, and missed cases. Group recurring problems by their
supported causes before choosing an intervention.

Use development examples to improve the process, and separate evaluation
examples to assess it. Rechecking the same examples used to tune a prompt or
rule demonstrates a local correction; it does not establish performance on
unseen work. Where outcomes vary between runs, define the repetition and
classification procedure before interpreting comparisons.

Describe the tested scope, unresolved cases, and important differences between
versions. An assistant's self-assessment can be review input, but it does not
replace independent evidence of correctness.
[Experiments with agents](../experiments-with-agents.md) covers planning and
reporting such evaluations in more detail.
