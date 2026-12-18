---
id: coding.frameworks.frontend-web.sveltekit
title: "SvelteKit"
type: reference
domain: Coding
related:
  - Coding/Frameworks/Frontend-Web/Svelte.md
---

# SvelteKit

## Kapan dipakai
Framework full-stack Svelte: routing berbasis file, SSR/SSG, form actions, banyak adapter.

## Sintaks inti
```ts
// src/routes/posts/[id]/+page.server.ts
import { error, fail } from "@sveltejs/kit";
import type { Actions, PageServerLoad } from "./$types";

export const load: PageServerLoad = async ({ params }) => {
  const post = await findPost(params.id);
  if (!post) error(404, "Post tidak ditemukan");
  return { post };
};

export const actions: Actions = {
  default: async ({ request, params }) => {
    const data = await request.formData();
    const text = String(data.get("text") ?? "").trim();
    if (!text) return fail(400, { missing: true });
    await addComment(params.id, text);
    return { success: true };
  },
};
```

```svelte
<script lang="ts">
  let { data, form } = $props();
</script>
<h1>{data.post.title}</h1>
<form method="POST"><input name="text" /><button>Kirim</button></form>
{#if form?.missing}<p>Komentar wajib diisi</p>{/if}
```

## Perubahan SvelteKit 3
- Konfigurasi pindah ke plugin `sveltekit()` di `vite.config`; `svelte.config.js` tidak dipakai.
- `$app/stores` dihapus (pakai `$app/state`); `$env/*` deprecated (pakai `$app/env/*`); `$lib` menjadi `#lib`.
- Remote functions masih experimental.

## Pitfalls
- State module di server dibagi antar user.
- Secret diimpor ke kode client.
- Auth hanya di layout `load`; cek di tiap endpoint/action atau `hooks.server.ts`.

## Tooling dan testing
- `npx sv create`, `svelte-check`, `npx sv migrate sveltekit-3`.
- Vitest, Playwright.
