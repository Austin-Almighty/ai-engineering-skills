"""Run one observable text mutation in three fresh copies of trusted, explicit inputs."""
import argparse
import json
import os
from pathlib import Path
import re
import shlex
import signal
import subprocess
import sys
import tempfile


def snapshot(names):
    files = {}
    for name in names:
        p = Path(name)
        if (p.is_absolute() or ".." in p.parts or ".git" in p.parts or not p.is_file()
                or any(part.is_symlink() for part in [p, *p.parents])):
            raise ValueError("expected regular project files without links")
        files[p] = p.read_bytes()
    return files


def run(files, command, timeout):
    with tempfile.TemporaryDirectory() as folder:
        for path, data in files.items():
            target = Path(folder) / path
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as output:
                output.write(data)
        env = {"PATH": os.pathsep.join(p for p in os.get_exec_path() if os.path.isabs(p)),
               "HOME": folder, "TMPDIR": folder, "PYTHONDONTWRITEBYTECODE": "1"}
        argv = shlex.split(command)
        if not argv:
            raise ValueError("empty command")
        with subprocess.Popen(argv, cwd=folder, env=env, start_new_session=True,
                              stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, encoding="utf-8", errors="replace") as process:
            try:
                output, _ = process.communicate(timeout=timeout)
            except (subprocess.TimeoutExpired, KeyboardInterrupt):
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                raise
            return subprocess.CompletedProcess(argv, process.returncode, output)


def main():
    cli = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    cli.add_argument("target", type=Path)
    cli.add_argument("--include", action="append", default=[])
    for key in ("old", "new", "observe", "good", "bad", "test", "ran", "signal"):
        cli.add_argument("--" + key, required=True)
    cli.add_argument("--timeout", type=int, default=30)
    a = cli.parse_args()
    if (os.name != "posix" or not a.old or a.old == a.new or a.good.strip() == a.bad.strip() or a.timeout < 1
            or not all(v.strip() for v in (a.ran, a.signal, a.observe, a.test))):
        cli.error("require one change, distinct observations and nonempty test markers")
    original = snapshot([a.target, *a.include])
    source = original[a.target].decode()
    if source.count(a.old) != 1:
        cli.error("match exactly one occurrence")
    mutant = {**original, a.target: source.replace(a.old, a.new).encode()}
    history = []
    for files, expected in [(original, a.good), (mutant, a.bad), (original, a.good)]:
        observation = run(files, a.observe, a.timeout)
        exposed = observation.returncode == 0 and observation.stdout.strip() == expected.strip()
        if not exposed and not history:
            raise ValueError("original observation failed")
        test = run(files, a.test, a.timeout)
        ran = a.ran in test.stdout
        failure = a.signal in test.stdout
        status = "inconclusive"
        skipped = re.search(r"\b(?:skipped|expected failures)=[1-9]|\b[1-9]\d* skipped\b|\bRan 0 tests\b", test.stdout)
        if exposed and ran and not skipped:
            if test.returncode == 0 and not failure:
                status = "passed"
            elif test.returncode == 1 and failure and "errors=" not in test.stdout:
                status = "rejected"
        history.append(status)
        if len(history) == 1 and status != "passed":
            raise ValueError("baseline did not pass")
    result = "inconclusive"
    if history[2] == "passed":
        result = {"passed": "missed", "rejected": "detected"}.get(history[1], result)
    print(json.dumps({"runs": history, "outcome": result}))
    return {"detected": 0, "missed": 1, "inconclusive": 2}[result]


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        print("Probe inconclusive:", type(error).__name__, file=sys.stderr)
        sys.exit(2)
