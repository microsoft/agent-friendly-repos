> **Audience**: Maintainers of generated documents and multi-stage artifact pipelines.
> **Source of truth for**: Input membership, naming, lineage, and durable corrections to generated content.

# Keep generated content explainable

Imagine the reporting tool publishes a reference page generated from its
option definitions. A reviewer corrects the page directly. The next generation
run restores the old wording. The durable correction belongs in the relevant
source or generation process.

## Identify the maintained source

Mark a generated output with its origin and a link to the procedure that
recreates it. Distinguish author-maintained inputs from derived outputs.
If the project supports reviewed overrides, document where those overrides
live and how regeneration preserves them.

## Make inputs and names predictable

When exact input membership matters, record the intended input set explicitly.
A file left in a directory after an earlier run should not silently become an
input merely because its name matches a broad search pattern.

Discovery can still be appropriate when discovering current contents is the
task. In that case, record the discovery rule and the resulting input set so
the output can be interpreted later.

Define output naming in terms of stable inputs, and centralize the naming
mechanism in the producing system. Explain how names remain unique and how
renames are handled. For incremental work, unchanged files should be reused
only when their relevant inputs and generation conditions still match.

## Preserve the path back to the inputs

Record enough information to answer:

| Question | Useful evidence |
|---|---|
| What produced this output? | Producer identity and version |
| Which source material was used? | Input identities and revisions or fingerprints |
| Which run does it belong to? | Run identity and the relevant generation context |
| Was the intended set processed? | Input/output membership and recorded failures or gaps |
| Can this output be compared with another version? | Preserved inputs and the conditions needed for the comparison |

If several stages transform the input, preserve the relationships across stage
boundaries. Decide where deduplication belongs and which identity defines a
duplicate. Similar-looking outputs can represent different source requirements;
merging them requires preserving those relationships.

Choose retention proportionate to the need, and avoid storing sensitive inputs
solely to make reproduction convenient. Document what was deliberately omitted
and the resulting limits on reproducibility.

## Route feedback to a durable fix

A useful feedback issue identifies the output, observed problem, expected
behavior, supporting example, and likely source of the correction. If the source
is uncertain, record that uncertainty rather than guessing.

Update the input, generator, or supported override; regenerate; and verify that
the original example is corrected without losing required behavior. Link the
resolved issue to the change. Track any remaining gaps explicitly. Related
files can be coordinated through [dependency records](file-dependencies.md).
