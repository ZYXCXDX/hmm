---
id: coding.languages.web-core.php
title: "php"
type: reference
domain: Coding
related:
  - Coding/Frameworks/Backend-API/Laravel.md
---

# PHP

## Kapan dipakai
Web backend, CMS (WordPress, Drupal), dan framework Laravel/Symfony. Pakai versi yang masih mendapat security support.

## Sintaks inti
```php
<?php
declare(strict_types=1);

enum Role: string { case Admin = 'admin'; case Member = 'member'; }

final class User
{
    public function __construct(
        public readonly int $id,
        public readonly string $name,
        public readonly Role $role = Role::Member,
    ) {}
}

$label = match ($user->role) {
    Role::Admin => 'Admin',
    Role::Member => 'Anggota',
};

$names = array_map(fn (User $u) => $u->name, $users);
$city = $profile?->address?->city ?? '-';

$stmt = $pdo->prepare('SELECT * FROM users WHERE email = :email');
$stmt->execute(['email' => $email]);
$row = $stmt->fetch(PDO::FETCH_ASSOC);
```

## Idiom
- `strict_types`, typed property dan return type.
- Constructor property promotion, `readonly`, enum, named arguments.
- PSR-4 autoloading via Composer; PSR-12 / PER untuk gaya.
- Exception spesifik, bukan return `false`.

## Pitfalls
- SQL injection dari string concatenation.
- XSS: escape output dengan `htmlspecialchars`.
- `==` melakukan type juggling; pakai `===`.
- Password: `password_hash` / `password_verify`, bukan `md5`/`sha1`.
- `unserialize` pada data tak tepercaya.
- Menampilkan error detail di production.

## Tooling dan testing
- Composer (`composer audit` untuk vulnerability).
- Static analysis: PHPStan atau Psalm.
- Format: PHP-CS-Fixer atau Laravel Pint.
- Test: PHPUnit atau Pest; debug: Xdebug.
