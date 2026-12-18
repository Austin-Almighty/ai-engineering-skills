# Design and baseline

Baseline `d1bd0ed` shipped five instructions and five display manifests. All twelve practices were described. No executable safeguards or repeatable tests shipped in that revision. The video links in the [README](../README.md) identify the original chapters.

| Law | Baseline limitation | v2 mechanism and acceptance evidence |
| --- | --- | --- |
| 1 | Permissions assessed manually | Explain required grants and inspect indirect operations. Only a host policy can deny a command. |
| 2 | Search guidance | Compare Python function syntax across explicit files. Renamed duplicates should surface for review. |
| 3 | Prose about edit and import rules | Return nonzero for a protected destination or banned absolute Python import. Exercise nested paths, aliases and allowed neighbors. |
| 4 | Manual Git inspection | Distinguish staged, unstaged, ignored and untracked destinations. Preserve unrelated work. |
| 5 | Interface guidance | Trace an operation across callers. Verify alternate paths and unchanged state on rejection. |
| 6 | Generation procedure | Compare the consumed output with two builds from authoritative inputs when deterministic. |
| 7 | Manual fault trials | Run a single edit between clean controls in temporary copies. Check for shared assertions and unrelated failures. |
| 8 | Criteria templates in prose | Record each critical decision, source, adversarial example, public check and evidence together. Leave undecided behavior open. |
| 9 | General cleanup advice | Keep each entry point focused. Load tool guides only when needed. Check for conflicting instructions. |
| 10 | Stack discovery | Require actual type and runtime input coverage for affected paths. Verify with a deliberate type error. |
| 11 | Manual check orchestration | Run reviewed checks directly with optional output requirements. Surface hidden failures and stale results. |
| 12 | Advisory cap | Enforce a shared repair count across stages within one invocation. Check exhaustion and timeouts. |

## Ownership

A focused task uses one skill. For a feature, guardrails can establish scope, the specification can define behavior, test integrity can challenge a risky assumption, and verification can check the result. Use only the steps that change a decision. The audit consults the four procedures in review mode and owns the final assessment. No specialist starts another audit. No task inherits permission to modify files from an earlier review.

A reusable result identifies the check, exact source inputs including local changes, environment, configuration, outcome, skips and limitations. Reuse it only if all relevant inputs still match and independence is unnecessary. Count prior retries against the same task even across tool invocations. Release decisions and human acceptance remain separate.

## Design choices

We selected local structural comparisons over uploading code to an embedding service, deterministic single edits over unconstrained mutation, and explicit command arguments over executing a discovered plan automatically. Use existing stack tools for static typing, graph analysis, dependency scanning, secrets checks and fuzzing. A skill can describe a missing control without installing it. Automated scoring cannot resolve contradictory decisions or certify a release.

The optional utilities run locally using Python’s standard library. Each lives with its owning skill. There is no shared runtime, standing agent, remote index or implicit project hook.
