---
id: 4
date: 2026-12-04
tool: Codex
model: not visible
stage: debugging
---
## Prompt summary
Diagnose and repair local HTTP 404.

## Exact prompt
English translation; the verbatim original is in [original record](originals/exchange-04.md).

Fix the error on the website:

# Error response

Error code: 404

Message: File not found.

Error code explanation: 404 - Nothing matches the given URI.

## Complete response
English translation of the complete final answer, not a newly generated historical response.

Fixed. The server used the wrong website directory. I added a reliable launcher and restarted the server.

**Open http://localhost:8000/** and refresh with **Ctrl+F5**. Verified: the page, styles, scripts and photo return **200 OK**.

For future sessions, run from the project directory:

```powershell
python serve.py
```

The fix has been pushed to GitHub.

## Output used
serve.py resolves src from its own absolute path, independent of shell working directory. Updated README and AGENTS commands.

## Problems found
404 reproduced while src/index.html existed. Process command inspected; original process working directory was not directly captured. Directory misconfiguration was the diagnosis supported by the successful restart.

## Changes made
Added script-relative root, missing-index validation and occupied-port error; restarted the identified preview server and fetched page/resources successfully.

## Verification sources
serve.py; README.md; AGENTS.md; commit ee79251. Tool output in conversation recorded HTTP 200 for /, styles.css, app.js, content.js and assets/arsen.webp; no separate persistent HTTP log was saved for that turn.

