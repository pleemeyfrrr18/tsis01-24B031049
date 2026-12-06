# TSIS #01 personal website

## Student
Arsen Karamurzanov · 24B031049 · Tue, 16 - 19 · Computer Engineering and Software, KBTU.

## Links
Repository: https://github.com/pleemeyfrrr18/tsis01-24B031049
Public hosting: https://tsis1-karamurzanov-arsen.infinityfree.io/ (InfinityFree HTTPS).

## Scope
Individual trilingual lo-fi portfolio. Iteration 1: requirements, design and local prototype. No authentication, backend, analytics or private content.

## How to run
Run `python serve.py` from this directory and open http://localhost:8000/ (local development only). You can also pass the absolute path to serve.py from any directory: its website path does not depend on the shell working directory. Use `--port 8001` if another server occupies port 8000. Stop with Ctrl+C. No build or dependencies. Upload the contents of src/ to htdocs for deployment.
Check JavaScript: `node --check src/app.js`.
Browser regression suite: `python docs/evidence/browser-tests.py` (requires Python playwright and installed Microsoft Edge; creates a temporary loopback server, then shuts it down). Results: docs/tests.csv; screenshots: docs/evidence/browser/. Human scenarios: docs/manual-test-plan.md. Local tooling was installed outside this repository and is not a website dependency.

## Repository map
src/: deployable site. docs/: working documentation and editable diagrams. ai/: actual exchange records. submission/: five assembled deliverables.
Acceptance: eight marked sections, complete kk/ru/en switching, keyboard navigation and responsive layout. See docs/requirements.csv. Participant-reported tests are recorded separately from automated results; final release tagging remains pending.

## Rebuild submission files
Render docs/diagrams/*.puml with PlantUML (SVG and PNG). Then run `python tools/build_submission.py` with reportlab, python-pptx and Pillow installed. The build uses Windows Arial fonts and the retained screenshots. Diagram wireframes.png accompanies its editable SVG. Generated QA previews are ignored by Git. See docs/evidence/package-validation.md for validation and docs/submission-status.md for release steps.


> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.
