# .NET Framework 4.8 / 4.8.1 Master Architect Skill

[![CI](https://github.com/vzubcu/dotnet-48-master-architect-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/vzubcu/dotnet-48-master-architect-skill/actions/workflows/ci.yml)
[![Install with skills](https://img.shields.io/badge/install-npx%20skills-blue)](#install)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Enterprise Agent Skill for Windows .NET Framework up to 4.8.1. Primary targets net48/net481; older targets require exact compatibility and lifecycle checks. Modern .NET is out of scope unless migration is explicitly requested. Version: [VERSION](VERSION).

## Install

The recommended method uses the open [Skills CLI](https://github.com/vercel-labs/skills) (Node.js and npm required). Run inside your project:

```bash
npx skills add vzubcu/dotnet-48-master-architect-skill --skill dotnet-48-master-architect
```

For all projects, add `-g`. For Codex globally:

```bash
npx skills add vzubcu/dotnet-48-master-architect-skill --skill dotnet-48-master-architect -g -a codex
```

See [agent-specific installation, updates and troubleshooting](docs/skills-cli.md). Inspect the repository and review the CLI's confirmation before installing. The CLI copies the complete skill, including all 15 specialist references and the optional Python scanner. It does not install .NET Framework, NuGet packages or Python.

### Manual / offline alternative

Clone this repository, then copy the entire `.agents/skills/dotnet-48-master-architect` directory to the skill location documented by your client. The six bundles are identical; existing .claude, .codex, .gemini, .cline and .github paths are retained as mirrors, not a guarantee of client discovery. On Windows:

```powershell
git clone https://github.com/vzubcu/dotnet-48-master-architect-skill.git
cd dotnet-48-master-architect-skill
.\scripts\install.ps1 -SkillsDirectory 'C:\path\to\project\.agents\skills'
```

Use -Force only to replace an existing installation; the installer retains a backup. See [setup](docs/multi-agent-setup.md).

## Capabilities

- Exact target/language/project format preservation, package and runtime evidence, no unrequested migration.
- Read-only [compatibility inventory](docs/compatibility-engine.md), runnable from the installed skill.
- 15 specialist references: Desktop, Web, Data, Security, Test, Modernize, Runtime/Operations, Compatibility, Build/Dependencies, Performance, Legacy Review, Services, Database, DevOps and Documentation.
- Single-agent fallback and progressive reference loading.
- [Executable smoke examples](docs/compiled-examples.md) on net48 and net481, SDK and classic MSBuild projects.
- [Cross-agent evaluation harness](docs/evaluation-cases.md): 12 cases, 48 default evaluation slots, no fabricated scores.
- Reproducible portable ZIP and SHA-256; [distribution guide](docs/distribution.md).

## Validate and develop

```sh
python scripts/inspect_framework.py /path/to/solution
python scripts/sync_bundles.py --check
python scripts/validate_skill.py
python -m unittest discover -s tests -p "test_*.py"
python scripts/package_skill.py
```

After editing original snippets run `python scripts/generate_fragments.py`; after editing canonical skill or root specialists run `python scripts/sync_bundles.py`. Review and commit generated changes. See [architecture decisions](docs/architecture-decisions.md), [changelog](CHANGELOG.md) and [CI](.github/workflows/ci.yml).

CI status, compiled fixture coverage and actual agent evaluations are separate. Static inventory does not evaluate MSBuild or certify NuGet assets. Uncompiled snippets are application-specific fragments. No claim of production readiness or universal agent compliance.

## Technical sources
- [C# language versions](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/language-versioning)
- [Framework TLS guidance](https://learn.microsoft.com/en-us/dotnet/framework/network-programming/tls)
- [WCF cleanup](https://learn.microsoft.com/en-us/dotnet/framework/wcf/samples/use-close-abort-release-wcf-client-resources)
- [EF6 performance](https://learn.microsoft.com/en-us/ef/ef6/fundamentals/performance/perf-whitepaper)

MIT licensed. Contributions and reproducible compatibility reports welcome.
