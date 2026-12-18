---
id: coding.languages.general-purpose.python
title: "python"
type: reference
domain: Coding
related:
  - Coding/Frameworks/Backend-API/FastAPI.md
  - Coding/Frameworks/Backend-API/Django.md
---

# Python

## Kapan dipakai
Scripting, automation, backend web, data, dan AI. Untuk CPU-bound berat, gunakan library native atau multiprocessing.

## Sintaks inti
```python
from dataclasses import dataclass, field
from pathlib import Path
import asyncio

@dataclass(slots=True)
class User:
    id: int
    name: str
    tags: list[str] = field(default_factory=list)

def read_lines(path: Path) -> list[str]:
    with path.open(encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

async def main(urls: list[str]) -> list[str]:
    async with asyncio.TaskGroup() as tg:
        tasks = [tg.create_task(fetch(u)) for u in urls]  # fetch: coroutine Anda
    return [t.result() for t in tasks]

match command.split():
    case ["get", key]: print(store.get(key))
    case _: print("perintah tidak dikenal")
```

## Idiom
- Type hints + type checker; f-string; `pathlib`.
- Generator untuk data besar; context manager untuk resource.
- `enumerate`, `zip(..., strict=True)`, comprehension yang tetap terbaca.
- `logging` alih-alih `print` di aplikasi.

## Pitfalls
- Mutable default argument (`def f(x=[])`).
- `except:` polos atau `except Exception: pass`.
- Late binding pada lambda di dalam loop.
- Memanggil fungsi blocking di dalam `async def`.
- `is` untuk membandingkan nilai (hanya untuk `None` dan singleton).
- GIL membatasi thread untuk CPU-bound pada build standar; build free-threaded tersedia terpisah.

## Tooling dan testing
- Environment dan dependency: `uv` atau `venv` + `pip`, konfigurasi di `pyproject.toml`.
- Lint/format: `ruff`; type check: `mypy` atau `pyright`.
- Test: `pytest` dengan fixture dan `@pytest.mark.parametrize`.
- Profiling: `cProfile`, `py-spy`, `tracemalloc`.
