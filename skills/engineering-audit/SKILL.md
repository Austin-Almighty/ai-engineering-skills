---
name: engineering-audit
description: Audit the 12 AI coding practices across a repository, change or workflow. Coordinate guardrails, specification, test integrity and verification evidence into one prioritized assessment. Use for a cross-cutting engineering audit or a requested subset of the 12 laws. Routine code review, repairs and ordinary test runs have separate workflows.
---

# Engineering audit

Assess what would prevent or reveal a consequential mistake. Keep the audit independent of remediation.

## Set the boundary

- Cover all 12 practices by default. Honor a narrower request, staged review or requested report format. Record the target, revision or working snapshot, relevant local edits, environment and exclusions. Include relevant uncommitted work when auditing the working tree. Preserve it.
- Default to static inspection. Read applicable instructions, decisions, code, tests, tooling and existing reports. Do not run project code in a static audit. Respect no-execution requests. Return findings in the response unless a report file is requested.
- When the user requests live checks or controlled faults, inspect commands and setup first. Use isolated local copies of the selected snapshot and synthetic data. Keep the source workspace unchanged. Avoid credentials, external services, deployment and destructive operations. Skip unsafe checks and identify the missing evidence. Redact sensitive details.
- Pick a consequential behavior and trace it from a confirmed requirement through real callers, side effects, assertions and the command that runs them. Sample additional paths in proportion to scope and risk. Name what was sampled.

## Coordinate the four reviews

Consult the relevant companion SKILL.md files by name from the available skills or sibling directories. For a full audit use all four. Apply their review procedures within the audit boundary. Keep one evidence record per finding. Reuse results only when their scope and inputs match. If a companion is unavailable, use the questions below and disclose the limitation. Do not install tools, configure safeguards, repair defects or start retry loops as part of an audit.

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

- **Pass** requires direct evidence for the stated scope. Label source inspection, recorded evidence and checks run during this audit separately. Never infer runtime success from configuration alone.
- **Partial** means a confirmed safeguard covers only part of the applicable scope. Name the uncovered part.
- **Fail** requires a concrete counterexample, a demonstrated violation or a confirmed missing required control. A failing critical path outweighs passing examples for that rule.
- **Unverified** means evidence is missing, stale, inaccessible or inconclusive. Identify the smallest check that would settle it.
- **N/A** requires a reason the practice does not apply. Keep unexamined items distinct from inapplicable ones.

Distinguish an application defect, a gap in its tests and an unverified environment. A missed mutation alone establishes a test gap. For law 7, a proven escape on a critical path is a failure. For law 8, judge which confirmed requirements have independent checks. Missing the central outcome or a mandatory protection is a failure even when input checks pass. Use partial for gaps in secondary cases when the core outcome is enforced.

Keep local and hosted findings separate. For example, a local command that swallows errors fails even if hosted enforcement is unknown. Prefer current evidence over stale reports and explain discrepancies. Treat the laws as review criteria. Identify local policy violations separately from recommendations.

## Deliver one assessment

Lead with the most consequential supported finding and what it affects. Provide a compact table with one row per requested law, status and specific evidence or gap. Cite paths and lines, commands with actual outcomes or dated reports tied to the snapshot. Group shared causes, rank by likely consequence and exposure, and give each priority finding a minimal correction and a concrete verification step. Close with scope limits and unresolved decisions. Avoid aggregate scores, duplicated findings and release approval claims.
