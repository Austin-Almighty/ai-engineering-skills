"""Check explicit paths from a Git root. No changes or project imports."""
import argparse
import ast
import json
import os
from pathlib import Path
import subprocess
import sys
import unicodedata


def git(*args):
    result = subprocess.run(
        ["git", "--no-optional-locks", "--literal-pathspecs", "-c", "core.fsmonitor=false", *args],
        capture_output=True, check=True, timeout=30,
    )
    return result.stdout


def local(name):
    path = Path(name)
    if path.is_absolute() or not path.parts or ".." in path.parts or ".git" in policy_key(path).parts:
        raise ValueError("expected a relative project path")
    if any(p.exists() and not p.is_dir() for p in path.parents):
        raise ValueError(f"file in parent path for {name}")
    for part in [path, *path.parents]:
        if part.is_symlink() or (part != Path(".") and (part / ".git").exists()):
            raise ValueError(f"symlink or nested repository in {name}")
    return path


def policy_key(path):
    # Compare conservatively across case-insensitive and Unicode-normalizing volumes.
    return Path(unicodedata.normalize("NFC", str(path)).casefold())


def imports(tree):
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                yield node.lineno, alias.name
        elif isinstance(node, ast.ImportFrom) and not node.level:
            yield node.lineno, node.module
            for alias in node.names:
                yield node.lineno, f"{node.module}.{alias.name}"


def main():
    cli = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    cli.add_argument("--target", action="append", default=[], help="prospective edit")
    cli.add_argument("--protect", action="append", default=[], help="protected file or directory")
    cli.add_argument("--python", action="append", default=[], help="file for syntax analysis")
    cli.add_argument("--deny-import", action="append", default=[], help="absolute module prefix")
    args = cli.parse_args()
    if not args.target and not args.python:
        cli.error("select at least one --target or --python")
    if args.deny_import and not args.python or args.protect and not args.target:
        cli.error("supply files for each policy")
    if git("rev-parse", "--show-prefix").strip() or git("rev-parse", "--is-inside-work-tree").strip() != b"true":
        cli.error("run from the Git working tree root")

    report = {"git": git("status", "--short", "--branch", "-uall").decode(errors="replace").splitlines(),
              "blocked": [], "overlap": [], "similar": []}
    protected = [policy_key(local(p)) for p in args.protect]
    pending = set()
    if args.target:
        # Compare both sides of renames and ignored directory prefixes across filesystems.
        status = git("status", "--porcelain=v1", "-z", "--ignored=matching", "-uall", "--no-renames")
        pending.update(policy_key(Path(os.fsdecode(row[3:]))) for row in status.split(b"\0") if row)
        for row in git("ls-files", "-v", "-z").split(b"\0"):
            if row and (row[:1].islower() or row[:1] == b"S"):
                pending.add(policy_key(Path(os.fsdecode(row[2:]))))
    for name in args.target:
        path = local(name)
        key = policy_key(path)
        if any(key.is_relative_to(p) or p.is_relative_to(key) for p in protected):
            report["blocked"].append(name)
        if any(key.is_relative_to(p) or p.is_relative_to(key) for p in pending):
            report["overlap"].append(name)

    functions = {}
    for path in dict.fromkeys(map(local, args.python)):
        if not path.is_file():
            raise ValueError(f"expected a regular file: {path}")
        tree = ast.parse(path.read_bytes(), filename=str(path))
        for line, module in imports(tree):
            if any(module == p or module.startswith(p + ".") for p in args.deny_import):
                report["blocked"].append(f"{path}:{line} imports {module}")
        for node in tree.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                location = f"{path}:{node.lineno} {node.name}"
                node.name = "_"
                key = ast.dump(node)
                if key in functions:
                    report["similar"].append([functions[key], location])
                else:
                    functions[key] = location
    print(json.dumps(report))
    return int(bool(report["blocked"] or report["overlap"]))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, SyntaxError, subprocess.SubprocessError) as error:
        print(f"Preflight incomplete: {error}", file=sys.stderr)
        sys.exit(2)
