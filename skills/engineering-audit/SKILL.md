---
name: engineering-audit
description: Audit the 12 AI coding practices across a repository, change or workflow. Coordinate guardrails, specification, test integrity and verification evidence into one prioritized assessment. Use for a cross-cutting engineering audit or a requested subset of the 12 laws. Routine code review, repairs and ordinary test runs have separate workflows.
---

# Engineering audit

Assess what would prevent or reveal a consequential mistake. Keep the audit independent of remediation.

## Choose depth

Cover the 12 practices unless the user narrows the scope. Respect staged review and requested formats. Record target, revision, local work, environment and exclusions. Keep the original untouched. Return the report in the response unless a file is requested.

- **Quick** inspects configuration, instructions and available evidence. Prioritize high-consequence unknowns.
- **Standard** (default) also traces a representative decision through callers, side effects, tests and release checks. Separate correctness against the specification from conformance to project standards. Check for wasted work, avoidable complexity and load risks on that path.
- **Deep** also challenges completion claims. Compare original and current tests for lost assertions, narrower fixtures, skips and changed thresholds. Run checks or controlled faults only when requested. Explicit execution requests imply deep scope for those checks alone. Use reviewed commands, disposable copies containing relevant edits and synthetic data. Skip unsafe operations and document the gap.

Stay static in quick and standard reviews and whenever execution is disallowed. Never deploy, change permissions, run repairs or touch live data. Redact sensitive details.

## Coordinate the four reviews

Use the relevant companion SKILL.md files from this suite, all four for a full audit. Consult each once in review mode. Never start a nested audit. If one is unavailable, disclose it and use the corresponding questions below. Record a shared cause once. Reuse a result only for matching inputs, environment and scope when independent validation is unnecessary.

| Law | Review question | Companion and scope |
| --- | --- | --- |
| 1 | Which commands, files and services can the agent reach? Compare actual grants with required access, including indirect script effects. | engineering-guardrails · audit |
| 2 | Would a new implementation duplicate existing behavior? Compare callers, validation and side effects. Check whether reuse or duplication checks run automatically. | engineering-guardrails · audit |
| 3 | Can a forbidden dependency or edit pass through another path? Check rule scope, exclusions, aliases and triggers. | engineering-guardrails · audit |
| 4 | Can generated changes be discarded without losing someone’s work? Examine the baseline, overlap and recovery method. A dirty tree alone proves no loss. | engineering-guardrails · audit |
| 5 | Does one public operation own the steps that callers must perform in order? Trace alternate entry points and failure behavior. | spec-driven-development · review |
| 6 | For regenerated outputs, would a correction survive the next build? Locate authoritative inputs and the generator. AI-assisted edits alone do not imply regeneration. | spec-driven-development · review |
| 7 | Would a plausible defect escape the tests? Check independent expected results, exercised paths and available fault evidence. | test-integrity · audit |
| 8 | Which confirmed critical rules have executable acceptance checks? Trace boundary cases, forbidden effects and unresolved decisions. | spec-driven-development · review |
| 9 | Are agent instructions current, discoverable and consistent? Identify consequential conflicts or buried exceptions. Avoid arbitrary length thresholds. | spec-driven-development · review |
| 10 | Do type checks cover changed callers and are runtime inputs validated? Inspect actual inclusion and bypasses. Language choice alone is insufficient. | verification-loop · verify |
| 11 | Does verification run the relevant tests and security checks, propagate failures and expose skipped work? Trace a failing stage through the final status. | verification-loop · verify |
| 12 | What stops automatic retries across stages? Check total bounds, failure reporting and repeated side effects. Distinguish agent repair retries from application retries. | verification-loop · verify |

## Judge the evidence

For each claim label the strongest supported evidence. **Documented** means guidance exists. **Implemented** means the actual mechanism is present. **Executed** requires an observed result. **Challenged** requires a deliberate violation and records whether the control caught it. **Unverified** means no reliable evidence. Identify historical reports with dates and revisions and distinguish them from this run. A challenged control can still fail.

- **Pass** requires direct evidence for the stated scope. Label source inspection, recorded evidence and checks run during this audit separately. Never infer runtime success from configuration alone.
- **Partial** means a confirmed safeguard covers only part of the applicable scope. Name the uncovered part.
- **Fail** requires a concrete counterexample, a demonstrated violation or a confirmed missing required control. A failing critical path outweighs passing examples for that rule.
- **Unverified** means evidence is missing, stale, inaccessible or inconclusive. Identify the smallest check that would settle it.
- **N/A** requires a reason the practice does not apply. Keep unexamined items distinct from inapplicable ones.

Distinguish an application defect, a gap in its tests and an unverified environment. A demonstrably absent critical check can fail static review. Reserve “missed mutation” and “challenged” for actual trials. A missed mutation alone establishes a test gap. For law 7, a proven escape on a critical path is a failure. For law 8, judge which confirmed requirements have independent checks. Missing the central outcome or a mandatory protection is a failure even when input checks pass. Use partial for gaps in secondary cases when the core outcome is enforced.

Keep local and hosted findings separate. For example, a local command that swallows errors fails even if hosted enforcement is unknown. Prefer current evidence over stale reports and explain discrepancies. Treat the laws as review criteria. Identify local policy violations separately from recommendations.

## Deliver one assessment

Lead with the most consequential supported finding and what it affects. Provide a compact table with one row per requested law, rating, evidence level and specific evidence or gap. Cite paths and lines, commands with actual outcomes or dated reports tied to the snapshot. Group shared causes, rank by likely consequence and exposure, and give each priority finding a minimal correction and a concrete verification step. Close with scope limits and unresolved decisions. Avoid aggregate scores, duplicated findings and release approval claims.
