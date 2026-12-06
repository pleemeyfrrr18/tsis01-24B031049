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
English translation; the verbatim original is in [original record](originals/exchange-03.md).

Start iteration 2, add the photo and prepare tests.

## Complete response
English translation of the complete final answer, not a newly generated historical response.

The photo has been added, tests prepared and changes **pushed to [GitHub](https://github.com/pleemeyfrrr18/tsis01-24B031049)**.

- The photo was converted to WebP: **148 KB**, without EXIF/XMP. The original DNG was not published.
- **16 browser tests passed** in Edge: languages, sections, links, keyboard interaction, photo loading and storage failure handling.
- No horizontal overflow at **375, 768 or 1440 px**.
- Results and screenshots were saved.
- A [manual testing plan](https://github.com/pleemeyfrrr18/tsis01-24B031049/blob/main/docs/manual-test-plan.md) was prepared for another person.

**Your next step:** inspect the website, check its text and run the prepared scenario with one participant. Automated checks do not replace that requirement.

Iteration 2 is still in progress: full AI review, another-browser testing, InfinityFree publication and final deliverables remain.

## Output used
Portrait, browser runner, tests.csv, screenshots and participant checklist.

## Problems found
T-02 first failed because the selector matched both hero and footer names. Test defect, not a missing site element. One Chromium engine does not establish independent browser compatibility or human testing.

## Changes made
Scoped T-02 selector to main and reran successfully (16/16). Localized navigation label, removed fixed English contact kicker and unused illustration CSS. Bundled CSS cleanup is not counted as a separate refactoring exchange.

## Verification sources
docs/evidence/browser/first-run.txt; docs/evidence/browser/results.txt; docs/evidence/browser-tests.py; docs/tests.csv; commits 7170c04 and 20b49a4.

