> **Audience**: Contributors maintaining the handbook's scope and organization.
> **Source of truth for**: Accepted decisions about this handbook.

# Design history

## Documentation-only first edition

**Date**: 2026-12-01

**Decision**: The first edition contains human-facing guidance, checklists, and
illustrative examples. It excludes executable implementations and runnable
agent skills.

**Reason**: The initial goal is to explain repository organization and
maintenance practices in a form a team can apply using its existing tools.
Tooling distribution can be considered separately if the project's scope
changes.

## Task-based reading paths

**Date**: 2026-12-01

**Decision**: Introduce the practices through a fictional reporting-tool change,
with dedicated pages for structure, change workflow, and maintenance topics.

**Reason**: A concrete example gives readers a way to connect document structure
to their own work. The example is illustrative and carries no claim of measured
effectiveness.

## Separate reusable guidance from project-specific evidence

**Date**: 2026-12-01

**Decision**: The initial handbook uses self-contained explanations and newly
written illustrative examples. It does not include raw conversations, internal
operational records, or numerical claims about a source project's performance.

**Reason**: Readers should be able to understand the advice and its limits
without access to another project's private context. Future empirical claims
need accessible evidence and an explicit account of their scope.

## Microsoft open-source governance baseline

**Date**: 2026-12-01

**Status**: The licensing decision is superseded by
[CC BY 4.0 content release](#cc-by-40-content-release). The community, security,
and support guidance remains applicable.

**Decision**: License the handbook under MIT and include local conduct,
security-reporting, and support guidance. Document Microsoft's CLA requirements
in the contribution guide and link community resources from the README.

**Reason**: Readers and contributors need explicit reuse terms and routes for
contributions, support, and concerns. The files follow the
[Microsoft repository templates](https://github.com/microsoft/repo-templates),
with project-specific support information. Local policy pages remain available
when the repository is cloned or downloaded.

These documents describe the project's policies. Their presence does not verify
that repository settings, CLA automation, or internal release approvals have
been configured or completed.

## CC BY 4.0 content release

**Date**: 2026-12-03

**Decision**: Apply Creative Commons Attribution 4.0 International (CC BY 4.0)
to the handbook's documentation and other content. Place the full license text
in the root LICENSE file and identify the current use terms in the README and
contribution guide. Require all contributions to be subject to Microsoft's CLA.

**Reason**: Follow the content-specific publication guidance for this
documentation-only project. The license text comes from the
[Microsoft documentation template](https://github.com/microsoft/repo-templates/blob/main/projections/microsoft.docs/LICENSE).
The README also provides the official Code of Conduct link, trademark notice,
and direct security-reporting instructions. Replace unrelated product-branded
ignore-file boilerplate with exclusions for local editor, operating-system,
and credential files.

The earlier MIT decision is retained as history. These document changes do not
establish naming-process clearance or authorize a repository visibility change.
