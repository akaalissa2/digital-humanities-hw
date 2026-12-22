# Финальный контрольный запуск на Mac / VS Code

1. Распакуйте архив `RVB_GITHUB_FINAL.zip` в `~/Downloads/RVB_GITHUB_FINAL`.
2. Распакуйте архив локальных входов `RVB_LOCAL_INPUTS.zip` в **эту же папку**: получите `data/private/rvb_v8_input.zip`, `data/private/v9_heldout_30.csv` и `data/private/v9_diagnostic_50.csv` и историческую `data/private/approved_50.csv`.
3. Откройте **папку проекта** в VS Code: `File → Open Folder → RVB_GITHUB_FINAL`. Для ноутбуков выберите Python 3.10+ с пакетами из `requirements.txt`.
4. Откройте терминал VS Code в корне проекта, выполните `python3 -m pip install -r requirements.txt` (один раз).
5. Откройте `notebooks/03_analyze_letters.ipynb`, выполните **Restart → Run All**. Входные файлы используются локально, интернет для этого шага не нужен. Если `outputs/analysis` уже существует и не пуста, ноутбук создаст папку с суффиксом времени; для полностью чистого теста удалите только `outputs/analysis` до начала.
6. В терминале из корня проекта: `python3 scripts/merge_restored_metadata.py` и `python3 scripts/check_outputs.py`.
7. Ожидаемые контрольные значения: 284 письма, 14 авторов, 296 обращений, 235 завершений, 294 подписи; 89 восстановленных адресатов поверх первоначальных 195; `rules_hash=36104121cff8`.
8. Откройте `outputs/analysis/v10_report.json`, убедитесь в `evaluation: NOT COMPUTED` — в ноутбуке это **намеренное** ограничение; отдельный файл `data/annotations/ai_review_metrics.json` содержит только предварительные метрики по ИИ-разметке.

**GitHub:** загружайте только публичный пакет. `data/private` и `outputs` не добавляйте через веб-интерфейс GitHub, даже если в `.gitignore` они перечислены: `.gitignore` защищает `git add`, но не обязательно ручную загрузку файлов через сайт.
