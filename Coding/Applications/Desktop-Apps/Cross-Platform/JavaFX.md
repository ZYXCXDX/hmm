---
id: coding.applications.desktop-apps.cross-platform.javafx
title: "Blueprint: JavaFX"
type: blueprint
domain: Coding
related:
  - Coding/Languages/General-Purpose/java.md
---

# JavaFX

UI desktop lintas OS di JVM.

## Kapan Pakai (Use When)

- Tim Java/Kotlin yang butuh GUI desktop.
- Aplikasi bisnis atau alat ilmiah.
- Satu runtime di Windows/macOS/Linux.

Jangan pakai bila: butuh tampilan sangat native atau distribusi sangat kecil.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Bahasa | Java (atau Kotlin) |
| Build | Maven/Gradle |
| UI | JavaFX + FXML + CSS |
| Paket | jlink + jpackage |

## Struktur Folder

```text
src/main/
  java/<pkg>/ controller  model
  resources/ fxml css
pom.xml atau build.gradle
```

## Langkah Build (Build Steps)

1. Siapkan JDK dan dependensi JavaFX.
2. Susun MVC/MVVM dengan FXML.
3. Style dengan CSS.
4. Uji (mis. TestFX).
5. Buat runtime dengan jlink dan installer dengan jpackage.

## Checklist Rilis (Release Checklist)

- [ ] Instal dan uninstal bersih.
- [ ] DPI tinggi, keyboard, dan screen reader diuji.
- [ ] Penandatanganan kode (code signing) selesai.
- [ ] Crash report aktif tanpa data pribadi.
- [ ] Mekanisme update dirancang.

Catatan: JavaFX dikembangkan sebagai proyek OpenJFX terpisah dari JDK; tambahkan sebagai dependensi.
