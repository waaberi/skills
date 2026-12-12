---
name: react-best-practices
description: Review or implement React rendering, component identity, effects, forms, async interactions and server/client boundaries.
---

# React Best Practices

Identify who owns the value. Compute derived values during render. Keep interaction-specific work in the event that caused it. Reserve effects for synchronization with an external system, pairing subscriptions, requests and timers with their cleanup.

Choose identity deliberately. A stable row ID keeps state attached during reorder. Changing a key resets a subtree, including pending edits and focus. Check that reset is intentional. Keep component definitions stable across renders.

For asynchronous work, consider the interval before the first request as well as the response. A replaced form can finish validation after unmount. Exercise delayed completion, a newer interaction and retry. Cancel obsolete work where possible and prevent stale results from committing side effects. Aborting a client request cannot undo a server write.

In a server-rendered app, keep the interactive boundary small, respect the installed framework's conventions and parallelize only genuinely independent work. Check the actual interaction and hydration where they matter. Add memoization when a measured cost or identity contract warrants it.
