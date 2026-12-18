---
id: coding.frameworks.backend-api.express
title: "Express"
type: reference
domain: Coding
related:
  - Coding/Languages/Web-Core/javascript.md
  - Coding/Frameworks/Backend-API/NestJS.md
---

# Express

## Kapan dipakai
API atau web server Node.js yang minimal dan fleksibel. Jika butuh struktur opinionated, pertimbangkan NestJS.

## Sintaks inti
```js
import express from "express";

const app = express();
app.use(express.json({ limit: "100kb" }));

const router = express.Router();

router.get("/:id", async (req, res) => {
  const user = await repo.find(Number(req.params.id));
  if (!user) return res.status(404).json({ error: "not found" });
  res.json(user);
});

app.use("/users", router);

app.use((err, req, res, next) => {
  console.error(err);
  res.status(500).json({ error: "internal error" });
});

app.listen(process.env.PORT ?? 3000);
```

## Idiom
- Susun per fitur: router, service, repository.
- Validasi input dengan schema (Zod, Joi).
- Satu error handler terpusat di akhir.
- Konfigurasi dari environment variable.

## Perubahan Express 5
- Promise yang reject di handler otomatis diteruskan ke error handler.
- Sintaks path berubah: wildcard harus bernama (`/*splat`), opsional memakai `{}`.
- `req.body` bernilai `undefined` jika tidak diparse.
- Method lama seperti `res.send(status)` dan `app.del` dihapus.

## Pitfalls
- Error handler harus punya 4 parameter.
- Lupa `return` sehingga response dikirim dua kali.
- Mempercayai `req.body` tanpa validasi.
- Di belakang proxy tanpa `trust proxy` yang tepat.
- Stack trace bocor ke client.

## Tooling dan testing
- Security: `helmet`, rate limiting, CORS yang ketat.
- Logging: `pino`.
- Test: Supertest + Vitest atau `node --test`.
- Pisahkan `app` dari `listen` agar mudah diuji; tangani `SIGTERM`.
