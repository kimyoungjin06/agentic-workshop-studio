"""Regression tests for artifact checks using synthetic, non-scientific fixtures."""
import csv
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1] / "workshops/hanyang-erica-ai"


class SessionReview(unittest.TestCase):
    def command(self, step, ok=True):
        result = subprocess.run([sys.executable, "tools/session.py", step], cwd=self.root,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / 'lab'
        shutil.copytree(SOURCE / 'lab', self.root)
        self.command("prepare")
        self.command("second")
        shutil.copytree(SOURCE / 'reference/lab', self.root, dirs_exist_ok=True)
        (self.root / 'runs/live/spring.csv').write_text('example')
        self.rows = []
        for n in range(1, 8):
            if n == 5:
                self.rows.append(['05.csv', 'HOLD', '', '', 'A1'])
                continue
            out = self.root / f'outputs/{n:02}'
            out.mkdir()
            g = .55 if n == 6 else .30
            (out/'parameters.csv').write_text(f'gamma_s_inv,f_hz\n{g},1.25\n')
            (out/'report.md').write_text('test')
            (out/'figure.png').write_bytes(bytes.fromhex("89504e470d0a1a0a")+bytes([n])+b'IEND')
            (out/'figure.pdf').write_bytes(b'%PDF-test%%EOF')
            if n > 2:
                self.rows.append([f'{n:02}.csv','REVIEW' if n in (4,7) else 'OK',g,1.25,{4:'A2 5.913 mm',7:'A4 1.034 mm'}.get(n,'A2')])
        self.command('save')
        self.command('next')
        (self.root/'runs/part2/progress.md').write_text(' '.join(r[0] for r in self.rows))
        self.summary()

    def summary(self):
        with (self.root/'outputs/summary.csv').open('w', newline='') as dst:
            writer = csv.writer(dst)
            writer.writerow(['file','status','gamma_s_inv','f_hz','reason'])
            writer.writerows(self.rows)

    def test_handoff(self):
        for name in ('HANDOFF.md','outputs/02/figure.pdf','runs/live/spring.csv'):
            p = self.root/name
            data = p.read_bytes()
            p.write_bytes(b'changed')
            for step in ('check','next','audit'):
                self.command(step, False)
            p.write_bytes(data)
        self.command('check')

    def test_artifacts(self):
        self.command('audit')
        for name in ('scripts/batch.py','.agents/skills/analyze-oscillation/SKILL.md',
                     'runs/part2/progress.md','outputs/04/figure.png','outputs/07/report.md'):
            p = self.root/name
            data = p.read_bytes()
            p.unlink()
            self.command('audit', False)
            p.write_bytes(data)
        (self.root/'outputs/05').mkdir()
        (self.root/'outputs/05/parameters.csv').write_text('stale')
        self.command('audit', False)

    def test_bad_estimates(self):
        for x in ('', 'nan', 'inf', '-1', '0.9'):
            self.rows[1][2] = x
            self.summary()
            self.command('audit', False)
        self.rows[1][2] = .30
        self.rows[-1][-1] = 'x'
        self.summary()
        self.command('audit', False)

    def test_duplicate_false_values(self):
        self.rows[-1][-1] = 'A3'
        self.summary()
        self.command('audit', False)
        self.rows[-1][-1] = 'A4 1.034 mm'
        self.rows[-1][2:4] = [999, 999]
        (self.root/'outputs/07/parameters.csv').write_text('gamma_s_inv,f_hz\n999,999\n')
        self.summary()
        self.command('audit', False)
