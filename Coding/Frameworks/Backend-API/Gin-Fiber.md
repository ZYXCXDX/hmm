---
id: coding.frameworks.backend-api.gin-fiber
title: "Gin-Fiber"
type: reference
domain: Coding
related:
  - Coding/Languages/General-Purpose/go.md
---

# Gin dan Fiber (Go)

## Kapan dipakai
HTTP API di Go. Gin berbasis `net/http`, ekosistem luas. Fiber bergaya Express, berbasis `fasthttp`. Untuk routing sederhana, `net/http` bawaan sudah mendukung method dan path parameter.

## Gin
```go
type CreateUser struct {
	Name  string `json:"name" binding:"required"`
	Email string `json:"email" binding:"required,email"`
}

r := gin.Default()
r.POST("/users", func(c *gin.Context) {
	var in CreateUser
	if err := c.ShouldBindJSON(&in); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"error": err.Error()})
		return
	}
	c.JSON(http.StatusCreated, in)
})
r.Run(":8080")
```

## Fiber v3
```go
app := fiber.New()
app.Post("/users", func(c fiber.Ctx) error {
	var in CreateUser
	if err := c.Bind().Body(&in); err != nil {
		return fiber.NewError(fiber.StatusBadRequest, err.Error())
	}
	return c.Status(fiber.StatusCreated).JSON(in)
})
log.Fatal(app.Listen(":8080"))
```

## Migrasi Fiber v2 ke v3
- `*fiber.Ctx` menjadi interface `fiber.Ctx`; `BodyParser` diganti `Bind()`.
- `app.Static` pindah ke middleware `static`; opsi `Listen` lewat `ListenConfig`.
- Tag `binding` di atas hanya divalidasi Gin; di Fiber pasang `StructValidator` sendiri.

## Pitfalls
- Fiber: nilai dari context dipakai ulang setelah handler selesai; copy bila disimpan.
- Gin: di goroutine gunakan `c.Copy()`.
- Lupa `return` setelah mengirim response error.
- `r.Run` tanpa timeout/graceful shutdown; production pakai `http.Server`.
- Gin: atur `SetTrustedProxies`.

## Tooling dan testing
- Gin: `httptest.NewRecorder()`; Fiber: `app.Test(req)`.
- `go test -race`, `golangci-lint`, mode `GIN_MODE=release`.
