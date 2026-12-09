# Zgodność

Historyczny [CI #48403319126](https://github.com/MatPomGit/lib-signals/actions/runs/48403319126), job `148658677332`, SHA `8b840cbd69a541fa5f49a5cd99710e4d45972eca`: 117/117 regresji, wheel z sdist, clean-install bez NumPy, 2/2 testy odbiorcy i PSD po instalacji extra; Ubuntu/Python 3.11. Rewizja E4.0 wymaga odrębnego CI na swoim HEAD.

| Warstwa | Zakres | Status historyczny |
| --- | --- | --- |
| Python 3.11 / Ubuntu | Model, DSP, wheel | PASS |
| NumPy 2.3.5 / SciPy 1.16.3 | Obliczenia referencyjne | PASS |
| Inne wersje Python >=3.11, Windows, macOS | Deklarowany zakres / platformy | NOT_RUN |
| Biosygnały / akustyka / IMU | Adaptery i urządzenia | NOT_RUN |
| MNE / BrainFlow / inne SDK | Adapter opcjonalny | NOT_RUN |

Wyniki syntetyczne nie zastępują walidacji sprzętowej ani testu rzeczywistego konsumenta.
