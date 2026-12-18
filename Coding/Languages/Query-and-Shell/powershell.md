---
id: coding.languages.query-and-shell.powershell
title: "powershell"
type: reference
domain: Coding
related:
  - Coding/Languages/Query-and-Shell/bash.md
---

# PowerShell

## Kapan dipakai
Administrasi Windows, Azure, Microsoft 365, dan automation lintas platform. PowerShell 7 (`pwsh`) berbeda dari Windows PowerShell 5.1 (`powershell.exe`).

## Sintaks inti
```powershell
[CmdletBinding(SupportsShouldProcess)]
param(
    [Parameter(Mandatory)] [string] $Path,
    [int] $Days = 30
)
$ErrorActionPreference = 'Stop'

$limit = (Get-Date).AddDays(-$Days)
Get-ChildItem -Path $Path -Filter *.log -File |
    Where-Object LastWriteTime -lt $limit |
    ForEach-Object {
        if ($PSCmdlet.ShouldProcess($_.FullName, 'Delete')) {
            Remove-Item -LiteralPath $_.FullName
        }
    }

try { $cfg = Get-Content config.json -Raw | ConvertFrom-Json }
catch { Write-Error "config rusak: $_" }

[pscustomobject]@{ Name = 'api'; Port = 8080 } | ConvertTo-Json
```

## Idiom
- Nama fungsi `Verb-Noun` dengan approved verb (`Get-Verb`).
- Keluarkan object, bukan teks; format hanya di ujung.
- Splatting: `$p = @{ Path = '.'; Recurse = $true }; Get-ChildItem @p`.
- `-WhatIf` untuk operasi destruktif.

## Pitfalls
- Perbandingan memakai `-eq`, `-lt`, `-like`, bukan `==` atau `<`.
- Output yang tidak ditangkap ikut menjadi return value fungsi.
- `try/catch` hanya menangkap terminating error; pakai `-ErrorAction Stop`.
- Exit code program native dicek lewat `$LASTEXITCODE`.
- Letakkan `$null` di kiri: `$null -eq $x`.
- `Get-WmiObject` tidak ada di PowerShell 7; pakai `Get-CimInstance`.

## Tooling dan testing
- Lint: PSScriptAnalyzer.
- Test: Pester.
- Modul dari PowerShell Gallery; editor VS Code + PowerShell extension.
- Jangan simpan secret di script; pakai SecretManagement atau secret store platform.
