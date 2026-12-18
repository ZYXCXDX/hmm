---
id: coding.frameworks.frontend-web.svelte
title: "Svelte"
type: reference
domain: Coding
related:
  - Coding/Frameworks/Frontend-Web/SvelteKit.md
---

# Svelte

## Kapan dipakai
UI dengan bundle kecil dan sintaks ringkas berbasis compiler. Untuk aplikasi penuh gunakan SvelteKit.

## Sintaks inti (Svelte 5, runes)
```svelte
<script lang="ts">
  let { title = "Todo", onsave }: { title?: string; onsave?: (n: number) => void } = $props();
  let items = $state<string[]>([]);
  let draft = $state("");
  let count = $derived(items.length);

  function add(event: SubmitEvent) {
    event.preventDefault();
    if (!draft.trim()) return;
    items.push(draft);
    draft = "";
    onsave?.(items.length);
  }
</script>

<h2>{title} ({count})</h2>
<form onsubmit={add}>
  <input bind:value={draft} aria-label="Item baru" />
  <button>Tambah</button>
</form>
{#each items as item}
  <p>{item}</p>
{:else}
  <p>Kosong</p>
{/each}
```

## Idiom
- `$state`, `$derived`, `$effect`, `$props`.
- Event sebagai attribute (`onclick`), bukan `on:click`.
- Snippet dan `{@render}` menggantikan slot.
- State bersama di file `.svelte.ts`.

## Pitfalls
- `$effect` untuk menyinkronkan state (pakai `$derived`).
- Destructure nilai reaktif sehingga kehilangan reaktivitas.
- Mencampur sintaks legacy (`export let`, `$:`) dengan runes.
- `{@html}` dengan input tak tepercaya.

## Tooling dan testing
- `npx sv create`, `svelte-check`, Svelte VS Code extension.
- Migrasi: `npx sv migrate`.
- Vitest, Testing Library; Playwright.
