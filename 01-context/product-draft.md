# Product draft

> **Note:** Your first draft of the product. Expect it to be wrong. Keep this version and add a dated "Revised" section later, so you can show how your thinking moved.

**Version:** Draft v1 · 2026-12-12
**Sources:** `[brief]` = [brief.md](brief.md) · `[ctx §n]` = section n of [project-context.md](project-context.md)
**Markers:** `[to confirm]` = a decision or assumption not yet made or checked. Nothing in this draft comes from research yet.

---

## User group

**Decision:** _[to confirm]_

The brief leaves this choice to you `[brief]`. The context describes how each group tends to behave, as a starting point to check `[ctx §1]`:

| Group | How they tend to handle money (to check) `[ctx §1]` | Possible design implication (my inference, not sourced) |
|---|---|---|
| Close friends | May let small differences (tens of thousands of đồng) slide | Exact splitting may feel petty; low friction matters more |
| Colleagues | Usually want things clear | Accuracy and a transparent record matter most |
| Family | One person may pay for everyone and not want to keep count | Tracking may feel awkward; it must not embarrass whoever is paying |

The same way of splitting can suit one group and annoy another `[ctx §1]`, so the choice of group shapes the whole design.

**Why this group:** _[to confirm]: your reason, e.g. who you can interview, or which group feels the problem most._

---

## Main job

**Core job** (from the problem statement `[brief]`):

> When a group trip has several people paying up front for shared costs, the group wants to record each expense as it happens, split it transparently and settle debts quickly, so they don't have to do long calculations or argue at the end and the trip stays enjoyable.

**Supporting jobs** (from the brief's scenarios `[brief]`):

| # | When… | They want to… | So that… |
|---|---|---|---|
| J1 | someone pays for a taxi at midnight | log it in a few seconds | they don't forget it |
| J2 | the group eats together but each person orders different dishes | split the bill by dish (the bookkeeper does this) | nobody pays for someone else's food |
| J3 | they get home after the trip | see who owes whom and settle with one transfer each (the bookkeeper does this) | the group doesn't have to message back and forth many times |
| J4 | someone doesn't want the whole group to see all their spending | see their own share without exposing anyone else's | their privacy is kept |

**Kinds of expense to support** `[ctx §1]`:
- **Shared by everyone:** accommodation, car rental, fuel, tolls.
- **Split among the people who took part:** sightseeing tickets for only some people, a taxi for only those who rode in it.
- **Split by item:** meals where each person orders differently.

---

## Rough solution idea

**Form:** _[to confirm] after Week 2 research._ The brief allows an app, a feature, a process or another approach, as long as you can explain why `[brief]`.

**Constraints the solution must meet** `[brief]`:
- Simple.
- Easy to use while on the move.
- Keeps each person's information private.

**Directions to consider**, drawn from what people do today `[ctx §2]`. None has been chosen.

| Direction | Builds on | Possible strength | Possible weakness |
|---|---|---|---|
| Something inside the group chat | Posting expenses in the chat | Nothing new to install | Messages get buried; hard to total up |
| A shared, structured log | One person's notes or spreadsheet | Flexible splitting | One person enters everything; others can't see it |
| A dedicated splitting app | Existing expense-splitting apps | Built-in splitting and settling | Everyone has to install it and sign up |
| A feature inside a bank or e-wallet app | Bill-splitting in those apps | Transfer money at the moment of settling | Little support for logging during the trip |

---

## Assumptions to check

These are questions for Week 2. None of them has been confirmed.

**Who and when**
- A1. Only one or two people pay at the counter; the rest pay back later `[ctx §1]`.
- A2. People rarely record expenses as they happen `[brief]`. To find out: when do they record, how, and when do they forget? `[ctx §4]`
- A3. Working out who owes whom at the end takes a long time and causes disagreements `[brief]`. To find out: who did it on their last trip, and how long it took `[ctx §4]`.

**Current methods** `[ctx §2]`
- A4. Group chat: how does the bookkeeper find past expenses again?
- A5. Notes or spreadsheet: who enters the data, and when?
- A6. Remembering and tallying at the end: up to what group size does this still work? `[to confirm]`
- A7. Existing apps: why did people try one and then stop? `[to confirm]`
- A8. Bank or e-wallet splitting: is it available, and does anyone use it? `[to confirm]`
- A9. There are at least two other methods not listed above. Research should find them `[ctx §2]`.

**Group dynamics** `[ctx §4]`
- A10. Who actually decides how to split, and are the others asked?
- A11. What makes one group's splitting relaxed and another's tense?
- A12. What do people want the whole group to see, and what do they want to keep private?

**Hard cases**: which of these are worth solving? `[ctx §3]`
- Splitting by dish, including service charge or tax.
- Someone arriving late or leaving early (they shouldn't pay for a night they didn't stay).
- Many small payments that are easy to forget.
- Debts that go round in a loop (A→B→C→A) and should be netted off.
- Odd amounts left over: round them or not, and who decides?
- Foreign currency: in or out of scope is your call `[to confirm]`.
- Privacy for personal spending.
- Someone treating the group on purpose: the tool shouldn't make them feel awkward.

---

## Revised

_Add a dated section here when research changes this draft. Don't delete v1._

## Revised · 2026-12-19

**User group: friends.** Decided by the owner on 2026-12-19.

**Why this group:** _[to confirm]: your reason._

**What changed:**
- The user-group decision above is no longer `[to confirm]`. The friends row of the table is now the focus; colleagues and family are out of scope for now.
- Two proto-personas, the bookkeeper and the careful spender, are in [proto-personas.md](../02-research/desk-research/proto-personas.md). They come from desk research `[W0x]`, not interviews, so they are hypotheses for Week 2.
- New questions raised by that desk research, to add to the Week 2 assumptions:
  - A13. The bookkeeper often takes the role reluctantly and finds reminders the hardest part `[W6]`. Is this true for Vietnamese friend groups?
  - A14. Wanting an exact split may itself make the group uncomfortable `[W2, W9]`. How do friend groups handle this?
- Desk research suggests Vietnamese Gen Z travel more with partners and family than with friends `[W5]`. Recruiting people with a recent friend trip may take longer `[to confirm]`.
