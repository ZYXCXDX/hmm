---
id: coding.frameworks.mobile-and-desktop.flutter
title: "Flutter"
type: reference
domain: Coding
related:
  - Coding/Languages/Mobile-Specific/dart.md
---

# Flutter

## Kapan dipakai
Satu codebase untuk Android, iOS, web, dan desktop dengan UI konsisten.

## Sintaks inti
```dart
import 'package:material_ui/material_ui.dart';

void main() => runApp(const MaterialApp(home: CounterPage()));

class CounterPage extends StatefulWidget {
  const CounterPage({super.key});
  @override
  State<CounterPage> createState() => _CounterPageState();
}

class _CounterPageState extends State<CounterPage> {
  int _count = 0;

  @override
  Widget build(BuildContext context) => Scaffold(
        appBar: AppBar(title: const Text('Counter')),
        body: Center(child: Text('$_count')),
        floatingActionButton: FloatingActionButton(
          onPressed: () => setState(() => _count++),
          child: const Icon(Icons.add),
        ),
      );
}
```

## Catatan Material/Cupertino
Sejak Flutter 3.50, `package:flutter/material.dart` dan `cupertino.dart` deprecated; widget pindah ke package `material_ui` dan `cupertino_ui` (`flutter pub add material_ui`). Migrasi import: `dart fix --apply --code=migrate_design_widgets`.

## Idiom
- Komposisi widget kecil, `const` constructor.
- State: `setState` untuk lokal; Riverpod atau Bloc untuk app.
- `go_router` untuk navigasi; `ListView.builder` untuk list panjang.

## Pitfalls
- Membuat `Future` di dalam `build` (dipanggil ulang).
- Pakai `BuildContext` setelah `await` tanpa cek `mounted`.
- Controller tidak di-`dispose`.
- Overflow layout karena constraint tak dibatasi (`Expanded`).

## Tooling dan testing
- `flutter doctor`, `analyze`, `test`, DevTools.
- Unit, widget, golden, dan `integration_test`.
