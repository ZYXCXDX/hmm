---
id: coding.languages.query-and-shell.bash
title: "bash"
type: reference
domain: Coding
related:
  - Coding/Languages/Query-and-Shell/powershell.md
---

# Bash

## Kapan dipakai
Automation di Linux/macOS, CI step, dan merangkai CLI. Jika script butuh struktur data kompleks atau lebih dari sekitar 100 baris, pertimbangkan Python atau Go.

## Sintaks inti
```bash
#!/usr/bin/env bash
set -euo pipefail

usage() { echo "usage: $0 <dir>" >&2; exit 2; }
[[ $# -eq 1 ]] || usage
dir=$1

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

while IFS= read -r -d '' file; do
  printf 'proses: %s\n' "$file"
done < <(find "$dir" -type f -name '*.log' -print0)

files=(a.txt "b c.txt")
for f in "${files[@]}"; do echo "$f"; done

name=${NAME:-default}
base=${dir##*/}
```

## Idiom
- Selalu quote variabel: `"$var"`, `"$@"`.
- `[[ ... ]]` untuk test, `$( ... )` untuk substitusi.
- `local` di dalam fungsi; pesan error ke stderr.
- `command -v tool >/dev/null` untuk cek dependency.
- `--` sebelum argumen nama file: `rm -- "$f"`.

## Pitfalls
- `set -e` tidak berlaku di banyak konteks (kondisi `if`, sisi kiri `&&`/`||`).
- `local x=$(cmd)` menyembunyikan exit status; pisahkan deklarasi.
- Mem-parse output `ls`.
- Pipe ke `while` berjalan di subshell, variabel hilang.
- macOS membawa Bash 3.2 dan tool BSD; `sed -i` berbeda dengan GNU.
- `eval` pada input user.

## Tooling dan testing
- `shellcheck` dan `shfmt`.
- Test: Bats.
- Debug: `bash -x script.sh`, `bash -n` untuk cek sintaks.
