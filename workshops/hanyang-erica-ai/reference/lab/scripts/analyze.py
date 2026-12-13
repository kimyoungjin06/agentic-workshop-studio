"""Part 1 reference implementation. Invoke from lab/ using scripts/analyze.py."""
import argparse
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit
from scipy.signal import find_peaks


def model(time, amplitude, gamma, freq, phase, center):
    return amplitude*np.exp(-gamma*time)*np.cos(2*np.pi*freq*time+phase)+center


def load(path):
    with path.open(encoding="utf-8-sig") as source:
        header = next(csv.reader(source))
    unit = header[0]
    if unit not in ("time_s", "time_ms"):
        raise ValueError("시간 단위 확인 필요")
    raw = np.genfromtxt(path, delimiter=",", skip_header=1)
    good = np.isfinite(raw).all(axis=1)
    time, position = raw[good].T
    if unit == "time_ms":
        time = time/1000
    return time, position, unit, len(raw)-good.sum()


def fit(time, position):
    frequencies = np.fft.rfftfreq(len(time), np.median(np.diff(time)))
    spectrum = abs(np.fft.rfft(position-position.mean()))
    freq = frequencies[1+np.argmax(spectrum[1:])]
    initial = (np.ptp(position)/2, .2, freq, 0, position.mean())
    return curve_fit(model, time, position, p0=initial, maxfev=20000)


def main(path):
    t, y, unit, missing = load(path)
    params, cov = fit(t, y)
    a, g, f, phase, c = params
    residual = y-model(t, *params)
    peaks = find_peaks(y-c, distance=max(1, int(.7/f/np.median(np.diff(t)))), height=.6)[0]
    peak_gamma = -np.polyfit(t[peaks], np.log(y[peaks]-c), 1)[0]
    peak_f = 1 / np.mean(np.diff(t[peaks]))
    alternative, _ = curve_fit(model, t, y, p0=[a*.9, g*1.5, f*.99, phase+.1, c], maxfev=20000)
    delta = abs(alternative[1:3] - params[1:3])
    rms = np.sqrt(np.mean(residual**2))
    pattern = ("큰 잔차를 먼저 점검하고 주기성도 확인한다." if rms > .15
               else "RMS는 실습 기준 이내다. 작은 주기 성분은 그래프에서 별도로 확인한다.")
    if path.stem in ("01", "02"):
        spec = abs(np.fft.rfft(residual - residual.mean()))[1:]
        ratio = max(spec**2)/sum(spec**2)
        pattern += f" 평균 제거 후 가장 큰 주파수 성분의 전력 비율은 {ratio:.2%}다. 단일 주기 성분의 지배 여부를 검토한다."
    dest = Path("outputs")/path.stem
    dest.mkdir(parents=True, exist_ok=True)
    with (dest/"parameters.csv").open("w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["gamma_s_inv","f_hz","A_mm","phase_rad","C_mm","gamma_se","f_se"])
        writer.writerow([g,f,a,phase,c,np.sqrt(cov[1,1]),np.sqrt(cov[2,2])])
    fig, (top, bottom) = plt.subplots(2,1,sharex=True,figsize=(9,5),
                                     height_ratios=[3,1],layout="constrained")
    top.scatter(t,y,s=8,color="#006763",label="Synthetic data")
    top.plot(t,model(t,*params),color="#c35123",label="Fit")
    for sign in (-1,1):
        top.plot(t,c+sign*a*np.exp(-g*t),"--",color="#6a788c",lw=1)
    top.legend()
    top.set_ylabel("Position (mm)")
    bottom.scatter(t,residual,s=7,color="#006763")
    bottom.axhline(0,color="#777777",lw=1)
    bottom.set(xlabel="Time (s)",ylabel="Residual (mm)")
    fig.savefig(dest/"figure.png",dpi=300)
    fig.savefig(dest/"figure.pdf")
    plt.close(fig)
    report = f"""# {path.name} 합성 데이터 분석
원래 열은 {unit}이며 계산 단위는 s와 mm다. 결측 행 수는 {missing}개다.

감쇠율은 {g:.6f} s⁻¹, 진동수는 {f:.6f} Hz다.
적합 공분산에서 구한 표준오차는 각각 {np.sqrt(cov[1,1]):.6f} s⁻¹와 {np.sqrt(cov[2,2]):.6f} Hz다.
독립 등분산 잡음을 가정한 근사치다. 잔차 RMS는 {np.sqrt(np.mean(residual**2)):.5f} mm다.

피크 진폭의 로그 기울기에서 구한 감쇠율은 {peak_gamma:.5f} s⁻¹이다.
피크 간 평균 주기로 구한 진동수는 {peak_f:.6f} Hz다. 표본 간격과 잡음에 따라 피크 위치가 달라질 수 있다.
초기 진폭, 감쇠율, 진동수, 위상을 바꾼 재적합 차이는 Δγ={delta[0]:.3g} s⁻¹, Δf={delta[1]:.3g} Hz다.
{pattern}
평형점은 적합값을 공유하므로 완전히 독립된 검증에는 별도 평형점 측정이 필요하다.
"""
    (dest/"report.md").write_text(report,encoding="utf-8")


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("input",type=Path)
    main(parser.parse_args().input)
