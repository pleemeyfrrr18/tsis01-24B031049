# AI workflow and agentic review

## Context given to the agent
Review performed by Codex on 2026-12-04, requested by the student: "Conduct the code review independently" (English translation). Context: source HTML/CSS/JS, course acceptance requirements, browser runner, submission metadata, design and existing evidence. Model name not visible. Decisions below are the reviewing agent's implementation decisions, not claimed student verification. Student should review them before submission.

Scope: static source, failure handling, keyboard basics, multilingual bindings, evidence preservation and maintainability. No backend/authentication exists. No claim of penetration testing, full WCAG compliance or Firefox execution by the agent. Existing public email is explicitly authorized.

## Review findings

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | High: preserve manual/hosted rows when rerunning automated tests; previous writer truncated tests.csv | accepted | Evidence loss is a real correctness issue. Merge owned IDs and refuse foreign collisions. Temporary synthetic rows test the writer only; they are not participant evidence. | docs/evidence/merge_test_results.py; T-19 |
| R-02 | Medium: translate decorative project captions as well as essential text | accepted | Visible English captions stayed unchanged in RU/KK. Added dictionary keys and data-text bindings. | src/content.js; src/index.html; T-01 |
| R-03 | Medium: associate navigation labels with anchor destinations rather than DOM order | accepted | Reordering links previously rewrote their destinations on language switch. Preserve href and find its translation by anchor ID. | src/app.js; T-17 |
| R-04 | Medium: provide a graceful no-JavaScript experience; consider fully duplicating all three pages | corrected | Retain existing readable Russian fallback, disable inactive controls until initialization, and show a trilingual notice. Duplicating pages would add content drift and is unnecessary for this scope; multilingual switching still requires JS and that limitation is explicit. | src/index.html; src/app.js; T-18 |
| R-05 | Consider replacing the explicit public email with a server contact form to avoid exposing it | rejected | Owner authorized this address. A form adds validation, spam protection, server maintenance and data processing outside scope. Keep mailto; disclose spam risk in privacy documentation. This is a considered design option, not a discovered vulnerability. | src/index.html; docs/02_content_privacy.md; T-07 |

## Verification
JavaScript syntax and static dictionary checks passed. The complete local Edge suite passed 19/19 following fixes; results in docs/tests.csv and docs/evidence/browser/results.txt. Reordered navigation, no-JS and manual-row preservation checks were added specifically for the findings. Existing tests also cover invalid/blocked storage and 375/768/1440px layouts in three languages. These changes have not yet been uploaded to InfinityFree; earlier hosted results describe the previous source version.

## Remaining findings and submission limits
- Medium: docs/diagrams/components.mmd is a conceptual class diagram, but the code defines functions/dictionaries, not those classes. Replace with a real component diagram before final reporting; diagram rendering has not yet been validated.
- Medium: blanket "no cookies" privacy wording describes authored code, but hosting behavior was not audited. Verify hosting cookies and clarify the statement before final launch evidence.
- Participant test completion, teacher checkpoints and final PDF/PPTX remain unconfirmed/incomplete. Do not infer them from automated PASS values.
- submission.json group was already changed by the student to Tue, 16 - 19; that uncommitted user edit was left untouched.
- No unsafe HTML injection was observed: content uses textContent. Locale keys are allowlisted; storage access is guarded. Review was limited to inspected files, not the entire machine or external account configuration.
