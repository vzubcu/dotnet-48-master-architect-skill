"""Static distribution checks, not C# compilation or agent evaluation."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
name = "dotnet-48-master-architect"
platforms = [".agents", ".claude", ".codex", ".gemini", ".cline", ".github"]
canonical = root / ".agents" / "skills" / name
expected = {p.relative_to(canonical): p.read_bytes() for p in canonical.rglob("*") if p.is_file()}
assert Path("SKILL.md") in expected
assert len([p for p in expected if p.parent == Path("references")]) == 7
for platform in platforms:
    bundle = root / platform / "skills" / name
    actual = {p.relative_to(bundle): p.read_bytes() for p in bundle.rglob("*") if p.is_file()}
    assert actual == expected, f"Bundle drift: {platform}"
    skill = (bundle / "SKILL.md").read_text(encoding="utf-8")
    for link in re.findall(r"\]\((references/[^)]+)\)", skill):
        assert (bundle / link).is_file(), f"Missing reference: {link}"
    for agent in (root / "agents").glob("dotnet-48-*-agent.md"):
        assert (bundle / "references" / agent.name).read_bytes() == agent.read_bytes(), agent.name
    assert "TLS 1.2 only" not in skill
    assert "Never silently retarget" in skill
assert "EF.CompileQuery((" not in (root / "snippets/ef6-compiled-query.cs").read_text(encoding="utf-8")
assert "HashCode.Combine(" not in (root / "snippets/immutable-value-object.cs").read_text(encoding="utf-8")
assert "await _db.SaveChangesAsync();" in (root / "snippets/test-integration-ef6.cs").read_text(encoding="utf-8")
assert "await _presenter.SaveAsync();" in (root / "snippets/test-moq-mvp.cs").read_text(encoding="utf-8")
print("PASS: six identical skill bundles; seven local references; specialist mirrors and policy checks")
