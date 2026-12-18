---
id: coding.frameworks.frontend-web.react
title: "React"
type: reference
domain: Coding
related:
  - Coding/Frameworks/Frontend-Web/Next.js.md
  - Coding/Languages/Web-Core/typescript.md
---

# React

## Kapan dipakai
UI interaktif berbasis komponen. Untuk aplikasi baru pakai framework (Next.js, React Router) atau Vite; Create React App sudah deprecated.

## Sintaks inti
```tsx
import { useEffect, useState } from "react";

export function Users({ query }: { query: string }) {
  const [users, setUsers] = useState<User[]>([]);

  useEffect(() => {
    const ctrl = new AbortController();
    fetch(`/api/users?q=${encodeURIComponent(query)}`, { signal: ctrl.signal })
      .then((r) => r.json())
      .then(setUsers)
      .catch((e) => { if (e.name !== "AbortError") console.error(e); });
    return () => ctrl.abort();
  }, [query]);

  return <ul>{users.map((u) => <li key={u.id}>{u.name}</li>)}</ul>;
}
```

## Idiom
- State sedekat mungkin dengan pemakainya; turunkan nilai saat render.
- Data server: TanStack Query, SWR, atau loader framework.
- React 19: Actions, `useActionState`, `useOptimistic`, `use`, `ref` sebagai prop.
- React Compiler mengurangi kebutuhan `useMemo`/`useCallback` manual.

## Pitfalls
- `useEffect` untuk menghitung derived state.
- Mutasi state langsung.
- `key` memakai index pada list yang berubah urutan.
- Hook dipanggil kondisional.
- Dependency effect tidak lengkap (stale closure).
- `dangerouslySetInnerHTML` tanpa sanitasi.

## Tooling dan testing
- `eslint-plugin-react-hooks`, React DevTools.
- Vitest + React Testing Library (query by role); MSW; Playwright.
