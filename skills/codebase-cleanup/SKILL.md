---
name: codebase-cleanup
description: Refactor a messy codebase, remove duplicated or dead paths, or reduce a large diff while preserving observable behavior.
---

# Codebase Cleanup

Sample representative callers and the history of repeated fixes before choosing a target. Prioritize patterns that have already caused drift, defects or repeated edits. Establish the behavior to preserve with a focused example.

Before deleting a seemingly unused export, check indirect entry points such as plugin configuration, file-based routes, generated registries, external consumers and dynamic imports. Keep genuinely public contracts compatible unless a break is intended.

Consolidate shared decisions. If a proposed abstraction needs a flag for each caller, keep the differences visible at the call sites. For a private replacement, migrate all callers and remove the old path together. Keep formatting churn out of the change.

Check both a typical caller and the caller most likely to differ. When size matters, report production, test and tooling changes separately. Avoid compressing readable code to meet a line count.
