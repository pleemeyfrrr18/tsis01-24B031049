# Testing, security and quality

## Automated checks
2026-12-06 refactoring regression: 19/19 local Edge tests passed after extracting focused rendering functions from render. Existing 12 participant-reported M-* rows were preserved. JavaScript syntax, dictionary/marker checks and diff whitespace validation passed. This run does not establish deployment of the refactored app.js or a new human session.
2026-12-04 code review regression: 19/19 local Edge tests passed. Added reordered-navigation, JavaScript-disabled and evidence-merge tests. Results in docs/tests.csv now reflect this local run; hosted evidence remains from the previous uploaded version. Runner preserves rows owned by other evidence sources.
Iteration 2: 16 browser tests passed in local headless Microsoft Edge (Chromium). Executable: docs/evidence/browser-tests.py; actual dated results: docs/tests.csv and docs/evidence/browser/results.txt. Every AC-01–08 is referenced. Content checks verify presence, not independent truth or translation quality.
Coverage: language text/metadata, content sections, contact destinations, internal anchors, nine width/language combinations (375/768/1440 px), keyboard skip/language control, photo loading, preference persistence, invalid locale fallback, blocked storage, local asset responses and uncaught JS errors. Screenshots desktop.png and mobile.png were visually inspected.
Limitations: only one browser engine, no real phone, no complete accessibility audit, external GitHub/mail delivery not exercised, no production HTTPS checks.
Iteration 1: node --check src/app.js and src/content.js passed. node docs/evidence/check-prototype.cjs passed: dictionary parity, nonempty content, text bindings, eight section markers and three language selectors. Source assets total 22,727 bytes. These are static checks, not browser acceptance results.

## Manual user testing
On 2026-12-06 the student supplied the final checklist for inclusion, dated 2026-12-04: participant B-01, MacBook Air M5, macOS Sequoia 15.8.3, Chrome 158.0.8127.108 and Firefox (version not supplied). The earlier explicit clarification confirms the participant did not develop the site, correcting the ambiguous repeated checkbox answer. All 12 results are recorded as participant-reported PASS in M-01–M-12, not assistant-observed browser tests. Report: docs/evidence/manual-session-2026-12-04.md. Exact tested commit and participant screenshots were not supplied. The project URL was filled from previous conversation; it was blank in the submitted checklist. Earlier postponement is retained in the session history, not presented as a separate completed session.
Participant feedback: clear, pleasant and simple interface; suggested public GitHub project links and additional personal/activity photos. These enhancements remain future work pending URLs, selected images and publication permissions.

## Defects and corrections
T-02 initially failed because the test selected both the hero and footer name. Scoped its locator to main; rerun passed. Original failure retained in docs/evidence/browser/first-run.txt. This was a test defect, not missing website content.
Removed the fixed English contact kicker and localized the navigation accessible label. Replaced unused CSS illustration with user-supplied portrait and removed its unused styles. Portrait web export contains no EXIF/XMP metadata.

## HTTPS, input validation, secrets, authentication, failure handling, backup
Production HTTPS was browser-verified on the published domain; see docs/06_deployment.md and docs/evidence/hosted/results.json. Local HTTP server is only a test harness and shuts down after tests. No backend, forms, authentication or user-input processing. Language input is allowlisted; localStorage denial and invalid values have tested fallbacks. No DNG or credentials committed. Source is versioned in Git. Public email was explicitly authorized by the owner. Hosting may add its own technical cookies; review finding about privacy wording remains open.

