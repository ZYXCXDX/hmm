---
id: coding.languages.general-purpose.rust
title: "rust"
type: reference
domain: Coding
related:
  - Coding/Languages/General-Purpose/cpp.md
  - Coding/Frameworks/Mobile-and-Desktop/Tauri.md
---

# Rust

## Kapan dipakai
Sistem, CLI, backend performa tinggi, WebAssembly, dan komponen yang butuh memory safety tanpa garbage collector.

## Sintaks inti
```rust
use std::collections::HashMap;

#[derive(Debug, thiserror::Error)]
enum AppError {
    #[error("user {0} tidak ditemukan")]
    NotFound(u32),
    #[error(transparent)]
    Io(#[from] std::io::Error),
}

struct User { name: String }

fn name_of(users: &HashMap<u32, User>, id: u32) -> Result<&str, AppError> {
    let user = users.get(&id).ok_or(AppError::NotFound(id))?;
    Ok(&user.name)
}

let total: u64 = items.iter().filter(|i| i.active).map(|i| i.qty).sum();

let Some(first) = items.first() else { return };
```

## Idiom
- Pinjam (`&T`, `&str`, `&[T]`) kecuali perlu ownership.
- `?` untuk propagasi error; `thiserror` untuk library, `anyhow` untuk aplikasi.
- Enum + `match` untuk state yang tidak boleh invalid.
- `Arc<Mutex<T>>` atau channel untuk berbagi antar thread.
- Async dengan runtime seperti Tokio.

## Pitfalls
- `unwrap()`/`expect()` pada input yang bisa gagal.
- `clone()` berlebihan untuk meredam borrow checker.
- Menahan `std::sync::MutexGuard` melewati `.await`.
- Operasi blocking di task async (pakai `spawn_blocking`).
- Integer overflow panic di debug, wrap di release secara default.
- `unsafe` tanpa komentar `// SAFETY:`.

## Tooling dan testing
- `cargo build`, `cargo test`, `cargo fmt`, `cargo clippy -- -D warnings`.
- Unit test di `#[cfg(test)]`, integration test di `tests/`.
- `cargo audit`, Miri untuk kode `unsafe`, Criterion untuk benchmark.
