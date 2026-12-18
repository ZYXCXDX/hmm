---
id: coding.languages.mobile-specific.swift
title: "swift"
type: reference
domain: Coding
related:
  - Coding/General/Debugging.md
---

# Swift

## Kapan dipakai
Aplikasi iOS, macOS, watchOS, visionOS dengan SwiftUI/UIKit; juga server-side (Vapor).

## Sintaks inti
```swift
struct User: Codable, Identifiable {
    let id: Int
    var name: String
}

enum APIError: Error { case badStatus(Int) }

func fetchUser(id: Int) async throws -> User {
    let url = URL(string: "https://api.example.com/users/\(id)")!
    let (data, response) = try await URLSession.shared.data(from: url)
    let status = (response as? HTTPURLResponse)?.statusCode ?? -1
    guard status == 200 else { throw APIError.badStatus(status) }
    return try JSONDecoder().decode(User.self, from: data)
}

actor Cache {
    private var store: [Int: User] = [:]
    func get(_ id: Int) -> User? { store[id] }
    func put(_ u: User) { store[u.id] = u }
}
```

## Idiom
- `struct` (value type) sebagai default, `class` jika perlu identitas.
- `guard let` / `if let` untuk optional.
- Protocol + extension untuk berbagi perilaku.
- `async let` dan `TaskGroup` untuk paralel; `@MainActor` untuk kode UI.

## Pitfalls
- Force unwrap `!` dan `try!` pada data eksternal.
- Retain cycle di closure; pakai `[weak self]`.
- Mode Swift 6 mengecek data race secara ketat (`Sendable`, isolation).
- Actor bisa reentrant: state dapat berubah setelah `await`.
- Kerja berat di main actor membuat UI freeze.

## Tooling dan testing
- Xcode, Swift Package Manager (`swift build`, `swift test`).
- Test: Swift Testing (`@Test`, `#expect`) atau XCTest.
- Lint/format: SwiftLint, `swift-format`.
- Profiling: Instruments.
