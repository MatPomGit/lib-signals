# Runbook uruchomienia i wydania biblioteki

**Stan: PACKAGING_CANDIDATE / RELEASE_HOLD.** Historyczny [CI #48403319126](https://github.com/MatPomGit/lib-signals/actions/runs/48403319126), job `148658677332`, SHA `8b840cbd69a541fa5f49a5cd99710e4d45972eca`: 117/117 regresji, wheel z sdist, clean-install bez NumPy, 2/2 testy odbiorcy i PSD po instalacji extra; Ubuntu/Python 3.11. Rewizja E4.0 wymaga odrębnego CI na swoim HEAD. Produkcyjny runtime i wsparcie pozostają nieskonfigurowane.

Po pierwszej implementacji zapisz zweryfikowane polecenia budowania, instalacji w czystym środowisku, testów API, diagnostyki, rollbacku i odtwarzania wersji. Opisz SHA źródeł, narzędzia, lockfile, hash wynikowego artefaktu i uprawnienia. Bez sekretów, prywatnych logów i rzeczywistych danych osób badanych.

Rozdziel: walidację statyczną, build, test artefaktu, wydanie, publikację do registry i instalację konsumenta. Każdy etap ma własne dowody. `NOT_RUN` i `NOT_RELEASED` nie oznaczają `PASS`.

Zobacz [instalację](installation.md), [release](releases.md), [kompatybilność](compatibility.md) i [supply-chain](security/supply-chain.md).

## Administracyjna bramka `main`

Stan odczytany 2026-12-09: aktywny ruleset `27808569` zawiera `deletion` i `non_fast_forward` oraz `bypass_mode: always`. Odczyt dodatkowej ochrony gałęzi zwrócił HTTP 403; pełne egzekwowanie bramek pozostaje NOT_VERIFIED. E4.0 nie zmienia ustawień administracyjnych. Dokumentacja i zielone testy nie zmieniają konfiguracji GitHub.

Przed wydaniem wymagaj `Require a pull request before merging`, niezależnego `APPROVED` i `Require status checks to pass` dla sprawdzonego joba `validate` (workflow `Scaffold CI`). Ustal poprawną tożsamość źródła checka, ogranicz bypass i bezpośrednie zapisy do `main` oraz przetestuj odmowę merge bez recenzji. W repo prywatnym `validate` może być pominięty; zapewnij uprawnioną kontrolę exact SHA zamiast traktować `SKIPPED` jako dowód. Do czasu faktycznego wdrożenia bramki obowiązuje `GATE_UNENFORCED / HOLD`.
