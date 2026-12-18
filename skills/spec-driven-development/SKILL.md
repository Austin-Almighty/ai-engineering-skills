---
name: spec-driven-development
description: Turn decisions into a behavior spec, resolve conflicting requirements, or implement approved behavior with acceptance tests. Use for requirement traceability, shared operations and reproducible generation. A routine edit needs no separate spec.
---

# Spec-driven development

**Draft** gives proposed criteria in the response unless a file is requested or required. **Review** compares decisions, tests, implementation and guidance without edits. **Implement** carries confirmed behavior through tests and code. An unambiguous implementation request needs no extra approval round.

## Determine authority

Read the request, applicable instructions, glossary, accepted decisions and examples. Follow real callers and compatibility constraints. Use project terms. Classify consequential rules as confirmed, proposed, inferred, unresolved, conflicting or superseded. Check scope, dates and explicit replacement. A newer draft or current code alone cannot override an approved decision.

When alternatives change outcomes, illustrate the smallest case that distinguishes them. Ask only for a needed decision. Continue independent work. Keep undecided policy out of binding tests and production defaults. Record new domain terms or decisions in the project’s existing location only when in scope.

## Connect rules to evidence

For several rules use one short table. For a small change a sentence suffices.

| Decision and source | Observable example | Independent check | Evidence |
| --- | --- | --- | --- |
| Confirmed retry rule | A client repeats a request after the response is lost | Same returned identity and one recorded effect via the public interface | Proposed until exercised |

Identify actor, prior state, action, expected result and forbidden effects. Include boundary neighbors, access denial, retries or ordering where they distinguish likely errors. Derive expectations from a worked example or authoritative rule. Mark manual acceptance pending with an observable procedure. Separate proposed, implemented and verified criteria.

## Build one behavior at a time

1. Trace every entry point. Put shared sequencing and validation behind the smallest existing public operation. Preserve caller-specific authorization, signatures and failure behavior. Avoid unnecessary layers.
2. Exercise one requirement through that interface. For changed behavior show the test fails for the intended reason when feasible. Implement the smallest fix, rerun it, then take the next case. Keep regression checks independent of implementation helpers.
3. Check alternate callers, fixtures, types, configuration and relevant docs. Explain any changed expectation with the decision that justifies it. Review the final diff and run affected regressions.

For generated outputs, establish ownership from build instructions, markers and actual inputs. Ordinary AI-assisted code remains editable. Fix the authoritative schema, template or generator. Protect local edits, inspect the command, regenerate and test the consumed result. For deterministic builds compare two runs. If blocked, name stale outputs and avoid a temporary patch that regeneration would erase.

When guidance cleanup is requested, trace each rule to its source. Consolidate repeats, preserve exceptions and approval boundaries, and replace enforceable prose with checks where authorized. Retain a short pointer to the source and verification procedure.

Report the decisions, evidence and open issues once. Hand off existing results with the tested inputs, environment, command and skips. Never assume permission to commit or publish.
