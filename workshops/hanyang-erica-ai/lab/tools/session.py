"""Check the local handoff and stage each class's inputs. Python 3.10+."""
import argparse
import csv
import hashlib
import json
import math
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
ORIGINAL = json.loads((TOOLS / "hashes.json").read_text())
RECORD = ROOT / "runs/part1/manifest.json"
HANDOFF = ROOT / "HANDOFF.md"
FILES = ["data/01.csv", "data/02.csv", "scripts/analyze.py", "runs/part1/spec.md"]
for stem in ("01", "02"):
    FILES.extend(f"outputs/{stem}/{name}" for name in ("parameters.csv", "figure.png", "figure.pdf", "report.md"))


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def output(name):
    path = ROOT / name
    require(path.is_file(), f"필수 파일 누락: {name}")
    data = path.read_bytes()
    require(data.strip(), f"빈 파일: {name}")
    if name.endswith(".png"):
        require(data.startswith(bytes.fromhex("89504e470d0a1a0a")) and b"IEND" in data[-16:], f"PNG 확인: {name}")
    if name.endswith(".pdf"):
        require(data.startswith(b"%PDF-") and b"%%EOF" in data[-1024:], f"PDF 확인: {name}")
    return data


def prepare():
    for name in ("scripts", "outputs", "runs/live", "runs/part1", "runs/part2"):
        (ROOT / name).mkdir(exist_ok=True, parents=True)
    require(digest(output("data/01.csv")) == ORIGINAL["01.csv"], "01 원본 확인 필요")
    print("준비 완료: runs/live 및 01.csv 확인")


