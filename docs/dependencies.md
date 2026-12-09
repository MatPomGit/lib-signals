# Zależności i łańcuch dostaw

`core` i `filters` korzystają wyłącznie ze standardowej biblioteki Python. **Moduł `spectral` wymaga NumPy**, ładowanego leniwie podczas obliczeń. Testowana, przypięta wersja to `numpy==2.3.5` z [requirements-spectral.txt](../requirements-spectral.txt). CI instaluje wyłącznie koła binarne w izolowanym GitHub-hosted runnerze. Wydanie i lockfile z sumami hash wymagają oddzielnego przeglądu supply-chain.

SciPy 1.16.3 jest przypięte **tylko dla testów porównawczych** w `requirements-spectral-test.txt` (weryfikacja względem `scipy.signal.periodogram` i `scipy.fft.rfft`), nie jest zależnością runtime biblioteki. Welch PSD, filtry i resampling pozostają planowane. MNE, BrainFlow i inne SDK pozostają opcjonalnymi zależnościami odbiorców, nie rdzenia.

`pyproject.toml` deklaruje opcjonalny extra `spectral` z `requirements-spectral.txt`; rdzeń nie ma zależności runtime. Brak wydania produkcyjnego. Ograniczenia wersji narzędzi CI znajdują się w `requirements-ci-constraints.txt`. Pełny audyt licencji, podatności i hash-based lockfile: **NOT_RUN**.
