---
name: accessibility-evaluation
description: Assesses how accessible a UX design is for people with disabilities, using W3C WAI guidance and WCAG 2.2 AA, and writes a report with who is affected, severity and fixes. Use whenever the user asks for an accessibility or a11y review, mentions WCAG, contrast, colour blindness, screen readers, keyboard access, touch target size, captions, alt text or inclusive design, or asks whether everyone (older people, people with a disability, someone in bright sunlight) can use a screenshot, prototype, URL, Figma design or user flow, even if they don't say "accessibility". Not for general usability reviews, and not for certifying legal compliance.
---

# Accessibility evaluation

Find barriers that stop people with disabilities from perceiving, understanding, navigating, interacting with or contributing to a design. That scope comes from W3C WAI's [Introduction to Web Accessibility](https://www.w3.org/WAI/fundamentals/accessibility-intro/).

The same page says tools alone can't determine whether a site meets accessibility guidelines; knowledgeable human evaluation is required. So this is a first review. Report the barriers found and what is still unknown, and never call a design "accessible" or "WCAG compliant", because someone may rely on that claim.

## 1. Set the context

Establish:
- Who uses it, and in what situation
- The 1–3 tasks to evaluate
- Stage: sketch, flow, prototype or live product
- Target standard: WCAG 2.2 level AA unless told otherwise

Look in the request and project files first (CLAUDE.md, README, persona, user flow, design system). Ask only about what is missing and would change the result. Otherwise state the assumption and mark it `[to confirm]`.

Project rules override this skill's defaults on language, citations, file locations and privacy.

## 2. Inspect the design

| Input | How to inspect | What it can't show |
|---|---|---|
| Screenshot or image | Read all visible text, controls and states. Sample colours from the image's pixels if you can, otherwise estimate them, and say which you did | Keyboard access, focus, alt text, label markup, reading order, zoom, hidden states |
| Figma | Use a Figma connector if available for exact colours and sizes; otherwise ask for exported images | Real keyboard and screen reader behaviour |
| Written flow | Look for time limits, memory demands, single-channel steps (only visual, only audio, only gesture) and missing error recovery | Anything visual or in code |
| Live page, prototype or code | Read the markup. Open the page, complete each task by keyboard only, check it at 320 CSS px wide and 200% zoom, and trigger errors | How real assistive technology users experience it |

On live products, use test data only, and don't submit anything that affects real people or money.

If something couldn't be checked, list it as "Not assessed" with how to check it. Don't guess: alt text you can't see in a screenshot is unknown, not missing. If you read the code but never ran the page, say so, and keep runtime behaviour at medium confidence or lower.

## 3. Evaluate in two passes

**Pass 1, by person.** Walk through each task once per row, skipping rows the design can't affect. This shows where a task actually breaks, which a checklist alone misses.

| Perspective | Ask |
|---|---|
| Visual: blind, low vision, colour blind | Does it work read aloud, enlarged, or without colour? |
| Auditory: deaf, hard of hearing | Is anything given only by sound? |
| Physical: keyboard, switch or voice use, tremor | Can every action be done without a mouse, precise taps or gestures? |
| Speech | Is speaking ever the only way to do something? |
| Cognitive | Is the language plain, with little to remember and an easy way back from mistakes? |
| Neurological | Does anything flash, move or distract? |
| Temporary or situational: broken arm, sunlight, noise, small screen, slow connection | Does the task survive the conditions these users are likely in? |

**Pass 2, by principle.** Read `references/checks.md` and go through Perceivable, Operable, Understandable and Robust. It holds the criterion numbers, levels and thresholds; use it instead of memory, since wrong citations send people to fix the wrong thing.

Calculate contrast, because ratios can't be judged reliably by eye. Run it from this skill's folder with one or more `foreground/background` pairs:

```bash
python3 scripts/contrast.py '#767676/#ffffff' '#1a1a1a/#f7f7f8'
```

Then merge duplicates. One problem is one finding, listed under its main criterion, with any others in brackets. Don't invent issues to fill a principle; "no issues found" is a valid result.

## 4. Rate each finding

Judge severity by how badly it affects the people it affects, not by how many they are. A barrier that fully blocks a small group is still a 4.

| Score | Meaning | Project label |
|---|---|---|
| 4 | Blocks a key task for some people, or causes harm | high |
| 3 | Major: they can finish, but with serious difficulty or errors | high |
| 2 | Minor: slows or annoys, but has a workaround | med |
| 1 | Cosmetic | low |

Also give each finding:
- **Type:** *WCAG failure* (the criterion's own wording isn't met) or *best practice* (a real barrier, but no A/AA criterion requires the fix). When unsure, check the criterion's Understanding page (linked in `references/checks.md`); overstating failures costs the report its credibility. Keeping these apart tells the team what is required and what is advice.
- **Criterion:** number and level, such as 1.4.3 (AA)
- **Who is affected**
- **Confidence:** high (directly seen or measured), medium (inferred) or low (needs testing). Anything near a threshold and estimated from an image is low.
- **Layer:** flow, content, UI or concept, meaning where the cause sits. Use UI for markup problems.

## 5. Write the report

Save as `accessibility-evaluation-YYYY-MM-DD.md` in the project's testing or audit folder, or ask where if there isn't one. Never overwrite an earlier report.

```
# Accessibility evaluation: [design]

> **Note:** First review by AI against WCAG 2.2 AA, not a conformance claim and not user evidence. Confirm with assistive technology and disabled users.

## Summary
[Overall verdict in 2–3 sentences, then the top 3 barriers to fix]

## Scope
[Users, tasks, version, target standard, inputs and how they were inspected, assumptions]

## What works
[2–4 specific strengths to keep]

## Findings
| ID | Barrier | Location | Criterion | Type | Severity | Confidence | Layer |

### AX1: [Barrier]
- **Observed:** [what is there, with measured values]
- **Who is affected:** [people and what happens to them in this task]
- **Recommendation:** [specific fix with a target value, plus the trade-off if there is one]

## Coverage by principle
[Perceivable, Operable, Understandable, Robust: finding IDs, no issues found, or not assessed]

## Not assessed
[What couldn't be checked, and how to check it]

## To validate with people
[Tasks to run with disabled people and assistive technology, starting with low-confidence findings]
```

Order findings by severity. Describe effects as expected, not as something users said or did. In chat, give only the verdict, the top 3 barriers, the main gaps in coverage and a link to the report.

If a recommended colour is new, check it with the script first. If the project has a design system, prefer its tokens, and say when a fix needs a new one.

If the project has an audit log such as `06-test/audit.md`, offer to add the findings to it in its own format. Don't change the design or make product decisions unless asked.
