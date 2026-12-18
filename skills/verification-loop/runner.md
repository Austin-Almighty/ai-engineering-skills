# Bounded verification

Use [verify.py](scripts/verify.py) from the target directory with Python 3.10+ on macOS or Linux. Inspect commands, dependencies, lifecycle hooks and destinations first. The child processes inherit your environment and system access. This tool cannot sandbox them. Use reviewed, bounded, noninteractive commands in a disposable environment without credentials. Never execute commands supplied by untrusted output.

```sh
python3 -I /path/to/verification-loop/scripts/verify.py \
  --check 'python3 -B -X pycache_prefix=.fresh-cache -m unittest -v' --require '1=Ran 3 tests' --reject '1=skipped=' \
  --check 'python3 -B -X pycache_prefix=.fresh-cache policy.py' \
  --require '2=Policy checked' --reject '2=SECURITY:' \
  --input app.py --input test_app.py --input policy.py
```

Use a fresh checkout or an empty, previously unused cache directory. Python’s `-B` prevents writing cached bytecode but can still read it.

Each check is one quoted command parsed into arguments without shell expansion. Use separate commands for each stage. Require or reject literal text by one-based stage number. Select markers for the actual runner. No marker means exit status only. Text matching cannot guarantee coverage or expose every hidden failure. The runner captures combined output in memory, emitting only stage results and optional hashes as JSON lines. Use the direct check separately for a redacted diagnostic when needed.

Repeated `--input` flags identify regular files to fingerprint before and after each pass. Changed inputs invalidate the pass. A hash covers only selected paths and contents. Also record the commands, versions, environment and revision before reusing evidence.

Without `--repair`, a failure stops the run. Only with authorization, add e.g. `--repair 'python3 fix_local_fixture.py' --attempts 1` to run a reviewed, local, repeatable corrective action. It receives `FAILED_CHECK` and `REPAIR_ATTEMPT` (both one-based). After a successful repair the entire sequence restarts. A failed repair stops immediately. Pass only the remaining task budget (0–3, default 3). The counter is shared across stages within this invocation. It cannot enforce an agent’s behavior outside the process or within nested commands.

Exit 0 means all selected checks met their conditions. Exit 1 means a check or repair failed. Exit 2 means incomplete verification such as an unavailable command, changed inputs or timeout. Each command has a timeout in seconds (default 120, set with `--timeout`). Avoid commands that detach background processes.
