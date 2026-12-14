---
name: code-smells
description: Review a diff for design problems it introduces or spreads, or audit recent history when asked which code smells keep recurring. Use for maintainability review and prevention.
---

# Code smells

Start with the next likely change. What would someone have to remember to update in two places? Trace a real caller through the code to check the answer.

For a diff, stay with changed behavior and its immediate dependencies. For a trend audit, state the comparison range, group changes by the decision they repeat, and verify examples still exist at the current head. Show at least two occurrences before calling a pattern recurring. Counts help locate candidates. They cannot establish harm on their own.

## Review questions

Use only the questions that fit the change.

- **Platform checks.** Why does this caller need to know the platform? If the decision depends on a capability such as writable storage, can the provider expose it? Keep target-specific imports and genuinely different implementations at the boundary.
- **Bypassed APIs.** Does another caller already handle lookup, fallback or ordering? Trace what happens on a miss. Share the operation where semantics match. Preserve intentional differences such as reading fresh files during reload.
- **Duplicated rules.** Could two consumers disagree after adding one action or changing one default? Let one owner decide eligibility and let adapters translate the result, even when one needs a snapshot in advance.
- **Retained state.** Who owns the cache, what makes it stale, and what happens on failure or replacement? Trace one missed update through the next read. Prefer invalidation tied to the owner's lifecycle over a growing list of external reset calls.
- **Cross-language contracts.** Could one side change a field, unit or argument order while both builds pass? Check sender and receiver together. Prefer an existing shared definition or a round trip that verifies the resulting behavior.
- **Performance tradeoffs.** What measured cost justifies this extra path or state? Compare the same workload before and after when making a performance claim. Look for work that can be removed first. Identify missing evidence without assuming a slowdown.

## Act on the evidence

Rank findings by concrete impact and how easily the mistake can recur. Cite the relevant locations, describe the change or failure that exposes the problem, and suggest the smallest correction. Distinguish a demonstrated bug from a maintenance risk. Skip speculative abstractions and checklist recaps.

In review mode, report findings only. During implementation, correct issues introduced by the change within scope and verify the affected behavior. Leave unrelated cleanup alone. If nothing material surfaced, say so briefly when a review was requested.
