# .NET Framework 4.8 / 4.8.1 Master Architect Skill

[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An Agent Skill for maintaining and improving Windows enterprise applications on .NET Framework up to 4.8.1. Primary targets: net48 and net481; older Framework projects require target-specific compatibility and lifecycle checks. It is not a modern .NET migration tool by default.

## What it does

- Detects the actual target, C# language version, project format, dependencies, runtime and deployment constraints before recommending changes.
- Routes to six domain specialists (Desktop, Web, Data, Security, Test, Modernize) and a runtime/build/deployment reference.
- Prefers incremental, behavior-preserving changes and evidence-based build/test reporting.
- Distinguishes supported language defaults, inbox APIs, NuGet-provided APIs and OS-dependent capabilities.
- Supports single-agent execution or delegation when the client offers it.

## Installation

Clone the repository and copy the entire skill directory (including references) to the location supported by your agent. For example, in a project using the .agents convention, copy `.agents/skills/dotnet-48-master-architect` into its `.agents/skills/` directory. On PowerShell:

```powershell
git clone https://github.com/vzubcu/dotnet-48-master-architect-skill.git
New-Item -ItemType Directory -Force .agents/skills | Out-Null
Copy-Item -Recurse -Force dotnet-48-master-architect-skill/.agents/skills/dotnet-48-master-architect .agents/skills/
```

Existing distribution mirrors: .claude, .codex, .gemini, .cline, .github. Client versions can differ in discovery support; consult their documentation. Legacy Cursor and Copilot instruction files are also included. See [installation guide](docs/multi-agent-setup.md).

## Specialist topics

| Reference | Topics |
|---|---|
| Desktop | WPF, WinForms, UI threading, COM and GDI+ |
| Web | MVC 5, Web API 2, WebForms, IIS |
| Data | EF6, ADO.NET, Dapper, SQL |
| Security | TLS, authorization, authentication, secrets |
| Test | Regression, characterization, integration testing |
| Modernize | Explicitly requested migration only |
| Runtime and operations | MSBuild, WCF, ASMX, Windows services, deployment |

## Validation

Run `python scripts/validate_skill.py` to check bundle mirrors, local reference links and selected policy regressions. See [behavioral evaluation cases](docs/evaluation-cases.md). These are static checks and manual agent scenarios, not evidence that snippets compile or that a particular AI agent will follow every instruction. Snippets are illustrative fragments requiring application context, compatible packages and Windows build/test validation.

## Technical sources

- [Microsoft: C# language versioning](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/language-versioning)
- [Microsoft: Framework TLS guidance](https://learn.microsoft.com/en-us/dotnet/framework/network-programming/tls)
- [Microsoft: WCF client cleanup](https://learn.microsoft.com/en-us/dotnet/framework/wcf/samples/use-close-abort-release-wcf-client-resources)
- [Microsoft: EF6 performance](https://learn.microsoft.com/en-us/ef/ef6/fundamentals/performance/perf-whitepaper)

MIT licensed. Contributions and reproducible compatibility reports welcome.
