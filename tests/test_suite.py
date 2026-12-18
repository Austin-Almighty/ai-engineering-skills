"""Black-box checks across skill boundaries, including an optional Node fixture."""
from pathlib import Path
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / 'skills'
RUNNER = SKILLS / 'verification-loop/scripts/verify.py'


class Suite(unittest.TestCase):
    def test_isolated_install(self):
        install = re.findall(r'```sh\n(for dest in .*?)\n```', (ROOT / 'README.md').read_text(), re.S)
        self.assertEqual(len(install), 1)
        with tempfile.TemporaryDirectory() as folder:
            home = Path(folder)
            clone = home / 'checkout with spaces'
            shutil.copytree(SKILLS, clone / 'skills')
            env = dict(os.environ, HOME=folder)
            for _ in range(2):
                subprocess.run(['bash', '-c', install[0]], cwd=clone, env=env, check=True,
                               stdout=subprocess.PIPE)
            for app in ('.agents', '.claude'):
                base = home / app / 'skills'
                audit = (base / 'engineering-audit/SKILL.md').read_text()
                rows = re.findall(r'^\| (\d+) \| [^|]+ \| ([a-z-]+) · ', audit, re.M)
                self.assertEqual([int(n) for n, _ in rows], list(range(1, 13)))
                self.assertEqual({s for _, s in rows} | {'engineering-audit'}, {p.name for p in base.iterdir()})
                for entry in base.iterdir():
                    self.assertTrue(entry.samefile(clone / 'skills' / entry.name))
                    self.assertIn('name: ' + entry.name + '\n', (entry / 'SKILL.md').read_text())
                    for ref in re.findall(r'\]\(([^)]+)\)', (entry / 'SKILL.md').read_text()):
                        self.assertTrue((entry / ref).is_file())

    @unittest.skipUnless(shutil.which("node"), "Node unavailable")
    def test_javascript(self):
        with tempfile.TemporaryDirectory() as folder:
            app = Path(folder) / 'check.cjs'
            app.write_text("const assert = require('node:assert/strict'); assert.equal(1,2)")
            args = [sys.executable, '-I', RUNNER, '--input', 'check.cjs',
                    '--check', 'node check.cjs', '--require', '1=complete']
            for text, status in [(app.read_text(), 1), ('', 1), ("console.log('complete')", 0)]:
                app.write_text(text)
                r = subprocess.run(args, cwd=folder, capture_output=True, text=True)
                self.assertEqual(r.returncode, status)
                self.assertEqual(json.loads(r.stdout)['passed'], status == 0)

    def test_policy_stage(self):
        with tempfile.TemporaryDirectory() as folder:
            policy = Path(folder) / 'policy.py'
            args = [sys.executable, '-I', RUNNER, '--check', 'python3 -B policy.py',
                    '--require', '1=Policy checked', '--reject', '1=SECURITY:', '--input', 'policy.py']
            for text, expected in [('clean', 0), ('SECURITY: fixture', 1), ('clean', 0)]:
                policy.write_text(f"print('Policy checked')\nprint({text!r})")
                result = subprocess.run(args, cwd=folder, capture_output=True)
                self.assertEqual(result.returncode, expected, result)
