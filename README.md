> **Audience**: Developers and maintainers working with AI coding assistants.
> **Source of truth for**: This handbook's purpose, scope, and reading paths.

# Agent-Friendly Repositories

Practical guidance for organizing repositories so people and AI assistants can
find the right context, make changes, and check their work.

Imagine asking an assistant to add an option to a report generator. It needs to
find the component, understand the expected behavior, identify the affected
tests, and update the user guide. A useful repository makes those connections
visible. This handbook explains how to build and maintain that kind of context.

Treat the repository as an interface for its contributors: make conventions
discoverable, show which documents are authoritative, and connect requested
changes to evidence that they work.

## Start with a real task

Read [Getting started](docs/getting-started.md) for a small adoption exercise.
The examples throughout the handbook are fictional and illustrative; they are
not measurements of a particular project's results.

| Your question | Read |
|---|---|
| Where should conventions and explanations live? | [Repository structure](docs/repository-structure.md) |
| How should an assistant work through a change? | [Change workflow](docs/change-workflow.md) |
| How do I know the assistant actually did what it reported? | [Verifying agent work](docs/verifying-agent-work.md) |
| Can someone implement our specification without our code? | [Specifications that stand alone](docs/specs-that-stand-alone.md) |
| How should we run experiments with assistants? | [Experiments with agents](docs/experiments-with-agents.md) |
| How should assistants write for human readers? | [Writing for readers](docs/writing-for-readers.md) |
| How do we keep related files, generated content, and published numbers consistent? | [Repository-management notes](docs/repo-management/README.md) |
| How can we check whether the guidance helps our project? | [Adoption checklist](docs/adoption-checklist.md) |
| Why is the handbook organized this way? | [Design history](docs/design-history.md) |

## Scope

This handbook is mainly prose, checklists, and illustrative examples. It also
includes a few short [example checkers](examples/checkers/README.md) that
illustrate checks the pages describe. It includes no application code,
executable workflows, models, datasets, or runnable agent skills.

The practices are recommendations to adapt to a project's size, tools, and
risks. Instruction files can guide an assistant, but access controls, tests,
and human review still need their own enforcement. This handbook makes no
guarantee about an assistant's correctness or the time a team will save.

See [Contributing](CONTRIBUTING.md) to suggest a correction or share a
publication-ready example.

## Community and support

Participation follows the
[Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/).
See the local [Code of Conduct resources](CODE_OF_CONDUCT.md) for contact
information and [Support](SUPPORT.md) for questions and documentation feedback. The
[contribution guide](CONTRIBUTING.md#contributor-license-agreement) explains
Microsoft's Contributor License Agreement requirements.

## Security reporting

**Do not report security vulnerabilities through public GitHub issues.**
For reporting locations, contact information, and policies, follow
[Microsoft's security-reporting guidance](https://aka.ms/SECURITY.md).
The local [Security policy](SECURITY.md) links to the same maintained guidance.

## License and use terms

Copyright (c) Microsoft Corporation and contributors.

Microsoft and any contributors license the documentation and other content in
this repository under the
[Creative Commons Attribution 4.0 International Public License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
See [LICENSE](LICENSE) for the full legal terms. The code in
[examples/checkers](examples/checkers/README.md) is licensed under the
[MIT License](LICENSE-CODE).

## Trademarks

This project may contain trademarks or logos for projects, products, or services.
The content license does not grant rights to use names, logos, or trademarks.
Authorized use of Microsoft trademarks or logos is subject to and must follow
[Microsoft's Trademark & Brand Guidelines](https://www.microsoft.com/legal/intellectualproperty/trademarks/usage/general).
Use of Microsoft trademarks or logos in modified versions of this project must
not cause confusion or imply Microsoft sponsorship. Any use of third-party
trademarks or logos is subject to those third parties' policies.
