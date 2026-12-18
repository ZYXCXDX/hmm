---
id: coding.frameworks.frontend-web.angular
title: "Angular"
type: reference
domain: Coding
related:
  - Coding/Languages/Web-Core/typescript.md
---

# Angular

## Kapan dipakai
Aplikasi enterprise besar yang butuh konvensi lengkap: routing, forms, HTTP, DI bawaan.

## Sintaks inti
```ts
@Component({
  selector: 'app-todos',
  template: `
    <input #box (keyup.enter)="add(box.value); box.value = ''" aria-label="Todo baru">
    @for (t of todos(); track t.id) {
      <li>{{ t.title }}</li>
    } @empty {
      <li>Kosong</li>
    }
    <p>Total: {{ count() }}</p>
  `,
})
export class Todos {
  private http = inject(HttpClient);
  readonly todos = signal<Todo[]>([]);
  readonly count = computed(() => this.todos().length);

  add(title: string) {
    this.todos.update(list => [...list, { id: Date.now(), title }]);
  }
}
```

## Idiom
- Standalone component (default); `inject()` untuk DI.
- Signals untuk state; `input()`, `output()`, `model()`.
- Control flow `@if`, `@for`, `@switch`; `@defer` untuk lazy.
- `resource` / `httpResource` untuk data async.

## Perubahan yang perlu diketahui
- Zoneless menjadi default untuk project baru (v21).
- v22: `OnPush` default (strategi lama bernama `Eager`), Signal Forms production-ready, decorator `@Service()` tersedia.
- `*ngIf` / `*ngFor` sudah deprecated.

## Pitfalls
- Mutasi array/objek di signal tanpa membuat referensi baru.
- Subscription RxJS bocor; pakai `takeUntilDestroyed` atau `toSignal`.
- Method mahal dipanggil dari template.
- `effect` untuk menurunkan state (pakai `computed`).

## Tooling dan testing
- CLI: `ng new`, `ng generate`, `ng update`, `ng test`.
- Vitest default di project baru; `TestBed`; E2E Playwright.
