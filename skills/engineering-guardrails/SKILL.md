---
name: engineering-guardrails
description: Audit AI coding permissions, preflight a proposed change for conflicting work or existing functionality, or configure repository protections such as restricted imports and protected paths. Use when asked to assess or set engineering safeguards. Routine edits, general code review and test effectiveness audits have separate workflows.
---

# Engineering guardrails

Choose the mode from the requested outcome. Keep the check proportional to the change.

- **Audit** examines current controls and ranks gaps by their consequences. Read only.
- **Preflight** answers whether a specific change can proceed, where to reuse code and what access it needs. Read only. If the user also requested implementation, apply the findings to that work within its existing scope.
- **Configure** adds or changes the requested safeguard and verifies it. A request to assess or recommend safeguards authorizes no configuration changes. When unclear, start with an audit.

## Establish the starting point

Read applicable instructions, ownership rules and decisions. Identify the actual project or package root and the paths the task could affect, including generated outputs and callers. Resolve symlinks before writing. Treat nested repositories, submodules and paths outside the requested root as distinct scopes.

In Git, inspect the branch, revision, staged and unstaged paths, conflicts and untracked work. For example, from the relevant root run:

```sh
git --no-optional-locks -c core.fsmonitor=false status --short --branch --untracked-files=all
git rev-parse --verify HEAD
```

Handle an initial branch without a commit and projects without Git explicitly. Check ignored destinations before proposing to overwrite them. Read only relevant non-sensitive diffs, disabling external diff drivers and text conversion. A clean status says nothing about ignored files or access to external systems.

Separate unrelated edits from overlaps. Preserve both. Prefer an isolated working copy when separation matters, including relevant local changes if needed. Never silently drop them by testing HEAD alone. Avoid automatic commits, stashes, resets, cleaning or switching branches. If conflicting work cannot be preserved, identify the specific blocked operation and continue independent checks.

## Trace the proposed change

1. **Least privilege.** Map operations to required read, write, command and network access. Inspect scripts, lifecycle hooks and destinations before recommending a command. Distinguish inspecting a test from running it. An allowed command can execute repository code. Prefer a narrower existing command and a local synthetic target. Avoid exposing secrets, private inputs or environment values. In read-only modes inspect files without executing project code, installing dependencies or contacting services.
2. **Reuse.** Search for the behavior, domain terms, alternate names and characteristic outputs. Follow imports, exports, tests and real callers across relevant packages. Compare validation, error behavior, permissions and side effects. Recommend reuse, a small extension or a separate implementation with a reason. Cite the closest match. Escalate from text and symbol search to existing structural or local semantic tools only if useful. Similarity is a lead. Do not send source to external indexes or add indexing infrastructure by default.
3. **Boundaries.** Trace the intended dependency direction and protected files to documented policy or existing configuration. Distinguish inferred conventions from explicit rules. Check aliases, re-exports, generated sources and alternative write paths where relevant. A restriction on imports and a restriction on editing a file solve different problems.
4. **Enforcement.** Find the actual settings, enabled hooks, lint rules, build or CI entry points that apply. Trace the trigger, matched paths, exclusions and failure handling. Separate guidance, optional checks, automatic detection and actions blocked before execution. A sample hook, ignored path, checker on disk or edit-tool restriction alone cannot establish comprehensive protection. Mark unavailable runtime or hosted settings as unverified.

## Configure only the requested control

Prefer an existing project mechanism at the narrowest effective scope. Recheck the target and local changes before writing, especially when another session may be active. Preserve adjacent rules, hook behavior and user edits. Avoid expanding permissions, changing global settings, enabling new external services or modifying unrelated workflows. If the requested mechanism cannot enforce the policy, explain the limitation before substituting a broader control.

Verify a legitimate operation passes, a representative violation fails for the intended reason, then the legitimate operation passes again. Use disposable fixtures and the real check. Include a relevant alternate path such as a nested file or import alias. Avoid probing protected live data. Test the actual trigger when safe. A direct check validates only the checker. Confirm the final diff preserves unrelated work and describe how to undo just this change.

## Report the decision

Lead with the highest consequence finding or the preflight decision (proceed, proceed within named limits, or blocked for a specific operation). Give concise evidence with file locations, current protection and the smallest next action. Include the starting revision, relevant local work, reuse candidate, required access and important uncertainties when applicable. For configuration, list changes, tests and remaining gaps. A successful preflight grants no new authority to modify, publish or deploy.
