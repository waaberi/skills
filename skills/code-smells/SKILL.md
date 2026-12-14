---
name: code-smells
description: Identify design problems a change introduces or spreads during implementation, independent review or an audit of recent history.
---

# Code smells

## Scope

Follow the user's explicit scope, then the invoking workflow's scope for this round.
Standalone reviews default to the entire branch.

For a branch review, state the merge base of HEAD and the PR target (otherwise
the default branch). Review `git diff <merge-base>` through the working tree.
This includes pushed and unpushed commits plus staged and unstaged changes.
Read relevant untracked files from `git status --short --untracked-files=all`
separately. Exclude unrelated work. If the base is unclear, ask before narrowing scope.

For large diffs, inventory all changed files by responsibility. Review each
group and its interactions, then make the cross-cutting pass below. Disclose
coverage gaps. For a trend audit, state the range and verify at least two
independent occurrences still exist before calling a pattern recurring.

## Decision rule

Trace a real caller through a plausible failure or the next likely change.
What must someone remember to update, in what order, and what breaks if they miss it?

Compare the current design and the smallest proposed fix against that same
scenario. Preserve correctness, compatibility and demonstrated performance
requirements first. Then prefer clear ownership, fewer coordinated edits and
less state or indirection, in that order. If neither design clearly wins,
leave it alone. Resolve competing recommendations before reporting.

## Review questions

1. **Duplication.** Would one rule change force both implementations to change
   for the same reason? Share that decision through an existing API when possible.
   Two loaders may need identical fallback rules while their parsing loops evolve
   independently. If sharing requires caller-specific flags, narrow what they share.

2. **Locality.** Walk through adding one behavior. Which files must change
   together? Group one scattered decision. Split responsibilities when changing
   one requires understanding unrelated behavior. Moving lines into helpers
   that hide no decisions only adds navigation.

3. **Boundaries.** Why does the caller need to know the backend? Keep platform
   imports in adapters. Let a mount expose writability when consumers infer it
   from the OS. Avoid wrappers that merely forward calls.

4. **State.** Who owns the authoritative value and who can change it? Trace
   the next read after a failed write, reload or replacement. A rejected GPU
   submission can leave a cache claiming an upload succeeded. Derive cheap
   values directly or tie invalidation to the owner's lifecycle.

5. **Contracts.** Compare producers and consumers for field meanings, units,
   ordering and optional values. Can ordinary callers construct an invalid
   state? Enforce the rule once at the boundary or in the representation.
   An enum can replace mutually exclusive flags when it eliminates illegal combinations.

6. **Lifecycle.** Who starts, cancels and releases the work? Trace partial
   initialization, retries, shutdown and out-of-order completion where relevant.
   Can an old result overwrite a newer one? Identify the failing interleaving
   before adding synchronization.

7. **Recovery.** What does the caller believe succeeded? Check partial writes,
   retries and swallowed errors. A missing optional index may justify fallback.
   A corrupt required registry silently becoming an empty catalog loses the
   distinction between failure and valid absence. Preserve actionable errors
   without repeating trusted validation.

8. **Performance.** Which operation repeats, how often, and can it be removed?
   Weigh saved work against memory, invalidation and extra execution paths.
   Check equivalent behavior. Compare like workloads for material speed claims,
   distinguish estimates from measurements and scale evidence to added complexity.

9. **Compatibility.** Which current caller, persisted format or supported
   environment needs each old path, flag or extension point? Verify consumers
   before removing anything. Retire superseded internal paths once callers move.
   Avoid adding flexibility solely for hypothetical requirements.

## Cross-cutting pass

Scan across groups for repeated conditionals, independently implemented
policies and lists of registrations or resets that must stay in sync.
Could one new backend, action or failure path make them disagree? Consider
the combined cost of individually reasonable optimizations. Group findings
by root cause and identify where the decision belongs.

## Findings

In review mode, report only concrete problems introduced or worsened within
scope. Cite file and line, the scenario and consequence, the smallest correction
and its cost. Follow the workflow's severity and format. Distinguish demonstrated
bugs from maintenance risks. Omit checklist recaps and speculative redesigns.

When authorized to edit, correct in-scope problems and verify affected behavior.
Prefer preventing recurrence through the API, types or a focused behavioral test.
