"""Verify the file lists, source copies and recovery for the ERICA downloads."""
import hashlib
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tempfile
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "workshops/hanyang-erica-ai"

PARTICIPANT_FILES = (
    "LICENSE", "README.md", "teams.md",
    "lab/.gitattributes", "lab/AGENTS.md", "lab/README.md", "lab/data/01.csv",
    "lab/requirements.txt", "lab/runs/live/.gitkeep",
    "lab/tools/hashes.json", "lab/tools/replay.py", "lab/tools/session.py",
    "lab/wiki/index.md", "lab/wiki/protocol.md", "lab/wiki/records.md",
    "materials/Atlas-LICENSE.txt", "materials/ab.md", "materials/atlas.html",
    "materials/choice1.html", "materials/choice2.html", "materials/choice3.html",
    "materials/design.html", "materials/map.html", "materials/rag.html", "materials/receipts.html",
    *(f"lab/tools/inputs/{number:02}.csv" for number in range(2, 8)),
)
RECOVERY_FILES = (
    "lab/HANDOFF.md", "lab/data/02.csv", "lab/runs/part1/manifest.json",
    "lab/runs/part1/spec.md", "lab/scripts/analyze.py",
    *(f"lab/outputs/{number}/{name}" for number in ("01", "02")
      for name in ("figure.pdf", "figure.png", "parameters.csv", "report.md")),
)
RESULTS_FILES = (
    "LICENSE", "README.txt", "res04.png", "res07.png", "summary.csv",
    *(f"{number}/{name}" for number in ("03", "04", "06", "07")
      for name in ("figure.pdf", "parameters.csv", "report.md")),
)
RESULTS_GUIDE = (
    "잔차 판정을 마친 뒤 여세요. summary.csv의 판정과 각 PDF의 잔차, report.md를 대조하세요. "
    "05는 시간 단위가 없어 추정값을 비워 둡니다. 이 폴더는 읽기 전용 비교 자료입니다. "
    "기존 lab에 덮어쓰지 마세요.\n"
)


def check_members(archive, expected, package):
    actual = [entry.filename for entry in archive.infolist() if not entry.is_dir()]
    allowed_dirs = {
        f"{parent}/" for name in expected for parent in PurePosixPath(name).parents if parent.parts
    }
    actual_dirs = {entry.filename for entry in archive.infolist() if entry.is_dir()}
    missing = sorted(set(expected) - set(actual))
    extras = sorted((set(actual) - set(expected)) | (actual_dirs - allowed_dirs))
    if missing or extras or len(actual) != len(set(actual)):
        raise SystemExit(f"{package}: invalid file list (missing={missing}, extra={extras})")


def check_site(folder):
    index = folder / "index.html"
    if not index.exists():
        return
    page = index.read_text(encoding="utf-8")
    source = (BASE / "README.md").read_text(encoding="utf-8")
    times = re.findall(r"^### (\d\d):(\d\d)–", source, re.M)
    if re.findall(r'<details id="s(\d{4})"', page) != [h + m for h, m in times]:
        raise SystemExit("Participant schedule and website differ")
    for package in ("start", "resume", "results"):
        version = hashlib.sha256((folder / f"{package}.zip").read_bytes()).hexdigest()[:9]
        if page.count(f'href="{package}.zip?v={version}"') != 1:
            raise SystemExit(f"{package}: expected one current website link")


def check_participant(folder, package):
    recovery = RECOVERY_FILES if package == "resume" else ()
    expected = PARTICIPANT_FILES + recovery
    with ZipFile(folder / f"{package}.zip") as archive:
        check_members(archive, expected, package)
        for name in PARTICIPANT_FILES:
            source = ROOT / name if name == "LICENSE" else BASE / name
            if archive.read(name) != source.read_bytes():
                raise SystemExit(f"{package}: source mismatch {name}")
        for document in ("README.md", "teams.md"):
            for link in re.findall(r"\]\(([^)]+)\)", archive.read(document).decode("utf-8")):
                if not link.startswith(("https://", "#")) and link.split("#")[0] not in expected:
                    raise SystemExit(f"{package}: broken link {link}")
        if recovery:
            for name in ("lab/scripts/analyze.py", "lab/runs/part1/spec.md"):
                if archive.read(name) != (BASE / "reference" / name).read_bytes():
                    raise SystemExit(f"{package}: recovery source mismatch {name}")
        with tempfile.TemporaryDirectory() as tmp:
            # Copy only the expected files before executing the verified local session script.
            for name in expected:
                path = Path(tmp) / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(archive.read(name))
            lab = Path(tmp) / "lab"
            steps = ("prepare", "check") if recovery else ("prepare",)
            for step in steps:
                subprocess.run([sys.executable, "-I", "tools/session.py", step], cwd=lab, check=True)
    print(package, "OK")


def check(folder):
    check_site(folder)
    for package in ("start", "resume"):
        check_participant(folder, package)
    with ZipFile(folder / "results.zip") as archive:
        check_members(archive, RESULTS_FILES, "results")
        expected = {
            "LICENSE": (ROOT / "LICENSE").read_bytes(),
            "README.txt": RESULTS_GUIDE.encode("utf-8"),
            "summary.csv": (BASE / "reference/summary.csv").read_bytes(),
        }
        for name, contents in expected.items():
            if archive.read(name) != contents:
                raise SystemExit(f"results: source mismatch {name}")
    print("results OK")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
