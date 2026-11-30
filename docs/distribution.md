# Distribution and releases

Canonical authoring location: .agents/skills/dotnet-48-master-architect. Existing root agents/ files and scripts/inspect_framework.py are synced into the canonical bundle. `python scripts/sync_bundles.py` propagates to five mirrors; --check detects drift and unexpected files without deleting them. Edit canonical references directly for enterprise specialists.

Build: `python scripts/package_skill.py --out dist`. ZIP includes the portable skill directory, its references, script, VERSION and LICENSE. SHA-256 file verifies bytes (not publisher identity). Builds are reproducible for the same files and compression implementation. Extract into a temporary directory and verify the hash before installing. Installation can also use scripts/install.ps1 with an explicit source directory and skills directory. Existing installations are refused unless -Force; backup retained.

CI uploads the ZIP as an artifact after checks. The release workflow runs on version tags vX.Y.Z, checks tag equals VERSION, requires the same validation and Windows smoke checks, then publishes a GitHub release with the ZIP/checksum. Create tags only after reviewing CI and changelog. No automatic release for an ordinary branch push. GitHub Actions execution requires workflow permissions; do not bypass protected branch or required checks.
