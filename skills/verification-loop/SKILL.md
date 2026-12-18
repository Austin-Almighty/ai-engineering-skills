---
name: verification-loop
description: Run a project’s relevant checks, investigate misleading passes, repair in-scope failures within a bounded retry budget when requested, and verify the final change. Use for a verification pass, a failing build or CI check that needs fixing and retesting, or setting up a repeatable verification command. For a test-quality audit or read-only code review, use the corresponding review workflow.
---

# Verification loop

Make a claim about a specific version of the work. Show the checks that support it and the gaps that remain.

## Choose the scope

- **Verify** runs safe checks and reports findings. A request to check alone leaves source and configuration untouched. Honor no-execution reviews by inspecting the plan and marking checks unrun.
- **Repair** applies when the user requests fixes or verification is part of implementing a change. Preserve existing work and keep repairs within the task.
- **Configure** applies when asked to create or change the verification workflow. Prefer one existing project entry point. Preserve original checks, make failures propagate, and test both a passing case and a controlled failure in isolation. Limit retries in any automation you add. Installing this skill creates no background job.

## Discover and run checks

Identify affected packages, callers, revision and local edits. Read applicable instructions, runtime pins, lockfiles, test configuration, scripts and CI definitions. Identify required checks and meaningful acceptance criteria before editing. If scope is broad, start with the changed behavior and state the boundary.

Inspect what commands actually run, including lifecycle scripts, nested targets, write destinations, credentials and network use. Prefer installed tooling, noninteractive single runs and isolated synthetic data. Avoid destructive cleanup, live writes, publication, deployment or paid services without specific authorization. If a composite command is unsafe, run safe components individually and mark the rest blocked. Never blindly retry an operation that may already have produced an external effect.

Start with the fastest relevant diagnostic. Expand to the project’s required checks and affected regressions. Consider these where applicable:

- Formatting in check mode, lint, import boundaries, type checking and compilation. Confirm the affected files are included. Use the project’s existing strictness and validate inputs at runtime where types cannot establish correctness.
- Focused behavior checks, then unit, integration and end-to-end suites. For critical invariants consider existing property, fuzz and mutation tests within the task budget.
- Existing security checks for exposed secrets, unsafe code and vulnerable dependencies. Identify what each scanner covers. An unavailable scanner or advisory database leaves a gap. Redact sensitive output.
- Production build or package validation when relevant. Keep release actions separate.

Check the exit status **and** the underlying results. Inspect wrappers for swallowed errors, pipelines that report only the last stage, filters, zero tests, skips, stale artifacts and unexpected warnings. A green wrapper cannot override a failed child. A skipped required case stays unverified. Distinguish pre-existing failures only with baseline evidence.

## Bound repairs

Use the user’s or project’s tighter limit. Otherwise allow **three repair attempts total per task**, shared across checks and failures. The initial diagnostic pass is free. One attempt is one evidence-based fix followed by verification, or one deliberate retry of an unchanged failure. A focused check and subsequent regression checks for the same fix belong to that attempt. Never reset the budget when the failing stage changes.

1. Record the failing command, diagnostic and suspected cause. Distinguish product defects from test, environment and infrastructure failures. Reproduce narrowly when useful. A flaky rerun does not erase the initial failure.
2. Repair the cause with the smallest justified change. For a bug, demonstrate a failing regression case and retain it when permitted. Never weaken assertions, type rules, security checks or acceptance criteria to get a pass.
3. Rerun the failing check. If it passes, verify dependent checks and the wider relevant suite on the final state. Invalidate earlier results affected by later edits. If it fails, use new evidence to revise the diagnosis before another attempt.

Stop repairs early if further attempts lack a new basis, exceed authorization or risk data loss. At the cap, stop editing and retrying. Finish independent safe checks and report the specific blocker, remaining changes and next diagnostic. Do not claim success on exhausted retries.

## Report

Lead with the verified scope or unresolved failure. Give the starting revision when available, changes made, attempts used, commands and outcomes with test counts, skips and material warnings. Separate passed, failed, blocked and unrun checks. Note concurrent changes that affect confidence. Verify the final diff and preserve unrelated work. Successful local checks do not establish hosted CI or release readiness.
