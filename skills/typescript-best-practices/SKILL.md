---
name: typescript-best-practices
description: Design or review TypeScript contracts, narrow external data, remove unsafe assertions, and model state transitions or schema variants.
---

# TypeScript Best Practices

Follow a suspect value back to its owner. Derive internal types from the existing schema, generated client, library props or function result. If a query selects a subset or returns an unresolved relationship, carry that precise shape to the consumer.

Keep untrusted data unknown until the boundary validates what the consumer needs. A generic response type or an assertion does not validate JSON. Prefer an existing parser and propagate its inferred result. Check that a type predicate actually proves every property it promises.

For mutually exclusive outcomes, put variant-specific data on the matching discriminant. Use exhaustive handling for closed unions and an explicit unknown case at open boundaries. Use satisfies to check a mapping while preserving literal inference. Avoid casts, non-null assertions and suppression comments that conceal missing evidence.

Test the tricky boundary with a malformed value and a legitimate falsy value when relevant. Run the project's typecheck with its real configuration.
