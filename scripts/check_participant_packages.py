"""Check both published participant archives against local lecture sources."""
from pathlib import Path
from zipfile import ZipFile
import re
import sys
import tempfile
import subprocess

BASE = Path(__file__).resolve().parents[1] / "workshops/hanyang-erica-ai"


def check(folder):
    for package in ("start", "resume"):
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
