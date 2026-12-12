---
name: verification
description: Choose and run evidence for a software change, reproduce regressions, or assess whether a fix is ready to ship.
---

# Verification

Match the evidence to the claim. Reproduce a bug before fixing it when practical. Run the same case afterward and check a nearby behavior that could have regressed. Confirm the check exercises the edited revision, configuration and execution path.

For a UI change, interact with the relevant state and inspect the result. For async behavior, control ordering and verify the absence of stale effects. For a data or permission boundary, exercise both an allowed and a rejected case using suitable fixtures. For a performance claim, compare equivalent workloads and report the measurement.

Use the project's existing commands and keep any extra fixtures isolated. A mocked service establishes client behavior only. Separate local results, hosted checks and production observations. Report material gaps, pre-existing failures and choices the user should know about. Verification does not expand permission to publish, deploy or mutate live data.
