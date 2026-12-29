> **Audience**: People proposing changes to this handbook.
> **Source of truth for**: Documentation contribution scope and review expectations.

# Contributing

Contributions can improve an explanation, correct a claim, clarify a limitation,
or add a self-contained example. An issue describing a confusing passage is
useful even without a proposed rewrite.

## Contributor License Agreement

All contributions to this project must be made subject to Microsoft's
Contributor License Agreement (CLA), declaring that you have the right to, and
actually do, grant us the rights to use your contribution. For details, visit
[Microsoft Contributor License Agreements](https://cla.opensource.microsoft.com).

Microsoft's CLA bot can report whether you need to provide an agreement and
post instructions on a pull request. Follow those instructions when they
appear. You only need to complete the agreement once across repositories using
Microsoft's CLA.

Maintainers must confirm the required CLA coverage before accepting
contributions. If a CLA check does not appear, verify the integration and the
contributor's coverage; an absent check does not establish an exemption.

Contributions to this handbook are made under its
[Creative Commons Attribution 4.0 International license](LICENSE).
Contributions to the example checkers are made under the
[MIT License](LICENSE-CODE).
Participation follows the [Microsoft Open Source Code of Conduct](CODE_OF_CONDUCT.md).

## Proposing a change

Identify the reader's question and the page that should answer it. Explain what
is missing or misleading, then propose the smallest coherent improvement.
Keep each topic in its authoritative page and link to it from other pages.

A pull request should describe the change, its reason, the evidence supporting
any factual claims, and how the revised text and links were checked. If the
change affects the handbook's scope or organization, propose the design in an
issue before making a large revision.

## Writing expectations

Use plain language and start unfamiliar ideas with a concrete example. Label
invented examples as illustrative. Explain when advice applies and where it
has limitations. Distinguish a recommendation from an observed result.

For numerical or comparative claims, provide a public source, describe what was
measured, and state the relevant scope. If evidence cannot be shared, make the
example illustrative or remove the claim. Link to third-party material with
appropriate attribution; include copied text or images only with permission
and any required notices.

Each page should identify its audience and the topic for which it is the source
of truth. Keep the [reading paths](README.md) and local links consistent with
renames or new pages.

## Content boundary

Keep contributions within the [handbook's scope](README.md#scope).
An example checker belongs in [examples/checkers](examples/checkers/README.md)
when a handbook page describes the check, the script uses only the language's
standard library, and a test shows it fails on the mistake and passes on correct
input. Application code, automation workflows, installable packages, and
runnable skills are outside the current scope. Do not include credentials,
private conversation records, confidential material, or personal data in
examples.

Before submitting, read the changed page as someone unfamiliar with the
original project: can they understand the example, follow the links, and tell
what action the guidance suggests?
