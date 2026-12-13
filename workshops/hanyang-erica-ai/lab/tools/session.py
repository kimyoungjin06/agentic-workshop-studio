"""Check the local handoff and stage each class's inputs. Python 3.10+."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
ORIGINAL = json.loads((TOOLS / "hashes.json").read_text())
RECORD = ROOT / "runs/part1/manifest.json"
HANDOFF = ROOT / "HANDOFF.md"
FILES = ["data/01.csv", "data/02.csv", "scripts/analyze.py", "runs/part1/spec.md"]
for stem in ("01", "02"):
    FILES.extend(f"outputs/{stem}/{name}" for name in ("parameters.csv", "figure.png", "report.md"))


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def fingerprint():
    hashes = {}
    for name in FILES:
        path = ROOT / name
        require(path.is_file() and path.stat().st_size, f"파일을 확인하세요. {name}")
        data = path.read_bytes()
        if name.endswith(".png"):
            require(data.startswith(b"\x89PNG\r\n\x1a\n"), f"PNG 형식을 확인하세요. {name}")
        hashes[name] = digest(data)
    for name in ("01.csv", "02.csv"):
        require(hashes["data/" + name] == ORIGINAL[name], f"원본 변경 감지. {name}")
    return hashes


def parameters(stem):
    with (ROOT / f"outputs/{stem}/parameters.csv").open(encoding="utf-8-sig") as stream:
        rows = list(csv.DictReader(stream))
    require(len(rows) == 1, f"{stem}의 추정값을 한 행으로 저장하세요.")
    try:
        values = tuple(float(rows[0][key]) for key in ("gamma_s_inv", "f_hz"))
    except (KeyError, ValueError, TypeError):
        raise SystemExit("parameters.csv의 gamma_s_inv, f_hz 두 열에 숫자를 입력하세요.")
    require(all(math.isfinite(x) and x > 0 for x in values), "유한한 양수를 사용하세요.")
    return values


def save():
    hashes = fingerprint()
    first, second = parameters("01"), parameters("02")
    require(abs(first[0]-second[0]) < 1e-6 and abs(first[1]-second[1]) < 1e-6,
            "초와 밀리초의 추정값 차이를 확인하세요.")
    require(abs(first[0] - .30) < .015 and abs(first[1] - 1.25) < .015,
            "교육용 기준 범위를 벗어났습니다. 단위와 모델을 확인하세요.")
    text = f"""# 1부 분석 인계

목표는 시간 단위가 다른 두 입력에서 같은 감쇠율과 진동수를 얻는 것이다.
분석 조건은 runs/part1/spec.md, 구현은 scripts/analyze.py에서 확인한다.

|파일|γ (s⁻¹)|f (Hz)|보고서|
|---|---:|---:|---|
|01.csv|{first[0]:.9g}|{first[1]:.9g}|[01](outputs/01/report.md)|
|02.csv|{second[0]:.9g}|{second[1]:.9g}|[02](outputs/02/report.md)|

원본 해시와 추정값 범위, 두 단위 간 일치 검사를 통과했다.
진폭 피크 비교와 잔차 해석은 각 보고서에서 확인한다.
재실행 명령은 `python scripts/analyze.py data/01.csv`와 `python scripts/analyze.py data/02.csv`다.
재실행할 때는 별도 복사본에서 결과를 비교한다.

## 다음 세션
1. `python tools/session.py check`로 저장한 파일을 대조한다.
2. AGENTS.md와 wiki/protocol.md를 읽고 분석 Skill을 작성한다.
3. `python tools/session.py next`로 03~07을 추가한다. 기존 코드와 01·02 결과는 보존한다.
4. 새 처리는 scripts/batch.py와 runs/part2/에 기록한다. 새 실험의 추정값은 달라질 수 있다.
"""
    if RECORD.exists() or HANDOFF.exists():
        require(RECORD.exists() and HANDOFF.exists() and
                json.loads(RECORD.read_text(encoding="utf-8")) == hashes and
                HANDOFF.read_text(encoding="utf-8") == text, "기존 인계본이 다릅니다. 변경 내역을 먼저 검토하세요.")
    else:
        RECORD.write_text(json.dumps(hashes, indent=2), encoding="utf-8")
        HANDOFF.write_text(text, encoding="utf-8")
    print("저장 완료. HANDOFF.md와 runs/part1/manifest.json을 확인하세요.")


def check():
    require(RECORD.is_file() and HANDOFF.is_file(), "1부에서 먼저 save를 실행하세요.")
    expected = json.loads(RECORD.read_text(encoding="utf-8"))
    current = fingerprint()
    changed = [p for p in FILES if current[p] != expected.get(p)]
    require(not changed, f"1부 저장 후 변경된 파일: {changed}")
    print("1부 파일 대조 통과", parameters("01"), parameters("02"))


def stage(numbers):
    for i in numbers:
        name = f"{i:02}.csv"
        path = ROOT / "data" / name
        data = (TOOLS / "inputs" / name).read_bytes()
        require(digest(data) == ORIGINAL[name], f"배포 원본 확인 필요. {name}")
        if path.exists():
            require(path.read_bytes() == data, f"기존 파일을 보존했습니다. {name}")
        else:
            with path.open("xb") as stream:
                stream.write(data)
        print("준비 완료", name)


def audit():
    check()
    for name, value in ORIGINAL.items():
        path = ROOT / "data" / name
        require(path.exists() and digest(path.read_bytes()) == value, f"입력 확인 필요. {name}")
    with (ROOT / "outputs/summary.csv").open(encoding="utf-8-sig") as stream:
        rows = list(csv.DictReader(stream))
    expected = {"03.csv":"OK", "04.csv":"REVIEW", "05.csv":"HOLD", "06.csv":"OK", "07.csv":"REVIEW"}
    require(len(rows)==5 and {r["file"] for r in rows}==set(expected), "03~07을 한 줄씩 기록하세요.")
    for row in rows:
        name = row["file"]
        require(row["status"]==expected[name] and row["reason"].strip(), f"판정 근거와 상태를 확인하세요. {name}")
        if name=="05.csv":
            require(not row["gamma_s_inv"].strip() and not row["f_hz"].strip(), "단위 미상 파일은 추정값을 비워 두세요.")
        if name in ("03.csv","06.csv"):
            target = .3 if name=="03.csv" else .55
            require(abs(float(row["gamma_s_inv"])-target)<.02 and abs(float(row["f_hz"])-1.25)<.02,
                    f"단위와 적합 결과 확인 필요. {name}")
    print("입력 보존 및 5건 상태 검사 통과. 04와 07의 해석은 잔차와 대조하세요.")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step", choices=["second","save","check","next","audit"])
    step = parser.parse_args().step
    if step=="second":
        stage([2])
    elif step=="next":
        check()
        stage(range(3,8))
    else:
        {"save":save,"check":check,"audit":audit}[step]()
