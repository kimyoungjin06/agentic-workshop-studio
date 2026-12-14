# 커피 한 잔으로 검산하는 뉴턴 냉각

감쇠진동과 다른 주제에서 연구 결과를 넘겨받는 짧은 실습이다. 실온 20 °C, 초기 온도 84 °C, 60초 뒤 52 °C인 합성 사례를 사용한다.

1. 학습자는 180초 뒤 온도를 예상하고 계산 근거를 적는다.
2. 새 대화에서 다음 요청과 `model.json`만 제공한다.

   > 온도 차가 지수적으로 감소한다고 가정하고 0초부터 180초까지 60초 간격으로 예측해 주세요. 계수의 시간 단위를 확인하고 근거가 부족하면 계산을 멈추세요. 마지막 온도를 먼저 기록한 다음에만 그래프를 확인하세요.

3. 별도 검산자에게는 처음 두 온도와 실온만 제공한다.

   > 실온과의 온도 차가 매분 같은 비율로 줄어듭니다. 손계산으로 3분 뒤의 온도를 구하고 각 단계의 온도 차를 기록하세요.

두 계산을 기록한 뒤 [예측 그림](prediction.svg)을 연다. 실온과의 차이는 64, 32, 16, 8 °C다. 따라서 마지막 온도는 28 °C다. 같은 합성 자료의 계산을 교차 검산한 것이므로 독립 측정의 증거로 인용하지 않는다.

## 재현

저장소 루트에서 실행한다. 첫 명령은 보관한 모델과 그림을 검산한다. 두 번째는 세 저장소를 나란히 둔 경우 원자료 해시와 전달 파일까지 대조한다.

```sh
python3 -m unittest discover -s tests -p test_cooling.py
COOLING_RESEARCH=../agentic-research-lab COOLING_VISUAL=../agentic-visualization-lab python3 -m unittest discover -s tests -p test_cooling.py
```

자료의 출처는 연구 저장소의 `exports/cooling/model.json`과 시각화 저장소의 `examples/physics/cooling/prediction.svg`다. 두 파일은 이 모듈에 보관한다.
