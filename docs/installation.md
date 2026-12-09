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

Budowa wheel/sdist i instalacja z wheel są objęte kandydackim CI; wynik wymaga osobnego dowodu exact SHA. Licencja własnego kodu Apache-2.0; przegląd dystrybucji i zależności pozostaje otwarty. Brak publicznego wydania.
