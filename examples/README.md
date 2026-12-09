# Przykłady

`offline_signal.py`: dwukanałowy, jawnie syntetyczny sygnał EEG/IMU, regularna oś czasu, jedna brakująca próbka oraz dwupunktowa przyczynowa średnia ruchoma. Wynik JSON pokazuje jednostki, timestampy, maskę, dane i historię transformacji. Braki są reprezentowane przez null; jest to widok demonstracyjny, nie normatywny format wymiany.

```bash
PYTHONPATH=src python examples/offline_signal.py
# lub po lokalnej instalacji:
python -I examples/offline_signal.py
```

Test: `python -m unittest discover -s tests -p test_offline_example.py -v`. Przykład nie używa aparatury ani danych uczestników.
