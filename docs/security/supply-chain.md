# Bezpieczeństwo łańcucha dostaw

**Stan: PACKAGING_CANDIDATE / RELEASE_HOLD.** Istnieje manifest PEP 517 i historycznie zbudowany pakiet lokalny. Historyczny [CI #48403319126](https://github.com/MatPomGit/lib-signals/actions/runs/48403319126), job `148658677332`, SHA `8b840cbd69a541fa5f49a5cd99710e4d45972eca`: 117/117 regresji, wheel z sdist, clean-install bez NumPy, 2/2 testy odbiorcy i PSD po instalacji extra; Ubuntu/Python 3.11. Rewizja E4.0 wymaga odrębnego CI na swoim HEAD.

Rdzeń bez zależności zewnętrznych; NumPy jako extra, SciPy tylko w testach. `requirements-ci-constraints.txt` przypina zaobserwowane zależności przechodnie narzędzi build/MkDocs dla Ubuntu/Python 3.11. Constraints nie są pełnym lockfile ani weryfikacją hash pobieranych kół. E4.0 dodaje log SHA-256 wytworzonych artefaktów, `pip check` i odczyt metadanych licencji NumPy. Audyt podatności, pełny przegląd licencji (w tym materiałów dołączonych do kół) oraz powtarzalność binarna: NOT_RUN; nie traktować inwentarza jako audytu.

Przed wydaniem sprawdź prawdziwe wyniki skanu podatności i licencji, pochodzenie materiałów, integralność i hash artefaktu, uprawnienia registry i clean install. Sekrety publikacyjne nigdy nie mogą trafiać do niezaufanych PR.

Powiązania: [zależności](../dependencies.md), [ADR](../adr/0003-supply-chain.md), [wydania](../releases.md).
