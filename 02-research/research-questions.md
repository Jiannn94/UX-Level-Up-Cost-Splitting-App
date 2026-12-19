# Research questions

> **Note:** What you need to learn. Start from section 4 of `01-context/project-context.md`, and add the assumptions from its "Cách mọi người đang làm" table you want to test.

**Version:** v1 · 2026-12-19
**Built from:** [assumptions-map.md](assumptions-map.md) (the revised version) · `[ctx §2]`, `[ctx §4]` · `[brief]`
**Status:** Claude recommended the five focus areas below; the owner kept all five on 2026-12-19.

## Focus: five assumptions that set the scope

These are the assumptions whose answer decides **what the design has to cover**: which stage of the trip, which jobs, and which hard cases. Each one is important (4–5) and has no user evidence yet (evidence 1–2) [assumptions-map.md].

| # | Assumption (IDs from the map) | Why it sets the scope | If it holds | If it fails |
|---|---|---|---|---|
| F1 | People want to keep some of their spending private from the group (P4), and members don't fully trust the bookkeeper's numbers (U8) | Decides whether job J4 (privacy) stays in scope, and what "private" means | Privacy stays a core constraint | Visibility and trust replace privacy as the constraint; the brief's wording needs a decision in Week 3 |
| F2 | The hardest part of settling is asking for the money and waiting for it, not the maths (P3, P11) | Decides which part of settling the design focuses on | Focus on asking, reminding and waiting | Focus on the calculation or on the transfer itself (P6) |
| F3 | People don't record costs as they happen (P1), and others besides the bookkeeper would do it (S1, S2) | Decides whether logging during the trip is in scope, and for whom | Logging on the go, by everyone, is in scope | Logging stays with one person, or happens after the trip |
| F4 | One or two people pay up front and are paid back later (U1), rather than the group pooling money first (U10) | Decides what has to be tracked: debts between people, or one shared pot | Track who owes whom | Track a pot: what went in, what came out and what's left |
| F5 | Friends split equally by default, but some quietly want to pay only for what they used (U3, U4, P5) | Decides how much splitting detail is needed, and which hard cases matter (by dish, late arrivals) | A simple equal split is enough, with exceptions | Splitting by use or by dish moves into scope |

**Left out of the five, and why:**
- **B1, recruiting:** needs a screener, not a research question. It's still the first thing to sort out.
- **S3, switching away from Zalo and bank transfers:** shapes the solution's form, which waits for Week 4. RQ3 covers which tools people use and drop.
- **P6, from final numbers to transfers:** included under RQ2.

## Questions

These are research questions: what you need to learn. They aren't interview questions yet. In interviews, ask about the last trip, not opinions [principles.md].

**RQ1. Visibility and privacy (F1)**
What do friends on a trip want the whole group to see, and what, if anything, do they want to keep to themselves?
- Which kinds of information feel sensitive: a single cost, a person's total, their budget, or what they can afford? `[SL08]`
- How much do members trust the numbers the bookkeeper produces, and what makes them trust or doubt them? `[W6, SL06]`
- From `[ctx §4]`: Họ muốn cả nhóm thấy gì, và muốn giữ kín gì?

**RQ2. Settling up (F2)**
What makes settling up hard: working out the amounts, asking for the money, waiting for it, or making the transfer?
- Who works out the amounts, and how long does it take? `[ctx §4]`
- How does the person who paid ask for the money back, how long does repayment take, and what happens when someone doesn't pay in full? `[W16, SL01]`
- What leaves the group unhappy with the result? `[ctx §4]`

**RQ3. Recording costs (F3)**
When, how and by whom are costs recorded during a trip, and which ones get forgotten?
- Does only the bookkeeper record costs, or do others too? Why? `[C01 S12, C02 S3]`
- Which costs get forgotten: small ones, cash, late at night, ones paid by someone else? `[brief]`
- Which tools or methods has the group tried and dropped, and why? `[ctx §4]`

**RQ4. How money moves (F4)**
How does money move on a friends' trip, and how does that shape what has to be tracked?
- Who pays up front, and how is that decided? `[ctx §1]`
- Has the group ever pooled money before a trip? Who held it, and how did it end? `[SL05, W3]`
- Do groups mix the two, such as a pot for planned costs and up-front payments for the rest? `[C03 S5]`

**RQ5. Deciding how to split (F5)**
How do friend groups decide how to split a cost, and when does a split feel unfair?
- Who actually decides how to split, and are the others asked? `[ctx §4]`
- Which costs are split equally, and which by who took part or what they ordered? `[ctx §1]`
- When someone thought a split was unfair, did they say so, or stay quiet and pay? `[W9, SL05]`
- What makes splitting relaxed in one group and tense in another? `[ctx §4]`

## Assumptions to test

With 2–3 interviews, anything backed by one person is **weak** [CLAUDE.md]. Record contradictions between participants; don't average them out.

| Assumption | How I'll check it |
|---|---|
| **P4** People want to keep some spending private | RQ1. Ask for a real time someone saw, or asked about, what they spent (CR Q3, SL Q5). **Supports:** someone hid, or wanted to hide, a cost, a total or their budget. **Against:** people describe wanting to see every cost. |
| **U8** Members don't fully trust the bookkeeper's numbers | RQ1. Ask members whether they checked or doubted the final numbers, and ask the bookkeeper whether they sensed it. **Supports:** checking, doubts or asking for proof. **Against:** members accepted the numbers without looking. |
| **P3** Asking for money back is the hardest part | RQ2. Ask the person who paid how they asked, and how it felt (SL Q1). **Supports:** delaying, softening the message, or letting money go rather than ask. **Against:** asking was routine; the effort was in the calculation. |
| **P11** Friends pay back later than expected | RQ2. Ask how long until everyone had paid, and who reminded them. **Supports:** several days, several reminders, or money never repaid. **Against:** everyone paid within a day without being asked. |
| **P1** Costs aren't recorded as they happen | RQ3. Walk through when each cost was noted, by whom and how (CR Q2). **Supports:** recorded later from memory, or costs forgotten. **Against:** recorded at the time. |
| **S1, S2** Others besides the bookkeeper would log costs on the go | RQ3. Ask who added costs on their last trip, and why the others didn't (CR Q4). Interviews only show past behaviour; confirm in the Week 6 test. **Supports:** several people added costs. **Against:** only one person ever did. |
| **U1** One or two people pay up front | RQ4. Ask who paid for each big cost on the last trip (SL Q1). **Supports:** one or two names come up repeatedly. **Against:** payments spread across everyone, or a pot was used. |
| **U10** Groups pool money before the trip | RQ4. Ask whether money was collected before or during the trip (SL Q6). **Supports:** money collected into one account or a MoMo Quỹ. **Against:** never pooled. |
| **U3, P5** Friends split equally, and equal splits of unequal use cause conflict | RQ5. Ask about the last meal or activity where people used different things (CR Q5, SL Q2). **Supports:** split equally, with someone unhappy about it. **Against:** split equally with no complaint, or split by use without fuss. |
| **U4** Some want to pay exactly, but stay quiet | RQ5. Ask whether they ever thought a split was unfair and didn't say so. **Supports:** stayed quiet, or overpaid to avoid an argument. **Against:** spoke up, or didn't mind. |

## Participants

To answer these questions, the 2–3 interviews need `[README §4]`:
- At least one **bookkeeper** and one **regular member**, ideally from the same trip, so RQ1 and RQ2 hear both sides.
- A **friends' trip** in the last few months, so they remember details `[ctx §4]`.
- If possible, one group that **pooled money** before the trip, for RQ4.
