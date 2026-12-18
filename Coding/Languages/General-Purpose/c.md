---
id: coding.languages.general-purpose.c
title: "c"
type: reference
domain: Coding
related:
  - Coding/Languages/General-Purpose/cpp.md
  - Coding/General/Debugging.md
---

# C

## Kapan dipakai
Embedded, kernel, driver, runtime, dan library yang harus punya ABI stabil. Hindari untuk aplikasi bisnis biasa karena memory management manual.

## Sintaks inti
```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { char *data; size_t len; } Str;

int str_init(Str *s, const char *src) {
    s->len = strlen(src);
    s->data = malloc(s->len + 1);
    if (!s->data) return -1;            /* selalu cek alokasi */
    memcpy(s->data, src, s->len + 1);
    return 0;
}

void str_free(Str *s) { free(s->data); s->data = NULL; s->len = 0; }
```

## Idiom
- Return code `int` untuk error, hasil lewat output parameter.
- Satu jalur cleanup dengan `goto cleanup;` pada fungsi yang memegang banyak resource.
- `const` untuk pointer input; `static` untuk fungsi internal file.
- Kirim ukuran buffer bersama pointer: `void f(char *buf, size_t cap)`.
- Pakai `snprintf`, bukan `sprintf`/`strcpy`; `gets` sudah dihapus dari standar.

## Pitfalls
- Buffer overflow, use-after-free, double free, memory leak.
- Signed integer overflow adalah undefined behavior.
- `sizeof(arr)` pada parameter fungsi menghasilkan ukuran pointer.
- `realloc` langsung ke pointer asal membocorkan memori jika gagal; tampung dulu di variabel sementara.
- Macro tanpa tanda kurung: `#define SQ(x) ((x) * (x))`, dan argumennya tetap bisa dievaluasi dua kali.

## Tooling dan testing
- Compiler: `gcc`/`clang` dengan `-Wall -Wextra -Werror -std=c17` (atau standar lebih baru bila toolchain mendukung).
- Runtime check: `-fsanitize=address,undefined -g`.
- Analisis: `clang-tidy`, `cppcheck`, `valgrind`; debugger `gdb`/`lldb`.
- Test: Unity, CMocka. Build: Make atau CMake.
- Fuzzing parser input dengan libFuzzer atau AFL++.
