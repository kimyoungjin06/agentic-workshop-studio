"""Check both published participant archives against local lecture sources."""
from pathlib import Path
from zipfile import ZipFile
import hashlib
import re
import sys
import tempfile
import subprocess

BASE = Path(__file__).resolve().parents[1] / "workshops/hanyang-erica-ai"


def check(folder):
    index = folder / "index.html"
    if index.exists():
        page = index.read_text(encoding="utf-8")
        times = re.findall(r"^### (\d\d):(\d\d)–", (BASE / "README.md").read_text(encoding="utf-8"), re.M)
        if re.findall(r'<details id="s(\d{4})"', page) != [h + m for h, m in times]:
            raise SystemExit("Participant schedule and website differ")
    for package in ("start", "resume"):
        if index.exists():
            version = hashlib.sha256((folder / (package + ".zip")).read_bytes()).hexdigest()[:9]
            if f'{package}.zip?v={version}' not in page:
                raise SystemExit(f"{package}: outdated website link")
        with ZipFile(folder / (package + ".zip")) as z:
            names = set(z.namelist())
            for path in ("README.md", "slides54.md", "slides64.md", "teams.md", "materials/ab.md", "lab/tools/session.py", "lab/tools/replay.py",
                         "lab/data/01.csv", "lab/wiki/protocol.md", "lab/runs/live/.gitkeep"):
                if z.read(path) != (BASE / path).read_bytes():
                    raise SystemExit(f"{package}: source mismatch {path}")
            for f in (BASE / "materials").iterdir():
                if f.is_file() and "materials/" + f.name not in names:
                    raise SystemExit(f"{package}: missing {f.name}")
            for doc in ("README.md", "slides54.md", "slides64.md", "teams.md"):
                for link in re.findall(r'\]\(([^)]+)\)', z.read(doc).decode()):
                    if not link.startswith(('https://', '#')) and link.split('#')[0] not in names:
                        raise SystemExit(f"{package}: broken link {link}")
            with tempfile.TemporaryDirectory() as tmp:
                trusted = BASE / "lab/tools/session.py"
                z.extractall(tmp)
                lab = Path(tmp) / "lab"
                if (lab / "tools/session.py").read_bytes() != trusted.read_bytes():
                    raise SystemExit("Unexpected session script")
                for step in (["prepare", "check"] if package == "resume" else ["prepare"]):
                    subprocess.run([sys.executable, "-I", "tools/session.py", step], cwd=lab, check=True)
            print(package, "OK")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
