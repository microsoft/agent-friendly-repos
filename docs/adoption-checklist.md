> **Audience**: Maintainers reviewing how well a repository supports a real task.
> **Source of truth for**: Task-based adoption questions and evidence to collect.

# Adoption checklist

Use this checklist with a concrete task, such as the
[illustrative reporting change](getting-started.md). Record the evidence or gap
for each applicable question. Choose improvements based on the task and the
project's needs; the checklist is not a certification or numerical score.

| Question | Evidence to inspect |
|---|---|
| Can a newcomer find the relevant component? | A path from the entry point to its overview and implementation |
| Can they identify the authoritative behavior? | A current contract with examples and clear status |
| Can they discover the supported development procedures? | Maintained setup and verification guidance appropriate to the task |
| Can they distinguish current behavior from proposed work? | Clearly marked plans, accepted decisions, and known gaps |
| Do related files stay consistent through a change? | Applicable dependency records and completed follow-up |
| Can a generated output be traced to maintained inputs? | Producer, input membership, and relevant versions |
| Will a correction survive regeneration? | An upstream fix or supported override, followed by verification |
| Are prior mistakes available before similar work? | Triggered lessons connected to regression examples |
| Can another session resume unfinished work? | A current handoff with verification and next actions |
| Can a reviewer verify the actual requested outcome? | Evidence from the relevant entry point and checks |
| Was every requested item done, or the gap stated? | A per-item account with the commands that ran and when |
| Can someone implement the specification without the code? | A blind rebuild and its resolved ambiguity log |
| Does every published number trace to recorded results? | A results manifest, claim check, and freshness check |
| Did experiments fix their plan before seeing results? | A dated plan, held-out data, and recorded exclusions and failures |
| Has a recurring lesson become a check? | A check that fails on the original mistake |
| Can the intended reader understand the result? | A reader walkthrough separate from technical correctness checks |
| Is public material built and checked separately from working files? | A release build with a forbidden-terms scan and checksums |

## Interpret the evidence carefully

Record the task, tool context, relevant repository revision, what was checked,
and unresolved uncertainty. If a practice was not exercised, mark it as
unassessed rather than claiming success.

Repeat the review on contrasting tasks before drawing broader conclusions.
For example, adding an option, correcting a generated reference page, and
changing a shared interface exercise different parts of the repository.

If measuring changes in effort or quality, define the comparison and evaluation
criteria before collecting results. Documentation presence, link validity,
passing tests, and reader usability are different observations. Explain which
ones support the conclusion being reported.

Use the [repository-management notes](repo-management/README.md) to address
specific gaps, and return to the [starting exercise](getting-started.md) when
choosing another bounded improvement.
