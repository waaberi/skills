---
name: architecture
description: Design system boundaries or evaluate a structural change involving multiple modules, persistence, trust boundaries or ownership of shared state.
---

# Architecture

Trace one representative operation through the proposed design, including failure and retry. Locate the authority for identity, permissions, validation, state transitions and durable writes. Treat these as responsibilities, not a list of modules to create.

Compare the simplest viable design with the leading alternative using the same change scenario. Consider what must move together, what can fail independently and what a caller could accidentally bypass. Prefer an API that makes the safe path obvious and invalid combinations hard to express.

For a migration, identify readers, writers, deployment ordering and the point at which rollback becomes costly. Remove superseded internal paths once consumers move. Preserve compatibility where consumers deploy independently. Record the consequential tradeoff and the condition that would justify revisiting it.
