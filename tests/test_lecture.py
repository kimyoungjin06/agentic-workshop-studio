from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
DECK = ROOT / 'workshops/hanyang-erica-ai/slides54.md'


class LectureReview(unittest.TestCase):
    def test_schedule(self):
        text = DECK.read_text(encoding='utf-8')
        pages = re.findall(r'^## (\d+) ·', text, re.M)
        self.assertEqual(list(map(int, pages)), list(range(1, 55)))
        ranges = re.findall(r'^\| (\d+):(\d+)–(\d+):(\d+) \| (\d+)(?:–(\d+))? \|', text, re.M)
        self.assertIn("| 13:00–13:05 | 휴식 |", text)
        minute, page = 720, 1
        for h, m, H, M, first, last in ranges:
            if minute == 780 and page == 34:
                minute += 5
            self.assertEqual((int(h)*60 + int(m), int(first)), (minute, page))
            end = int(H)*60 + int(M)
            self.assertGreater(end, minute)
            self.assertGreaterEqual(int(last or first), page)
            minute, page = end, int(last or first)+1
        self.assertEqual((minute, page), (840, 55))
        slots = re.findall(r'^\| (\d\d:\d\d–\d\d:\d\d) \|', text, re.M)
        handbook = DECK.with_name('README.md').read_text(encoding='utf-8')
        self.assertEqual(re.findall(r'^### (\d\d:\d\d–\d\d:\d\d) ', handbook, re.M), slots)
        self.assertEqual(len(slots), 21)
        for page_number, check in {6: '실습용 요청문', 8: '실습용 요청문',
                                   28: '12:33', 34: '13:05', 42: '13:24',
                                   43: 'Residuals', 44: '판정표'}.items():
            section = text.split('\n## ')[page_number]
            self.assertIn(check, section)
            if page_number in (6, 8):
                self.assertIn(section.split('실습용 요청문　')[1].strip(), handbook)
        self.assertNotRegex(text, r'canva\.com/design|[\w.+-]+@[\w.-]+\.[A-Za-z]+')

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

    def test_speaker_and_close(self):
        screen = DECK.read_text(encoding="utf-8")
        notes = DECK.with_name("speaker.md").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"^## .*", screen, re.M), re.findall(r"^## .*", notes, re.M))
        closing = "학생 시절의 배움이<br>\n지금의 교수님을 만들었습니다.\n\n**오늘의 고생**이<br>\n**내일의 여유**가 되길 바랍니다."
        # Only the title and agenda are narrated separately. The Q&A cue is for the host.
        for page, (slide, speech) in enumerate(zip(screen.split('\n## ')[3:],
                                                   notes.split('\n## ')[3:], strict=True), 3):
            line = re.search(r'^> (.+)', slide, re.M)[1]
            if page == 53:
                line = line.removesuffix(' 질문을 4분간 받은 뒤 QR을 30초 동안 보여 줍니다.')
            spoken = speech.split('\n', 1)[1].replace('<br>', '').replace('**', '')
            self.assertEqual(line, ' '.join(spoken.split()), f'{page}쪽 발화문')
        self.assertIn('- ' + closing.replace('**', '').replace('<br>', '').replace(
            '\n\n', '\n').replace('\n', '\n- '), screen.split('\n## 54 ·')[1])
        for source in (notes, (ROOT / ".agents/skills/lecture-emphasis/prompt.md").read_text()):
            self.assertIn(closing, source)
