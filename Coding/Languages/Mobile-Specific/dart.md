---
id: coding.languages.mobile-specific.dart
title: "dart"
type: reference
domain: Coding
related:
  - Coding/Frameworks/Mobile-and-Desktop/Flutter.md
---

# Dart

## Kapan dipakai
Bahasa untuk Flutter (mobile, web, desktop); juga bisa untuk CLI dan server. Sound null safety.

## Sintaks inti
```dart
sealed class LoadState {}
class Loading extends LoadState {}
class Done extends LoadState { Done(this.items); final List<String> items; }
class Failed extends LoadState { Failed(this.error); final Object error; }

String describe(LoadState s) => switch (s) {
  Loading() => 'memuat',
  Done(:final items) => '${items.length} item',
  Failed(:final error) => 'gagal: $error',
};

Future<List<String>> fetchAll(List<Uri> urls) =>
    Future.wait(urls.map(fetch));

// record dan destructuring
(int, String) pair() => (1, 'a');
final (id, label) = pair();
```

## Idiom
- `final` dan `const` sebisa mungkin.
- `?.`, `??`, `??=`; hindari `!`.
- Named parameter dengan `required`.
- `Stream` untuk data berkelanjutan, `Future` untuk sekali.
- Collection `if` / `for` / spread `...`.
- `Isolate.run` untuk kerja CPU berat.

## Pitfalls
- Lupa `await` sehingga error hilang.
- `StreamSubscription` / controller tidak di-`cancel`/`close`.
- `late` yang diakses sebelum diisi.
- `dynamic` yang mematikan type check.
- Kerja berat di main isolate membuat UI jank.

## Tooling dan testing
- `dart format`, `dart analyze`, `dart fix --apply`, `dart test`.
- Lint: paket `lints` atau `flutter_lints` di `analysis_options.yaml`.
- Dependency: `pubspec.yaml`, `dart pub add`.
- Code generation: `build_runner` (mis. `json_serializable`, `freezed`).
