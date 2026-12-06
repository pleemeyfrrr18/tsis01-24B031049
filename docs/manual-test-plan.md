# Manual test plan

This checklist is a reusable plan, not evidence that a session has occurred. Invite someone who did not develop the site. Allow 10-15 minutes and record observations without directing their navigation.

Participant or pseudonym: ___ Date: ___ Device/OS: ___ Browser/version: ___ URL: ___

| ID | Task | Expected result | Traceability |
|---|---|---|---|
| M-01 | Identify the author, university and previous school | Name, KBTU, major and school found | AC-02 |
| M-02 | Switch KK / RU / EN and read menus, headings, projects and privacy | Complete understandable translations and correct Kazakh characters | AC-01 |
| M-03 | Find completed subjects and the related course project | Six subjects and project description found | AC-03 |
| M-04 | Find hobbies | Football, camping and skiing found | AC-04 |
| M-05 | Explain the purpose of both projects | Study assistant distinguished from message sorter | AC-05 |
| M-06 | Find internship and further-study plans | Plans understandable without unsupported claims | AC-06 |
| M-07 | Open email and GitHub links without sending a message | Correct email recipient and accessible profile | AC-07 |
| M-08 | Find every section and read the privacy statement | Understandable navigation without dead ends | AC-08 |
| M-09 | Repeat on a phone and rotate the screen | Readable content without overflow or overlap | NFR-01 |
| M-10 | Navigate with Tab, Shift+Tab and Enter | Visible focus, usable links and language controls, no traps | NFR-02 |
| M-11 | Zoom to 200 percent and try another browser | Content and controls remain accessible | NFR-01/03 |
| M-12 | Check the portrait and descriptions with Arsen | Owner confirms image, facts and translations | NFR-04 |

Record actual results, PASS/FAIL, defects, evidence and fixes. Add results to tests.csv only after execution, with unique IDs that do not overwrite existing tests. This plan's task numbering differs from the conversational checklist used for the recorded participant session; follow the session report when interpreting its rows.

## Hosted-site checks
Check the public HTTPS address, certificate, mixed content, photo/CSS/JS loading, languages, contacts and mobile layout. Repeat relevant tasks on the hosted version. Completed evidence and any limitations are recorded in 04_testing.md and 06_deployment.md, not inferred from this plan.
