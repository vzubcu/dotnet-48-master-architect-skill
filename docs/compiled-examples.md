# Compiled examples

The SDK-style FrameworkSmoke console project targets net48 and net481 with C# 7.3 and references eight original snippets (four directly linked and four generated class-member wrappers). Run the generator with --check to prevent drift. The classic MSBuild project also compiles the actual Money snippet on both targets.

Windows: `dotnet build tests/FrameworkSmoke/FrameworkSmoke.csproj -c Release`; execute both bin/Release/net48 and net481 FrameworkSmoke.exe files. Use Visual Studio MSBuild for tests/ClassicSmoke/ClassicSmoke.csproj with /p:TargetFrameworkVersion=v4.8 or v4.8.1. The Windows CI workflow performs these checks.

The SDK smoke program asserts Money behavior, WPF command behavior, presenter validation/save/redaction/unsubscription and WCF binding construction. EF6, ADO.NET, WCF and payment fragments are compile checks only; no database, real endpoint, UI automation or payment gateway contacted. Both target builds may execute on the same in-place 4.8.1 runtime; this does not establish execution on an older 4.8 installation.

Remaining snippets are illustrative: result-pattern.cs, async-composition.cs, JWT design notes, and four NUnit/Moq/legacy/integration test fragments. Validate them in actual application context. No claim that all snippets are standalone projects.

Pinned reference assemblies: https://www.nuget.org/packages/Microsoft.NETFramework.ReferenceAssemblies/1.0.3
EF6 fixture dependency: https://www.nuget.org/packages/EntityFramework/6.5.2
