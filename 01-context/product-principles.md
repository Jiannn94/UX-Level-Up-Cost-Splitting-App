# Product principles

> **Note:** How we, the team behind the product, work and decide. How the product itself should behave is in [design-principles.md](design-principles.md). How you do research is in [principles.md](../02-research/principles.md).

## Metadata

| Field | Value |
|---|---|
| Document | Product principles |
| Project stage | Week 1 · Context |
| Version | Draft v4 |
| Written | 2026-12-22 |
| Status | `[to confirm]`. Suggested by Claude; the owner asked for an organisation focus |
| History | Was v2 in this file until 2026-12-22, when the earlier v1 became design-principles.md. Principle 3 was replaced twice, and 6 and 7 added, the same day (see Revised) |
| Who "we" is | A one-person course project today, and whoever builds the product after handoff |
| Evidence | Based on the brief and context. The "Day to day" and "We don't" lines are Claude's suggestions, not research findings |
| Next review | After P02 and P03 |
| Project sources | `[brief]` = [brief.md](brief.md) · `[ctx §n]` = [project-context.md](project-context.md) |
| Outside source | `[W22]`, listed at the end |
| Related | [design-principles.md](design-principles.md) · [data-rules.md](data-rules.md) |

**Written to meet five criteria** `[W22]`: shape goals, match business requirements, drive the culture, be easy to understand, be adopted.

---

## What we want to achieve

Help groups enjoy their time together, by making the shared admin quick, clear and private. *(Drawn from the problem statement `[brief]`; wording `[to confirm]`)*

## The principles

### 1. Give people their time back
We succeed when people get done and get back to each other.
- **Day to day:** before adding anything, we ask what we can remove.
- **We don't:** compete for attention, or count time spent with us as success.

### 2. Show our working
We earn trust by explaining ourselves, to the people we serve and to each other.
- **Day to day:** we write down each decision with its reason and its source.
- **We don't:** say "trust us", or hide what we're unsure about.

### 3. AI drafts, people decide
A person always reviews what AI produces before we use it, share it or act on it.
- **Day to day:** we check AI results against the original source, correct them, and put a person's name to the final call.
- **We don't:** pass on AI results unread, or treat a confident answer as a correct one.

### 4. Learn before we decide
People already have their own ways of doing things. We start there, not with our opinions.
- **Day to day:** we ask what really happened last time, and change our minds when the evidence does.
- **We don't:** let the most confident voice win, or tell people the "right" way to do things.

### 5. Leave no one out
If it only works for the most organised person, it isn't finished.
- **Day to day:** we check our work with the least confident person, and look for moments that could embarrass someone.
- **We don't:** design for experts and expect everyone else to catch up.

### 6. Start small, improve often
We share early, learn from it, then make it better.
- **Day to day:** we show rough work to real people, fix what matters most, and go again.
- **We don't:** wait until it's perfect, or treat the first version as the last.

### 7. Protect what people share with us
We handle people's information with care, in research as well as in the product.
- **Day to day:** we ask for the least we need, say who will see it, and delete it when we're done.
- **We don't:** collect things just in case.

## How they match our goals

There is no real organisation behind this project, so the brief stands in for business requirements.

| Principle | Requirement it serves | Question to ask in reviews |
|---|---|---|
| 1. Give people their time back | Simple and easy to use on the go `[brief]` | What did we remove? |
| 2. Show our working | Transparent splitting `[brief]` | Could someone explain this without us? |
| 3. AI drafts, people decide | AI helps with the prototype audit, and you explain your own choices `[brief]` | Who reviewed this, and what did they check it against? |
| 4. Learn before we decide | Explain why you chose your approach `[brief]` | What evidence is this based on? |
| 5. Leave no one out | Groups differ `[ctx §1]`; don't make someone who treats feel awkward `[ctx §3]` | Who would struggle, or feel awkward? |
| 6. Start small, improve often | Test with real people and fix the right layer `[brief]` | What did we learn, and what changed because of it? |
| 7. Protect what people share with us | Each person's privacy `[brief]`; [data-rules.md](data-rules.md) | Do we need this, and who sees it? |

Wider business goals, such as growth or revenue: `[to confirm]`, none are set.

## How we use them

Proposed habits, `[to confirm]`:
- **Choosing a concept (Week 4):** name the principle that tipped the decision in [decision.md](../04-ideate/decision.md).
- **Reviewing the prototype (Weeks 5–6):** ask the questions in the table above.
- **End of each week:** note one decision a principle changed. If a principle never changes anything, rewrite or drop it.
- **Handoff:** include them, so the next team knows how decisions were made.

## If principles conflict

- **3 and 6:** we share rough work early, but a person reviews anything AI made first. `[to confirm]`
- **2 and 7:** we're open about our reasoning and about anything that affects someone. We're not open with other people's information. `[to confirm]`
- **6 and 7:** we share rough work early, but never with real people's data in it. `[to confirm]`

## Outside source

| ID | Source | Used for | How it was read |
|---|---|---|---|
| W22 | [Hustle Badger: Product Management Principles Guide](https://www.hustlebadger.com/what-do-product-teams-do/product-principles/) | The five criteria; short names with explainers; the "We don't" lines, based on its Cisco and Box examples of stating the opposite | Full page, 2026-12-22 |

## Revised

_Add a dated section here when these principles change. Don't delete earlier versions._

### Revised · 2026-12-22

**Principle 3 replaced** at the owner's request. Reason: `[to confirm]`. The review question and the conflict rule changed with it.

**Previous version:**
- **3. Treat information as borrowed.** What people tell us still belongs to them, in research as well as in the product.
  - **Day to day:** we ask for the least we need, say who will see it, and delete it when we're done.
  - **We don't:** collect things in case they're useful later.
  - **Requirement:** each person's privacy `[brief]`; [data-rules.md](data-rules.md). **Review question:** Do we need this, and who sees it?
- **If principles 2 and 3 conflict:** we're open about our reasoning and about anything that affects someone. We're not open with other people's information.

**Privacy is still covered** by principle 3 in [design-principles.md](design-principles.md), by [data-rules.md](data-rules.md), and by the goal at the top of this file.

### Revised · 2026-12-22 (second change)

**Principles 6 and 7 added,** chosen by the owner from eight options. Reason: `[to confirm]`. Principle 7 brings back the earlier "Treat information as borrowed" in simpler words, so privacy is covered in this set again. Principles 1–5 are unchanged.

### Revised · 2026-12-22 (third change)

**Principle 3 replaced** at the owner's request, so that people always review results generated by AI. Reason: `[to confirm]`. The review question and one conflict rule changed with it. This principle is about how the team works; principle 6 in [design-principles.md](design-principles.md) covers automation inside the product.

**Previous version:**
- **3. Do one thing well.** We'd rather solve one real problem completely than touch many lightly.
  - **Day to day:** we pick the problem that hurts most, write down what we're leaving out, and finish before starting something new.
  - **We don't:** add things to cover every case, or to match what others offer.
  - **Requirement:** a simple solution `[brief]`; not every hard case needs solving `[ctx §3]`. **Review question:** What are we leaving out, and why?
- **If principles 3 and 5 conflict:** we narrow the problem we solve, not who can use the solution.
