---
id: 3
date: 2026-12-03
tool: Codex
model: not visible
stage: testing
---
## Prompt summary
Start iteration 2, integrate portrait and prepare tests.

## Exact prompt
начни итерацию 2, добавь фото и подготовь тесты

## Complete response
Фото добавлено, тесты подготовлены и изменения **запушены в [GitHub](https://github.com/pleemeyfrrr18/tsis01-24B031049)**.

- Фото преобразовано в WebP — **148 КБ**, без EXIF/XMP. Исходный DNG не опубликован.
- **16 браузерных тестов прошли** в Edge: языки, разделы, ссылки, клавиатура, загрузка фото и обработка ошибок хранения.
- На ширинах **375, 768 и 1440 px** горизонтального переполнения нет.
- Сохранены результаты и скриншоты.
- Подготовлен [план ручного тестирования](https://github.com/pleemeyfrrr18/tsis01-24B031049/blob/main/docs/manual-test-plan.md) для другого человека.

**Твой следующий шаг:** посмотреть сайт, проверить тексты и пройти подготовленный сценарий с одним участником. Автоматические проверки это требование не заменяют.

Итерация 2 ещё продолжается: остаются полноценный AI-review, проверка другого браузера, публикация на InfinityFree и итоговые материалы.

## Output used
Portrait, browser runner, tests.csv, screenshots and participant checklist.

## Problems found
T-02 first failed because the selector matched both hero and footer names. Test defect, not a missing site element. One Chromium engine does not establish independent browser compatibility or human testing.

## Changes made
Scoped T-02 selector to main and reran successfully (16/16). Localized navigation label, removed fixed English contact kicker and unused illustration CSS. Bundled CSS cleanup is not counted as a separate refactoring exchange.

## Verification sources
docs/evidence/browser/first-run.txt; docs/evidence/browser/results.txt; docs/evidence/browser-tests.py; docs/tests.csv; commits 7170c04 and 20b49a4.

