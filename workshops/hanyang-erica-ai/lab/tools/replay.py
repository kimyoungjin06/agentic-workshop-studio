"""Run reviewed, trusted scripts in a clean output directory. This is not a sandbox."""
import argparse
import csv
import math
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]


def run(folder, *args):
    subprocess.run([sys.executable, *args], cwd=folder, check=True, timeout=240)


def values(folder, stem):
    with (folder / "outputs" / stem / "parameters.csv").open(encoding="utf-8-sig") as f:
        row, = list(csv.DictReader(f))
    return [float(row[k]) for k in ("gamma_s_inv", "f_hz")]


def replay():
    run(root, "tools/session.py", "audit")
    with tempfile.TemporaryDirectory() as tmp:
        lab = Path(tmp) / "lab"
        shutil.copytree(root, lab, ignore=shutil.ignore_patterns("outputs", ".venv", ".git", "__pycache__"))
        (lab / "outputs").mkdir()
        (lab / "runs/part2/progress.md").unlink()
        for stem in ("01", "02"):
            run(lab, "scripts/analyze.py", f"data/{stem}.csv")
        # Recreate the manifest because PDF export metadata may change.
        for name in ("HANDOFF.md", "runs/part1/manifest.json"):
            (lab / name).unlink()
        run(lab, "tools/session.py", "save")
        run(lab, "scripts/batch.py")
        run(lab, "tools/session.py", "audit")
        with (root / "outputs/summary.csv").open(encoding="utf-8-sig") as stream:
            stems = [Path(r["file"]).stem for r in csv.DictReader(stream) if r["status"] != "HOLD"]
        for stem in ["01", "02", *stems]:
            pairs = zip(values(root, stem), values(lab, stem))
            if not all(math.isclose(a, b, abs_tol=1e-6, rel_tol=0) for a, b in pairs):
                raise SystemExit(f"{stem} 재실행 추정값 불일치")
    print("새 출력 폴더에서 추정값 재현 및 단위 미상 보류 확인")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trusted", required=True, action="store_true", help="직접 검토한 신뢰 가능한 코드만 실행")
    parser.parse_args()
    replay()
