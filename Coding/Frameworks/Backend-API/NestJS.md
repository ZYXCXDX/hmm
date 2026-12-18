---
id: coding.frameworks.backend-api.nestjs
title: "NestJS"
type: reference
domain: Coding
related:
  - Coding/Languages/Web-Core/typescript.md
  - Coding/Frameworks/Backend-API/Express.md
---

# NestJS

## Kapan dipakai
Backend TypeScript yang terstruktur untuk tim besar: modules, DI, decorators. Adapter Express atau Fastify.

## Sintaks inti
```ts
export class CreateUserDto {
  @IsEmail() email!: string;
  @MinLength(2) name!: string;
}

@Injectable()
export class UsersService {
  create(dto: CreateUserDto) { return { id: 1, ...dto }; }
}

@Controller('users')
export class UsersController {
  constructor(private readonly users: UsersService) {}

  @Post()
  create(@Body() dto: CreateUserDto) { return this.users.create(dto); }
}

@Module({ controllers: [UsersController], providers: [UsersService] })
export class UsersModule {}

// main.ts
app.useGlobalPipes(new ValidationPipe({ whitelist: true, transform: true }));
```

## Idiom
- Satu module per domain.
- Guard untuk auth, Pipe untuk validasi, Interceptor untuk cross-cutting, Filter untuk error.
- `ConfigModule` untuk konfigurasi.
- `HttpException` turunan seperti `NotFoundException`.

## Catatan NestJS 12
- Package inti dirilis sebagai ESM; cek setup bootstrap, bundler, dan test runner saat upgrade.
- Decorator seperti `@Body` mendukung Standard Schema (Zod, Valibot) lewat opsi `schema`.
- Project ESM baru default ke Vitest; lint template memakai oxlint.

## Pitfalls
- Circular dependency antar module (`forwardRef` adalah tanda desain perlu dibenahi).
- Lupa export provider yang dipakai module lain.
- DTO berupa `interface` tidak bisa divalidasi saat runtime.
- Request-scoped provider menambah overhead.

## Tooling dan testing
- CLI: `nest new`, `nest g resource`.
- Unit test: `Test.createTestingModule()` dengan provider di-mock.
- E2E: Supertest. Docs API: `@nestjs/swagger`.
