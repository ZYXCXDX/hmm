---
id: coding.frameworks.frontend-web.vue
title: "Vue"
type: reference
domain: Coding
related:
  - Coding/Frameworks/Frontend-Web/Nuxt.md
---

# Vue

## Kapan dipakai
UI progresif, dari widget sampai SPA. Learning curve ramah; untuk SSR pakai Nuxt.

## Sintaks inti
```vue
<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'

const props = defineProps<{ title: string }>()
const emit = defineEmits<{ saved: [count: number] }>()

const items = ref<string[]>([])
const draft = ref('')
const count = computed(() => items.value.length)

function add() {
  if (!draft.value.trim()) return
  items.value.push(draft.value)
  draft.value = ''
  emit('saved', count.value)
}

watch(count, (n) => localStorage.setItem('n', String(n)))
onMounted(() => { /* akses DOM di sini */ })
</script>

<template>
  <h2>{{ props.title }} ({{ count }})</h2>
  <form @submit.prevent="add"><input v-model="draft" /></form>
  <li v-for="(item, i) in items" :key="i">{{ item }}</li>
</template>
```

## Idiom
- Composition API dengan `<script setup>`.
- Composables `useXxx` untuk logika bersama.
- `defineModel` untuk `v-model` komponen.
- State global: Pinia; routing: Vue Router.

## Pitfalls
- Lupa `.value` di script.
- Destructure `reactive` menghilangkan reaktivitas (`toRefs`).
- Mutasi props.
- `v-if` dan `v-for` pada elemen yang sama.
- `v-html` dengan input user.
- Vapor Mode (3.6) masih bertahap; cek status sebelum dipakai.

## Tooling dan testing
- `npm create vue`, Vite, `vue-tsc`, Vue DevTools.
- Vitest + Vue Test Utils; Playwright.
