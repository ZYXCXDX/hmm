---
id: coding.languages.general-purpose.cpp
title: "cpp"
type: reference
domain: Coding
related:
  - Coding/Languages/General-Purpose/c.md
  - Coding/Languages/General-Purpose/rust.md
---

# C++

## Kapan dipakai
Game engine, trading, HPC, browser, dan sistem yang butuh kontrol performa dengan abstraksi tinggi. Targetkan modern C++ (C++20 ke atas jika toolchain mendukung).

## Sintaks inti
```cpp
#include <algorithm>
#include <memory>
#include <optional>
#include <string>
#include <vector>

struct User { int id; std::string name; };

std::optional<User> find(const std::vector<User>& users, int id) {
    auto it = std::ranges::find(users, id, &User::id);
    if (it == users.end()) return std::nullopt;
    return *it;
}

auto owner = std::make_unique<User>(1, "Ani");  // ownership jelas

for (const auto& [id, name] : std::vector<User>{{2, "Budi"}}) { }
```

## Idiom
- RAII: resource dilepas oleh destructor.
- Rule of Zero: biarkan member (`vector`, `unique_ptr`) mengurus copy/move.
- `std::unique_ptr` sebagai default, `shared_ptr` hanya jika ownership memang dibagi.
- Parameter baca: `const T&`, `std::string_view`, `std::span<T>`.
- `constexpr`, `enum class`, `override`, `[[nodiscard]]`.
- Error: exception atau `std::expected` (C++23), pilih satu konvensi per codebase.

## Pitfalls
- Dangling reference/`string_view` ke objek temporary.
- Iterator invalid setelah `push_back` atau `erase`.
- Raw `new`/`delete` di kode aplikasi.
- Base class polimorfik tanpa virtual destructor.
- Object slicing saat menyalin derived ke base by value.
- Data race tanpa `std::mutex`/`std::atomic`.

## Tooling dan testing
- Build: CMake; dependency: vcpkg atau Conan.
- Flags: `-Wall -Wextra -Wpedantic`, sanitizer ASan/UBSan/TSan.
- Format/lint: `clang-format`, `clang-tidy`.
- Test: GoogleTest, Catch2; benchmark: Google Benchmark.
