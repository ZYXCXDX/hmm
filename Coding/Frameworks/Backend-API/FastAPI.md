---
id: coding.frameworks.backend-api.fastapi
title: "FastAPI"
type: reference
domain: Coding
related:
  - Coding/Languages/General-Purpose/python.md
---

# FastAPI

## Kapan dipakai
REST API Python berbasis type hints, serving model ML, dan service async. OpenAPI docs otomatis.

## Sintaks inti
```python
from typing import Annotated
from fastapi import Depends, FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI()

class ItemIn(BaseModel):
    name: str = Field(min_length=1)
    price: float = Field(gt=0)

class ItemOut(ItemIn):
    id: int

Db = Annotated[Repo, Depends(get_repo)]   # Repo, get_repo: milik aplikasi

@app.post("/items", response_model=ItemOut, status_code=status.HTTP_201_CREATED)
async def create_item(item: ItemIn, db: Db):
    return await db.add(item)

@app.get("/items/{item_id}", response_model=ItemOut)
async def read_item(item_id: int, db: Db):
    if (found := await db.get(item_id)) is None:
        raise HTTPException(404, "item tidak ditemukan")
    return found
```

## Idiom
- `Annotated` untuk dependency dan parameter.
- Model input dan output terpisah.
- `APIRouter` per domain.
- `lifespan` untuk startup/shutdown (bukan `on_event` yang deprecated).
- Settings dengan `pydantic-settings`.

## Pitfalls
- Memanggil library blocking di `async def`; pakai `def` biasa atau library async.
- Pydantic v1 sudah tidak didukung di rilis baru; gunakan API v2 (`model_dump`, `model_validate`).
- `BackgroundTasks` bukan job queue yang durable.
- Session database global yang dipakai bersama.
- CORS `*` dengan credentials.

## Tooling dan testing
- Jalankan: `fastapi dev` (development), `fastapi run` atau Uvicorn (production).
- Test: `TestClient` atau `httpx.AsyncClient`; override dependency via `app.dependency_overrides`.
- Migrasi: Alembic.
