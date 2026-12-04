---
id: 2
date: 2026-12-03
tool: Codex
model: not visible
stage: implementation
---
## Prompt summary
Start iteration 1 from the course template and supplied personal content.

## Exact prompt
начни **Итерация 1 — требования, дизайн и рабочий прототип**  

## Complete response
Первая итерация подготовлена и **отправлена в [GitHub](https://github.com/pleemeyfrrr18/tsis01-24B031049)** — три отдельных коммита.

Сделано:

- требования, пользовательские истории и план двух итераций;
- контент и оценка приватности;
- архитектура, две UML-диаграммы, карта сайта и макеты;
- lo-fi прототип на HTML/CSS/JavaScript с восемью разделами и переключением **KK/RU/EN**;
- обязательные маркеры для автоматической проверки.

**Проверено:** синтаксис JavaScript, соответствие словарей и наличие обязательных разделов. Визуальное тестирование в браузере пока не выполнено.

Посмотреть локально: открой папку `tsis01-24B031049` и выполни:

```powershell
python -m http.server 8000 --directory src
```

Затем открой http://localhost:8000.

Фото пока не встроено — нужен доступный локальный файл. Сейчас используется CSS-иллюстрация. Переводы и описания проектов нужно проверить тебе; встречи с преподавателем, ручные тесты и публикация на InfinityFree пока не выполнены. Полный AI-транскрипт также ещё требуется сохранить для сдачи.

## Output used
Source and documentation from commits 8d30c5e, e99e540 and 7c7d62c. Generated files are preserved separately from this final response.

## Problems found
Relative src launch command depended on working directory; later caused a 404. Portrait not available locally at this stage. Static checks did not constitute browser testing.

## Changes made
Later added portrait, browser tests and serve.py in subsequent exchanges; these are not attributed to initial generation.

## Verification sources
docs/evidence/initial-prompt.txt; docs/evidence/first-usable-output.zip; docs/evidence/check-prototype.cjs; commits above.

