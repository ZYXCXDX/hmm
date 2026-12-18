---
id: coding.frameworks.mobile-and-desktop.kmp
title: "KMP"
type: reference
domain: Coding
related:
  - Coding/Languages/Mobile-Specific/kotlin.md
---

# Kotlin Multiplatform (KMP)

## Kapan dipakai
Berbagi business logic (networking, data, domain) antar Android, iOS, desktop, dan server, dengan UI native. Compose Multiplatform jika UI juga ingin dibagi.

## Struktur
```
shared/src/commonMain   # kode bersama
shared/src/androidMain  # implementasi Android
shared/src/iosMain      # implementasi iOS
androidApp/  iosApp/    # entry point per platform
```

## Sintaks inti
```kotlin
// commonMain
expect fun platformName(): String

class Greeting { fun text() = "Halo dari ${platformName()}" }

// androidMain
actual fun platformName() = "Android ${android.os.Build.VERSION.SDK_INT}"

// iosMain
actual fun platformName(): String =
    platform.UIKit.UIDevice.currentDevice.systemName
```

## Idiom
- Utamakan interface + DI; `expect/actual` seperlunya.
- Library multiplatform: Ktor, kotlinx.serialization, coroutines, SQLDelight atau Room, Koin.
- API publik yang ramah Swift.

## Pitfalls
- Library JVM-only dipakai di `commonMain`.
- `suspend`/`Flow` kurang nyaman dari Swift; pertimbangkan SKIE atau wrapper.
- Exception tanpa `@Throws` bisa crash di iOS.
- Build iOS butuh macOS dan Xcode.
- Dengan Android Gradle Plugin 9, modul shared memakai plugin `com.android.kotlin.multiplatform.library` dan app Android dipisah modulnya.

## Tooling dan testing
- Android Studio atau IntelliJ dengan plugin KMP.
- Test di `commonTest` dengan `kotlin.test`; `./gradlew allTests`.
- Versi Kotlin, Gradle, AGP, dan Xcode harus kompatibel; cek compatibility guide.
