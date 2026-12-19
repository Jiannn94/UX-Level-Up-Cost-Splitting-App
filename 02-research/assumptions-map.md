# Assumptions map

> **Note:** The beliefs this project is resting on, about users, the problem, the solution and the project itself, ranked by how much they matter and how little evidence backs them. The top-ranked ones become what the Week 2 interviews must test first. Based on the [assumptions-map template](https://github.com/vannguyen2910/ai-design-workflow-template/blob/main/toolkit/project-template/work/assumptions-map.md) (Discover stage). No interviews have been done yet, so **no assumption here has user evidence**.

**Version:** v1 · 2026-12-19
**User group:** friends (owner's decision, 2026-12-19)
**Built from:** [product-draft.md](../01-context/product-draft.md) (A1–A14) · [competitor-research.md](desk-research/competitor-research/competitor-research.md) (`[C0x]`, gaps G1–G4) · [social-listening.md](desk-research/social-listening.md) (`[SL0x]`) · [proto-personas.md](desk-research/proto-personas.md) (`[W0x]`) · `[brief]`, `[ctx §n]`
**Not used:** [interviews/P01.md](interviews/P01.md) is still an empty template.

## When to use

Now: the project has plenty of opinions from the brief and desk research, but no facts from users, and the interviews are about to start.

## How

1. Each assumption is one sentence starting "We believe that…".
2. Each belongs to one group: **Users**, **Problem**, **Solution** or **Business**.
3. Each gets two scores:
   - **Importance (1–5):** how much the project would change if it's wrong.
   - **Evidence (1–5):** how much evidence backs it today.
4. The ones that matter most and have least evidence (importance 4–5, evidence 1–2) are tested first.

### Scales

The template doesn't define the ends of the scales, so these are this project's definitions.

| Score | Importance: if this is wrong… | Evidence: what backs it today |
|---|---|---|
| 5 | the core job or a brief constraint changes | several interviews plus observed behaviour or a test |
| 4 | a main part of the design changes | several interviews agree |
| 3 | one hard case or detail changes | one interview (**weak**) |
| 2 | something minor changes | desk research only: several sources agree, or Vietnamese sources with a contradiction |
| 1 | almost nothing changes | no source, a single non-Vietnam source, or only the brief or context saying so |

**Why evidence stops at 2:** desk research `[C0x, W0x, SL0x]` can raise questions but never counts as user evidence. Scores of 3 and above are reserved for interviews `P0x`.

**Who set the scores:** Claude proposed them from the sources below. They are judgements, so adjust them where you disagree. Only the ranking matters, not the exact numbers.

## Output

"Test with" points to the existing question lists: **CR Q1–5** = *Questions for user research* in competitor-research.md, **SL Q1–6** = the same section in social-listening.md. "Links" gives the related assumption from product-draft.md (A) or gap from competitor research (G).

### Users

| # | Assumption | Group | Importance (1-5) | Evidence (1-5) | Test with | Links |
|---|---|---|---|---|---|---|
| U1 | We believe that on a friends' trip, one or two people pay up front and the rest pay them back later `[ctx §1, SL01, SL02, W3]` | Users | 5 | 2 | Interview: last trip walkthrough, SL Q1 | A1 |
| U2 | We believe that the bookkeeper often takes on the role reluctantly `[W6 non-VN]` | Users | 3 | 1 | Interview: "How did you end up holding the money?" | A13 |
| U3 | We believe that close friends prefer to split equally and let small differences slide `[ctx §1, SL02, SL03]`. Contradicted by an equal split that ended a friendship `[SL05]` | Users | 4 | 2 | Interview: CR Q5, SL Q2 | A10, A11 |
| U4 | We believe that some members want to pay exactly for what they used, but stay quiet so they don't look stingy `[W2, SL08, W9 non-VN]` | Users | 4 | 1 | Interview: "Was there a split you thought was unfair but didn't mention?" | A14 |
| U5 | We believe that the bookkeeper would rather the request for money didn't come from them personally (proto-persona inference). Contradicted: with close friends, an app request can feel cold `[W8 non-VN]` | Users | 3 | 1 | Interview: "How did you remind people, and how did it feel?" | A13 |
| U6 | We believe that members want to see their own running total during the trip `[W6 non-VN]` | Users | 3 | 1 | Interview: "Did you know how much you'd spent before the trip ended?" | J4 |
| U7 | We believe that language matters: some friends won't use a money app that isn't in Vietnamese `[C02 S1]` | Users | 2 | 1 | Interview: CR Q4 | G4 |

### Problem

| # | Assumption | Group | Importance (1-5) | Evidence (1-5) | Test with | Links |
|---|---|---|---|---|---|---|
| P1 | We believe that people rarely record costs as they happen, and small ones get forgotten `[brief]`. Some groups do log in phone notes `[SL05, SL06]` | Problem | 5 | 2 | Interview: CR Q2 | A2 |
| P2 | We believe that working out who owes whom at the end takes a long time and causes disagreements `[brief, SL06, W6 non-VN]` | Problem | 5 | 2 | Interview: CR Q1, SL Q3 | A3 |
| P3 | We believe that the hardest part of settling is the social cost of asking for money back, more than the maths `[SL01, SL02, SL05, W6 non-VN]` | Problem | 5 | 2 | Interview: SL Q1 | A11, A13 |
| P4 | We believe that people want to keep some of their own spending private from the group `[brief]`. Contradicted: Vietnamese sources ask for **more** visibility of shared costs `[SL06, SL13]` | Problem | 5 | 1 | Interview: CR Q3, SL Q5 | A12, G1 |
| P5 | We believe that splitting equally when people used different things causes the most conflict `[SL05, SL11, SL13]` | Problem | 4 | 2 | Interview: SL Q2 | A10, G3 |
| P6 | We believe that going from the final numbers to the actual transfers is a pain point `[C01 S8, C02 S9]`. Vietnamese sources suggest the transfer is easy and the asking is hard `[SL01, SL02]` | Problem | 4 | 1 | Interview: CR Q1 | A8, G2 |
| P7 | We believe that settling only at the end of the trip leads to more mistakes and disputes than settling daily `[SL06]` | Problem | 3 | 1 | Interview: SL Q3 | A3 |
| P8 | We believe that splitting by dish happens often enough on trips to be worth solving `[ctx §3]`. No source measures how often | Problem | 3 | 1 | Interview: CR Q5 | G3 |
| P9 | We believe that arriving late or leaving early happens on friends' trips and is handled unfairly today `[ctx §3]` | Problem | 3 | 1 | Interview: "Did anyone miss part of the trip? How was it split?" | — |
| P10 | We believe that someone treating the group is common, and can be awkward to record `[ctx §3, SL03, SL04, SL12]` | Problem | 2 | 1 | Interview: SL Q4 | — |

### Solution

These are beliefs that *any* solution would rely on, not design ideas. Ideas wait until Week 4.

| # | Assumption | Group | Importance (1-5) | Evidence (1-5) | Test with | Links |
|---|---|---|---|---|---|---|
| S1 | We believe that members other than the bookkeeper are willing to log costs themselves. Today, apps and spreadsheets often rely on one person `[C01 S12, C02 S3, C04 S4]` | Solution | 5 | 1 | Interview: CR Q2, CR Q4 (past behaviour only); Week 6 test | A5 |
| S2 | We believe that people will log a cost on their phone at the moment they pay, even late at night `[brief]` | Solution | 5 | 1 | Interview: CR Q2 (past behaviour only); Week 6 test | A2 |
| S3 | We believe that friend groups would try something new instead of staying with bank transfers and the Zalo group chat `[SL01, SL02]` | Solution | 5 | 1 | Interview: CR Q4 | A4, A7 |
| S4 | We believe that settling will happen by bank transfer, so a solution has to work alongside banking apps and MoMo rather than replace them `[SL01, SL02, SL04, SL09, C03 S1]` | Solution | 4 | 2 | Interview: CR Q1 | A8, G2 |
| S5 | We believe that splitting apps such as Splitwise and Tricount are rarely used by Vietnamese friend groups. Only one of 13 social-listening sources mentions an app `[SL05]`, and neither app lists Vietnamese `[C01 S10, C02 S10]` | Solution | 3 | 1 | Interview: CR Q4 | A7 |

### Business

For a course project, "business" means whether the project is viable.

| # | Assumption | Group | Importance (1-5) | Evidence (1-5) | Test with | Links |
|---|---|---|---|---|---|---|
| B1 | We believe that we can recruit 2–3 friends who went on a group trip recently, including at least one bookkeeper `[README §4]`. Gen Z may travel more with family than friends `[W5]` | Business | 5 | 1 | Recruiting: screener question "When was your last trip with friends, and who held the money?" | — |
| B2 | We believe that free tools (Tricount, MoMo Quỹ, a spreadsheet) aren't good enough for many groups, so there's room for something better `[C02 S7, C03 S9, C04 S1]` | Business | 4 | 1 | Interview: CR Q4, SL Q6 | A9, G1–G4 |

## Test first

These score importance 4–5 and evidence 1–2. They need to be covered in the interview guide.

| Priority | # | Why first |
|---|---|---|
| 1 | B1 | No interviews happen without the right participants |
| 2 | P4 | Privacy is a brief constraint `[brief]`, but the only Vietnamese sources point the other way `[SL06, SL13]` |
| 3 | P3 | If asking is the real pain, the problem is social rather than about calculation, and that reshapes the brief |
| 4 | S3 | If groups won't move away from transfers and Zalo, the solution has to fit inside them |
| 5 | S1, S2 | The core job assumes everyone logs costs as they happen `[brief]`, but nothing shows people do |
| 6 | U3, U4, P5 | Equal vs exact splitting: the sources contradict each other, and it may be the core tension between the two proto-personas |
| 7 | P6 | Decides whether settling up (G2) is worth solving at all |

**Interviews can't fully test S1 and S2.** They only show what people did before. Whether people *would* log as they go needs a test of the prototype in Week 6.

### By score

Grouping by the two scores. The template names only the top-right corner, so the other labels are mine.

| | Evidence 1 | Evidence 2 |
|---|---|---|
| **Importance 5** | P4, S1, S2, S3, B1 (test first) | U1, P1, P2, P3 (test first, likely true) |
| **Importance 4** | U4, P6, B2 (test first) | U3, P5, S4 (check) |
| **Importance 3** | U2, U5, U6, P7, P8, P9, S5 (ask if time allows) | — |
| **Importance 1–2** | U7, P10 (park) | — |

## Contradictions to keep

Record these as they are. Interviews should hear both sides, not pick one in advance.

- **Visibility:** the brief wants privacy `[brief]`; Vietnamese sources want more visibility, and asking for proof caused offence `[SL06, SL13]` (P4).
- **Equal split:** keeps friendships going `[SL03]` vs caused a falling-out `[SL05]` (U3, P5).
- **Asking through an app:** might take the pressure off the bookkeeper (inference) vs feels cold with close friends `[W8 non-VN]` (U5).
- **Recording costs:** phone notes worked for one group `[SL05]` and failed another `[SL06]` (P1).

## Next steps

- Turn the **Test first** rows into [research-questions.md](research-questions.md) → "Assumptions to test", and into questions in [interview-guide.md](interview-guide.md).
- After each interview, update the **Evidence** score and cite `P0x`. Don't change v1: add `## Revised · YYYY-MM-DD`.

## Revised · 2026-12-19

This revision checks v1 against all four desk-research files, including the new [cost-splitting-research.md](desk-research/cost-splitting-research.md) (`[W13]`–`[W17]`, plus more detail on `[W6]` and `[W8]`). v1 above stays as it was. No interviews have been done yet, so evidence still can't go above 2.

**What changed overall:**
- **Visibility and trust matter more than v1 said.** Members who paid back after a trip felt they couldn't see what was actually spent (58%), and some said the bookkeeper overcharged them (45%) `[W6 non-VN]`. With the Vietnamese sources `[SL06, SL13]`, this makes privacy (P4) more contested.
- **The bookkeeper's cost is now clearer:** repaying a friend feels fine, but the friend who paid gets no such boost `[W14 non-VN]`. Repayment also takes about 12 days against the 3 people expect `[W16 non-VN]`.
- **Treating isn't only a problem.** With a best friend, paying for both can feel better than splitting `[W15 non-VN]`. That raises treating from "park" to "ask if time allows".
- **Some things v1 missed.** Pooling money before the trip appears in three sources `[SL05, W3, C03 S9]`. Even splits may make people spend more `[W13 non-VN]`.
- **Still not from Vietnam:** everything new in cost-splitting-research.md is from the US, Singapore or not stated, and every industry report was commissioned by a company that sells a payment product.

### Changes to v1 rows

| # | What changed | Importance | Evidence | Why |
|---|---|---|---|---|
| U3 | Note added: people often pay more than their share to avoid an argument `[W9 non-VN, W17 non-VN, weak]` | 4 (same) | 2 (same) | Supports "let small differences slide", but doesn't settle the contradiction with `[SL05]` |
| U4 | Wording: "…but stay quiet or overpay so they don't look stingy" | 4 (same) | 1 → **2** | Several sources now agree: `[W2, SL08]` in Vietnam, plus `[W9, W13, W17]` elsewhere. W13 also suggests the careful spender's worry is reasonable: with an even split, others order more |
| U5 | Note added: reminding is one of the two hardest parts of a group payment (28%) `[W16 non-VN]` | 3 (same) | 1 (same) | Reminders being hard is better supported. Whether the request should come from someone else is still only an inference, contradicted by `[W8]` |
| U6 | Note added: travellers had no real-time view of group spending (30%) and couldn't see what was spent (58%) `[W6 non-VN]` | 3 (same) | 1 (same) | Both figures are from one non-Vietnam survey, and they're about the group's spending, not your own total |
| P3 | Sources added: `[W16, W9]` | 5 (same) | 2 (same) | More non-Vietnam support. The Vietnamese evidence is still forums and articles |
| P4 | Contradiction strengthened: members want to *see* what was spent `[W6 non-VN]`. Social listening hints that privacy may be about what each person can afford, not about single costs `[SL08]` | 5 (same) | 1 (same) | Every source found points to more visibility, not less. This is now the riskiest assumption |
| P5 | Source added: `[W13 non-VN]` | 4 (same) | 2 (same) | An experiment, but in restaurants, not trips |
| P10 | Wording: "…is common, and can feel good or awkward depending on the group" | 2 → **3** | 1 → **2** | `[SL03, SL04, SL12]` and `[W15]` agree that treating happens. W15 suggests a tool shouldn't push every cost into a split |
| B1 | Note added: a search snippet says 41% of Southeast Asian travellers travel with friends `[cost-splitting-research, Grab, unconfirmed]` | 5 (same) | 1 (same) | Not read, so it can't offset `[W5]` |

### New assumptions

| # | Assumption | Group | Importance (1-5) | Evidence (1-5) | Test with | Links |
|---|---|---|---|---|---|---|
| U8 | We believe that members don't fully trust the bookkeeper's numbers, even when nobody says so `[W6 non-VN: 45% felt overcharged; SL06; W12 non-VN]` | Users | 4 | 2 | Interview: "Did anyone doubt the final numbers? Did the bookkeeper sense it?" | A10, A11 |
| U9 | We believe that the bookkeeper carries a cost the rest of the group doesn't notice: money, time and goodwill `[W14 non-VN, W6 non-VN, SL05]` | Users | 4 | 2 | Interview, bookkeeper: "What did holding the money cost you?" Member: "What do you think it cost them?" | A13 |
| U10 | We believe that some friend groups pool money into one person's account before the trip, instead of paying up front and settling after `[SL05, W3, C03 S9]` | Users | 4 | 2 | Interview: SL Q6 | A1, A9 |
| P11 | We believe that friends pay back much later than the payer expects, and some never pay back in full `[W16 non-VN, W7 non-VN, SL02, SL09]` | Problem | 4 | 2 | Interview: "How long until everyone had paid you back? Who reminded them?" | A3 |
| P12 | We believe that when costs are split evenly, some people spend more because the extra is shared `[W13 non-VN]` | Problem | 3 | 1 | Interview: "Did anyone order more because it was all being split anyway?" | A10, G3 |

**U10 may change U1.** If pooling is common, "one or two people pay up front" isn't the only pattern. Ask about both, and don't assume either.

### Test first (revised)

| Priority | # | Why first |
|---|---|---|
| 1 | B1 | No interviews happen without the right participants |
| 2 | P4, U8 | **Privacy vs visibility and trust.** The brief asks for privacy `[brief]`, but every source found points to people wanting to see more `[SL06, SL13, W6]`. Find out *what* people would keep private, if anything |
| 3 | P3, P11 | Asking and waiting: the pain may be social and slow, not about calculation |
| 4 | S3 | If groups won't move away from transfers and Zalo, the solution has to fit inside them |
| 5 | S1, S2 | The core job assumes everyone logs costs as they happen `[brief]`, but nothing shows people do |
| 6 | U3, U4, P5 | Equal vs exact splitting: the sources still contradict each other |
| 7 | U9, U10 | Who carries the load, and whether pooling replaces paying up front |
| 8 | P6 | Decides whether settling up (G2) is worth solving at all |

### By score (revised)

| | Evidence 1 | Evidence 2 |
|---|---|---|
| **Importance 5** | P4, S1, S2, S3, B1 (test first) | U1, P1, P2, P3 (test first, likely true) |
| **Importance 4** | P6, B2 (test first) | U3, U4, U8, U9, U10, P5, P11, S4 (check) |
| **Importance 3** | U2, U5, U6, P7, P8, P9, P12, S5 (ask if time allows) | P10 (ask if time allows) |
| **Importance 1–2** | U7 (park) | — |

### Contradictions added

- **Bookkeeper vs members:** the bookkeeper feels the burden `[W6, W14]`, while members suspect overcharging `[W6]`. Both sides may be unhappy for different reasons (U8, U9).
- **Treating:** can feel good with a best friend `[W15]` vs people skipping get-togethers to avoid being expected to treat `[SL12]` (P10).

### For the owner to decide

The brief lists privacy as a constraint `[brief]`, and no desk source supports it so far. This doesn't change the brief. But if interviews also find people want more visibility, you'll need to decide in Week 3 how to word the privacy constraint in the problem brief.
