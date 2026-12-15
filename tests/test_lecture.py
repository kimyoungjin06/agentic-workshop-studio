from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
WORKSHOP = ROOT / 'workshops/hanyang-erica-ai'
PUBLIC_DECK = 'https://kimyoungjin06.my.canva.site/erica-ai'


class LectureReview(unittest.TestCase):
    def test_schedule(self):
        handbook = (WORKSHOP / 'README.md').read_text(encoding='utf-8')
        ranges = re.findall(r'^### (\d\d):(\d\d)–(\d\d):(\d\d) ', handbook, re.M)
        self.assertEqual(len(ranges), 21)
        self.assertIn("### 13:00–13:05 휴식", handbook)
        minute = 720
        for h, m, H, M in ranges:
            self.assertEqual(int(h)*60 + int(m), minute)
            end = int(H)*60 + int(M)
            self.assertGreater(end, minute)
            minute = end
        self.assertEqual(minute, 840)
        for event in ('12:33–12:45 직접 실습', '13:05–13:10 직접 실습', '13:24–13:39 직접 실습'):
            self.assertIn(f'### {event}', handbook)
        self.assertNotRegex(handbook, r'canva\.com/design|[\w.+-]+@[\w.-]+\.[A-Za-z]+')

    def test_public_presentation(self):
        for path in (ROOT / 'README.md', WORKSHOP / 'guide.md',
                     WORKSHOP / 'field.md', WORKSHOP / 'instructor.md'):
            text = path.read_text(encoding='utf-8')
            self.assertIn(f']({PUBLIC_DECK})', text)
            self.assertNotIn('canva.com/design', text)
        for name in ('guide.md', 'field.md', 'instructor.md'):
            self.assertNotRegex((WORKSHOP / name).read_text(encoding='utf-8'), r'\d+쪽')

    def test_skill(self):
        folder = ROOT / '.agents/skills/lecture-emphasis'
        skill = (folder / 'SKILL.md').read_text(encoding='utf-8')
        self.assertEqual(re.findall(r'^\| (\d+)\.', skill, re.M), list('1234567'))
        for f in ('prompt.md', 'review.md'):
            self.assertIn('](' + f + ')', skill)
            self.assertTrue((folder / f).is_file())

    def test_critical_review(self):
        skills = ROOT / '.agents/skills'
        review = (skills / 'lecture-review/SKILL.md').read_text(encoding='utf-8')
        emphasis = (skills / 'lecture-emphasis/SKILL.md').read_text(encoding='utf-8')
        self.assertIn('../lecture-review/SKILL.md', emphasis)
        for step in (2, 4, 6):
            self.assertIn(f'## {step}단계', review)
        self.assertIn('$lecture-review', (skills / 'lecture-emphasis/prompt.md').read_text(encoding='utf-8'))
        self.assertIn('비판 검토 기록', (skills / 'lecture-emphasis/review.md').read_text(encoding='utf-8'))

    def test_independent_review_instructions(self):
        skills = ROOT / '.agents/skills'
        policy = (skills / 'lecture-review/independent.md').read_text(encoding='utf-8')
        for role in ('구성·논리', '시각·가독성', '실습·재현'):
            self.assertIn(role, policy)
        self.assertIn('fork_turns="none"', policy)
        self.assertIn('미실시', policy)
        for name in ('lecture-review', 'lecture-emphasis'):
            self.assertIn('independent.md', (skills / name / 'SKILL.md').read_text(encoding='utf-8'))

    def test_residuals_before_results(self):
        for name in ('field.md', 'instructor.md', 'README.md'):
            text = (WORKSHOP / name).read_text(encoding='utf-8')
            self.assertLess(text.index('13:34'), text.index('results.zip'))
            self.assertIn('판정', text[text.index('13:34'):text.index('results.zip')])
