# Design principles

> **Note:** How the product should behave, for choosing between two good design options. How the team works and decides is in [product-principles.md](product-principles.md). How you do research is in [principles.md](../02-research/principles.md).

## Metadata

| Field | Value |
|---|---|
| Document | Design principles |
| Project stage | Week 1 · Context |
| Version | Draft v2 |
| Written | 2026-12-22 |
| Status | `[to confirm]`. Suggested by Claude; the owner asked for general principles |
| History | Split out of product-principles.md on 2026-12-22, where it was v1. Principle 6 was added the same day (see Revised) |
| Users | Friends (owner's decision, 2026-12-19) |
| Evidence | Weak: the brief, desk research and one interview |
| Next review | After P02 and P03 |
| Project sources | `[brief]` = [brief.md](brief.md) · `[ctx §n]` = [project-context.md](project-context.md) · `[P01]` = [P01.md](../02-research/interviews/P01.md) · `[SL0x]` = [social-listening.md](../02-research/desk-research/social-listening.md) · `[W6]` = [cost-splitting-research.md](../02-research/desk-research/cost-splitting-research.md) |
| Outside sources | `[W18]`–`[W21]` and `[W23]`, listed at the end |
| Related | [product-principles.md](product-principles.md) |

---

## The principles

### 1. Life first, product second
People are here for each other, not for us. Ask for as little attention as possible, and make it easy to come back later.
- **Choose:** low effort over completeness.
- **From the project:** easy to use on the go `[brief]`; people forgot to log while chatting `[P01, weak]`.
- **Inspired by:** Calm Technology, on asking for the smallest possible amount of attention `[W20]`.

### 2. Clear enough to trust
People should understand what they see and where it came from, without having to ask.
- **Choose:** explainable over clever.
- **From the project:** transparency `[brief]`; 58% of people paying back after a trip felt they couldn't see what was actually spent `[W6 non-VN]`.
- **Inspired by:** GOV.UK, "Do the hard work to make it simple" `[W19]`.

### 3. Private unless shared for a reason
Show others only what they need, and make it obvious who can see what.
- **Choose:** discretion over exposure.
- **From the project:** each person's privacy `[brief]`, `[ctx §3]`. **Contradiction:** Vietnamese sources ask for more visibility `[SL06, SL13]`.
- **Inspired by:** Privacy by Design, on privacy as the default setting `[W21]`.

### 4. People set the rules
Every group has its own idea of what's right. Support it without judging or imposing ours.
- **Choose:** flexibility over one "correct" way.
- **From the project:** groups differ `[ctx §1]`; one group agreed on unequal shares `[P01, weak]`.
- **Inspired by:** GOV.UK, "Understand context" `[W19]`.

### 5. Easy for everyone, awkward for no one
Work for the least confident person as well as the most organised, and never put anyone on the spot.
- **Choose:** inclusion and tact over efficiency.
- **From the project:** don't embarrass someone who treats the group `[ctx §3]`; asking for money back can feel awkward `[SL01, SL02]`. **Contradiction:** nobody had to chase anyone in P01's group `[P01, weak]`.
- **Inspired by:** GOV.UK, "This is for everyone" `[W19]`; Calm Technology, on respecting social norms `[W20]`.

### 6. People have the final say
Technology can suggest, fill in or remind, but a person decides. Make it clear what was automated, and easy to correct, undo or turn off.
- **Choose:** human control over full automation.
- **From the project:** P01 found location tracking for reminders intrusive, and didn't want AI to read account numbers, but liked the idea of AI scanning receipts `[P01, weak]`.
- **Inspired by:** Google's People + AI Guidebook, on balancing control and automation `[W23]`.

## If principles conflict

- **2 and 3:** people can always see what affects them. Everything else stays private by default. `[to confirm]`
- **1 and 6:** ask for confirmation only when a mistake would affect someone. Let small, easily undone things happen quietly. `[to confirm]`

## To check

- **Principle 6 doesn't decide that the product uses AI.** That depends on the solution form, which is the owner's choice in Week 4. It applies to any automation, such as a calculation or a reminder.
- **Principle 3 is the riskiest.** The brief asks for privacy, but desk research leans towards more visibility. RQ1 in [research-questions.md](../02-research/research-questions.md) covers this.
- **The evidence is thin.** There is one interview so far, and desk research never counts as user evidence.
- **P01's group were colleagues who are also close friends.** Whether that fits the "friends" user group is the owner's call `[to confirm]`.

## Outside sources

All accessed 2026-12-22. `[W0x]` numbering continues from cost-splitting-research.md. W22 is in [product-principles.md](product-principles.md).

| ID | Source | Used for | How it was read |
|---|---|---|---|
| W18 | [NN/g: Crafting Product-Specific Design Principles](https://www.nngroup.com/articles/design-principles/) | The format: take a stand, say why it matters to users, keep the list short | Article |
| W19 | [GOV.UK: Government Design Principles](https://www.gov.uk/guidance/government-design-principles) | Principles 2, 4 and 5 | Full page |
| W20 | [Calm Technology, Amber Case](https://calmtech.com/) | Principles 1 and 5 | Principles section |
| W21 | [Privacy by Design: The 7 Foundational Principles, Ann Cavoukian](https://student.cs.uwaterloo.ca/~cs492/papers/7foundationalprinciples_longer.pdf) | Principle 3 | Search excerpts only: read it before citing |
| W23 | [Google PAIR: People + AI Guidebook, Feedback + Control](https://pair.withgoogle.com/chapter/feedback-controls/) | Principle 6 | Opening and the section on control and automation |

## Revised

_Add a dated section here when research changes these principles. Don't delete earlier versions._

### Revised · 2026-12-22

**Principle 6 added** at the owner's request, about keeping humans in the loop. Reason: `[to confirm]`. A rule for when it conflicts with principle 1 was added too. Principles 1–5 are unchanged.
