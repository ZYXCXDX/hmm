---
id: coding.languages.web-core.javascript
title: "javascript"
type: reference
domain: Coding
related:
  - Coding/Languages/Web-Core/typescript.md
  - Coding/Frameworks/Backend-API/Express.md
---

# JavaScript

## Kapan dipakai
Bahasa native browser; juga server (Node.js, Deno, Bun). Untuk codebase menengah ke atas, pertimbangkan TypeScript.

## Sintaks inti
```js
// ES modules
import { readFile } from "node:fs/promises";

const { name, tags = [] } = user;
const next = { ...user, tags: [...tags, "new"] };
const city = user.address?.city ?? "-";

async function getJson(url, { signal } = {}) {
  const res = await fetch(url, { signal });
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

const results = await Promise.allSettled(
  urls.map((u) => getJson(u, { signal: AbortSignal.timeout(5000) }))
);

const byRole = Object.groupBy(users, (u) => u.role);
const sorted = users.toSorted((a, b) => a.name.localeCompare(b.name));
```

## Idiom
- `const` default, `let` jika perlu, hindari `var`.
- `===`; `??` untuk nilai `null`/`undefined`.
- Array method (`map`, `filter`, `reduce`, `find`).
- `async/await` dengan `try/catch` di boundary.

## Pitfalls
- `fetch` tidak reject pada status 4xx/5xx.
- `forEach` dengan callback `async` tidak menunggu; pakai `for...of` atau `Promise.all`.
- `this` hilang saat method dilepas dari objeknya.
- `0.1 + 0.2 !== 0.3`; `sort()` default membandingkan sebagai string.
- `innerHTML` dengan input user menimbulkan XSS; pakai `textContent`.
- Shallow copy pada objek bersarang (`structuredClone` untuk deep copy).

## Tooling dan testing
- Lint/format: ESLint (flat config), Prettier, atau Biome.
- Build: Vite, esbuild.
- Test: Vitest, Jest, `node --test`; E2E: Playwright.
