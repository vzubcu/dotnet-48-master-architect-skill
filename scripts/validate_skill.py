"""Static skill/distribution checks; not a compiler or agent evaluator."""
import re
from pathlib import Path
from sync_bundles import ROOT, CANONICAL, bundle_files, sync
from generate_fragments import render

def validate():
    count=sync(check=True)
    skill=(CANONICAL/"SKILL.md").read_text(encoding="utf-8")
    if not skill.startswith("---\n") or "name: dotnet-48-master-architect\n" not in skill:
        raise ValueError("Invalid skill frontmatter")
    links=re.findall(r"\]\((references/[^)]+)\)",skill)
    expected={p.as_posix() for p in bundle_files(CANONICAL) if p.parent==Path("references")}
    if len(links)!=len(set(links)) or set(links)!=expected or len(links)!=15:
        raise ValueError("Missing/duplicate specialist links")
    if not all((CANONICAL/x).is_file() for x in links):
        raise ValueError("Broken skill reference")
    checks=[
        ("TLS 1.2 only" not in skill,"TLS policy"),
        ("Never silently retarget" in skill,"target preservation"),
        ("EF.CompileQuery((" not in (ROOT/"snippets"/"ef6-compiled-query.cs").read_text(encoding="utf-8"),"EF6 API"),
        ("HashCode.Combine(" not in (ROOT/"snippets"/"immutable-value-object.cs").read_text(encoding="utf-8"),"BCL API"),
        ("await _db.SaveChangesAsync();" in (ROOT/"snippets"/"test-integration-ef6.cs").read_text(encoding="utf-8"),"EF6 commit"),
        ("await _presenter.SaveAsync();" in (ROOT/"snippets"/"test-moq-mvp.cs").read_text(encoding="utf-8"),"async test"),
        (render()==(ROOT/"tests"/"FrameworkSmoke"/"CompiledFragments.cs").read_text(encoding="utf-8"),"compile wrapper drift"),
        (bool(re.fullmatch(r"\d+\.\d+\.\d+",(ROOT/"VERSION").read_text().strip())),"version")
    ]
    for ok,name in checks:
        if not ok: raise ValueError(name)
    return count,len(links)
if __name__=="__main__":
    files,refs=validate()
    print("PASS: six identical bundles,",files,"files,",refs,"references, generated wrappers and policy checks")
