# nowaAPKA

Prosta aplikacja z harmonogramem uruchamiana automatycznie przez GitHub Actions.

- Harmonogram: co 30 minut (minuty `13` i `43` kazdej godziny UTC), 5 uruchomien liczac od wdrozenia.
- Po 5. uruchomieniu workflow wylacza sie automatycznie (`gh workflow disable`).
- Kazde uruchomienie dopisuje wpis do `log.txt` i zwieksza licznik w `run_count.txt`.
- Mozesz odpalic zadanie recznie w zakladce **Actions** (przycisk *Run workflow*).
