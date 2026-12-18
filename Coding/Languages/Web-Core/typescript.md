---
id: coding.languages.web-core.typescript
title: "typescript"
type: reference
domain: Coding
related:
  - Coding/Languages/Web-Core/javascript.md
---

# TypeScript

## Kapan dipakai
JavaScript dengan static types untuk frontend, backend, dan library. Type hilang saat runtime.

## Sintaks inti
```ts
type Result<T> =
  | { ok: true; value: T }
  | { ok: false; error: string };

interface User { id: number; name: string; email?: string }

function unwrap<T>(r: Result<T>): T {
  if (r.ok) return r.value;          // narrowing
  throw new Error(r.error);
}

type UserPatch = Partial<Omit<User, "id">>;

const routes = {
  home: "/",
  user: "/users/:id",
} as const satisfies Record<string, string>;

function isUser(x: unknown): x is User {
  return typeof x === "object" && x !== null
    && "id" in x && typeof x.id === "number"
    && "name" in x && typeof x.name === "string";
}
```

## Idiom
- `unknown` untuk data luar, lalu validasi (mis. Zod) di boundary.
- Discriminated union + `never` untuk exhaustive check.
- Utility types: `Partial`, `Pick`, `Omit`, `Record`, `ReturnType`.
- Biarkan inference bekerja; anotasi di API publik.

## Pitfalls
- `any` dan `as` menyembunyikan bug.
- Mengira type memvalidasi data runtime.
- `!` non-null assertion tanpa alasan.
- Array index tidak menyertakan `undefined` kecuali `noUncheckedIndexedAccess`.

## Catatan TypeScript 7
- Compiler native (port ke Go); `strict` aktif secara default dan `types` default `[]`.
- Opsi lama seperti `baseUrl`, `target: es5`, dan `moduleResolution: node` kini error.
- 7.0 belum punya programmatic API: tool seperti typescript-eslint dan template Vue/Svelte/Angular/Astro masih perlu TypeScript 6. Cek status terbaru sebelum upgrade.

## Tooling dan testing
- `tsc --noEmit` di CI; `typescript-eslint` atau Biome.
- Jalankan file: `tsx`, atau type stripping bawaan Node.js versi baru.
- Test: Vitest atau Jest; test type dengan `expectTypeOf`.
