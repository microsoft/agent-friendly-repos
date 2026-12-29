> **Audience**: Maintainers preparing internal work for public release.
> **Source of truth for**: Separating active development from a deliberate release pass, and handling reports after release.

# Prepare a public release deliberately

Suppose the reporting tool started as an internal project and the team now
wants to publish it with a short paper. The repository contains internal
server names in configuration examples, sample data drawn from real customer
files, run logs with colleagues' account names, and draft notes. An assistant
asked to "clean up the repo for release" renames identifiers throughout the
working repository. Two weeks later, results can no longer be matched to the
runs that produced them.

Keep the working repository stable, and build the public release as a separate,
checked output.

## Keep internal identifiers stable during development

Renaming internal identifiers while work is active breaks links between
results, logs, and code. Leave them alone until release. Record which
identifiers will need replacement as you notice them.

## Build the release with a script

Produce the public tree from the working repository with a repeatable build:

1. Copy an explicit list of files and directories. Leave out anything not
   listed.
2. Apply the recorded replacements.
3. Scan the output for a forbidden-terms list (internal host names, account
   names, internal project names, private paths) and fail if any appear.
4. Write a checksum file (for example, `SHA256SUMS`) for the released files.
5. Produce a short report of what was included, excluded, and replaced.

Rerunning the build after a change gives the same checked result, and the
forbidden-terms list grows as reviewers find new cases.

If anonymous review requires it, build a second variant that also removes
author and organization names, using a stricter forbidden list.

## Decide what each artifact may contain

Review each category before including it:

| Category | Questions |
|---|---|
| Code | Is it licensed for release? Does it embed credentials or internal endpoints? |
| Data | Do you have the right to publish it? Does it contain personal or customer data? |
| Assistant prompts and outputs | Do the project's policies allow releasing them? |
| Logs and transcripts | Do they reveal people, systems, or confidential material? |

When code or data cannot be released, a precise specification can still let
others reproduce the work. Describe the inputs, every computed value, rounding,
and the expected outputs, then test the description with a
[blind rebuild](../specs-that-stand-alone.md).

## Get approval before anything leaves

Text that will appear outside the team, such as issue comments, pull request
descriptions, and release notes, should be approved by a person before it is
posted. Assistants can draft; people publish.

Follow the organization's release review process. A clean scan supports that
review and does not replace it.

## Handle reports after release

When someone reports an error in released work:

1. Reproduce the report deterministically.
2. If it is confirmed, publish an erratum that describes the problem, its
   effect on results, and the corrected values.
3. Credit the reporter, with their permission.
4. Add a check or test so the same error is caught next time, following
   [from lesson to checker](from-lesson-to-checker.md).
