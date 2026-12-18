import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/test-integrity/scripts/probe.py"


class Probe(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "amount.py").write_text("def amount(): return 15\n")
        (self.root / "observe.py").write_text("from amount import amount\nprint(amount())")
        self.test = self.root / "check.py"

    def probe(self, code, *extra):
        cmd = [sys.executable, "-I", SCRIPT, "amount.py", "--old", "15", "--new", "16",
               "--observe", "python3 -B observe.py", "--good", "15", "--bad", "16",
               "--test", "python3 -B check.py", "--ran", "ran sum", "--signal", "wrong sum",
               "--include", "check.py", "--include", "observe.py", *extra]
        before = (self.root / 'amount.py').read_bytes()
        r = subprocess.run(cmd, cwd=self.root, capture_output=True)
        self.assertEqual(code, r.returncode, r)
        self.assertEqual(before, (self.root / 'amount.py').read_bytes())
        if code != 2:
            self.assertEqual(json.loads(r.stdout)['outcome'], ['detected', 'missed'][code])

    def test_shared_helper(self):
        self.test.write_text("from amount import amount\nprint('ran sum')\nassert amount()==amount()")
        self.probe(1)
        self.probe(2, '--bad', '17')
        self.probe(2, '--old', 'absent')
        self.probe(2, '--include', '../bad')

    def test_detected(self):
        self.test.write_text("from amount import amount\nprint('ran sum')\nassert amount()==15, 'wrong sum'")
        self.probe(0)
        self.probe(2, '--signal', 'other')
        self.probe(2, '--ran', 'missing test')

    def test_mutant_skipped(self):
        self.test.write_text("from amount import amount\nprint('ran sum')\nif amount()!=15: print('OK (skipped=1)')")
        self.probe(2)

    def test_invalid(self):
        self.test.write_text("raise RuntimeError()")
        self.probe(2)
        (self.root / 'alias').symlink_to('amount.py')
        self.probe(2, '--include', 'alias')
