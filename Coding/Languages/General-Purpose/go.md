---
id: coding.languages.general-purpose.go
title: "go"
type: reference
domain: Coding
related:
  - Coding/Frameworks/Backend-API/Gin-Fiber.md
---

# Go

## Kapan dipakai
Service backend, CLI, tooling infrastruktur, dan sistem concurrent. Single binary, build cepat, standard library kuat.

## Sintaks inti
```go
var ErrNotFound = errors.New("not found")

type Store interface {
	Get(ctx context.Context, id int) (User, error)
}

func Load(ctx context.Context, s Store, id int) (User, error) {
	u, err := s.Get(ctx, id)
	if err != nil {
		return User{}, fmt.Errorf("load user %d: %w", id, err)
	}
	return u, nil
}
```

Concurrency dengan `errgroup` (`golang.org/x/sync/errgroup`):
```go
g, ctx := errgroup.WithContext(ctx)
g.SetLimit(8)
for _, id := range ids {
	g.Go(func() error { return process(ctx, id) })
}
if err := g.Wait(); err != nil { return err }
```

## Idiom
- Interface kecil, didefinisikan di sisi pemakai.
- `context.Context` sebagai parameter pertama.
- Cek error dengan `errors.Is` / `errors.As`.
- `defer` untuk cleanup; logging terstruktur dengan `log/slog`.
- Zero value yang langsung berguna.

## Pitfalls
- Goroutine leak karena channel tidak pernah dibaca/ditutup.
- Menulis `map` dari banyak goroutine tanpa mutex.
- `nil` pointer di dalam interface membuat interface tidak `== nil`.
- Slice berbagi backing array; `append` bisa mengubah data asal.
- `defer` di dalam loop panjang baru jalan saat fungsi selesai.
- Sejak Go 1.22 variabel loop baru per iterasi (tergantung versi `go` di `go.mod`).

## Tooling dan testing
- `gofmt`, `go vet`, `staticcheck`, `golangci-lint`.
- `go test ./... -race -cover`; table-driven test dengan `t.Run`.
- `go test -bench .`, `pprof`, `govulncheck`, `go mod tidy`.
