---
id: meta.templates.frontmatter-spec
title: Frontmatter Spec (Reference)
type: spec
domain: _meta
---

# Frontmatter Spec

## Minimal

```yaml
---
id: unique-id
title: Title
type: <enum>
domain: <enum>
---
```

## Type Enum
`doc`, `options-catalog`, `selection-rules`, `readme`, `template`, `spec`, `index`, `reference`, `blueprint`, `requirement`

## Domain Enum
`Text`, `Coding`, `Image`, `Audio`, `Video`, `Data`, `_meta`

## Layer Enum (Tech-Stack)
`presentation`, `application-logic`, `data`, `infrastructure`, `quality`, `security`, `observability`

## Common Patterns

### options-catalog.md
```yaml
selection_rules: Coding/Tech-Stack/Frontend/SELECTION-RULES.md
```

### README.md
```yaml
related:
  - Coding/General/Generation.md
```

### reference (Frameworks/Languages)
```yaml
related:
  - Coding/Applications/Web-Apps/Multi-File-Project/Framework-Based/React.md
```
