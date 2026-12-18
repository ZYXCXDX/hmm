---
id: coding.frameworks.backend-api.asp-net-core
title: "ASP-NET-Core"
type: reference
domain: Coding
related:
  - Coding/Languages/General-Purpose/csharp.md
---

# ASP.NET Core

## Kapan dipakai
Web API, MVC, Blazor, gRPC, dan real-time (SignalR) di .NET. Performa tinggi dan cross-platform.

## Sintaks inti (Minimal API)
```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Services.AddDbContext<AppDb>(o =>
    o.UseNpgsql(builder.Configuration.GetConnectionString("Db")));
builder.Services.AddOpenApi();
builder.Services.AddProblemDetails();

var app = builder.Build();
app.UseExceptionHandler();
app.MapOpenApi();

var users = app.MapGroup("/users");
users.MapGet("/{id:int}", async (int id, AppDb db, CancellationToken ct) =>
    await db.Users.FindAsync([id], ct) is { } u
        ? Results.Ok(u)
        : Results.NotFound());

app.Run();
```

## Idiom
- Pilih Minimal API atau Controller secara konsisten.
- DTO untuk request/response, jangan expose entity EF.
- Options pattern (`IOptions<T>`) untuk konfigurasi.
- Lifetime DI: `Singleton`, `Scoped` (per request), `Transient`.
- `ProblemDetails` untuk error.

## Pitfalls
- Inject service `Scoped` ke `Singleton`.
- Urutan middleware: `UseAuthentication` sebelum `UseAuthorization`.
- `DbContext` tidak thread-safe.
- N+1 di EF Core; pakai projection `Select` atau `Include`, `AsNoTracking` untuk read.
- Secret di `appsettings.json`; pakai user-secrets atau vault.
- Swashbuckle tidak lagi ada di template default; OpenAPI memakai `AddOpenApi`.

## Tooling dan testing
- `dotnet watch`, `dotnet ef migrations add`.
- Integration test: `WebApplicationFactory<Program>` + Testcontainers.
- Observability: `ILogger`, OpenTelemetry, health checks.
