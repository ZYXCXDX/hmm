---
id: coding.applications.desktop-apps.web-based.electron
title: "Blueprint: Electron"
type: blueprint
domain: Coding
related:
  - Coding/Frameworks/Mobile-and-Desktop/Electron.md
  - Coding/Languages/Web-Core/javascript.md
  - Coding/Languages/Web-Core/typescript.md
---

# Electron

Aplikasi desktop dengan Chromium + Node.js memakai teknologi web.

## Kapan Pakai (Use When)

- Tim web ingin aplikasi desktop lintas OS.
- Butuh ekosistem npm dan perilaku identik antar OS.
- Integrasi OS lewat API Electron.

Jangan pakai bila: aplikasi kecil yang sensitif ukuran/memori; pertimbangkan Tauri.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Runtime | Electron (Chromium + Node) |
| UI | web framework apa pun |
| Paket | electron-builder atau Electron Forge |
| Test | Playwright for Electron |

## Struktur Folder

```text
src/
  main/      # proses utama
  preload/   # contextBridge
  renderer/  # UI web
forge.config
package.json
```

## Langkah Build (Build Steps)

1. Pisahkan main, preload, dan renderer.
2. Aktifkan contextIsolation; jangan ekspos Node ke renderer.
3. Definisikan IPC bertipe dan terbatas.
4. Uji dengan Playwright.
5. Paketkan, tanda tangani, dan siapkan auto-update.

## Checklist Rilis (Release Checklist)

- [ ] Instal dan uninstal bersih.
- [ ] DPI tinggi, keyboard, dan screen reader diuji.
- [ ] Penandatanganan kode (code signing) selesai.
- [ ] Crash report aktif tanpa data pribadi.
- [ ] Mekanisme update dirancang.

Catatan: Perbarui Electron secara berkala; ia membawa Chromium sehingga patch keamanan penting.
