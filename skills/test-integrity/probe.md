# One controlled text replacement

Use [probe.py](scripts/probe.py) from the project root with Python 3.10+ on macOS or Linux. Select only reviewed, synthetic files. This runner executes commands without a shell in fresh temporary directories, with a reduced environment. **It is not a sandbox.** Run only trusted, bounded commands inside an appropriate sandbox. They retain the host’s filesystem and network privileges. Never use untrusted code, real services or sensitive data.

Suppose `bill.py` computes `return sum(items)`, `example.py` prints the total for two known items, and the public unit test expects 150. Run:

```sh
python3 -I /path/to/test-integrity/scripts/probe.py bill.py \
  --include example.py --include test_bill.py \
  --old 'return sum(items)' --new 'return sum(items) + 1' \
  --observe 'python3 example.py' --good 150 --bad 151 \
  --test 'python3 -m unittest -v test_bill' --ran 'Ran 1 test' \
  --signal 'AssertionError: 151 != 150'
```

The target must be UTF-8 and the old text must occur exactly once. Repeat `--include` for required regular files. No directories, links or parent paths. Each observer and test command gets its own copy. Use the exact observed values and a distinctive assertion diagnostic. Select a single case where possible. Set `--timeout` in seconds per command (default 30). Commands receive PATH, temporary HOME and TMPDIR, and disabled Python bytecode writes.

Exit 0 indicates detection, 1 a missed fault and 2 an inconclusive run. Check that the markers identify the actual test and failure. The runner rejects common nonzero unittest skip and expected-failure summaries. Silent skips, dishonest wrappers or a marker printed for another reason can mislead text matching. Use the project runner for complex setup, large suites or structured reporting.
