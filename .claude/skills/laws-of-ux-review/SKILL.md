---
name: laws-of-ux-review
description: Evaluates a UX design against the Laws of UX (lawsofux.com) and writes a report explaining why people may struggle, with severity ratings and fixes. Use whenever the user mentions Laws of UX, UX psychology, cognitive load, Gestalt grouping or a named law (Hick's, Fitts's, Jakob's, Miller's, Tesler's, Doherty, Von Restorff, Peak-End and so on), or asks why a screen, flow or prototype feels confusing, overwhelming, cluttered, slow or hard to remember. For a general usability review or UX audit with no psychology angle, use heuristic-evaluation instead.
---

# Laws of UX review

Explain why a design may be hard for people, using the Laws of UX collected by Jon Yablonski at https://lawsofux.com/. The laws describe tendencies, not rules. They predict problems that testing must confirm, so never present findings as user evidence.

## 1. Set the context

Establish these first, because the same law can matter a lot in one situation and not at all in another:
- Who uses it, and in what situation (rushed, tired, one-handed, new to it)
- The 1–3 tasks to evaluate
- Stage: sketch, flow, prototype or live product

Look in the request and project files first (CLAUDE.md, README, persona, user flow, problem brief). Ask only about what is missing and would change the result. Otherwise state the assumption and mark it `[to confirm]`.

Project rules override this skill's defaults on language, citations, file locations and privacy.

## 2. Inspect the design

| Input | How to inspect | What it can't show |
|---|---|---|
| Screenshot or image | Read all visible text, controls, grouping and emphasis | Speed, motion, hidden states, true sizes unless the scale is known |
| Live page or prototype | Complete each task at the target screen size; measure sizes, spacing and response times where they matter | Anything behind access you don't have |
| Figma | Use a Figma connector if available; otherwise ask for exported images | Speed, unlinked interactions |
| Written flow | Count the decisions, steps and things to remember | Visual laws |

On live products, use test data only, and don't submit anything that affects real people or money.

In a prototype, a control that does nothing may be unfinished rather than badly designed. Report what a user would experience, and mark the cause `[to confirm]`.

List what couldn't be seen as "Not assessed" instead of guessing.

## 3. Select the laws

Read [references/laws.md](references/laws.md). Scan all 30 laws, then apply only those that affect the chosen tasks. Forcing every law onto a design produces weak findings that hide the important ones.

## 4. Evaluate

Walk through each task, then check each selected law. Build every finding as a chain:

**observation → law → effect on this task → fix**

Naming a law is not evidence. If you can't point to something in the design and explain its effect on the task, leave the finding out.

- Merge findings with the same cause. Name one main law, and others only if they add something.
- Check the "Watch out" note for each law you cite, because several are often misquoted.
- When two laws pull in different directions, state the trade-off and recommend a balance for this user and task.
- Don't recommend anything that uses psychology against the user, such as fake progress, false urgency or hidden costs. Flag it if the design does this.

## 5. Rate each finding

Judge severity by frequency, impact and persistence:

| Score | Meaning | Project label |
|---|---|---|
| 4 | Blocks a key task or causes serious harm | high |
| 3 | Major: causes frequent errors or delays | high |
| 2 | Minor: slows or annoys, but has a workaround | med |
| 1 | Cosmetic | low |

Also give:
- **Confidence** that the problem will affect users: high (directly seen, with a clear effect), medium (inferred) or low (needs testing)
- **Layer:** flow, content, UI or concept, meaning where the cause sits

## 6. Write the report

Save as `laws-of-ux-review-YYYY-MM-DD.md` in the project's testing or audit folder, or ask where if there isn't one. Never overwrite an earlier report; add `-2`, `-3` if the name is taken.

If a `heuristic-evaluation-*.md` report covers the same version, add its matching `HE` ID to a finding instead of explaining the issue again.

```
# Laws of UX review: [design]

> **Note:** Expert inspection by AI, not user evidence. Confirm key findings through testing. Laws of UX by Jon Yablonski, https://lawsofux.com/

## Summary
[Overall verdict in 2–3 sentences, then the top 3 issues to fix]

## Scope
[Users, tasks, version, inputs, assumptions, not assessed]

## What works
[2–4 specific strengths to keep, with the law each supports]

## Findings
| ID | Issue | Location | Main law | Severity | Confidence | Layer |

### LX1: [Issue]
- **Observed:** [what is in the design, with measurements if taken]
- **Law:** [linked law name, and why it applies here]
- **Effect:** [what happens to this user on this task]
- **Recommendation:** [specific fix]
- **Related:** [HE ID, if any]

## Trade-offs between laws
[Where laws conflict and the balance suggested, or "None found"]

## Laws coverage
- **Applied:** [laws used, with finding IDs or "supports the design"]
- **Not used:** [laws with little effect here, or covered by a more specific law]
- **Not assessed:** [laws, and what would be needed]

## To validate with users
[Low-confidence findings written as test tasks or questions]
```

Order findings by severity. Account for all 30 laws once in the coverage section. In chat, give only the verdict, the top 3 issues and a link to the report.

If the project has an audit log such as `06-test/audit.md`, offer to add the findings to it in its own format. Don't change the design or make product decisions unless asked.
