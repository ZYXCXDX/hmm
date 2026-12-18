---
id: coding.frameworks.mobile-and-desktop.tauri
title: "Tauri"
type: reference
domain: Coding
related:
  - Coding/Languages/General-Purpose/rust.md
  - Coding/Frameworks/Mobile-and-Desktop/Electron.md
---

# Tauri

## Kapan dipakai
Desktop (dan mobile, sejak v2) app kecil dengan frontend web dan backend Rust, memakai WebView sistem.

## Sintaks inti (v2)
```rust
// src-tauri/src/lib.rs
#[tauri::command]
fn greet(name: String) -> Result<String, String> {
    if name.is_empty() { return Err("nama kosong".into()); }
    Ok(format!("Halo, {name}"))
}

#[cfg_attr(mobile, tauri::mobile_entry_point)]
pub fn run() {
    tauri::Builder::default()
        .invoke_handler(tauri::generate_handler![greet])
        .run(tauri::generate_context!())
        .expect("gagal menjalankan aplikasi");
}
```

```ts
import { invoke } from "@tauri-apps/api/core";
const msg = await invoke<string>("greet", { name: "Ani" });
```

## Idiom
- Logika sensitif di Rust; frontend hanya UI.
- Fitur sistem lewat plugin (`fs`, `dialog`, `updater`).
- Izin diatur per window di `src-tauri/capabilities/`.
- State bersama via `.manage()` dan `tauri::State`.

## Pitfalls
- Memakai contoh v1 (`@tauri-apps/api/tauri`, allowlist).
- Permission terlalu luas atau CSP dimatikan.
- Perbedaan rendering antar WebView (WebView2, WKWebView, WebKitGTK).
- Kerja blocking di command sync membekukan UI; jadikan `async`.
- Lupa mendaftarkan command di `generate_handler!`.

## Tooling dan testing
- `npm create tauri-app`, `tauri dev`, `tauri build`.
- Butuh toolchain Rust dan prerequisite OS.
- `cargo test`; test frontend dengan mock IPC; E2E via WebDriver.
