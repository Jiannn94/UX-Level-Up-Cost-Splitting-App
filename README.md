# Group Trip Expense Splitting

A 6-week UX project: designing a simple way for a group on a trip to log shared costs as they happen, split them fairly, and settle up quickly, while keeping each person's spending private.

**User group:** _TBD (friends / colleagues / family), and why_
**Current week:** 2 · Research
**Live page:** [jiannn94.github.io/UX-Level-Up-Cost-Splitting-App](https://jiannn94.github.io/UX-Level-Up-Cost-Splitting-App/)

---

## 1. Introduction

On a group trip, one or two people usually pay at the counter for meals, rides, rooms and tickets, and everyone else pays them back later. Hardly anyone writes it down as it happens. By the end of the trip, working out who paid what and who owes whom takes a long time, gets things wrong, and can spoil the mood.

This project researches how groups handle this today, defines the most painful part of the problem, and designs, prototypes and tests a solution. The solution doesn't have to be an app. It could be a feature, a process, or something else. Research decides which.

---

## 2. Purpose of the product

The product should help a group:

1. **Log an expense in seconds**, right when it happens, even a taxi at midnight.
2. **Split it fairly**: equally, only among the people who took part, or by what each person ordered.
3. **Settle up fast**: see who owes whom and finish with as few transfers as possible.
4. **Keep it private**: each person sees their own share without exposing everyone else's spending.

It must be simple enough to use while travelling.

### Key scenarios

| Moment | Who | What they need |
|---|---|---|
| Paying for a taxi at midnight | The person who paid | Log it in a few seconds so they don't forget |
| A shared meal, everyone orders different dishes | The bookkeeper | Split by dish so nobody pays for someone else's food |
| Back home after the trip | The bookkeeper | See who owes whom and settle in one go |
| Checking their own spending | Any member | See their own share without seeing everyone else's |

### Hard cases

- Splitting by dish, plus service charge and tax.
- Someone joining late or leaving early.
- Many small payments that get forgotten.
- Debts that loop round (A→B→C→A).
- Rounding odd amounts.
- Foreign currency.
- Privacy.
- Someone who wants to treat everyone without it getting awkward.

Not all of these need solving. What's out of scope is recorded in [problem-brief.md](03-define/problem-brief.md).

Full background: [brief.md](01-context/brief.md) · [project-context.md](01-context/project-context.md)

---

## 3. How to use the folder

### Weekly rhythm

- **Thursday:** lesson, and the week's practice is released.
- **Thursday → Sunday:** work in that week's folder. One step = one file.
- **Sunday:** submit. Update the progress table below and `CLAUDE.md`, then push.

### Conventions

- Every file starts with a `> Note:` explaining what goes in it. Replace the `_TBD_` placeholders.
- When an earlier file turns out to be wrong, add a dated **Revised** section instead of deleting the original.
- Research IDs and privacy rules are covered in [Research data](#4-research-data).

### Folders

| Folder | Week | What it's for | Key files | Done when |
|---|---|---|---|---|
| `01-context/` | 1 | Starting point: the brief and your first assumptions | `brief.md`, `project-context.md` (given, don't edit) · `product-draft.md` · `data-rules.md` | Draft and data rules written, repo pushed, live page works |
| `02-research/` | 2 | Find out what really happens on group trips | `principles.md` → `business-question.md` → `research-questions.md` → `interview-guide.md` · `interviews/P01.md…` · `insights.md` | Every insight cites at least one `P0x` |
| `03-define/` | 3 | Turn insights into a clear problem | `persona.md` · `journey-map.md` · `opportunities.md` · `problem-brief.md` | Problem brief names the user, problem, evidence, scope and success |
| `04-ideate/` | 4 | Explore broadly, then commit to one direction | `solutions.md` (3+) · `sketches/` (2 concepts with different assumptions) · `decision.md` · `user-flow.md` (5–7 screens) | Decision links back to insights; flow is buildable |
| `05-prototype/` | 5 | Clickable flow in the browser | `index.html`, `styles.css`, `app.js` · `design-system.md` · `rules.md` | Whole flow works at `/05-prototype/` on the live site |
| `06-test/` | 6 | Test with real users and fix the right layer | `audit.md` · `test-plan.md` · `sessions/T01.md…` · `findings.md` · `changes.md` | Every high-severity finding is fixed or explained |
| `handoff/` | 6 | Package for whoever builds the real product | `README.md` · `specs.md` · `open-questions.md` | Someone new can pick it up without asking you anything |

**Root files:**
- `CLAUDE.md`: context Claude reads every session.
- `index.html`: the live page.
- `.gitignore`: keeps private data off GitHub.
- `.claude/`: your Week 1 skill and agent.

### Progress

| Week | Stage | Main file | Status |
|---|---|---|---|
| 1 | Context | [product-draft.md](01-context/product-draft.md) | 🟨 |
| 2 | Research | [insights.md](02-research/insights.md) | 🟨 |
| 3 | Define | [problem-brief.md](03-define/problem-brief.md) | ⬜ |
| 4 | Ideate | [decision.md](04-ideate/decision.md) | ⬜ |
| 5 | Prototype | [05-prototype/](05-prototype/index.html) | ⬜ |
| 6 | Test | [changes.md](06-test/changes.md) | ⬜ |
| — | Handoff | [handoff/](handoff/README.md) | ⬜ |

Status: ⬜ not started · 🟨 in progress · ✅ submitted

---

## 4. Research data

### What gets collected

| Data | Participants | ID | Summaries (pushed) | Raw files (local only) | Status |
|---|---|---|---|---|---|
| Interviews | 2–3 people who went on a group trip recently: at least one bookkeeper, one regular member | `P01`, `P02`… | `02-research/interviews/P0x.md` | `02-research/interviews/raw/` | 3 done: P01 (2026-12-20), P02 (2026-12-21), P03 (2026-12-22). All members who paid for some costs; no dedicated bookkeeper yet |
| Usability tests | 3–5 people | `T01`, `T02`… | `06-test/sessions/T0x.md` | `06-test/sessions/raw/` | Not started |

### How it's used

- **Insights** in [insights.md](02-research/insights.md) and **findings** in [findings.md](06-test/findings.md) cite the IDs behind them, like `[P01, P03]`. Something backed by only one person is labelled weak.
- **The persona, journey map and opportunities** use only traits and pain points that can be traced to an ID.
- **Contradictions** between participants are recorded, not smoothed over.

### Privacy rules

Full rules are in [data-rules.md](01-context/data-rules.md). In short:

- Participants are always referred to by ID, never by name.
- Recordings, full transcripts and anything identifying stay in `raw/` folders, which Git ignores.
- No real names, phone numbers or bank details appear in any pushed file, including the prototype's sample data.

### Starting hypotheses (not yet validated)

These come from the course context. They are assumptions for research to confirm or reject.

| Current method | Possible strength | Possible weakness |
|---|---|---|
| Posting in the group chat | Nothing to install | Messages get buried; hard to total up |
| One person's notes or spreadsheet | Flexible | One person enters everything; others can't see it |
| Remembering, tallying at the end | Low effort on small trips | Things get missed; arguments |
| Existing expense-splitting apps | Built-in splitting and settling | Everyone has to install and sign up |
| Splitting in a bank or e-wallet app | Transfer money right away | Little support for logging during the trip |

Research should also uncover at least two methods not listed here.
