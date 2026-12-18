---
name: engineering-guardrails
description: Audit coding-agent access, preflight a change for conflicts or duplicated work, or configure repository safeguards. Use for permissions, protected paths, restricted imports and working tree safety. Ordinary feature edits need no full audit.
---

# Engineering guardrails

**Audit** identifies current protections and gaps. **Preflight** decides whether a particular change can proceed. Both are read-only. **Configure** changes only the safeguards requested. A separate implementation request can proceed within the resulting limits.

Before inspecting Git status or diffs, check for configured filters, external diff drivers and monitors. They can run code. Skip execution in untrusted repositories.

1. Find the applicable rules, project root, relevant packages and owner decisions. Record revision, branch, conflicts, staged, unstaged, untracked and ignored work at the destinations. Distinguish an unborn branch and a non-Git project. Inspect relevant diffs with external drivers and text conversion disabled. Preserve local edits and concurrent work. Avoid automatic commits, resets, switches and stashes.
2. Trace the smallest complete change through actual callers, tests, exports and generated outputs. Search by behavior, domain synonyms and distinctive outputs. Check existing helpers for differences in validation, authorization, errors and side effects. Prefer reuse or a narrow extension. Similar syntax alone cannot establish equivalent behavior. Avoid sending code to external indexes.
3. Map operations to required file, command, network and service access. Inspect scripts, lifecycle hooks and output locations without executing project code. Protect credentials and sensitive paths. Resolve symlinks, nested repositories and alternative write paths. If needed, isolate work with relevant local changes included. Block only the operation that cannot proceed safely.
4. Compare documented dependency direction with actual imports, aliases and re-exports. Identify which controls block a write, which detect a violation later, and which are advisory. Check triggers, exclusions and failure propagation. Treat inaccessible runtime permissions as unverified.

For a trusted Git checkout, [preflight.py](scripts/preflight.py) checks explicit targets and optional Python syntax. From the project root, substitute the skill’s actual path and the project’s policy.

```sh
python3 -I /path/to/engineering-guardrails/scripts/preflight.py --target app/order.py --protect ops
python3 -I /path/to/engineering-guardrails/scripts/preflight.py --python domain/a.py --python domain/b.py --deny-import infra
```

Repeat flags for multiple paths. Exit 1 means overlap, uncertain index state (including assume-unchanged or skip-worktree), or policy violation. Exit 2 means incomplete inspection, including symlinks. Review the JSON before sharing filenames. Path rules compare literal relative paths conservatively across case differences. Similarity flags top-level Python functions identical apart from function name and formatting. Import checks cover absolute static imports only. Use native lint rules for other languages and indirect paths. A successful preflight grants no new access.

When configuring, use the smallest existing project mechanism. Recheck concurrent edits before writing. On disposable fixtures verify a valid case, a violation, an alternate route and the restored control. Test the actual trigger when safe. Report how to undo only this change.

Lead with what can proceed, the blocked operation or highest risk. Cite evidence, reusable code, minimum access, uncertainties and the smallest next action.
