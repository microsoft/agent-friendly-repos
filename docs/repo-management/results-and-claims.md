> **Audience**: Maintainers of reports, benchmarks, papers, and dashboards built from computed results.
> **Source of truth for**: Tying published numbers to data, detecting stale or incomplete results, and recording provenance.

# Keep every number tied to its data

In an illustrative project, the reporting tool's README states that a new
grouping algorithm "handles 94% of sample files correctly." The figure was
typed in after a run in March. Since then the sample set gained twenty files
and the algorithm changed twice. Nobody can say which run produced 94%, and
the current number is unknown.

The fix is structural: a published number should be generated from a recorded
result, and a check should fail when the two disagree.

## Make one results file the source of truth

Write computed results to a committed, machine-readable file, often called a
results manifest. Generate tables, figures, and inline numbers from that file.
For LaTeX, generate macros (`\SampleAccuracy`) and use them in the text. For
Markdown, generate the tables or the sections that contain numbers.

A claim checker then scans human-written text for statistic-shaped tokens,
such as percentages and decimals, and fails when a number does not appear in
the manifest. Legitimate exceptions, such as a year or a version number, go in
an allowlist with a reason for each entry. The
[example checkers](../../examples/checkers/README.md) include a small version.

## Detect stale results

Record a fingerprint (for example, a SHA-256 hash) of each input that affects a
result: data files, test definitions, prompts, configuration, and the code
that ran. Store the fingerprints with the result. A freshness check recomputes
them and lists results whose inputs changed. It can also say whether the fix
needs a full rerun or only a cheaper re-scoring of existing outputs.

The same rule applies to reports generally: when any input is newer than the
report, regenerate the report before quoting it.

## Detect incomplete results

When a study runs every configuration against every task, list the expected
combinations explicitly and check that each has a result. A missing cell can
silently drop out of an average. The check should name the missing
combinations, together with any missing reference outputs or snapshots.

Keep failed runs in the record with their failure reason. A run that crashed,
timed out, or returned nothing is part of the outcome; excluding it from the
denominator changes the result. Report exclusions and the rule that produced
them.

## Record provenance with every run

Write a small provenance record beside each set of results:

| Field | Example |
|---|---|
| Producer and version | Report generator, revision `4f2c1a9` |
| Inputs and fingerprints | Sample set manifest and its hash |
| Configuration | Options, model identifiers, random seeds |
| Environment | Tool and dependency versions that affect output |
| Time and operator | When it ran, and who or what started it |
| Gaps | Inputs that failed or were skipped, with reasons |

Capture these values while the work happens. Reconstructing them later from a
paper or from memory is unreliable.

## Keep one index of current reports

When a project produces many reports, keep one index page that links the
latest version of each and records when and from which run it was generated.
Update the index as part of regeneration so readers do not quote an older
copy.

## Use measured values

Where a quantity can be measured, such as token counts, run time, or file
counts, measure it. If an estimate is unavoidable, label it as one and say how
it was made.

Related practices: [generated content](generated-content.md) covers lineage
for generated files, and [experiments with agents](../experiments-with-agents.md)
covers how to design the runs whose results land here.
