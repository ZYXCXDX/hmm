---
id: coding.frameworks.backend-api.spring-boot
title: "Spring-Boot"
type: reference
domain: Coding
related:
  - Coding/Languages/General-Purpose/java.md
---

# Spring Boot

## Kapan dipakai
Service enterprise di JVM: REST, data, security, messaging dengan auto-configuration.

## Sintaks inti
```java
public record CreateUser(@NotBlank String name, @Email String email) {}

@RestController
@RequestMapping("/users")
class UserController {
    private final UserService service;

    UserController(UserService service) { this.service = service; }

    @PostMapping
    @ResponseStatus(HttpStatus.CREATED)
    UserDto create(@Valid @RequestBody CreateUser body) {
        return service.create(body);
    }
}

interface UserRepository extends JpaRepository<User, Long> {
    Optional<User> findByEmail(String email);
}
```

## Idiom
- Constructor injection; `@ConfigurationProperties` untuk konfigurasi.
- `@Transactional` di service layer.
- `@RestControllerAdvice` + `ProblemDetail` untuk error.
- DTO terpisah dari entity JPA.
- Virtual threads: `spring.threads.virtual.enabled=true`.

## Catatan Spring Boot 4
- Berbasis Spring Framework 7 dan Jakarta EE 11.
- Default JSON pindah ke Jackson 3 (package `tools.jackson`).
- Modul dan starter dipecah lebih granular; baca migration guide sebelum upgrade.

## Pitfalls
- `@Transactional` pada pemanggilan internal (self-invocation) tidak berlaku karena proxy.
- Secara default rollback hanya untuk unchecked exception.
- N+1 dan `LazyInitializationException`.
- Actuator terbuka ke publik.
- `ddl-auto` mengubah skema di production; pakai Flyway/Liquibase.

## Tooling dan testing
- start.spring.io, Maven/Gradle.
- Test slice (`@WebMvcTest`, `@DataJpaTest`), `@SpringBootTest`, Testcontainers.
- Observability: Actuator, Micrometer.
