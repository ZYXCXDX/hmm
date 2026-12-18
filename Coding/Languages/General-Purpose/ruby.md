---
id: coding.languages.general-purpose.ruby
title: "ruby"
type: reference
domain: Coding
related:
  - Coding/General/Testing.md
---

# Ruby

## Kapan dipakai
Web app dengan Ruby on Rails, scripting, automation, dan DSL. Mengutamakan produktivitas dan keterbacaan.

## Sintaks inti
```ruby
User = Data.define(:id, :name, :email)

class UserRepo
  include Enumerable

  def initialize(users = []) = @users = users

  def each(&block) = @users.each(&block)

  def find_by_id(id) = find { |u| u.id == id }
end

repo = UserRepo.new([User.new(id: 1, name: "Ani", email: nil)])
repo.filter_map(&:email)
repo.find_by_id(1)&.name

case response
in { status: 200, body: }
  puts body
in { status: Integer => code }
  warn "gagal #{code}"
end
```

## Idiom
- Block dan `Enumerable` (`map`, `select`, `each_with_object`, `tally`).
- Predicate berakhiran `?`, method berbahaya berakhiran `!`.
- Keyword arguments untuk API yang jelas.
- `# frozen_string_literal: true` di awal file.
- Duck typing; module untuk mixin.

## Pitfalls
- Hanya `nil` dan `false` yang falsy (`0` dan `""` truthy).
- `rescue Exception` menangkap sinyal sistem; pakai `rescue StandardError`.
- Default `Hash.new([])` berbagi satu array; gunakan `Hash.new { |h, k| h[k] = [] }`.
- Monkey patching core class.
- N+1 query di Rails; pakai `includes`.
- String interpolation ke SQL; pakai parameterized query.

## Tooling dan testing
- Versi: `rbenv` atau `mise`; dependency: Bundler (`Gemfile`).
- Lint: RuboCop atau Standard; type opsional: RBS, Sorbet.
- Test: Minitest atau RSpec; data: FactoryBot.
- Security: Brakeman, `bundler-audit`.
