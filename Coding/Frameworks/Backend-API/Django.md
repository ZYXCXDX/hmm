---
id: coding.frameworks.backend-api.django
title: "Django"
type: reference
domain: Coding
related:
  - Coding/Languages/General-Purpose/python.md
---

# Django

## Kapan dipakai
Web app dan CMS berbasis database yang butuh ORM, auth, dan admin siap pakai. Untuk API gunakan Django REST Framework atau Django Ninja.

## Sintaks inti
```python
# models.py
class Post(models.Model):
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    created = models.DateTimeField(auto_now_add=True)

# views.py
def post_detail(request, pk):
    post = get_object_or_404(Post.objects.select_related("author"), pk=pk)
    return render(request, "blog/detail.html", {"post": post})

# urls.py
urlpatterns = [path("posts/<int:pk>/", post_detail, name="post-detail")]
```

## Idiom
- Custom user model sejak awal project.
- `ModelForm` / serializer untuk validasi.
- `select_related` (FK) dan `prefetch_related` (M2M).
- Logika domain di model atau service, view tetap tipis.
- `transaction.atomic()` dan `F()` untuk update konkuren.
- Django 6.0 membawa Tasks framework dan dukungan CSP bawaan; eksekusi task production tetap butuh backend/worker terpisah.

## Pitfalls
- N+1 query di template atau serializer.
- `DEBUG = True` atau `SECRET_KEY` hardcode di production.
- Migration tidak di-commit.
- Mematikan CSRF tanpa alasan kuat.
- `raw()` dengan string formatting.
- Memanggil ORM sync dari view async.

## Tooling dan testing
- `manage.py makemigrations`, `migrate`, `check --deploy`.
- Test: `TestCase` bawaan atau `pytest-django`; `assertNumQueries`.
- Debug: django-debug-toolbar.
- Deploy: Gunicorn (WSGI) atau Uvicorn (ASGI), static via WhiteNoise/CDN.
