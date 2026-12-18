---
id: coding.applications.desktop-apps.web-based.tauri
title: "Blueprint: Tauri"
type: blueprint
domain: Coding
related:
  - Coding/Frameworks/Mobile-and-Desktop/Tauri.md
  - Coding/Languages/General-Purpose/rust.md
  - Coding/Languages/Web-Core/typescript.md
---

# Tauri

Aplikasi desktop (dan mobile) dengan webview sistem dan backend Rust.

## Kapan Pakai (Use When)

- Ingin installer kecil dan memori lebih hemat.
- UI web dengan inti Rust.
- Butuh model izin (capabilities) yang ketat.

Jangan pakai bila: tim yang sama sekali tidak mau menyentuh Rust, atau butuh engine web identik antar OS.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Backend | Rust (Tauri core) |
| UI | web framework apa pun |
| Build | Cargo + npm/pnpm, `tauri` CLI |
| Test | cargo test, WebDriver |

## Struktur Folder

```text
src/            # frontend
src-tauri/
  src/ main.rs  lib.rs
  capabilities/
  tauri.conf.json
  Cargo.toml
```

## Langkah Build (Build Steps)

1. Pasang Rust dan prasyarat OS.
2. Scaffold dengan `create-tauri-app`.
3. Tulis command Rust dan panggil dari frontend.
4. Batasi izin lewat capabilities.
5. `tauri build` untuk installer tiap OS.

## Checklist Rilis (Release Checklist)

- [ ] Instal dan uninstal bersih.
- [ ] DPI tinggi, keyboard, dan screen reader diuji.
- [ ] Penandatanganan kode (code signing) selesai.
- [ ] Crash report aktif tanpa data pribadi.
- [ ] Mekanisme update dirancang.

Catatan: Webview berbeda per OS (WebView2, WKWebView, WebKitGTK); uji tampilan di semua target.
