---
name: verification-loop
description: Verify a change, investigate misleading passes or fix failing checks within a bounded budget. Use for a failing build, CI diagnostics or a repeatable verification command. Test-quality audits and static reviews have separate scopes.
---

# Verification loop

**Verify** runs safe checks and reports results without editing source or configuration. **Repair** applies to requested fixes and in-scope implementation defects. **Configure** creates or changes a workflow only when requested. Honor no-execution reviews by inspecting the plan and marking checks unrun.

## Plan checks against the change

- Identify the revision and local edits, affected callers and acceptance criteria. Inspect project guidance, runtime pins, scripts including lifecycle hooks, CI and write destinations. Preserve unrelated work. Use local tools and isolated synthetic data. Keep live writes, publishing, paid services and deployment outside scope without authorization.
- Start with the quickest relevant diagnostic. For small changes stop after sufficient evidence. For consequential changes cover applicable lint and boundaries, static types and runtime validation, focused then wider behavior tests, integration, property or mutation checks and build. Check which files are included.
- Inspect actual security stages for secrets, unsafe code and dependency advisories. Note scanner coverage and unavailable databases. Avoid outputting secrets. If a composite command is unsafe, run safe components and name the gap.
- Inspect exit status, test counts, skips, stale outputs and wrappers that swallow failures. Attribute pre-existing failures only with a baseline. A required skipped check remains unverified.

## Diagnose and bound repairs

Default to three repair attempts across the entire task, or the user’s or project’s tighter limit. The initial diagnostic pass is free. One fix and its verification, or one deliberate retry of the same failure, consumes one attempt. Changing stages or starting a new process does not replenish it.

1. Record the command, observed failure and expected result. Minimize the reproducer. Distinguish product, test, environment and infrastructure causes. For intermittent failures capture inputs and timing. A passing rerun alone cannot establish a fix.
2. State which observation would distinguish likely causes. Gather it using the least invasive diagnostic. Remove temporary instrumentation. Repair the root cause with a small change, retaining a regression case when permitted. Never relax assertions, types, security controls or acceptance criteria to get a pass.
3. Rerun the affected checks. Widen to relevant regressions. Use new evidence before further repair. Stop on exhaustion, lack of a new basis, risk of data loss or uncertain external effects. Finish independent safe checks.

Prefer an existing reliable project command. For reviewed local commands, [verify.py](runner.md) can enforce a shared limit within one invocation. When configuring a check, demonstrate success, a deliberate failure and recovery in isolation.

## Report

Record scope, changes, attempts consumed, commands, counts, skips and material warnings. Separate passed, failed, blocked and unrun checks. Reuse evidence only when the relevant inputs including edits, toolchain, environment, configuration and criteria still match. Repeat when independent verification is required. Recheck final changes. Local success alone cannot establish hosted CI or release readiness.
