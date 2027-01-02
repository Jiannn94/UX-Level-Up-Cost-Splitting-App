# Project context for Claude

> **Note:** Claude reads this at the start of every session. Keep it short and current: stale context gives stale answers.

## Project
A 6-week UX course project: helping a group split shared costs on a trip (logging expenses on the go, splitting fairly, settling fast, keeping each person's spending private).

## Users
Friends (owner's decision, 2026-12-19). Reason: [to confirm]. Proto-personas: `02-research/desk-research/proto-personas.md`.

## Current week
Week 3: Define

## Folder map
- `01-context/` brief, context, product draft, data rules
- `02-research/` interviews (P01…) and insights
- `03-define/` persona, journey map, opportunities, problem brief
- `04-ideate/` solutions, sketches, decision, user flow
- `05-prototype/` browser prototype + design system + rules
- `06-test/` audit, test sessions (T01…), findings, changes
- `Knowledge hub/` the live site's pages, shared style and build script (root `index.html` only redirects here)
- `handoff/` package for whoever builds the product

## Rules

### 1. Stage gates
- Work only in the current week's folder unless told otherwise.
- Before starting a stage, read the previous stage's main file (e.g. `problem-brief.md` before ideating, `user-flow.md` before prototyping).
- A stage is done when its **Done when** line in `README.md` is met. Flag gaps before moving on.
- Don't design solutions during research or define. Park early ideas in `04-ideate/solutions.md` → "Parked ideas".

### 2. Evidence
- Cite every claim: `[P0x]` interviews, `[T0x]` tests, `[brief]` / `[ctx §n]` course material, `[C0x]` competitor teardowns (`02-research/desk-research/competitor-research/competitors/`), `[W0x]` other web sources (listed in the file that cites them).
- `[C0x]` and `[W0x]` are desk research: they can raise questions, but never count as user evidence for an insight.
- No source → mark `[to confirm]`, never state it as fact.
- One participant only → label the insight **weak**.
- Record contradictions between participants; don't average them out.
- Never invent quotes, participants, numbers or test results.
- Search the insights before planning new research. Add or merge insights only by following `02-research/insights/hub-rules.md`.

### 3. Decisions belong to the owner
- Don't decide these alone: user group, scope, solution form, chosen concept, rounding rules, foreign currency.
- Offer options with trade-offs and a recommendation; leave the item `[to confirm]` until the owner picks.
- Record each decision and its reason in that stage's decision file (`decision.md`, `problem-brief.md`).

### 4. File conventions
- Keep each file's `> Note:` and heading structure.
- Don't overwrite earlier thinking: add `## Revised · YYYY-MM-DD`.
- One step = one file.
- End of each week: update **Progress** in `README.md` and **Current week** here.
- Docs in English; Vietnamese only for user-facing copy and direct quotes. Money format: `150.000đ`.

### 5. Data and AI
- Follow `01-context/data-rules.md`.
- Never write real names, phone numbers or bank details outside `**/raw/`. Never read raw files into the conversation unless asked.
- Before writing a file, check which sources it relies on. If a source is empty (e.g. no interviews yet), say so instead of filling the gap.
- When reviewing, trace work back to the previous stage (persona → insights, flow → chosen opportunity).
- Keep changes small and say which files changed.

### 6. Prototype
- Build only the screens listed in `04-ideate/user-flow.md`; follow `05-prototype/rules.md`.
- Use only tokens from `design-system.md`; add new tokens there first.
- Mobile-first (≈375px), fake data only.
- When fixing test findings, name the layer (flow / content / UI / concept) and fix that layer, not just the surface.
