from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class FacultyStyle(unittest.TestCase):
    def test_standalone_defaults(self):
        text = (ROOT / ".agents/skills/faculty-slides/SKILL.md").read_text(encoding="utf-8")
        for item in ("학술 미니멀", "주제만으로", "업로드를 요구하지 않는다", "1920×1080",
                     "Pretendard", "1.1", "−0.02em", "#006ABA", "빈 프레젠테이션"):
            self.assertIn(item, text)
        for scene in ("표지", "목차", "비교", "개념", "실습", "메시지"):
            self.assertIn(f"| {scene} |", text)
        for name in ("STPI", "SciSci", "ERICA"):
            self.assertNotIn(name, text)

    def test_no_mandatory_reference_pair(self):
        for path in (ROOT / ".agents/skills/lecture-emphasis").glob("*.md"):
            self.assertNotRegex(path.read_text(encoding="utf-8"),
                                "참고작 두 편|학술 발표 두 편|접근 가능한 STPI|참고 발표자료")
