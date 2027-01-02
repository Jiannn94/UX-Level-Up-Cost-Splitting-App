# Group Trip Expense Splitting

A 6-week UX project: designing a simple way for a group on a trip to log shared costs as they happen, split them fairly, and settle up quickly, while keeping each person's spending private.

**User group:** friends (decided 2026-12-19). Why: `[to confirm]`
**Current week:** 3 · Define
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
- `Knowledge hub/all-pages.html` is built from the other pages in that folder. Don't edit it by hand: change the page itself, then run `python3 "Knowledge hub/build-all-pages.py"`.
- The visual pages in `03-define/` read their content from the `.md` files. Edit the `.md`, then run the same script to refresh the copy each page shows when opened as a file.

### Folders

| Folder | Week | What it's for | Key files | Done when |
|---|---|---|---|---|
| `01-context/` | 1 | Starting point: the brief and your first assumptions | `brief.md`, `project-context.md` (given, don't edit) · `product-draft.md` · `data-rules.md` | Draft and data rules written, repo pushed, live page works |
| `02-research/` | 2 | Find out what really happens on group trips | `principles.md` → `business-question.md` → `research-questions.md` → `interview-guide.md` · `interviews/P01.md…` · `insights.md` + `insights/` (one file each, with `hub-rules.md` and `project-log.md`) · `user-profiles.md` · `research-report.md` · `desk-research/` | Every insight cites at least one `P0x` |
| `03-define/` | 3 | Turn insights into a clear problem | `persona.md` · `journey-map.md` · `opportunities.md` · `problem-brief.md` · `opportunity-maps.md` | Problem brief names the user, problem, evidence, scope and success |
| `04-ideate/` | 4 | Explore broadly, then commit to one direction | `solutions.md` (3+) · `sketches/` (2 concepts with different assumptions) · `decision.md` · `user-flow.md` (5–7 screens) | Decision links back to insights; flow is buildable |
| `05-prototype/` | 5 | Clickable flow in the browser | `index.html`, `styles.css`, `app.js` · `design-system.md` · `rules.md` | Whole flow works at `/05-prototype/` on the live site |
| `06-test/` | 6 | Test with real users and fix the right layer | `audit.md` · `test-plan.md` · `sessions/T01.md…` · `findings.md` · `changes.md` | Every high-severity finding is fixed or explained |
| `handoff/` | 6 | Package for whoever builds the real product | `README.md` · `specs.md` · `open-questions.md` | Someone new can pick it up without asking you anything |

**Root files and the Knowledge hub:**
- `CLAUDE.md`: context Claude reads every session.
- `index.html`: sends visitors from the live page's address to `Knowledge hub/index.html`. Edit that one, not this.
- `context.html`, `research.html`, `desk-research.html`, `user-interview.html`, `all-pages.html`: keep old links working by sending visitors to the same page in `Knowledge hub/`.
- `404.html`: sends old page addresses (such as `/research.html`) to the same page in `Knowledge hub/`.
- `Knowledge hub/index.html`: the live page's home. It links to `context.html` and `research.html`, which leads to `desk-research.html`, `user-interview.html` and `insight-hub.html`.
- `03-define/*.html`: visual versions of the [bookkeeper persona](03-define/bookkeeper.html), [journey map](03-define/journey-map.html), [first opportunity map](03-define/opportunities.html) and [three problem maps](03-define/opportunity-maps.html).
- `Knowledge hub/insight-hub.html`: the [insight hub](<Knowledge hub/insight-hub.html>), where checked insights can be searched and filtered. Built by `build-insight-hub.py`, which `build-all-pages.py` also runs. To add insights, follow [hub-rules.md](02-research/insights/hub-rules.md).
- `Knowledge hub/hub.css`: the shared style for the hub pages.
- `Knowledge hub/all-pages.html`: the hub pages in one file, built by `build-all-pages.py`.
- `.gitignore`: keeps private data off GitHub.
- `.claude/`: your Week 1 skill and agent.

### Progress

| Week | Stage | Main file | Status |
|---|---|---|---|
| 1 | Context | [product-draft.md](01-context/product-draft.md) | 🟨 |
| 2 | Research | [insights.md](02-research/insights.md) | 🟨 |
| 3 | Define | [problem-brief.md](03-define/problem-brief.md) | 🟨 |
| 4 | Ideate | [decision.md](04-ideate/decision.md) | ⬜ |
| 5 | Prototype | [05-prototype/](05-prototype/index.html) | ⬜ |
| 6 | Test | [changes.md](06-test/changes.md) | ⬜ |
| — | Handoff | [handoff/](handoff/README.md) | ⬜ |

Status: ⬜ not started · 🟨 in progress · ✅ submitted

**Week 2, research:** 8 interviews done, 12 checked insights and a draft [research report](02-research/research-report.md). Every insight cites at least one participant.

Still open:

- [x] Check the 12 insights. The owner checked and kept all of them on 2027-01-02. IN-08 and IN-11 stay as hypotheses.
- [x] Build the [insight hub](<Knowledge hub/insight-hub.html>).
- [ ] Confirm the insight ranking. Rank, impact and confidence are still AI proposals.
- [ ] Write the `_TBD_` parts of the report: why we did this research, how people were recruited, your decision, and what you noticed yourself.
- [x] Confirm whether P02 and P05 describe the same trip. They don't (confirmed by the owner on 2026-12-27).

**Week 3, define:** all drafted by AI, waiting for the owner to validate.

- [x] [Persona](03-define/persona.md): the bookkeeper and the member. The bookkeeper also has a visual page.
- [x] [Journey map](03-define/journey-map.md): the bookkeeper's trip in six stages.
- [x] [First opportunity map](03-define/opportunities.md): covers working out shares. The owner chose O1.2, knowing who shared each cost, on 2026-12-27.
- [x] [Problem statements](03-define/problem-brief.md): eight drafts, PS1 to PS8.
- [x] [Three opportunity maps](03-define/opportunity-maps.md): one each for PS1, PS2 and PS3.

Still to do before Week 4:

- [ ] Choose one problem statement. PS3 is suggested `[to confirm]`.
- [ ] Pick one need to take forward, and write why. This includes the reason for O1.2.
- [ ] Finish the [problem brief](03-define/problem-brief.md): user, evidence, chosen opportunity, out of scope and success are still `_TBD_`.

---

## 4. Research data

### What gets collected

| Data | Participants | ID | Summaries (pushed) | Raw files (local only) | Status |
|---|---|---|---|---|---|
| Interviews | Planned: 2–3 people who went on a group trip recently, with at least one bookkeeper and one regular member | `P01`, `P02`… | `02-research/interviews/P0x.md` | `02-research/interviews/raw/` | 8 done: P01–P08 (2026-12-19 to 2026-12-23), including bookkeepers (P05, P06, P08) and regular members. Written summaries exist for P01–P03 only. All 8 have a short summary and anonymised transcript on the [User interview page](Knowledge%20hub/user-interview.html) |
| Usability tests | 3–5 people | `T01`, `T02`… | `06-test/sessions/T0x.md` | `06-test/sessions/raw/` | Not started |

### How it's used

- **Insights** in [insights.md](02-research/insights.md) and **findings** in [findings.md](06-test/findings.md) cite the IDs behind them, like `[P01, P03]`. Something backed by only one person is labelled weak. Quotes are listed in [quote-index.md](02-research/insights/quote-index.md).
- **The persona, journey map, problem statements and opportunities** use only traits and pain points that can be traced to an ID. Anything nobody said is marked as an assumption or `[to confirm]`.
- **Contradictions** between participants are recorded, not smoothed over.

### Privacy rules

Full rules are in [data-rules.md](01-context/data-rules.md). In short:

- Participants are always referred to by ID, never by name.
- Recordings, raw transcripts and anything identifying stay in `raw/` folders, which Git ignores.
- Interview transcripts are published on the live page only after names, ages, jobs, places and trip dates are hidden. `data-rules.md` doesn't cover this yet: it only mentions summaries `[to confirm]`.
- No real names, phone numbers or bank details appear in any pushed file, including the prototype's sample data.

### Starting hypotheses (not yet validated)

These come from the course context. They are assumptions for research to confirm or reject. For what the interviews suggest so far, see [insights.md](02-research/insights.md#what-this-means-for-our-assumptions).

| Current method | Possible strength | Possible weakness |
|---|---|---|
| Posting in the group chat | Nothing to install | Messages get buried; hard to total up |
| One person's notes or spreadsheet | Flexible | One person enters everything; others can't see it |
| Remembering, tallying at the end | Low effort on small trips | Things get missed; arguments |
| Existing expense-splitting apps | Built-in splitting and settling | Everyone has to install and sign up |
| Splitting in a bank or e-wallet app | Transfer money right away | Little support for logging during the trip |

Research should also uncover at least two methods not listed here.
