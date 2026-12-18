---
id: coding.frameworks.backend-api.laravel
title: "Laravel"
type: reference
domain: Coding
related:
  - Coding/Languages/Web-Core/php.md
---

# Laravel

## Kapan dipakai
Aplikasi web full-stack dan API PHP dengan batteries included: ORM, queue, auth, mail, scheduler.

## Sintaks inti
```php
// routes/web.php
Route::middleware('auth')->group(function () {
    Route::resource('posts', PostController::class);
});

// app/Models/Post.php
class Post extends Model
{
    protected $fillable = ['title', 'body'];

    public function author(): BelongsTo
    {
        return $this->belongsTo(User::class, 'user_id');
    }
}

// PostController
public function store(StorePostRequest $request)
{
    $post = $request->user()->posts()->create($request->validated());
    return redirect()->route('posts.show', $post);
}

$posts = Post::with('author')->latest()->paginate(20);
```

## Idiom
- Form Request untuk validasi; Policy untuk authorization.
- Route model binding.
- Queue untuk kerja lambat (email, export).
- API Resource untuk bentuk response.
- Struktur ramping (sejak Laravel 11): middleware dan exception dikonfigurasi di `bootstrap/app.php`.
- Versi baru juga menawarkan konfigurasi berbasis PHP attributes; property klasik seperti di atas tetap umum.

## Pitfalls
- N+1; aktifkan `Model::preventLazyLoading()` di development.
- `$guarded = []` dengan `$request->all()` (mass assignment).
- `env()` di luar file config mengembalikan `null` setelah `config:cache`.
- `{!! !!}` dengan input user (XSS).
- Queue worker tidak di-restart setelah deploy.

## Tooling dan testing
- `php artisan make:*`, `migrate`, `tinker`, `route:list`.
- Test: Pest atau PHPUnit dengan `RefreshDatabase` dan factory.
- Pint, Larastan; monitoring queue dengan Horizon.
