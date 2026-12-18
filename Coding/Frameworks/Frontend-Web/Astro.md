---
id: coding.frameworks.frontend-web.astro
title: "Astro"
type: reference
domain: Coding
related:
  - Coding/Frameworks/Frontend-Web/Next.js.md
---

# Astro

## Kapan dipakai
Situs berfokus konten: blog, docs, marketing. Output HTML dengan JavaScript minimal (islands).

## Sintaks inti
```astro
---
// src/pages/blog/[id].astro
import { getCollection, render } from "astro:content";
import Counter from "../../components/Counter.jsx";

export async function getStaticPaths() {
  const posts = await getCollection("blog");
  return posts.map((post) => ({ params: { id: post.id }, props: { post } }));
}

const { post } = Astro.props;
const { Content } = await render(post);
---
<article>
  <h1>{post.data.title}</h1>
  <Content />
  <Counter client:visible />
</article>
```

## Content collections
```ts
// src/content.config.ts
import { defineCollection } from "astro:content";
import { glob } from "astro/loaders";
import { z } from "astro/zod";

const blog = defineCollection({
  loader: glob({ pattern: "**/*.md", base: "./src/content/blog" }),
  schema: z.object({ title: z.string(), date: z.coerce.date() }),
});
export const collections = { blog };
```

## Idiom
- Default tanpa JS; hydrate seperlunya (`client:load`, `client:idle`, `client:visible`).
- Komponen React/Vue/Svelte bisa dipakai lewat integration.
- Server islands (`server:defer`) untuk bagian dinamis.
- Adapter jika perlu render on-demand.

## Pitfalls
- Komponen interaktif tanpa directive `client:*` tidak jalan di browser.
- Frontmatter berjalan di server/build, bukan di client.
- Contoh lama memakai `Astro.glob` atau content collection tanpa loader.
- Upgrade major (6, 7) membawa breaking changes; baca upgrade guide.

## Tooling dan testing
- `npm create astro`, `astro dev`, `astro check`, `astro build`.
- Test: Vitest, Playwright; Lighthouse untuk performa.
