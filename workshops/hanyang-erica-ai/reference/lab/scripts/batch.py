"""Run with the instructor's analyze.py after session.py next."""
from pathlib import Path
import csv
import numpy as np
from analyze import fit, load, model, main

rows = []
for i in range(3,8):
    p = Path(f'data/{i:02}.csv')
    if p.read_text(encoding='utf-8-sig').split(',')[0] not in ('time_s','time_ms'):
        rows.append([p.name,'HOLD','','','A1 단위 미상. 장비 담당자 확인 필요'])
        continue
    t,y,unit,missing=load(p)
    main(p)
    pars,_=fit(t,y)
    r=y-model(t,*pars)
    rms=np.sqrt(np.mean(r*r))
    keep=np.arange(len(t))!=np.argmax(abs(r))
    change=fit(t[keep],y[keep])[0][1]-pars[1]
    peak=np.argmax(abs(np.fft.rfft(r))[1:])+1
    hz=peak/(len(t)*np.median(np.diff(t)))
    frac=missing/(len(t)+missing)
    status='REVIEW' if frac>.01 or max(abs(r))>1 or rms>.15 else 'OK'
    reason=f'A2 최대 {max(abs(r)):.3f} mm, 한 점 제외 Δγ {change:.5f}/s, A3 결측 {missing}개 ({frac:.2%}), A4 RMS {rms:.3f} mm, 잔차 FFT 최고점 {hz:.2f} Hz'
    rows.append([p.name,status,pars[1],pars[2],reason])
with open('outputs/summary.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f)
    w.writerow(['file','status','gamma_s_inv','f_hz','reason'])
    w.writerows(rows)

log = Path("runs/part2/progress.md")
log.parent.mkdir(parents=True, exist_ok=True)
with log.open("a", encoding="utf-8") as stream:
    stream.write("## 일괄 분석 결과\n\n")
    for name, status, _, _, reason in rows:
        stream.write(f"- {name} · {status} · {reason}\n")
