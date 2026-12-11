# Data rules

> **Note:** How you handle people's data, in your own words. The brief puts weight on privacy, so be thoughtful here.

**Version:** v1 · 2026-12-12
**Scope:** applies to interview participants (`P0x`), test participants (`T0x`), and any sample data in the prototype.
**Markers:** `[brief]` / `[ctx §n]` = the rule comes from the course material. `[repo]` = the rule is already built into this folder. `[to confirm]` = a proposed default for you to accept or change.

Why this matters: the topic is money. Who paid what, who owes whom, and how much each person spends are sensitive details, and the brief asks for a solution that protects each person's privacy `[brief]`. Research has to treat this data at least as carefully as the product will.

---

## Consent

Before every interview or test, tell the participant:

1. **What it's for:** a 6-week UX course project about splitting costs on group trips.
2. **What you'll ask:** about a real recent trip `[ctx §4]`, including who paid, who owed, and how the group settled.
3. **What gets recorded:** notes, and audio only if they agree `[to confirm]`.
4. **Who sees it:** you, and anonymised summaries shared with your mentor and class (showcase) `[brief]`.
5. **What gets published:** only anonymised summaries in this repo and on the live page, which are public.
6. **Their rights:** they can skip any question, stop at any time, or ask for their data to be removed.

Get a clear yes before you start, and write down the date of consent in the raw file (not in the public summary).

**Third parties:** participants will mention friends and family who were on the trip. Those people haven't agreed to anything, so treat them as anonymously as the participant ("friend A", "the cousin").

---

## Anonymisation

- **IDs, not names:** interviewees are `P01, P02…` and test participants are `T01, T02…` `[repo]`.
- **Remove or generalise** before anything leaves `raw/`:
  - names, including the people they mention, nicknames and group-chat names;
  - phone numbers, bank or e-wallet account details, screenshots of transfers;
  - workplace, school and exact home town (use "office team" or "university friends");
  - exact trip dates and small places that could identify the group (use "3-day beach trip, 2026").
- **Amounts of money:** keep them only when the number matters to an insight. Round them where you can ("about 2 million đồng").
- **Quotes:** keep the wording, but remove anything identifying inside the quote.
- **Profile line in a summary:** role (bookkeeper or member), type of group, size of group, length of trip. Nothing else.

---

## Storage

- **Raw data** (recordings, full transcripts, consent notes, the key that maps IDs to real names) lives only in `raw/` folders, which Git ignores `[repo]`.
  - Interviews: `02-research/interviews/raw/`
  - Tests: `06-test/sessions/raw/`
- **Never pushed:** anything in `raw/`, audio or video files (blocked by `.gitignore`) `[repo]`, real names, contact details, bank details.
- **The repo and live page are public.** Assume anything pushed can be read by anyone.
- **AI tools:** paste only anonymised text into Claude or other AI tools. Never paste raw transcripts or recordings with names in them `[to confirm]`.
- **Prototype data:** fake names and amounts only, never data from a real participant `[repo]`.
- **Before every push:** check `git status` to make sure nothing from `raw/` or any personal detail has slipped in.

---

## Deletion

- **Recordings:** delete once the summary has been written and checked `[to confirm]`.
- **Transcripts, consent notes and the ID key:** delete after the course ends (after Week 6 and handoff) `[to confirm]`.
- **Anonymised summaries** stay in the repo as part of the project.
- **If a participant asks to be removed:** delete their raw files and summary, remove their ID from insights and findings, and note "Pxx withdrawn" in `insights.md` so the gaps in the IDs make sense.

---

## Product data (principles for the design)

These are starting principles for the product, not research findings. Week 2 research checks them.

- **Each person can see their own share** without seeing everyone else's spending in detail `[brief]`.
- **Personal spending stays personal.** Some people don't want the group to see what they spent on something personal `[ctx §3]`.
- **What the group sees and what stays private** is a research question, not a decision made in advance `[ctx §4]`.
- **Someone treating the group** shouldn't be made to feel awkward by the tool `[ctx §3]`.
