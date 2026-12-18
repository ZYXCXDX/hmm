---
id: coding.frameworks.frontend-web.next.js
title: "Next.js"
type: reference
domain: Coding
related:
  - Coding/Frameworks/Frontend-Web/React.md
---

# Next.js

## Kapan dipakai
Aplikasi React full-stack dengan SSR, static rendering, streaming, dan SEO. Gunakan App Router untuk project baru.

## Sintaks inti
```tsx
// app/posts/[id]/page.tsx  (Server Component)
import { notFound } from "next/navigation";

export default async function Page({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const post = await getPost(id);
  if (!post) notFound();
  return <article><h1>{post.title}</h1></article>;
}

// app/actions.ts
"use server";
import { revalidatePath } from "next/cache";

export async function addPost(formData: FormData) {
  await requireUser();                       // selalu cek auth
  const title = String(formData.get("title") ?? "").trim();
  if (!title) return;
  await db.post.create({ data: { title } });
  revalidatePath("/posts");
}
```

## Idiom
- Server Component default; `"use client"` hanya untuk interaktivitas.
- `loading.tsx`, `error.tsx`, `<Suspense>` untuk streaming.
- `next/image`, `next/font`, `next/link`.
- `route.ts` untuk HTTP endpoint.

## Perubahan Next.js 16
- `middleware.ts` diganti `proxy.ts` (middleware deprecated).
- `params`, `cookies()`, `headers()` wajib di-`await`.
- Turbopack default; `next lint` dihapus.
- Cache Components (`cacheComponents: true`, directive `"use cache"`) direkomendasikan, menjadi default di versi 17.

## Pitfalls
- Secret bocor lewat `NEXT_PUBLIC_*` atau props ke client.
- Server Action adalah endpoint publik: validasi dan authorize.
- Waterfall fetch; pakai `Promise.all`.
- Mengandalkan proxy saja untuk authorization.

## Tooling dan testing
- `create-next-app`, `next build`.
- Vitest/Testing Library; Playwright untuk Server Component async.
- Pantau security advisory dan patch rutin.
