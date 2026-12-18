---
id: coding.frameworks.mobile-and-desktop.electron
title: "Electron"
type: reference
domain: Coding
related:
  - Coding/Frameworks/Mobile-and-Desktop/Tauri.md
---

# Electron

## Kapan dipakai
Desktop app lintas platform dengan web stack dan akses Node.js. Konsekuensi: ukuran dan memori besar karena membawa Chromium.

## Sintaks inti
```js
// main.js
import { app, BrowserWindow, ipcMain } from "electron";
import path from "node:path";

app.whenReady().then(() => {
  ipcMain.handle("note:save", (_e, text) => saveNote(String(text)));
  const win = new BrowserWindow({
    webPreferences: {
      preload: path.join(import.meta.dirname, "preload.cjs"),
      contextIsolation: true,
      nodeIntegration: false,
      sandbox: true,
    },
  });
  win.loadFile("index.html");
});

// preload.cjs
const { contextBridge, ipcRenderer } = require("electron");
contextBridge.exposeInMainWorld("api", {
  saveNote: (text) => ipcRenderer.invoke("note:save", text),
});
```

## Idiom
- Main untuk OS, renderer untuk UI, preload sebagai jembatan sempit.
- `ipcRenderer.invoke` / `ipcMain.handle`.
- Kerja berat di `utilityProcess`.

## Pitfalls
- `nodeIntegration: true` atau mematikan sandbox.
- Meng-expose `ipcRenderer` utuh.
- Tidak memvalidasi argumen dan sender IPC.
- Memuat konten remote tanpa CSP dan pembatasan navigasi.
- Versi lama cepat habis masa support; upgrade rutin dan baca breaking changes.

## Tooling dan testing
- Electron Forge atau electron-builder; code signing dan notarization.
- Auto update dengan `autoUpdater`.
- E2E: Playwright (dukungan Electron) atau WebdriverIO.
