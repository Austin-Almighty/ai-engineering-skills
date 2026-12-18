---
name: spec-driven-development
description: Turn product decisions and requirements into acceptance criteria, public interfaces and executable tests. Use to draft a behavior spec, implement an agreed specification, align conflicting rules with code, or preserve a change through regeneration. Routine edits and general code reviews need no specification process.
---

# Spec-driven development

Keep one authoritative statement of each rule. Make it possible to trace a decision to an observable result and the check that protects it.

## Respect the requested deliverable

- For **drafting**, give a concise specification with examples, open decisions and proposed checks. Keep it in the response unless a file is requested or required by project instructions.
- For **review**, compare the specification, tests, implementation and guidance. Report discrepancies with evidence and leave files untouched.
- For **implementation**, carry confirmed behavior through tests, code and verification. A clear request needs no extra approval round. Preserve local work and stay within the requested scope.

## Resolve what governs

Read the request and applicable project instructions, glossary, accepted decisions and relevant examples. Inspect existing callers and tests for compatibility. Use the project’s terms. Identify who can perform the operation, the starting state, the triggering event, the observable outcome and any forbidden side effects.

Separate confirmed rules from proposals, inferred behavior and open questions. Cite the decision or source for consequential rules. Check scope, effective dates and explicit supersession before resolving contradictions. A newer draft, passing test or current implementation alone cannot establish policy.

When an ambiguity would change a consequential outcome, show the smallest example where the alternatives differ. Ask only for the missing decision if needed. Continue independent work. Keep unresolved policy out of binding tests and production defaults.

## Define acceptance at the public interface

For each important rule, describe an input or starting state, an action, the exact expected result and what must remain unchanged. Choose cases that distinguish plausible mistakes. Include a success and a rejection where applicable. Add boundary neighbors, repeated requests, ordering, access or persistence checks only where relevant.

For example, if a retry must have one effect, repeat the operation with the same key after the first response is lost. Check the returned identity and independently count stored effects. Two successful responses alone cannot prove the rule.

Trace each criterion to an existing or proposed check. Use a short table for several rules. Distinguish proposed, implemented and verified checks. For a requirement that needs human judgment, record an observable acceptance procedure and leave its result pending.

## Implement the confirmed behavior

1. Find the smallest existing operation that can own the rule. When several callers must perform the same sequence, put the ordering and validation behind one operation. Keep caller-specific permissions and error behavior intact. Avoid extra layers for a single simple rule.
2. Test through a public interface with expected results derived independently from the requirement. For changed behavior, demonstrate the failing case before the fix when feasible. Check that the failure is for the intended reason.
3. Make the smallest complete change. Trace affected callers, alternate entry points, fixtures, types and documentation. Preserve compatible behavior outside the decision. If an old test conflicts with a confirmed change, explain the source of the change and retain coverage of unaffected cases.
4. Rerun the focused checks and relevant regressions. Verify that the tested path actually exercises the changed rule. Account for skipped, blocked and manual checks.

### If output is regenerated

Establish ownership from the build instructions, generation command, input files and output markers. Ordinary AI-assisted source remains editable. For reproducible generated files, change the authoritative schema, template, specification or generator and an independent regression test. Inspect the command and outputs before running it. Protect local edits and avoid unrelated rewrites. Regenerate using the project tool, inspect the diff and test the consumed result. For deterministic generation, confirm a second run introduces no further changes. If regeneration is blocked, identify what remains stale and avoid an output-only fix that would disappear.

### If instructions have accumulated

When guidance cleanup is in scope, check each affected rule against its source. Consolidate duplicates, flag contradictions and preserve exceptions, rationale and human approval boundaries. Move testable invariants into checks where authorized. Keep short pointers to the authoritative source and how to verify it. Report recommendations separately when edits are outside scope.

## Handoff

Summarize what changed or was proposed, which criteria have evidence, and what remains undecided or unverified. Link to relevant files and give actual verification results. Avoid duplicating the specification in a second document.
