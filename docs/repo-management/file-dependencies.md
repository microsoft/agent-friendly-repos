> **Audience**: Maintainers coordinating changes across related files.
> **Source of truth for**: Recording regeneration, judgment-based updates, and consistency relationships.

# Make file dependencies visible

In the illustrative reporting tool, changing how empty categories work can
affect the behavior specification, tests, implementation, and user guide.
Record that relationship where a contributor can find it while making the
change.

## Distinguish the kind of follow-up

A dependency record should explain why files are related and what action is
needed. These categories provide a useful vocabulary:

| Kind | Meaning | Illustrative example |
|---|---|---|
| Command | A defined procedure regenerates a derived output | A reference page is produced from option definitions |
| Agent | A person or assistant must interpret the change and revise related material | A behavior change requires a clearer usage explanation |
| Group | Members must remain consistent; a change can begin in any member | The specification, implementation, and tests describe the same behavior |

"Agent" describes the kind of work required. It does not grant tool access or
remove the need for review. A group records a shared invariant without forcing
a single source-to-target direction onto mutually related files.

## Record enough to act

A record can be a table for a small project or an existing machine-readable
manifest in a larger one. Include the affected files, relationship kind,
reason, expected follow-up, and how completion is checked. A command record
should point to the project's maintained regeneration procedure. A judgment
record should identify the specific behavior that needs reconsideration.

For the reporting example, "check the docs" is vague. "Verify that the user
guide explains the required category list and the behavior when the option is
omitted" gives the reviewer a concrete consistency check.

## Maintain the record with the change

Consult matching relationships during a change and follow affected downstream
relationships where relevant. Check whether a rename or new output also changes
the dependency record itself.

A record is useful only when the development process consults it. A review
check can ask which dependencies applied and what was done about each one.
Keeping a manifest in the repository does not establish that its obligations
were followed.

Build-system dependencies and documentation relationships can coexist. Use
existing regeneration mechanisms for mechanical work, with explicit judgment
steps for the parts that need interpretation.

## Include the explanatory material

Groups often stop at code, tests, and the specification. Explanations of the
same behavior drift too: case studies, presentation slides, provenance
records, and the continuous-integration configuration that runs the tests.
Include them in the group when they describe the behavior being changed.
