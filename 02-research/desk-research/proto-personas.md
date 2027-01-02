# Proto-personas: friend groups

> **Note:** Assumption-based personas built from desk research, before any interviews. They are hypotheses to test in Week 2, not user evidence. Final personas go in `03-define/persona.md` and must cite interviews (`P0x`).

**Version:** v1 · 2026-12-19
**User group:** friends (owner's decision, 2026-12-19; see [product-draft.md](../../01-context/product-draft.md) → Revised)
**Sources:** `[W0x]` = desk research from public web sources (table at the end). `[V]` = Vietnam, `[non-VN]` = elsewhere. W13–W17, from academic papers and industry reports, are in [cost-splitting-research.md](cost-splitting-research.md).
**Markers:** `[to confirm]` = not yet checked. "My inference" = Claude's reasoning, not sourced.

**Read these with care:**
- Desk research can raise questions but never counts as user evidence (same limits as `[C0x]`).
- Most non-Vietnam surveys were commissioned by companies that sell payment or splitting products (W6, W7, W9, W10) or by a restaurant chain (W11).
- Friend groups in Vietnam may behave differently from those in Singapore, the US or Ireland `[to confirm]`.
- People in the sources are described by role only, following [data-rules.md](../../01-context/data-rules.md).

---

## Proto-persona 1: The bookkeeper (*thủ quỹ*)

**Who (hypothesis):** the friend who pays up front, keeps the record and chases everyone for the money afterwards.

### Goals
- Get every cost back, without losing money of their own `[W6 non-VN]`.
- Finish settling quickly and without a fight `[to confirm]`.

### What they do
- **Vietnam:**
  - Collects money from everyone into their own account before the trip, logs costs in their phone's notes, and settles after the trip `[W3 V]`.
  - Records and calculates every cost themselves `[W3 V]`.
- **Singapore:**
  - The "accountant" pays up front and manages the group's spending `[W6 non-VN]`.
  - 45% of accountants spend more than a day settling up after the trip `[W6 non-VN]`.
- **Close friends vs acquaintances:** people prefer to ask close friends for repayment in person, because a request through an app can feel cold. With acquaintances they prefer an app `[W8 non-VN]`.

### Frustrations
- **Often didn't want the job:** a third of accountants took the role reluctantly `[W6 non-VN]`.
- **Top pains** `[W6 non-VN]`:
  - Sending awkward payment reminders (54%).
  - Losing their own money through tracking mistakes (53%).
  - Sorting through many receipts (47%).
- **Not paid back:**
  - 76% of Gen Z who fronted money for a group weren't fully repaid `[W7 non-VN]`.
  - 47% went into debt covering group travel costs `[W7 non-VN]`.
- **Money they can't trace:** one Vietnamese bookkeeper sometimes covers gaps she can't account for `[W3 V]`.
- **Avoid asking:**
  - Only 4% would always ask for money they're owed `[W9 non-VN]`.
  - 46% don't remind friends to pay them back `[W10 non-VN, 2017]`.
- **More likely to end up in an argument:** 35% of accountants had a money dispute, against 30% of those who paid back afterwards `[W6 non-VN]`.
- **Apps don't fully solve it:** in one small study, users believed a split was right and found mistakes later, and struggled to find how to settle up `[W12 non-VN]`.

### Needs (my inference, not sourced)
- A record the whole group can trust, so the bookkeeper doesn't have to defend the numbers.
- A way to remind people that doesn't come from them personally.

### Strength of evidence
- **Medium outside Vietnam:** several independent surveys agree, though most were commissioned by interested companies.
- **Weak in Vietnam:** two people in one article `[W3]`.

### To check in interviews
- Did they choose the role or were they given it?
- How long did settling take?
- How did they remind people, and has anyone not paid them back in full?

---

## Proto-persona 2: The careful spender

**Who (hypothesis):** a friend on a tight budget who wants to pay exactly their share.

### Goals
- Stay within their own budget `[W2 V]`.
- Pay only for what they used `[W2 V]`.

### What they do
- **Vietnam:**
  - Prefers cheaper places and wants bills split clearly after every meet-up `[W2 V]`.
  - Turns down expensive trips `[W2 V]`.
- **Budget matters:** it's the top factor in Vietnamese Gen Z's travel choices (55%) `[W5 V]`.
- **Even splits are unpopular:** a third of Americans think a bill shouldn't be split evenly when meals cost different amounts `[W11 non-VN]`.

### Frustrations
- **Being judged:** friends called her stingy for splitting exactly and stopped inviting her `[W2 V]`.
- **Itemising makes the group uncomfortable:** two-thirds of adults in Ireland feel uncomfortable when someone suggests itemising a group bill `[W9 non-VN]`.
- **Group trips blow budgets:** 88% of Singaporean travellers went over their own budget on a group trip `[W6 non-VN]`. Reasons given include:
  - Losing track of who paid for what (37%).
  - Having no real-time view of the group's spending (30%).

### Needs (my inference, not sourced)
- Seeing their own running total during the trip.
- A way to ask for an exact split that doesn't look petty.

### Strength of evidence
- **Weak in Vietnam:** one person's letter `[W2]`.
- **Medium outside Vietnam** for the tension around even vs itemised splits.

### To check in interviews
- Has anyone kept quiet about a split they thought was unfair?
- Has anyone gone over budget because they lost track of the group's spending?

---

## Themes and contradictions

- **Exact splits vs group comfort:**
  - The careful spender wants itemised splits `[W2]`, but most people find it awkward when someone suggests itemising `[W9]`.
  - In Ireland, 46% regularly overpay or round up rather than ask; among 25–34-year-olds it's 74% `[W9 non-VN]`.
  - This is a conflict between the two personas, and may be the core design problem `[to confirm]`.
- **Trust vs privacy:** asking a friend to show her bank statements ended a 10-year friendship `[W1 V]`. Singaporean travellers named wrong calculations as the second biggest cause of arguments (53%) `[W6 non-VN]`.
- **Who friends travel with:** Agoda says Vietnamese Gen Z mostly travel with partners and family rather than friends `[W5 V]`. Recent friend-trip participants may be harder to recruit `[to confirm]`.
- **Late payers:** 20% of Gen Z muted chats or cancelled plans to avoid paying back `[W7 non-VN]`. Not made a persona; treated as one of the bookkeeper's frustrations.

## Gaps

- No source shows how friends in Vietnam actually transfer the money when they settle.
- Nothing from Vietnam measures how many people pay up front.
- Pages that failed to load and are not used: an ACM paper on shared-finance apps, a CardRates travel-budget survey, a Medium case study and a university student project.

---

## Sources

All accessed 2026-12-19.

| ID | Source | Where | Who paid / type | Sample | Date |
|---|---|---|---|---|---|
| W1 | [aFamily: 3 financial mistakes after a trip with a best friend](https://afamily.vn/3-sai-lam-tai-chinh-ma-toi-ngo-ra-khi-bi-ban-than-cach-mat-sau-chuyen-du-lich-chung-dau-tien-20231104194151746.chn) | VN | Retold personal story | 1 pair | 2023-11-09 |
| W2 | [Ngôi Sao: cut off over a 10 million đồng trip](https://ngoisao.vnexpress.net/bi-nhom-ban-than-nghi-choi-vi-khong-chiu-gop-10-trieu-dong-di-du-lich-5135198.html) | VN | Reader letter | 1 | 2026-10-21 |
| W3 | [Phụ Nữ Việt Nam: managing money on group trips](https://phunuvietnam.vn/quan-ly-tien-the-nao-khi-di-du-lich-nhom-de-khong-cai-nhau-20220916142627173.htm) | VN | Short interviews | 4 | 2022-09-19 |
| W4 | [Tuổi Trẻ: 9 things before backpacking with strangers](https://tuoitre.vn/9-dieu-it-ai-noi-voi-ban-truoc-khi-du-lich-bui-cung-nguoi-xa-la-100261101133747261.htm) | VN | Advice essay | – | 2026-11-02 |
| W5 | [Agoda 2026 Travel Outlook](https://www.matterhorncommunications.com/agoda-vietnamese-gen-z-embrace-bite-sized-frequent-and-experience-first-travel-across-the-region/) | VN | Agoda (travel booking site) | not stated | 2026-04-22 |
| W6 | [AsiaOne: YouTrip survey on group trips](https://www.asiaone.com/lifestyle/singaporean-travellers-fight-money-youtrip-survey) | Singapore | YouTrip, which promotes its own splitting feature | 1,000 | 2026-09-17 |
| W7 | [AOL/USA Today: Gen Z group-trip repayment](https://www.aol.com/articles/gen-z-taking-group-trips-120129000.html); 47% debt figure from [Black Enterprise](https://www.blackenterprise.com/gen-z-friends-loan-money-group-trips/) | US | Zelle (payments app); one study | not stated | 2026-07 |
| W8 | [Kelley School: relationship strength and repayment](https://blog.kelley.indianapolis.iu.edu/2025/06/26/relationship-strength-influences-how-people-ask-for-repayment-research-finds/) | US | University blog about a peer-reviewed paper (paper itself not read) | 9 studies | 2025-06-26 |
| W9 | [IBTimes: AIB research](https://www.ibtimes.co.uk/ireland-money-conversations-cost-aib-research-1825092) | Ireland | AIB (bank) | 1,009 | 2026-10-12 |
| W10 | [Refinery29: Bank of America study](https://www.refinery29.com/en-us/bank-of-america-study-friendship-money) | US | Bank of America | not stated | 2017 |
| W11 | [StudyFinds: splitting the dinner bill](https://studyfinds.com/sharing-food-splitting-dinner-bill/) | US | Fogo de Chão (restaurant chain); OnePoll | 2,000 | 2023-03-18 |
| W12 | [Splitwise UX research (portfolio, archived copy)](https://web.archive.org/web/20260905180632/https://www.ashwindesign.com/splitwiseuxresearch) | US | Personal portfolio | 12 international students, roommates | not dated |
