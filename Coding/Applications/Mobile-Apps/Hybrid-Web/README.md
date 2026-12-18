---
id: coding.applications.mobile-apps.hybrid-web
title: "Mobile Hybrid Web"
type: blueprint
domain: Coding
---

# Mobile Hybrid Web

## Kapan Pakai

- Web app sudah ada dan perlu hadir di store.
- Fitur native terbatas: kamera, push, file.

Jangan pakai bila: UI butuh animasi atau gesture berat.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Wrapper | Capacitor |
| UI | Ionic atau framework web yang sudah dipakai |
| Data lokal | SQLite plugin atau IndexedDB |

## Struktur Folder

```text
app/
  src/           # web app
  dist/          # hasil build
  android/
  ios/
  capacitor.config
```

## Langkah Build

1. Rapikan web app agar mobile-first.
2. Tambah Capacitor dan platform.
3. Ganti API browser yang tidak cocok dengan plugin.
4. Atur safe area, tombol back, deep link.
5. Uji device dan kirim beta.

## Checklist Rilis

- [ ] Terasa seperti aplikasi, bukan sekadar situs dibungkus.
- [ ] Jalan saat koneksi buruk.
- [ ] WebView hanya memuat origin tepercaya.
- [ ] Ketentuan store dicek.

## Blueprint Detail

- [Capacitor](Capacitor.md)
- [Ionic Framework](Ionic.md)
- [Progressive Web App (PWA)](PWA.md)
