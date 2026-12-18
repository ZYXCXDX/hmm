---
id: coding.applications.mobile-apps.hybrid-web.capacitor
title: "Blueprint: Capacitor"
type: blueprint
domain: Coding
related:
  - Coding/Frameworks/Frontend-Web/React.md
  - Coding/Languages/Web-Core/typescript.md
  - Coding/Languages/Web-Core/html.md
---

# Capacitor

Aplikasi web yang dikemas (Capacitor) menjadi aplikasi mobile atau aplikasi terpasang.

## Kapan Pakai (Use When)

- Sudah punya aplikasi web dan ingin ke store/terpasang.
- Tim berkeahlian web.
- Fitur native cukup lewat plugin.

Jangan pakai bila: game berat, AR, atau UI native yang sangat kompleks.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Runtime | Capacitor (webview + plugin) |
| Web | framework web apa pun |
| Native | Android Studio, Xcode |
| Plugin | resmi + komunitas |

## Struktur Folder

```text
web/            # app web
dist/ atau build/
android/  ios/
capacitor.config.ts
package.json
```

## Langkah Build (Build Steps)

1. Bangun app web (`npm run build`).
2. `npx cap init`, lalu `npx cap add android` / `ios`.
3. `npx cap sync` setiap build web baru.
4. Buka di Android Studio/Xcode dan uji di perangkat.
5. Tanda tangani lalu unggah ke store.

## Checklist Rilis (Release Checklist)

- [ ] Aplikasi usable offline sesuai kebutuhan.
- [ ] Permission dan plugin diuji di perangkat nyata.
- [ ] Splash, ikon, dan metadata lengkap.
- [ ] Performa scroll dan startup diukur.
- [ ] Kebijakan store dipenuhi (bukan sekadar situs terbungkus).

Catatan: Capacitor open source dan dapat dipakai tanpa Ionic UI.
