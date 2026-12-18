from pathlib import Path
import json
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'skills/engineering-guardrails/scripts/preflight.py'


class Guard(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.git('init', '-q', '--template=')

    def git(self, *args):
        return subprocess.check_output(['git', *args], cwd=self.root)

    def check(self, code, *args):
        r = subprocess.run([sys.executable, '-I', SCRIPT, *args], cwd=self.root, capture_output=True)
        self.assertEqual(r.returncode, code, r)
        return json.loads(r.stdout) if code != 2 else None

    def test_overlap(self):
        file = self.root / 'app'
        file.write_text('index')
        self.git('add', 'app')
        file.write_text('later')
        (self.root / 'notes').touch()
        (self.root / '.gitignore').write_text('private\n')
        (self.root / 'private').touch()
        before = self.git('ls-files', '--stage')
        for name in ('app', 'notes', 'private'):
            self.assertEqual(self.check(1, '--target', name)['overlap'], [name])
        self.check(0, '--target', 'other')
        self.assertEqual(before, self.git('ls-files', '--stage'))
        self.assertEqual(file.read_text(), 'later')

    def test_paths(self):
        self.check(1, '--protect', 'ops', '--target', 'ops/nested/file')
        self.check(1, '--protect', 'ops', '--target', 'OPS/file')
        self.check(0, '--protect', 'ops', '--target', 'ops2/new')
        (self.root / 'alias').symlink_to('ops')
        for name in ('../outside', '/tmp', 'alias/file', '.git/config'):
            self.check(2, '--target', name)

    def test_local_aliases_and_hidden_changes(self):
        f = self.root / "Mixed"
        f.touch()
        self.git("add", "Mixed")
        self.check(1, "--target", "mixed")
        self.check(2, "--target", "Mixed/child")
        self.check(2, "--target", ".GIT/config")
        self.git("-c", "user.email=test@example.invalid", "-c", "user.name=fixture",
                 "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null", "commit", "-qm", "baseline")
        self.check(0, "--target", "Mixed")
        self.git("update-index", "--assume-unchanged", "Mixed")
        f.write_text("preserve")
        self.check(1, "--target", "Mixed")
        self.git("update-index", "--no-assume-unchanged", "Mixed")
        f.unlink()
        self.check(1, "--target", "Mixed/child")

    def test_python(self):
        text = 'raise RuntimeError()\ndef first(x): return x + 1\n'
        (self.root / 'a.py').write_text(text)
        (self.root / 'b.py').write_text(text.replace('first', 'second'))
        self.assertEqual(len(self.check(0, '--python', 'a.py', '--python', 'b.py')['similar']), 1)
        for body, code in [('import infra.db as db', 1), ('from infra import db as store', 1),
                           ('import infrastructure', 0), ('bad syntax', 2)]:
            (self.root / 'b.py').write_text(body)
            self.check(code, '--python', 'b.py', '--deny-import', 'infra.db')
