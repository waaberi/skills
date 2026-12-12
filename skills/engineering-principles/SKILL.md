---
name: engineering-principles
description: Diagnose a persistent engineering problem or weigh implementation tradeoffs when a local fix and a wider change are both plausible.
---

# Engineering Principles

Trace one failing case from input to the first incorrect decision. Distinguish an incorrect assumption from the downstream code that merely exposes it. Look for another caller that would still fail after the proposed fix.

Compare plausible changes by the number of decisions future callers must get right, the scope of failure, and how easily the behavior can be verified. A small patch at a shared boundary can remove many local exceptions. Keep a local fix when the callers only look alike.

Treat existing code as evidence of constraints. Check history, tests and actual consumers before promoting a workaround to a convention. If a change needs a new dependency or ongoing operational work, weigh that cost against the concrete problem it removes.
