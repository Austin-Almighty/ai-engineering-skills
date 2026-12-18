---
name: test-integrity
description: Challenge an existing suite with independent expectations, controlled faults, mutation tests, properties or fuzzing. Use to investigate which defects a passing suite could miss. Routine test runs and feature implementation need no audit.
---

# Test integrity

Answer “Which mistakes could still pass?” Keep changes out of the source workspace during an audit. For static or no-execution requests, label findings as inferred and describe the smallest discriminating test.

## Decide what should fail

- Identify the selected revision including relevant local work, affected public operations and confirmed outcomes. Trace expected values back to examples or decisions independent of the code under test.
- Look for shared calculations, mocks that bypass decisions, weakened assertions, unchecked writes, skipped paths and false success on setup errors. Compare changes to tests with the actual requirement.
- Choose one plausible violation at a time. Preserve superficial signals such as row count, aggregate total or HTTP status. If a workflow checks results before and after reload, change only the second result to test whether the caller still invokes the check. Include a legitimate case.

## Run controlled trials

When authorized, inspect commands and fixtures first. Use disposable local copies, synthetic inputs and a restricted environment. Keep secrets, external services, real data and writable links to the original out. If isolation is unavailable, continue with static evidence.

1. Run a clean control. Confirm the target tests ran and passed. A skipped case or unstable baseline cannot prove detection.
2. Prefer existing project mutation tools. For small trusted examples, [run one controlled edit](probe.md). Otherwise change one implementation decision or observed response in a fresh copy. Keep tests and expected results fixed. Label fixture probes separately.
3. Independently observe that the change violates the requirement. Rerun the same tests. Confirm the intended assertion rejected the defect. Restore clean inputs and repeat the passing control.
4. For boundaries and parsers, state an independent property, try valid neighbors and specified invalid cases, then vary inputs within a time or case budget. Record random seeds. Reduce a failure to a minimal synthetic example and retain it as a regression when authorized.

## Classify and report

- **Detected** requires the intended failure between passing controls.
- **Missed** requires a verified defect with passing tests. Distinguish an unexercised path from a weak assertion.
- **Equivalent** requires a reason the change preserves required behavior for every relevant input.
- **Inconclusive** includes compilation, setup, unrelated failures, uncertain exposure, timeouts and unstable controls.

Rank by consequence. Give the source of the rule, test location, counterexample, observed results, reproduction and smallest independent check. Separate new diagnostics from existing coverage. Exclude invalid and equivalent edits from detection rates. A missed mutation establishes a test gap alone. Never extrapolate reliability from a sample. When asked to repair, verify the new test against both the defect and the original, then run relevant regressions.
