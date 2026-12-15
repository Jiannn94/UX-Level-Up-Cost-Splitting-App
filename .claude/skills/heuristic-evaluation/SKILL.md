---
name: heuristic-evaluation
description: Runs a structured heuristic evaluation of a design using Nielsen's 10 usability heuristics and writes a full report with severity ratings and fixes. Use whenever the user asks for a heuristic evaluation, usability review, UX audit, design critique or expert review, or shares a screenshot, prototype, URL, Figma design or user flow and asks what's wrong or how to improve it, even if they don't say "heuristic". Not for analysing user test sessions or reviewing code quality.
---

# Heuristic evaluation

Find usability problems by inspecting a design against Nielsen's 10 heuristics. This is expert inspection, not user research: it predicts problems that testing must confirm, so never present findings as user evidence.

## 1. Set the context

Establish these before judging, because an issue only matters relative to a user and a task:
- Who uses it, and in what situation
- The 1–3 tasks to evaluate
- Stage: sketch, flow, prototype or live product

Look in the request and project files first (CLAUDE.md, README, persona, user flow, problem brief). Ask only about what is missing and would change the result. Otherwise state the assumption and mark it `[to confirm]`.

Project rules override this skill's defaults on language, citations, file locations and privacy.

## 2. Inspect the design

| Input | How to inspect | What it can't show |
|---|---|---|
| Screenshot or image | Read all visible text, controls and states | Interaction, motion, hidden states |
| Live page or prototype | Open it, complete each task at the target screen size, then try empty, invalid and undo cases | Anything behind access you don't have |
| Figma | Use a Figma connector if available; otherwise ask for exported images | Unlinked interactions |
| Written flow | Walk through each step, looking for missing steps, feedback and exits | Visual issues |

On live products, use test data only, and don't submit anything that affects real people or money.

If something couldn't be seen, list it as "Not assessed". Don't guess: a missing error state in a screenshot is unknown, not a violation.

## 3. Evaluate in two passes

**Pass 1, by task.** Walk through each task as the user. Note where they might hesitate, make a mistake or get stuck.

**Pass 2, by heuristic.** Check every screen against each one:

| # | Heuristic | Ask |
|---|---|---|
| H1 | Visibility of system status | Does the user know what is happening and whether it worked? |
| H2 | Match with the real world | Are words, order and concepts familiar to these users? |
| H3 | User control and freedom | Can they undo, cancel, go back or edit? |
| H4 | Consistency and standards | Do the same things look, read and behave the same way? |
| H5 | Error prevention | Are likely mistakes prevented before they happen? |
| H6 | Recognition over recall | Is needed information visible, not remembered? |
| H7 | Flexibility and efficiency | Are frequent tasks fast, with shortcuts or good defaults? |
| H8 | Aesthetic and minimalist design | Does everything on screen support the task? |
| H9 | Recover from errors | Do errors say what happened and how to fix it? |
| H10 | Help and documentation | Is help available where it is needed? |

Then merge duplicates. One problem is one finding, listed under its main heuristic. Don't invent issues to fill a heuristic; "no issues found" is a valid result.

## 4. Rate severity

Judge by frequency, impact and persistence:

| Score | Meaning | Project label |
|---|---|---|
| 4 | Blocks a key task or causes serious harm | high |
| 3 | Major: causes frequent errors or delays | high |
| 2 | Minor: slows or annoys, but has a workaround | med |
| 1 | Cosmetic | low |

Leave out matters of taste. If you can't explain how an issue affects the task, it isn't a finding.

Also give each finding:
- **Confidence:** high (directly seen), medium (inferred) or low (needs testing)
- **Layer:** flow, content, UI or concept, meaning where the cause sits, so the fix goes deeper than the surface

## 5. Write the report

Save as `heuristic-evaluation-YYYY-MM-DD.md` in the project's testing or audit folder, or ask where if there isn't one. Never overwrite an earlier report.

```
# Heuristic evaluation: [design]

> **Note:** Expert inspection by AI, not user evidence. Confirm key findings through testing.

## Summary
[Overall verdict in 2–3 sentences, then the top 3 issues to fix]

## Scope
[Users, tasks, version, inputs, assumptions, not assessed]

## What works
[2–4 specific strengths to keep, with the heuristic each supports]

## Findings
| ID | Issue | Location | Heuristic | Severity | Confidence | Layer |

### HE1: [Issue]
- **Observed:** [what is on the screen]
- **Why it matters:** [effect on this user and task]
- **Recommendation:** [specific fix, plus the trade-off if there is one]

## Coverage by heuristic
[H1–H10: finding IDs, no issues found, or not assessed]

## To validate with users
[Low-confidence findings written as test tasks or questions]
```

Order findings by severity. In chat, give only the verdict, the top 3 issues and a link to the report.

If the project has an audit log such as `06-test/audit.md`, offer to add the findings to it in its own format. Don't change the design or make product decisions unless asked.
