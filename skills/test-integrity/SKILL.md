---
name: test-integrity
description: Audit whether existing tests would catch meaningful defects. Use for test effectiveness, missing business requirements, shared expected-value logic, mutation testing, controlled faults, or property and fuzz testing of a specific behavior. Ordinary feature development, debugging and routine test runs do not need this audit.
---

# Test integrity

Answer “Which mistakes could still pass?” Lead with a concrete missed defect or the most important limit on the evidence. A missed fault demonstrates a gap in the selected checks. It does not establish a defect in the shipped application.

## Establish the contract

- Scope the audit to the requested behavior, revision and suite. If unspecified, start with the changed behavior and its highest-consequence failure modes. Record any narrower selection.
- Derive required outcomes from user decisions, specifications, authoritative examples or documented invariants. Identify ambiguities. An implementation detail alone cannot establish a requirement.
- Map each important rule to an observable result and the test that checks it. Trace how each expected value was obtained. Look for shared helpers, values copied from actual output, mocks that bypass the decision, unchecked side effects, broad error assertions and skipped paths. Sharing a helper matters when it can make both sides wrong in the same way.
- Choose a plausible single violation per priority rule. Preserve superficial signals such as row counts, aggregate totals and success codes when testing identity or contents. Include a legitimate case that must continue to pass.
- Check where the assertion runs. If a workflow verifies a result before and after reload, vary only the second result. Testing the assertion helper alone cannot show that the workflow still calls it after reload.

## Probe safely

Default to an audit that leaves the source workspace unchanged. Respect review-only and no-execution requests. For static review, label conclusions as inferred and give the smallest discriminating probe.

For execution, inspect the test command and its setup first. Use disposable local copies with synthetic data. Preserve the requested revision, including relevant uncommitted changes. Keep secrets, external services, real datasets and writable links back to the original out of the experiment. If isolation is unavailable, continue with static evidence. Never reset, stash or patch the user’s working tree to run a probe.

1. **Control.** Run the smallest relevant existing suite. Confirm the targeted tests were collected, executed and passed. Isolate unrelated failures. Without a stable passing control, report the affected probe as inconclusive.
2. **Fault.** Prefer the project’s mutation tooling when suitable. Otherwise make one reversible change in a disposable copy. Keep the tests and expected results fixed. For a response validator, change only the observed synthetic response. Distinguish these fixture probes from implementation mutations.
3. **Verify exposure.** Use an independent example or observation to show the fault changes required behavior. Run the same tests with fresh state. Check the failing assertion and diagnostic. A crash in setup, compile failure, timeout or unrelated failure earns no detection credit.
4. **Restore.** Repeat the passing control on clean inputs. Discard disposable modifications. Record the test selector, fault, observed result and controls. Stop further automated attempts on unstable results or exhausted scope.

Classify each probe separately.

| Outcome | Evidence required |
| --- | --- |
| Detected | The intended check rejects the fault between passing controls. |
| Missed | The fault demonstrably violates the contract and the selected tests still pass. Identify an unexercised path separately from a weak assertion. |
| Equivalent | The change preserves the required behavior for all relevant inputs. A passing test alone cannot show this. |
| Inconclusive | Exposure, attribution, isolation or a stable control could not be established. |

Keep untested requirements separate. Label new diagnostic probes separately from pre-existing tests. Report targeted counts with scope, excluding invalid and equivalent changes from detection rates. Avoid inferring overall reliability from a sample.

## Explore input variation when useful

For parsers, numeric boundaries or stateful workflows, state an independent property first. Try valid boundary neighbors and invalid inputs with defined rejection behavior. For example, retrying a completed operation with the same key should leave exactly one effect. Use existing generators or a small deterministic input set. Bound runs by time or case count, record the seed when randomized and shrink failures to a minimal synthetic example. Distinguish exploratory findings from existing coverage.

## Finish with evidence

Rank findings by consequence. For each, provide the requirement, test or gap with file location, counterexample, observed evidence and smallest independent regression check. Include reproducible commands or mutation identifiers, scope limits and skipped checks. Redact sensitive output.

Only change project tests when requested. When repairing, preserve a minimal failing input, show the new check fails on the fault and passes on the original, then rerun the relevant suite. Report before and after separately. Never relax a requirement to make a test pass.
