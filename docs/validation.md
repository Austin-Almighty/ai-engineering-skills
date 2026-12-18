# Validation for v2.0.0

Run the regression suite from the repository root on macOS or Linux with Python 3.10+, Git and Bash:

```sh
python3 -B -m unittest discover -s tests -v
```

Node is optional. Its JavaScript case reports a skip when unavailable. Tests create disposable directories with synthetic data. No login, cloud service or external AI skill is required. The skills work as instructions without Python. The optional command-line helpers require Python.

## What the automated tests cover

- Git index and working copy preservation, hidden and ignored files, protected paths, aliases, nested paths, Python syntax and duplicate functions.
- A controlled fault missed by a shared calculation, caught by an independent assertion, and classified as inconclusive when execution or observation fails.
- A verification sequence with two failures on different stages, budget exhaustion, timeout handling, marker checks, fingerprints and an opt-in repair.
- A clean installation under a path containing spaces, repeat installation, the twelve-law mapping and a report-only policy failure.

## Additional release checks

The following were separate local checks on macOS using Python 3.13.7. They are distinct from the automated suite above.

| Exercise | Observation |
| --- | --- |
| CLI discovery | Codex 0.179.0 and Claude Code 2.1.349 each enumerated the five skills in separate personal directories with no other user skills. Only initialization and listing were requested. |
| Requirements | An approved threshold remained authoritative over a later proposal. The synthetic alternate caller failed at the disputed boundary before repair. |
| Full static audit | A repeated voucher debit, a masked policy error and an unbounded repair loop were traced through the four companion procedures. The audit did not execute the sample project. |
| Cross-language verification | A TypeScript compilation failure was repaired once. The compiler and Node 24 behavior check then passed. A separate Go fixture ran offline. |
| Independent response checks | A synthetic rehearsal detected 22 of 22 changed responses. Removing a post-reload assertion in a copy dropped detection to 21. The child command still exited successfully. The verification runner rejected that result and accepted the restored control. |

## Limits

CLI discovery verifies registration only. It does not test the behavior of every model, plugin configuration or remote session. Linux was not independently exercised for this release. No production system, live security feed or deployed permission policy was tested.

The helpers run trusted commands with local privileges. Temporary copies protect source inputs from ordinary edits but do not isolate malicious code. Use a separate sandbox for untrusted inputs. Text markers cannot prove test coverage or distinguish every failure. Recheck raw diagnostics locally before accepting conclusions.
