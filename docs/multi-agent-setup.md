# Installation and specialist routing

Each platform skill folder contains SKILL.md and references/. Copy the entire dotnet-48-master-architect directory, not just SKILL.md. The .agents bundle is the canonical portable distribution; the other five are byte-identical mirrors for existing consumers. Platform discovery paths vary by client/version; check the client documentation. Use the project-local .agents/skills layout for clients supporting it.

The six specialist files in agents/ are mirrored in each bundle's references/ directory. The orchestrator loads relevant references on demand and delegates only when the host has an actual agent tool. Single-agent fallback is fully supported. The runtime-operations reference covers WCF, MSBuild and deployment.

When updating a specialist or the orchestrator, update all mirrors together and run python scripts/validate_skill.py. No claim is made that every client automatically discovers these paths.
