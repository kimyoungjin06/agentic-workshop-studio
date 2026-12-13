from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
DECK = ROOT / 'workshops/hanyang-erica-ai/slides61.md'


class LectureReview(unittest.TestCase):
    def test_schedule(self):
        text = DECK.read_text(encoding='utf-8')
        pages = re.findall(r'^## (\d+) ·', text, re.M)
        self.assertEqual(list(map(int, pages)), list(range(1, 62)))
        ranges = re.findall(r'^\| (\d+):(\d+)–(\d+):(\d+) \| (\d+)(?:–(\d+))? \|', text, re.M)
        minute, page = 720, 1
        for h, m, H, M, first, last in ranges:
            self.assertEqual((int(h)*60 + int(m), int(first)), (minute, page))
            end = int(H)*60 + int(M)
            self.assertGreater(end, minute)
            self.assertGreaterEqual(int(last or first), page)
            minute, page = end, int(last or first)+1
        self.assertEqual((minute, page), (840, 62))
        self.assertNotRegex(text, r'canva\.com/design|[\w.+-]+@[\w.-]+\.[A-Za-z]+')

    def test_skill(self):
        folder = ROOT / '.agents/skills/lecture-emphasis'
        skill = (folder / 'SKILL.md').read_text(encoding='utf-8')
        self.assertEqual(re.findall(r'^\| (\d+)\.', skill, re.M), list('1234567'))
        for f in ('prompt.md', 'review.md'):
            self.assertIn('](' + f + ')', skill)
            self.assertTrue((folder / f).is_file())
