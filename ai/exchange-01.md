---
id: 1
date: 2026-12-03
tool: Codex
model: not visible
stage: planning
---
## Prompt summary
Clarify the engineering purpose of the assignment and scope the solution.

## Exact prompt
English translation; the verbatim original is in [original record](originals/exchange-01.md).

What is the purpose of this project and what skills does it assess? It is just a simple one-page website.

## Complete response
English translation of the complete final answer, not a newly generated historical response.

Yes, technically it can be a simple one-page website. **The purpose of the assignment is to demonstrate the full development lifecycle and your ability to supervise AI output**, rather than build a complicated application.

The website is a small product through which the teacher assesses Software Engineering skills:

| Skill | How it is demonstrated |
|---|---|
| **Requirements analysis** | Define the audience, features, constraints and verifiable completion criteria |
| **Planning** | Divide work into at least two iterations, prioritize tasks and incorporate feedback |
| **Design** | Produce wireframes and UML; explain architecture and trade-offs |
| **Working with AI** | Provide precise context, verify results, correct errors and justify rejected suggestions |
| **Implementation quality** | Write understandable code and provide three languages, responsiveness and accessibility |
| **Testing** | Link requirements to tests, record real defects and verify fixes |
| **Security and ethics** | Protect private data and secrets; consider licenses and content accuracy |
| **Git and release management** | Maintain change history, publish the site and identify a specific release |
| **Technical communication** | Document decisions and explain them during the demonstration |

For example, a **RU** button is a simple feature. However, an engineering approach requires you to:

1. Define exactly what must be translated.
2. Design translation storage.
3. Implement switching of text, metadata and `html lang`.
4. Check it on a phone and on the hosted site.
5. Record the test result and fix discovered problems.

This **connection between a requirement, a decision and evidence that it works** is the main educational value of the assignment.

Adding a backend, database or authentication merely to increase complexity is unnecessary. **Choosing a simple architecture for a justified reason is an engineering skill.** The quality of your project depends on implementation quality and understanding: you should explain how it works, what AI produced, what you verified and which limitations remain.

The assignment explicitly states that a website without verifiable engineering evidence is incomplete.

## Output used
Static single-page scope without backend or authentication; engineering documentation treated as a separate deliverable.

## Problems found
This conceptual answer does not itself establish executed tests, teacher approval or completed planning artifacts.

## Changes made
Subsequent implementation used buildless HTML/CSS/JavaScript and separate translation dictionaries. Student evaluation remains subject to owner review.

## Verification sources
Course T1–T8; docs/01_requirements.md; docs/03_design.md; commits e99e540 and 7c7d62c.

