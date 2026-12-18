---
id: coding.languages.general-purpose.java
title: "java"
type: reference
domain: Coding
related:
  - Coding/Frameworks/Backend-API/Spring-Boot.md
  - Coding/Languages/Mobile-Specific/kotlin.md
---

# Java

## Kapan dipakai
Backend enterprise, big data, dan sistem jangka panjang di JVM. Pakai rilis LTS yang masih didukung.

## Sintaks inti
```java
public record User(long id, String name, String email) {}

sealed interface Result permits Ok, Err {}
record Ok(User user) implements Result {}
record Err(String reason) implements Result {}

static String describe(Result r) {
    return switch (r) {
        case Ok(var user) -> "ok " + user.name();
        case Err(var reason) -> "gagal: " + reason;
    };
}

var names = users.stream()
    .filter(u -> u.email() != null)
    .map(User::name)
    .toList();
```

Virtual threads untuk beban I/O:
```java
try (var exec = Executors.newVirtualThreadPerTaskExecutor()) {
    exec.submit(() -> fetch(url));
}
```

## Idiom
- Immutability: `record`, `final`, `List.of()`.
- `Optional` untuk return value, bukan field atau parameter.
- try-with-resources untuk semua `AutoCloseable`.
- Constructor injection; composition di atas inheritance.

## Pitfalls
- `==` pada `String`/`Integer` membandingkan referensi; pakai `equals`.
- Override `equals` tanpa `hashCode`.
- Mengubah collection saat di-iterasi (`ConcurrentModificationException`).
- Menelan `InterruptedException`; panggil `Thread.currentThread().interrupt()`.
- `toList()` pada stream menghasilkan list unmodifiable.
- Jangan pool virtual thread.

## Tooling dan testing
- Build: Maven atau Gradle.
- Test: JUnit, AssertJ, Mockito, Testcontainers.
- Kualitas: SpotBugs, Error Prone, Checkstyle, Spotless.
- Profiling: JDK Flight Recorder, `jcmd`, async-profiler.
