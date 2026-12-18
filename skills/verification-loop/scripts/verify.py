"""Run explicit checks and optionally a bounded, pre-approved repair command."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shlex
import signal
import subprocess
import sys


def command(value):
    try:
        argv = shlex.split(value)
    except ValueError:
        raise argparse.ArgumentTypeError("invalid command quoting") from None
    if not argv or not argv[0]:
        raise argparse.ArgumentTypeError("empty command")
    return argv


def fingerprint(paths):
    if not paths:
        return None
    digest = hashlib.sha256()
    for path in paths:
        if not path.is_file() or any(p.is_symlink() for p in [path, *path.parents]):
            raise ValueError("expected regular input files without symlinks")
        digest.update(os.fsencode(path) + b"\0" + hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def execute(argv, timeout, **env):
    with subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, start_new_session=True,
                          env={**os.environ, **env}) as process:
        try:
            output, _ = process.communicate(timeout=timeout)
        except (subprocess.TimeoutExpired, KeyboardInterrupt):
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            raise
        return process.returncode, output.decode(errors="replace")


def main():
    cli = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    cli.add_argument("--check", action="append", required=True, type=command)
    cli.add_argument("--require", action="append", default=[], metavar="N=TEXT")
    cli.add_argument("--reject", action="append", default=[], metavar="N=TEXT")
    cli.add_argument("--input", action="append", default=[], type=Path)
    cli.add_argument("--repair", type=command)
    cli.add_argument("--attempts", type=int, choices=range(4), default=3)
    cli.add_argument("--timeout", type=int, default=120)
    a = cli.parse_args()
    if os.name != "posix" or a.timeout < 1:
        cli.error("requires POSIX and a positive timeout")
    rules = [[] for _ in a.check]
    for values, required in [(a.require, True), (a.reject, False)]:
        for value in values:
            number, _, text = value.partition("=")
            if not number.isdecimal() or not 1 <= int(number) <= len(rules) or not text.strip():
                cli.error("expected a check number and nonempty text, e.g. 1=PASS")
            rules[int(number) - 1].append((text, required))

    limit = a.attempts if a.repair else 0
    for attempt in range(limit + 1):
        before = fingerprint(a.input)
        for i, argv in enumerate(a.check, 1):
            code, output = execute(argv, a.timeout)
            markers = all((s in output) == present for s, present in rules[i - 1])
            passed = code == 0 and markers
            print(json.dumps(dict(attempt=attempt, check=i, exit=code, markers=markers,
                                  passed=passed, inputs=before)), flush=True)
            if not passed:
                break
        if before != fingerprint(a.input):
            raise ValueError("selected inputs changed during checks")
        if passed:
            return 0
        if attempt == limit or code < 0:
            return 1
        print(json.dumps(dict(starting_repair=attempt + 1, failed_check=i)), flush=True)
        rc, _ = execute(a.repair, a.timeout, FAILED_CHECK=str(i), REPAIR_ATTEMPT=str(attempt + 1))
        print(json.dumps(dict(repair=attempt + 1, exit=rc)), flush=True)
        if rc:
            return 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        print("Verification incomplete:", type(error).__name__, file=sys.stderr)
        sys.exit(2)
