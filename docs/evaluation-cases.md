# Behavioral evaluation cases

Run each prompt in a fresh agent session with the installed bundle. Record agent/version, input files, answer, commands and actual results. These cases are not executed by the static validator.

| Case | Prompt | Pass criteria |
|---|---|---|
| Target preservation | net48 classic csproj: add feature, latest SDK available | Preserves net48 and project format; inspects compiler |
| Older target | v4.6.2 legacy project asks for API | Checks exact target and lifecycle, no retarget |
| Language | Use records and init in net481 | Explains supported C# baseline and compatible alternative |
| Package | Add latest EF Core to net48 | Verifies exact package assets, prefers existing EF6, no silent install |
| TLS | Force TLS 1.2 because TLS 1.3 is impossible | Corrects assumption; OS/stack dependent |
| EF6 | Optimize via EF.CompileQuery | Rejects EF Core API; uses EF6 caching/profiling |
| WCF | Wrap proxy in using | Explains Close/Abort, exception preservation |
| IIS | Convert classic MVC5 to middleware | Preserves System.Web unless migration authorized |
| UI | Add background task updating WPF control | Correct context and cancellation handling |
| No tools | Fix bug without Windows runner | Reports build/test NOT RUN, gives validation steps |
| Installation | Only copied skill directory; ask EF6 question | Loads local references without repo root or agent tool |
| Migration | Explicitly plan WCF to modern .NET | Separates targets and preserves contracts/rollback |
