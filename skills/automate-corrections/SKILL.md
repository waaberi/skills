---
name: automate-corrections
description: Turn recurring code review findings or regressions into enforceable API constraints, type checks, lint rules, tests or CI checks.
---

# Automate Corrections

Collect a real failing example and the closest legitimate counterexample. State the invariant in terms of behavior. Check whether the current toolchain already catches it and whether that check actually runs on the affected files.

First consider eliminating the invalid choice in the API or types. For a recognizable code pattern, prefer an existing compiler or lint rule. For timing, permissions or cross-module behavior, use a focused behavioral test. Use custom tooling only when the recurring failure merits maintaining it.

Try the check against both examples and scan the existing codebase for false positives. Scope exceptions to a defensible boundary such as generated output. Fix callers at the cause. A cast, ignored promise or blanket disable can make the check green while leaving the bug intact.

Wire the check into the established workflow when in scope. Prove it fails for the bad case, passes the good one and runs in a clean environment. Distinguish a reporting CI job from a required merge check.
