> **Audience**: People who direct assistants to write reports, documentation, papers, or slides for human readers.
> **Source of truth for**: Writing guidance for human-facing output and a review step before publishing it.

# Write for the reader

An assistant drafts a summary of the reporting tool's new option for the
team's weekly update. The draft opens with two paragraphs of background,
introduces three named concepts, and reaches the actual change in its fourth
paragraph. Everything in it is accurate. Most readers stop before the point.

A revised opening states the result first: "Reports can now list categories
with no matching rows. Turn it on with `--show-empty`." Background follows for
readers who want it.

Assistants tend toward a recognizable style: long preambles, abstract labels,
lists of three, and balanced contrasts. Asking for a different style in each
request is unreliable. A short writing guide in the repository, linked from
the assistant entry point, makes the expectation available every time.

## Lead with the point

Put the main result or request in the first sentence of a document, section,
or slide. Supporting detail comes after it. A reader who stops early should
still leave with the main message.

## Show an example first

Introduce an idea with a concrete case, then name the general idea. "A report
that lists a category twice when its name has trailing spaces" is easier to
follow than "insufficient normalization of category identifiers."

## State what is true

Describe the thing directly. Framing a point as a contrast with something the
reader never assumed ("this is a configuration change rather than a code
change") adds a distracting alternative. Remove the alternative unless readers
actually hold it.

## Make every word carry weight

Cut sentences that restate the heading, summarize what was just said, or
describe the writing process. Remove internal working labels and session
details that mean nothing to an outside reader.

## Slides need to work without a speaker

A slide should make its main point to someone who reads it without hearing the
talk. Keep each slide to one or two ideas. Use large type; when space runs
short, cut words before reducing the font size.

## Tie numbers to evidence

Every count, percentage, comparison, or causal claim should trace to a source
the reader could check. Generate numbers from results files where possible, as
described in [Results and claims](repo-management/results-and-claims.md).
Qualify claims to match the evidence: a result on one data set supports a
statement about that data set.

## Review before publishing

Before human-facing output is published, read it once as the intended reader:

| Check | Question |
|---|---|
| Point | Can a reader state the main message after the first paragraph? |
| Examples | Does each new idea have a concrete case? |
| Claims | Can each number and comparison be traced to evidence? |
| Leakage | Is anything left over from the drafting process, such as internal labels or notes to self? |
| Length | Can any section be removed without loss? |

A second session given only the draft and this table can perform the review.
Its findings are suggestions for the author; the author decides what to
change.

For case studies and other recurring document types, a short style guide with
one good example saves repeating the same corrections.
