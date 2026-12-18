import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/verification-loop/scripts/verify.py"


class Verify(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / 'fix.py').write_text("""import os, pathlib
pathlib.Path(os.environ['FAILED_CHECK']).write_text(os.environ['REPAIR_ATTEMPT'])
""")
        (self.root / 'check.py').write_text("""from pathlib import Path
import sys
print('sensitive demo')
sys.exit(0 if Path(sys.argv[1]).exists() else 1)
""")
        self.checks = ['--check', 'python3 check.py 1', '--check', 'python3 check.py 2']
        self.fix = ['--repair', 'python3 fix.py']

    def verify(self, code, *args):
        r = subprocess.run([sys.executable, '-I', SCRIPT, *args], capture_output=True,
                           text=True, cwd=self.root, timeout=12)
        self.assertEqual(r.returncode, code, r)
        self.assertNotIn('sensitive demo', r.stdout + r.stderr)
        return [json.loads(line) for line in r.stdout.splitlines()]

    def test_shared_budget(self):
        log = self.verify(1, *self.checks, *self.fix, '--attempts', '1')
        self.assertEqual([row.get('check') for row in log if 'starting_repair' not in row], [1, None, 1, 2])
        self.assertFalse((self.root / '2').exists())

    def test_verify_only_and_success(self):
        self.verify(1, *self.checks)
        self.assertFalse((self.root / '1').exists())
        log = self.verify(0, *self.checks, *self.fix)
        self.assertEqual([row['check'] for row in log if row.get('attempt') == 2], [1, 2])

    def test_limit(self):
        log = self.verify(1, '--check', 'python3 check.py never', *self.fix)
        self.assertEqual([row['repair'] for row in log if 'repair' in row], [1, 2, 3])
        self.verify(2, '--attempts', '4', *self.checks)

    def test_false_pass(self):
        (self.root / 'green.py').write_text("print('ok, skipped=1')")
        args = ['--check', 'python3 green.py', '--input', 'green.py']
        a = self.verify(0, *args, '--require', '1=ok')[0]
        self.verify(1, *args, '--require', '1=tests passed')
        self.verify(1, *args, '--reject', '1=skipped=1')
        self.verify(2, *args, '--require', '2=wrong')
        (self.root / 'green.py').write_text("print('changed')")
        b = self.verify(0, *args)[0]
        self.assertNotEqual(a['inputs'], b['inputs'])

    def test_secret_and_abbreviation(self):
        self.verify(2, *self.checks, '--rep', 'python3 fix.py')
        self.verify(2, '--check', "python3 'sensitive demo")
        self.assertFalse((self.root / '1').exists())

    def test_timeout_records_attempt(self):
        (self.root / "stuck.py").write_text("import time; time.sleep(10)")
        log = self.verify(2, *self.checks, '--repair', 'python3 stuck.py', '--timeout', '1')
        self.assertEqual(log[-1]['starting_repair'], 1)

    def test_abort(self):
        (self.root / 'bad.py').write_text("open('check.py','w').close()")
        self.verify(2, '--check', 'python3 bad.py', '--input', 'check.py')
        self.verify(2, '--check', './missing', *self.fix)
        (self.root / 'bad.py').write_text('import time; time.sleep(10)')
        self.verify(2, '--check', 'python3 bad.py', '--timeout', '1', *self.fix)
        self.assertFalse((self.root / '1').exists())
