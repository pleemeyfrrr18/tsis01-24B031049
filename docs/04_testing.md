# Testing, security and quality

## Automated checks
2026-12-04 code review regression: 19/19 local Edge tests passed. Added reordered-navigation, JavaScript-disabled and evidence-merge tests. Results in docs/tests.csv now reflect this local run; hosted evidence remains from the previous uploaded version. Runner preserves rows owned by other evidence sources.
Iteration 2: 16 browser tests passed in local headless Microsoft Edge (Chromium). Executable: docs/evidence/browser-tests.py; actual dated results: docs/tests.csv and docs/evidence/browser/results.txt. Every AC-01–08 is referenced. Content checks verify presence, not independent truth or translation quality.
Coverage: language text/metadata, content sections, contact destinations, internal anchors, nine width/language combinations (375/768/1440 px), keyboard skip/language control, photo loading, preference persistence, invalid locale fallback, blocked storage, local asset responses and uncaught JS errors. Screenshots desktop.png and mobile.png were visually inspected.
Limitations: only one browser engine, no real phone, no complete accessibility audit, external GitHub/mail delivery not exercised, no production HTTPS checks.
Iteration 1: node --check src/app.js and src/content.js passed. node docs/evidence/check-prototype.cjs passed: dictionary parity, nonempty content, text bindings, eight section markers and three language selectors. Source assets total 22,727 bytes. These are static checks, not browser acceptance results.

## Manual user testing
Current status (2026-12-04): the student subsequently deferred this session until deployment. Earlier reported PASS values below are historical, not confirmed participant completion. Environment now supplied: macOS Sequoia 15.8.3 and Chrome 158.0.8127.108. Target URL is recorded in docs/06_deployment.md. Await actual hosted session confirmation and results. Separate automated hosted checks passed; see docs/evidence/hosted/results.json.
The student supplied a manual session dated 2026-12-04 with participant B-01 and confirmed that the participant did not take part in development. Report: docs/evidence/manual-session-2026-12-04.md. Eleven checklist items were reported PASS; the twelfth (second-browser check, conversational step 11) was also reported PASS but lacks the browser identity and is not counted as verified compatibility evidence. Device: MacBook Air M5; Chrome version, OS version and test URL were not supplied. No screenshots were provided. These are participant-reported results, not checks observed by the coding assistant. Public-hosting validation remains pending.

## Defects and corrections
T-02 initially failed because the test selected both the hero and footer name. Scoped its locator to main; rerun passed. Original failure retained in docs/evidence/browser/first-run.txt. This was a test defect, not missing website content.
Removed the fixed English contact kicker and localized the navigation accessible label. Replaced unused CSS illustration with user-supplied portrait and removed its unused styles. Portrait web export contains no EXIF/XMP metadata.

## HTTPS, input validation, secrets, authentication, failure handling, backup
Production HTTPS: pending InfinityFree launch. Local HTTP server is only a test harness and shuts down after tests. No backend, forms, authentication or user-input processing. Language input is allowlisted; localStorage denial and invalid values have tested fallbacks. No DNG or credentials committed. Source is versioned in Git. Public email was explicitly authorized by the owner.

