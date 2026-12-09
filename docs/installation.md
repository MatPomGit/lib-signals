# Instalacja eksperymentalnej biblioteki Signal

Pakiet dystrybucyjny nosi nazwę `lib-signals`, import Pythona pozostaje `lib_sig`. Python >=3.11. Rdzeń i FIR korzystają wyłącznie ze standardowej biblioteki; NumPy jest opcjonalnym backendem spectral.

Instalacja lokalna ze źródeł w izolowanym venv:

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install .
# Opcjonalnie: RFFT i PSD
python -m pip install '.[spectral]'
python -I examples/offline_signal.py
```

Historyczny [CI #48403319126](https://github.com/MatPomGit/lib-signals/actions/runs/48403319126), job `148658677332`, SHA `8b840cbd69a541fa5f49a5cd99710e4d45972eca`: 117/117 regresji, wheel z sdist, clean-install bez NumPy, 2/2 testy odbiorcy i PSD po instalacji extra; Ubuntu/Python 3.11. Rewizja E4.0 wymaga odrębnego CI na swoim HEAD. Licencja własnego kodu Apache-2.0; przegląd dystrybucji i zależności pozostaje otwarty. Brak publicznego wydania.
