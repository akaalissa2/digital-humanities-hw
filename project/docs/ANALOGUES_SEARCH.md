# Предварительный поиск аналогов — 22.12.2026

Цель поиска — выяснить, существует ли уже пригодный **датасет отдельных писем русских писателей XVIII века с адресатами и выделенными формулами начала/конца**. Проверялись названия и общие описания результатов, а не все файлы потенциальных наборов; отсутствие полного аналога **не доказано**.

| Где | Использованный запрос | Проверенный результат | Почему это не тот же датасет |
|---|---|---|---|
| GitHub | `site:github.com Russian 18 century letters corpus dataset csv` | [natasha/corus](https://github.com/natasha/corus), каталог ссылок и загрузчиков русскоязычных корпусов; [nevmenandr/RSD](https://github.com/nevmenandr/RSD), тексты для стилометрии | Это общие/стилометрические ресурсы; в проверенных описаниях нет таблицы именно 284 писем РВБ с адресатами, HTML-блоками и речевыми формулами. |
| Hugging Face | `site:huggingface.co/datasets Russian letters corpus historical` | [Imperius/ru-classic](https://huggingface.co/datasets/Imperius/ru-classic) — классика XIX — начала XX века; [zait-ai/RuHeritage-Corpus](https://huggingface.co/datasets/zait-ai/RuHeritage-Corpus) — общий корпус классики; [PleIAs/Russian-PD](https://huggingface.co/datasets/PleIAs/Russian-PD) — публично-доступные русскоязычные произведения | Другая совокупность текстов, цель и разметка; структура адресных частей и конкретные письма РВБ не установлены по кратким описаниям. |
| Kaggle | `site:kaggle.com/datasets russian literature letters corpus` | При поиске получены общие литературные наборы и [Adult and Child Russian Tales Dataset](https://www.kaggle.com/idoldev/adult-and-child-russian-tales-dataset-with-label) | Найденный пример — сказки, не письма; это не доказывает отсутствия иных близких наборов на Kaggle. |
| Профильный ресурс | `site:ruscorpora.ru 18 век корпус русский язык` | [НКРЯ: Основной корпус](https://ruscorpora.ru/corpus/main), в том числе частная переписка; [Корпус русской классики](https://ruscorpora.ru/corpus/classics) | Объём и назначение шире; сравнение полей и точных совпадений с письмами РВБ требует отдельного запроса/исследования. |

**Ограничение:** поисковая выдача не равнозначна полному обследованию каталогов. Перед защитой стоит дополнительно проверить точные совпадения текстов, наличие выгрузок, условия лицензии и при необходимости расширить журнал.
