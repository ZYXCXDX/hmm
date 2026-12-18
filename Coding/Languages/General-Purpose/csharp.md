---
id: coding.languages.general-purpose.csharp
title: "csharp"
type: reference
domain: Coding
related:
  - Coding/Frameworks/Backend-API/ASP-NET-Core.md
---

# C#

## Kapan dipakai
Backend ASP.NET Core, desktop Windows, game Unity, dan layanan cloud di ekosistem .NET. Unity memakai versi bahasa yang bisa tertinggal dari .NET terbaru.

## Sintaks inti
```csharp
public record User(int Id, string Name, string? Email = null);

public class UserService(IUserRepository repo)   // primary constructor
{
    public async Task<User?> FindAsync(int id, CancellationToken ct = default)
        => await repo.GetAsync(id, ct);
}

var names = users.Where(u => u.Email is not null)
                 .Select(u => u.Name)
                 .ToList();

var label = user switch
{
    { Email: null } => "tanpa email",
    { Id: < 100 }   => "lama",
    _               => "biasa"
};
```

## Idiom
- Aktifkan nullable reference types (`<Nullable>enable</Nullable>`).
- `record` untuk data immutable, `class` untuk entity dengan identitas dan perilaku.
- `using var stream = File.OpenRead(path);` untuk `IDisposable`.
- Async sampai ke atas, teruskan `CancellationToken`.
- Dependency injection bawaan .NET.

## Pitfalls
- `.Result` atau `.Wait()` pada Task bisa deadlock.
- `async void` hanya untuk event handler.
- LINQ deferred execution: query dievaluasi ulang tiap enumerasi.
- `new HttpClient()` per request menguras socket; pakai `IHttpClientFactory`.
- `catch (Exception)` lalu diam; atau `throw ex;` yang merusak stack trace (pakai `throw;`).

## Tooling dan testing
- CLI: `dotnet new`, `dotnet build`, `dotnet test`, `dotnet format`.
- Test: xUnit, NUnit; mock: NSubstitute, Moq.
- Analyzer Roslyn dan `TreatWarningsAsErrors`.
- Performa: BenchmarkDotNet, `dotnet-counters`, `dotnet-trace`.
