---
id: coding.languages.mobile-specific.kotlin
title: "kotlin"
type: reference
domain: Coding
related:
  - Coding/Frameworks/Mobile-and-Desktop/KMP.md
  - Coding/Languages/General-Purpose/java.md
---

# Kotlin

## Kapan dipakai
Android (bahasa utama), backend JVM (Ktor, Spring Boot), dan Kotlin Multiplatform.

## Sintaks inti
```kotlin
data class User(val id: Int, val name: String, val email: String? = null)

sealed interface UiState {
    data object Loading : UiState
    data class Success(val users: List<User>) : UiState
    data class Error(val message: String) : UiState
}

fun render(state: UiState): String = when (state) {
    UiState.Loading -> "..."
    is UiState.Success -> state.users.joinToString { it.name }
    is UiState.Error -> state.message
}

suspend fun loadBoth(api: Api): Pair<User, User> = coroutineScope {
    val a = async { api.user(1) }
    val b = async { api.user(2) }
    a.await() to b.await()
}
```

## Idiom
- `val` di atas `var`; tipe non-null sebagai default.
- `?.`, `?:`, `let`, `apply`, `also` seperlunya.
- Extension function untuk utilitas.
- Structured concurrency; `Flow`/`StateFlow` untuk stream.
- `require` / `check` untuk precondition.

## Pitfalls
- `!!` memindahkan NPE, bukan menyelesaikannya.
- `GlobalScope` membuat coroutine bocor.
- `runCatching` / `catch (e: Exception)` menelan `CancellationException`; lempar ulang.
- Platform type dari Java bisa `null` tanpa peringatan.
- `lateinit` diakses sebelum inisialisasi.
- Scope function bertumpuk sulit dibaca.

## Tooling dan testing
- Build: Gradle Kotlin DSL dengan version catalog.
- Lint/format: ktlint, detekt.
- Test: `kotlin.test`, JUnit, MockK, `kotlinx-coroutines-test` (`runTest`), Turbine untuk Flow.