def fingerprint():
    hashes = {}
    for name in FILES:
        hashes[name] = digest(output(name))
    for name in ("01.csv", "02.csv"):
        require(hashes["data/" + name] == ORIGINAL[name], f"원본 변경 감지. {name}")
    live = "runs/live/spring.csv"
    if (ROOT / live).exists():
        hashes[live] = digest(output(live))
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
    import ast
    code = output("scripts/analyze.py")
    try:
        tree = ast.parse(code)
    except SyntaxError as exc:
        raise SystemExit(f"분석 코드 구문 오류: {exc}")
    require(any(isinstance(n, ast.Call) for n in ast.walk(tree)), "분석 코드에 실행할 호출이 없습니다.")
    hashes = fingerprint()
    first, second = parameters("01"), parameters("02")
    require(abs(first[0]-second[0]) < 1e-6 and abs(first[1]-second[1]) < 1e-6,
            "초와 밀리초의 추정값 차이를 확인하세요.")
    _, gamma, freq, _, _ = reference_fit(ROOT / "data/01.csv")
    require(abs(first[0] - gamma) < .015 and abs(first[1] - freq) < .015,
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
    hashes["HANDOFF.md"] = digest(text.encode("utf-8"))
    if RECORD.exists() or HANDOFF.exists():
        require(RECORD.exists() and HANDOFF.exists() and
                json.loads(RECORD.read_text(encoding="utf-8")) == hashes and
                HANDOFF.read_text(encoding="utf-8") == text, "기존 인계본이 다릅니다. 변경 내역을 먼저 검토하세요.")
    else:
        RECORD.write_text(json.dumps(hashes, indent=2), encoding="utf-8")
        HANDOFF.write_bytes(text.encode("utf-8"))
    print("저장 완료. HANDOFF.md와 runs/part1/manifest.json을 확인하세요.")


def check():
    require(RECORD.is_file() and HANDOFF.is_file(), "1부에서 먼저 save를 실행하세요.")
    expected = json.loads(RECORD.read_text(encoding="utf-8"))
    current = fingerprint()
    current["HANDOFF.md"] = digest(output("HANDOFF.md"))
    require(isinstance(expected, dict), "인계 목록 형식 확인 필요")
    changed = [p for p in sorted(set(current) | set(expected)) if current.get(p) != expected.get(p)]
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


def reference_fit(path):
    """Independently recompute checks from observations after submission."""
    import numpy as np
    from scipy.optimize import curve_fit

    with path.open(encoding="utf-8-sig") as stream:
        header = next(csv.reader(stream))
    scale = {"time_s": 1., "time_ms": .001}.get(header[0])
    if scale is None:
        return "HOLD", None, None, None, None
    raw = np.genfromtxt(path, delimiter=",", skip_header=1)
    valid = raw[np.isfinite(raw).all(axis=1)]
    t, x = valid.T
    t = t * scale
    dt = np.median(np.diff(t))
    f = np.fft.rfftfreq(len(x), dt)[np.argmax(abs(np.fft.rfft(x - x.mean())))]

    def model(time, gamma, freq, a, b, offset):
        theta = 2 * np.pi * freq * time
        return offset + np.exp(-gamma * time) * (a * np.cos(theta) + b * np.sin(theta))

    pars, _ = curve_fit(model, t, x, p0=(1 / np.ptp(t), f, np.ptp(x) / 2, 0., x.mean()), maxfev=10000)
    residual = x - model(t, *pars)
    peak, rms = abs(residual).max(), np.sqrt(np.mean(residual ** 2))
    review = peak > 1 or rms > .15 or (len(raw) - len(valid)) / len(raw) > .01
    return ("REVIEW" if review else "OK"), pars[0], pars[1], peak, rms


def audit():
    check()
    for name, value in ORIGINAL.items():
        path = ROOT / "data" / name
        require(path.exists() and digest(path.read_bytes()) == value, f"입력 확인 필요. {name}")
    output("scripts/batch.py")
    skill = output(".agents/skills/analyze-oscillation/SKILL.md").decode("utf-8-sig")
    require("name:" in skill and "description:" in skill, "분석 스킬 이름과 설명 확인 필요")
    progress = output("runs/part2/progress.md").decode("utf-8-sig")
    output("outputs/summary.csv")
    with (ROOT / "outputs/summary.csv").open(encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        columns = {"file", "status", "gamma_s_inv", "f_hz", "reason"}
        require(set(reader.fieldnames or []) == columns and len(reader.fieldnames)==5, "요약표 열 이름 확인 필요")
        rows = list(reader)
        require(all(None not in r and None not in r.values() for r in rows), "요약표 행 길이 확인 필요")
    expected = {f"{i:02}.csv" for i in range(3, 8)}
    require(len(rows)==5 and {r["file"] for r in rows}==set(expected), "03~07을 한 줄씩 기록하세요.")
    figures = {digest(output(f"outputs/{i}/figure.png")) for i in ("01", "02")}
    for row in rows:
        name = row["file"]
        status, gamma, freq, peak, rms = reference_fit(ROOT / "data" / name)
        require(row["status"]==status and row["reason"].strip(), f"판정 근거와 상태를 확인하세요. {name}")
        require(name in progress, f"진행 기록 누락: {name}")
        reason = row["reason"].strip()
        if status == "HOLD":
            for item in ("parameters.csv", "figure.png", "figure.pdf"):
                require(not (ROOT / "outputs" / name[:2] / item).exists(), f"{name} 보류 파일에 추정 산출물이 있습니다: {item}")
            require("A1" in reason, f"{name} 단위 보류 근거 A1 누락")
            require(not row["gamma_s_inv"].strip() and not row["f_hz"].strip(), "단위 미상 파일은 추정값을 비워 두세요.")
            continue
        require(any(code in reason for code in ("A2", "A3", "A4")), f"{name}의 판정 근거에 지침 번호 필요")
        stem = name[:2]
        for item in ("figure.png", "figure.pdf", "report.md", "parameters.csv"):
            output(f"outputs/{stem}/{item}")
        figure = digest(output(f"outputs/{stem}/figure.png"))
        require(figure not in figures, f"{name} 그림이 다른 입력의 결과와 동일합니다.")
        figures.add(figure)
        try:
            values = float(row["gamma_s_inv"]), float(row["f_hz"])
        except ValueError:
            raise SystemExit(f"{name}의 추정값이 숫자가 아닙니다.")
        require(all(math.isfinite(x) and x > 0 for x in values), f"{name} 추정값은 양의 유한수여야 합니다.")
        require(all(math.isclose(x, y, rel_tol=1e-6, abs_tol=1e-8)
                    for x, y in zip(values, parameters(stem))), f"{name} 요약표와 개별 추정값 불일치")
        require(abs(values[0] - gamma) < .02 and abs(values[1] - freq) < .02,
                f"{name} 원자료 재적합과 차이가 큽니다. 단위와 추정값을 확인하세요.")
        if status == "REVIEW" and (peak > 1 or rms > .15):
            numbers = [float(x) for x in re.findall(r"(?<![A-Za-z])(?:[0-9]+[.][0-9]+|[.][0-9]+)", reason)]
            require(any(code in reason and any(abs(x - val) < .015 for x in numbers)
                        for code, val in (("A2", peak), ("A4", rms))),
                    f"{name} 사유에 A2 최대 절대 잔차 또는 A4 RMS와 실측값(mm, 소수 두 자리 이상)을 기록하세요.")
    print("입력과 산출물, 5건 판정 및 추정값 대조 통과. 근거의 의미는 원자료와 잔차에서 직접 확인하세요.")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step", choices=["prepare","second","save","check","next","audit"])
    step = parser.parse_args().step
    if step=="second":
        stage([2])
    elif step=="next":
        check()
        stage(range(3,8))
    else:
        {"prepare":prepare,"save":save,"check":check,"audit":audit}[step]()
