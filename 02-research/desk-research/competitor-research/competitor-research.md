# Competitor research

> **Note:** Desk research from public sources by AI, not user research. Use it to sharpen interview questions, not to replace interviews.

**Date:** 2026-12-16

## Summary

Recording shared costs and splitting them in different ways is well covered by Splitwise, Tricount and, with more effort, a shared spreadsheet `[C01, C02, C04]`. Two things look less well covered: going from "who owes whom" to actually paying in Vietnam, and keeping one person's spending private from the rest of the group. MoMo can move the money, but no source describes it keeping a record of debts across a whole trip `[C03]`. The evidence is solid for official features, but thin on real use: no app was opened, few reviews were read, and the spreadsheet evidence is weak.

## Scope

- **Key tasks:** log an expense on the go, split fairly, settle fast, keep each person's spending private.
- **Hard cases:** the eight listed in `README.md`.
- **Market:** Vietnam, confirmed by the owner on 2026-12-19.
- **Method:** public pages only. No apps were installed and no accounts were created.

### Competitors studied

The owner approved this list.

| ID | Competitor | Type | Why included | Teardown |
|---|---|---|---|---|
| C01 | Splitwise | direct | Built for splitting group costs | [C01-splitwise.md](competitors/C01-splitwise.md) |
| C02 | Tricount | direct | Same job, but free with no daily limit | [C02-tricount.md](competitors/C02-tricount.md) |
| C03 | MoMo (Chia tiền and Quỹ) | indirect | Vietnamese e-wallet that can move the money | [C03-momo.md](competitors/C03-momo.md) |
| C04 | Shared spreadsheet (Google Sheets) | workaround | A method named in the course context | [C04-shared-spreadsheet.md](competitors/C04-shared-spreadsheet.md) |

### Considered but left out

None were assessed, because the list was set in advance. Names that came up in the search include Settle Up, Splid, Kittysplit, SplitSheet and bill splitting in bank apps. Posting in the group chat and relying on memory, both in the course context, weren't studied either.

## Comparison

"Unknown" means no source was found. It doesn't mean "no".

| Key task | C01 Splitwise | C02 Tricount | C03 MoMo | C04 Spreadsheet |
|---|---|---|---|---|
| Log an expense on the go | **Partly.** Works offline; 4 a day on the free plan | **Yes.** Works offline; no daily limit | **Partly.** Records MoMo payments; a trip-long list is unknown | **Partly.** Works offline; cells typed by hand |
| Split fairly | **Yes.** Equal, shares, amounts, percentages or items | **Yes.** Equal, shares or amounts | **Partly.** By total and people; different amounts unknown | **Yes,** if someone builds it |
| Settle fast | **Partly.** Reduces transfers; no listed in-app payment in Vietnam | **Partly.** Reduces transfers; payment links don't cover Vietnam | **Partly.** Pays in the app; netting debts unknown | **Partly.** Adds up totals; who pays whom is hard |
| Keep spending private | **Partly.** Not inside a group, only for costs outside one | **Unknown.** The list is shared; hiding an expense unknown | **Partly.** Quỹ is visible to all members; Chia tiền unknown | **No,** within one file |

| Other | C01 Splitwise | C02 Tricount | C03 MoMo | C04 Spreadsheet |
|---|---|---|---|---|
| Getting started | Account needed, but others can be added without one | Can be tried without an account; when login is needed is unknown | Creating a Quỹ needs ID and a bank account; others can pay by QR without MoMo | Opens from a link without an account; someone must build it |
| Vietnamese | Not listed | Not supported | Yes | Yes |
| Cost | Free with limits; paid Pro plan | Free | Quỹ free; Chia tiền fees unknown | Free; some add-ons are paid |

| Hard case | C01 Splitwise | C02 Tricount | C03 MoMo | C04 Spreadsheet |
|---|---|---|---|---|
| Split by dish, with service charge and tax | Yes, but free access unclear | Partly: amounts per person only | Unknown | Partly: by hand |
| Arriving late or leaving early | Partly | Partly | Partly | Partly |
| Many small payments | Partly | Yes | Partly | Partly |
| Debts that loop round | Yes | Yes | Unknown | Partly: add-on or by hand |
| Rounding odd amounts | Unknown | Partly: one person gets the extra 0.01 | Unknown | Partly: the group decides |
| Foreign currency | Partly: converting needs Pro | Yes | Unknown | Partly: must be built in |
| Privacy | Partly | Unknown | Partly | No, within one file |
| Someone treating the group | Unknown | Unknown | Unknown | Unknown |

The sources for each cell are in the four teardowns: `[C01]`, `[C02]`, `[C03]`, `[C04]`.

### Which suits which situation

These are interpretations based on the table above:

- **Splitwise:** groups that need detailed splits, such as by dish, and are comfortable in English `[C01]`.
- **Tricount:** trips with many small costs or several currencies, for groups comfortable with a language it supports `[C02]`.
- **MoMo:** collecting money for a single bill, or a trip with a budget agreed in advance `[C03]`.
- **Spreadsheet:** groups with someone willing to build and look after it `[C04]`.

## Patterns

1. **The group sees shared costs by default.** Splitwise members can see every expense in their group `[C01 S6]`, Tricount shows everyone who paid for what `[C02 S5]`, members of a MoMo Quỹ can see its transactions `[C03 S11]`, and a spreadsheet's hidden tabs can be revealed `[C04 S7]`. MoMo and the spreadsheet article present openness as a benefit `[C03 S5, C04 S5]`.
2. **Working out the debt and paying it are separate in Vietnam.** Splitwise and Tricount suggest who pays whom, but their payment services don't list Vietnam `[C01 S8, C01 S9, C02 S9]`. No source describes a way to pay from a spreadsheet `[C04]`. MoMo is the only one of the four shown to handle the payment `[C03]`.
3. **Dedicated apps reduce the number of transfers automatically** `[C01 S5, C02 S4]`. In a spreadsheet, this needs an add-on or manual work `[C04 S4, C04 S6]`.
4. **One person can keep the books for others.** Splitwise and Tricount let one person add participants `[C01 S12, C02 S3]`, and both describe including people who aren't on the app `[C01 S12, C02 S1]`. Spreadsheets often rely on one person too, but here the sources describe it as a weakness `[C04 S4, C04 S5]`.
5. **The two dedicated apps don't list Vietnamese** `[C01 S10, C02 S10]`. Two of the 11 Tricount reviews read ask for it `[C02]`.

**Single example, not a pattern:** only MoMo's Quỹ collects money before the trip, so nobody has to pay up front `[C03 S9]`.

## Gaps

A gap is something these four don't cover well. It doesn't prove that people want it, or that no other product does it.

| # | Gap | Evidence | What would show whether it matters |
|---|---|---|---|
| G1 | Seeing your own share without the group seeing everyone's spending | Group members see all expenses in C01 and all pot transactions in C03; not possible within one file in C04; unknown in C02 | People describing a real time when being seen caused a problem, or when they left a cost out to avoid it |
| G2 | One path from logging costs to paying, in Vietnam | C01 and C02 calculate but list no payment in Vietnam; C03 pays, but a trip-long record is unknown; C04 has no described way to pay | How people moved from the final numbers to the transfers on their last trip, and where it went wrong |
| G3 | Splitting by dish with service charge and tax, without extra cost or manual work | C01 supports it but free access is unclear; C02 sets amounts per person; C04 does it by hand; unknown in C03 | How often groups split by dish, rather than equally, on a real trip |
| G4 | Vietnamese in the two dedicated apps studied. **Not a market gap:** such apps exist (see below) | Not listed in C01 or C02. C03 and C04 have Vietnamese, but weren't built for this job | Whether anyone was left out of, or gave up on, an app because of language |

**Already offered outside these four:** MoMo's article on splitting apps lists group debt apps in Vietnamese, apps that split a scanned bill by dish, and bill splitting inside Vietnamese bank apps `[C03 S9]`. One example is [Billmate](https://apps.apple.com/vn/app/id6469167381?l=vi), a splitting app in Vietnamese on the Vietnam App Store (5 ratings, accessed 2026-12-16). None were studied, so check them before treating G2, G3 or G4 as open space.

**Not gaps, just unknown:** how each product handles someone treating the group, and how it rounds amounts in đồng. Nothing was found, so these need to be tested first.

## Conflicting evidence

- **Splitwise's daily limit:** 4 expenses in its help centre, 5 in an April 2026 article `[C01 S3, C01 S15]`.
- **Tricount and ads:** the company says there are none, but Google Play labels the app "Contains ads" `[C02 S4, C02 S2]`.
- **Tricount on the web:** one reviewer describes a full web app, while a competitor says it only shows balances `[C02 S16, C02 S14]`.
- **MoMo's Quỹ limits:** its own pages disagree on how many one person can create, 2 or 10 `[C03 S22, C03 S5]`.
- **Spreadsheets on a phone:** an add-on maker says it works; a competing app's founder says it's miserable `[C04 S6, C04 S5]`. Both have something to sell.

## Limits

- **No app was opened,** so steps, speed and ease of use weren't checked. This matters most for "log in a few seconds", which no source measured.
- **MoMo's Chia tiền may have changed.** The descriptions date from 2022 to 2024, and MoMo's 2026 article mentions only Quỹ `[C03]`.
- **Few reviews were read:** 11 for Splitwise, 11 for Tricount, 7 for MoMo and 7 for Google Sheets. The stores chose which to show, and none of the MoMo or Google Sheets reviews were about splitting.
- **Spreadsheet evidence is weak,** and none of it describes Vietnamese groups `[C04]`.
- **Possible bias:** most sources are the companies themselves. Several of the others sell a competing or related product.
- **Uneven detail:** MoMo and Google publish little about group trips, so some "unknown" cells reflect missing documentation rather than missing features.
- **Not accessible:** Trustpilot, Money Crashers, Android Authority and Oyster blocked automated access.

## Questions for user research

1. Walk me through what happened after your last trip, from the last expense to the last transfer. Who did what, and with which apps? *(A3, A8; G2)*
2. When were costs noted down, who did it, and which ones were forgotten or added later? *(A2, A5)*
3. Tell me about a time someone in the group saw, or asked about, what you had spent. Was there ever a cost you chose not to share? *(A12; G1)*
4. If your group has tried an app or spreadsheet, who used it, who didn't, and what made you stop or continue? *(A5, A7; G4)*
5. Think of the last meal where people ordered very different things. How was it split, and who decided? *(A10; G3)*

## Revised · 2026-12-19

This revision adds a SWOT view of the same evidence, document metadata, and one list of every source the file relies on. No new research was done: every point below comes from the four teardowns, and the findings above still stand.

### Metadata

| Field | Value |
|---|---|
| Document | Competitor research, SWOT revision |
| Project stage | Week 1 · Context |
| Research type | Desk research from public sources, by AI. Not user research `[C01–C04]` |
| First written | 2026-12-16 |
| Revised | 2026-12-19 (SWOT, metadata, combined source list) |
| Decisions | Market confirmed as Vietnam by the owner, 2026-12-19. This was `[to confirm]` when the research was done; the findings didn't change, since every source was already chosen for Vietnam |
| Sources accessed | 2026-12-16, except the screenshots, viewed 2026-12-19 |
| Competitors | 4: C01 Splitwise, C02 Tricount, C03 MoMo, C04 Shared spreadsheet |
| Sources | 71 in the teardowns (18 + 16 + 23 + 14), plus 1 extra link (Billmate). The MoMo blog appears twice, as C03 S9 and C04 S14 |
| Source mix | Mostly official company pages. Independent sources include store reviews, press, a bank, retailers, a forum and three competing products |
| Reviews read | 36 in total: 11 Splitwise, 11 Tricount, 7 MoMo, 7 Google Sheets |
| Market | Vietnam (confirmed by the owner on 2026-12-19) |
| Users | Not yet chosen `[to confirm]` |
| Confidence | Medium for official features, low for real use (see Limits) |
| Visual summary | [competitor-research-board.html](competitor-research-board.html) |
| Related | [social-listening.md](../social-listening.md): what people say on Vietnamese forums and news sites about splitting costs, added 2026-12-19 |

### How to read the SWOT

- **Strengths** and **Weaknesses** describe the competitor itself, as its public sources show it.
- **Opportunities** are openings the competitor leaves for this project. **Threats** are reasons people might stay with it instead. Both are *interpretations*, not findings, and none of them is user evidence.
- Opportunities name a need to check in interviews, not a solution. Design ideas wait until week 4.

### C01 Splitwise

**Strengths**
- Many ways to split: equally, by people who took part, by exact amount, percentage, shares or item, with tax and tip `[C01 S4]`.
- "Simplify Debts" cuts the number of repayments, and recalculates after every new expense `[C01 S5]`.
- One person can keep the books; friends can be included without signing up `[C01 S12]`.
- Expenses can be added offline `[C01 S10]`.
- 100+ currencies on the free plan `[C01 S1]`.

**Weaknesses**
- Every group member can see, edit and delete every group expense. Splitwise says this is deliberate `[C01 S6]`.
- Free plan allows 4 expenses a day (5 in one article) `[C01 S3, C01 S15]`.
- No listed in-app payment in Vietnam `[C01 S8, C01 S9]`.
- Vietnamese isn't among its 12 languages `[C01 S10]`.
- Converting currencies and, by one account, splitting by item need Pro `[C01 S3, C01 S13]`.

**Opportunities for this project** *(interpretation)*
- People who want to see their own share without exposing everyone's spending (G1) `[C01 S6]`.
- Groups that log many small costs a day and hit the free limit `[C01 S3]`.
- Groups that include members who aren't comfortable in English (G4) `[C01 S10]`.

**Threats to this project** *(interpretation)*
- Well known and feature-rich; reviewers and press call it easy to use `[C01 S15, C01 S17]`.
- A Trip Pass gives Pro features to a whole trip group for 30 days, which lowers the cost barrier `[C01 S3]`.

### C02 Tricount

**Strengths**
- Free, with no limit on groups or expenses `[C02 S1, C02 S7]`.
- Works offline and syncs later `[C02 S6]`.
- Converts foreign currency for free at a daily rate `[C02 S3, C02 S8]`.
- Suggests repayments that limit the number of transfers `[C02 S4]`.
- Can be tried without signing up; others join from a link `[C02 S3, C02 S5]`.

**Weaknesses**
- The list is shared "so everyone can see who paid for what"; no private option is described `[C02 S5]`.
- Payment links only work in four European countries `[C02 S9]`.
- Vietnamese isn't among its 38 languages; two of 11 reviews ask for it `[C02 S10, C02 S1]`.
- Splitting by dish isn't described; only amounts per person `[C02 S3]`.
- Three of 11 reviews mention lost data or wrong balances `[C02 S1, C02 S2, C02 S15]`.

**Opportunities for this project** *(interpretation)*
- Moving from "who owes whom" to an actual payment in Vietnam (G2) `[C02 S9]`.
- Vietnamese-speaking groups, including friends who, one reviewer says, can't use an app in a foreign language (G4) `[C02 S1]`.
- Splitting by dish with service charge and tax (G3) `[C02 S3]`.

**Threats to this project** *(interpretation)*
- Free with no cap, which is hard to undercut `[C02 S7]`.
- Owned by the bank bunq, so it has resources to add features `[C02 S2, C02 S14]`.
- Its Vietnam store page is already written in Vietnamese `[C02 S1]`.

### C03 MoMo (Chia tiền and Quỹ)

**Strengths**
- The split and the payment happen in one app `[C03 S3, C03 S10]`.
- With the QR version, people can pay from any bank or e-wallet, without MoMo `[C03 S4]`.
- The collector sees who has paid, and the app can send reminders `[C03 S4, C03 S8, C03 S10]`.
- Quỹ collects money before the trip, so nobody pays up front for planned costs `[C03 S9]`.
- In Vietnamese, and Quỹ is free to use `[C03 S1, C03 S9]`.

**Weaknesses**
- No source describes a running record of who owes whom across a whole trip `[C03]`.
- Every Quỹ member sees all its transactions `[C03 S11]`.
- Cash and other payments fall outside the Quỹ and must be noted separately `[C03 S5]`.
- A Quỹ needs a budget agreed in advance, and may end with too much or too little `[C03 S9]`.
- Chia tiền may have changed: sources date from 2022 to 2024, and MoMo's 2026 article mentions only Quỹ `[C03 S3, C03 S4, C03 S9]`.
- Creating a Quỹ needs ID and face checks and a linked bank account `[C03 S12]`.

**Opportunities for this project** *(interpretation)*
- A trip-long record of many costs paid by different people (G2) `[C03 S3, C03 S4]`.
- Costs paid in cash or outside the pot `[C03 S5]`.
- Personal costs that people may not want the whole pot to see (G1) `[C03 S11]`.

**Threats to this project** *(interpretation)*
- Widely used in Vietnam: #3 in Finance on the Vietnam App Store when viewed on 2026-12-19, with about 400,000 ratings `[C03 S1]`. A new product would likely need to work alongside it.
- MoMo is actively promoting Quỹ for group spending `[C03 S9]`.
- Payments by VietQR from a Quỹ were added in January 2026, so the feature is still growing `[C03 S16]`.

### C04 Shared spreadsheet (Google Sheets)

**Strengths**
- Opens from a link without an account `[C04 S3]`.
- Can handle any split, if someone builds it `[C04 S4]`.
- The maths is visible, so anyone can check it `[C04 S5]`.
- Works offline in the phone apps, and in Vietnamese `[C04 S1, C04 S2]`.
- Earlier versions can be restored `[C04 S13]`.

**Weaknesses**
- Depends on one skilled person to build and fix formulas `[C04 S4, C04 S5]`.
- Working out who pays whom is the hardest part `[C04 S4, C04 S5]`.
- No way to pay or remind people is described `[C04 S5]`.
- Everyone with access sees the whole file; hidden tabs can be revealed `[C04 S7]`.
- Typing into small cells on a phone may be hard; sources disagree `[C04 S5, C04 S6]`.

**Opportunities for this project** *(interpretation)*
- Groups that want flexible splits without building formulas `[C04 S4]`.
- Logging costs on the go, which the spreadsheet evidence says is awkward `[C04 S5]`.

**Threats to this project** *(interpretation)*
- Free, familiar and fully under the group's control `[C04 S1, C04 S3]`.
- Add-ons such as SplitSheet already add "who pays whom" to a sheet `[C04 S6]`.

### Across all four

| | What the evidence shows |
|---|---|
| **Shared strengths** | Recording costs and splitting them is well covered `[C01 S4, C02 S3, C04 S4]`. The two dedicated apps reduce the number of transfers automatically `[C01 S5, C02 S4]`. |
| **Shared weaknesses** | The group sees shared costs by default in all four `[C01 S6, C02 S5, C03 S11, C04 S7]`. None was shown to both keep a trip-long record and pay in Vietnam `[C01 S8, C02 S9, C03]`. Nobody describes how to handle someone treating the group `[C01–C04]`. |
| **Opportunities** *(interpretation)* | G1 privacy, G2 from debts to payment in Vietnam, G3 splitting by dish with charges, G4 Vietnamese. See **Gaps** above. Each still needs user evidence. |
| **Threats** *(interpretation)* | Vietnamese splitting apps and bank-app splitting already exist but weren't studied `[C03 S9]`. MoMo already moves the money `[C03]`. Tricount is free with no cap `[C02 S7]`. Groups may be content with what they use now: unknown until interviews. |

### Screenshots used in the visual board

Images are shown from the companies' own store listings and pages; they are marketing images, not screenshots taken by us. All viewed 2026-12-19. Copies were saved on 2026-12-19 in [competitors/screenshots/](competitors/screenshots/), so the board works offline. File names start with the competitor ID, for example `C01-splitwise-1.webp`.

| Competitor | Images | Source |
|---|---|---|
| C01 Splitwise | 3 App Store screenshots: "Track balances", "Organize expenses", "Add expenses easily" | `[C01 S10]` |
| C02 Tricount | 3 App Store screenshots: "The easiest way to split bills", "Manage expenses in one tap", "Split any way you like" | `[C02 S1]` |
| C03 MoMo | 1 App Store screenshot of the home screen; 1 banner for Chia tiền với QR | `[C03 S1, C03 S4]` |
| C04 Spreadsheet | 2 App Store screenshots of Google Sheets on iPhone | `[C04 S1]` |

### All sources

Every source cited in this file, gathered from the four teardowns. "Label" says who published it; "official" means the company itself. All accessed 2026-12-16 unless stated.

| ID | Source | Competitor | Label | Published or updated |
|---|---|---|---|---|
| C01 S1 | [Splitwise home page](https://www.splitwise.com/) | Splitwise | official | unknown |
| C01 S2 | [Splitwise Pro](https://www.splitwise.com/pro) | Splitwise | official | unknown |
| C01 S3 | [Help: What is Splitwise Pro?](https://kb.splitwise.com/pro/what-is-splitwise-pro) | Splitwise | official | unknown |
| C01 S4 | [Help: Ways to split an expense](https://kb.splitwise.com/balances-and-expenses/what-are-different-ways-i-can-split-an-expense) | Splitwise | official | unknown |
| C01 S5 | [Help: What is Simplify Debts?](https://kb.splitwise.com/balances-and-expenses/what-is-simplify-debts) | Splitwise | official | unknown |
| C01 S6 | [Help: Group permissions](https://kb.splitwise.com/groups/can-i-prevent-group-members-from-changing-expenses-or-set-permissions) | Splitwise | official | unknown |
| C01 S7 | [Privacy statement](https://www.splitwise.com/privacy) | Splitwise | official | 2026-11-30 |
| C01 S8 | [Help: Sending money](https://kb.splitwise.com/payment-integrations/how-do-i-send-money-to-someone-on-splitwise) | Splitwise | official | unknown |
| C01 S9 | [Help: Pay by Bank countries](https://kb.splitwise.com/payment-integrations/can-i-link-my-bank-account-to-pay-friends-directly-uk-eu) | Splitwise | official | unknown |
| C01 S10 | [App Store, Vietnam](https://apps.apple.com/vn/app/splitwise/id458023433?l=vi) | Splitwise | official, reviews | Version 26.12.1, about 2026-12-10 |
| C01 S11 | [Google Play, Vietnam](https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile&hl=en&gl=VN) | Splitwise | official, reviews | 2026-12-10 |
| C01 S12 | [Help: Adding a friend without contact details](https://kb.splitwise.com/getting-started/can-i-add-a-friend-without-adding-their-email-address-or-phone-number) | Splitwise | official | unknown |
| C01 S13 | [Help: Multiple currencies](https://kb.splitwise.com/balances-and-expenses/how-can-i-manage-a-friendship-or-group-with-multiple-currencies) | Splitwise | official | unknown |
| C01 S14 | [Help: Non-group expenses](https://kb.splitwise.com/groups/why-do-i-have-a-non-group-expenses-group) | Splitwise | official | unknown |
| C01 S15 | [Android Central: Splitwise for group trips](https://www.androidcentral.com/apps-software/the-app-splitwise-is-the-best-hack-to-split-group-trip-expenses-in-2026) | Splitwise | independent (site earns affiliate commission) | 2026-04-28 |
| C01 S16 | [App Store, US](https://apps.apple.com/us/app/splitwise/id458023433) | Splitwise | official, reviews | Version 26.12.1, about 2026-12-10 |
| C01 S17 | [VPBank: Group expense apps](https://www.vpbank.com.vn/bi-kip-va-chia-se/retail-story-and-tips/others/app-chia-tien-nhom) | Splitwise | independent (published by a bank) | 2025-08-20 |
| C01 S18 | [Help: Joining a group](https://kb.splitwise.com/groups/how-do-i-join-an-existing-group) | Splitwise | official | unknown |
| C02 S1 | [App Store, Vietnam](https://apps.apple.com/vn/app/id349866256?l=vi) | Tricount | official, reviews | Version 14.7.0, 2026-11-27 |
| C02 S2 | [Google Play, Vietnam](https://play.google.com/store/apps/details?id=com.tribab.tricount.android&hl=en&gl=VN) | Tricount | official, reviews | 2026-11-26 |
| C02 S3 | [Help: Managing tricounts and expenses](https://help.tricount.com/articles/how-can-i-manage-my-tricounts-and-expenses) | Tricount | official | unknown |
| C02 S4 | [Help: FAQs](https://help.tricount.com/articles/tricount-faqs) | Tricount | official | unknown |
| C02 S5 | [Tricount home page](https://tricount.com/) | Tricount | official | unknown |
| C02 S6 | [Features](https://tricount.com/features) | Tricount | official | unknown |
| C02 S7 | [Tricount vs Splitwise](https://tricount.com/comparisons/tricount-vs-splitwise) | Tricount | official (promotional comparison) | Reviewed 2026-09-10 |
| C02 S8 | [Multi-currency support](https://tricount.com/features/multi-currency-support) | Tricount | official | unknown |
| C02 S9 | [Help: Request links](https://help.tricount.com/articles/tricount-request-links) | Tricount | official | unknown |
| C02 S10 | [Help: Languages](https://help.tricount.com/articles/use-the-tricount-app-in-a-language-of-your-choice) | Tricount | official | unknown |
| C02 S11 | [Travel and trips](https://tricount.com/use-cases/travel-and-trips) | Tricount | official | unknown |
| C02 S12 | [Help: Who can get the card](https://help.tricount.com/articles/who-can-sign-up-for-a-free-credit-card-and-how) | Tricount | official | unknown |
| C02 S13 | [Privacy policy](https://tricount.com/documents/privacy-policy) | Tricount | official | 2025-03-07 |
| C02 S14 | [Kittysplit: A Tricount alternative](https://www.kittysplit.com/en/tricount-alternative) | Tricount | independent (competing app) | unknown |
| C02 S15 | [App Store, US](https://apps.apple.com/us/app/tricount/id349866256) | Tricount | official, reviews | Version 14.7.0, 2026-11-27 |
| C02 S16 | [Pilot: Tricount review](https://www.pilotplans.com/blog/tricount-review) | Tricount | independent (sells a trip-planning product) | 2025-12-24 |
| C03 S1 | [App Store, Vietnam](https://apps.apple.com/vn/app/id918751511?l=vi) | MoMo | official, reviews | Version 5.19.0, 2026-12-01 |
| C03 S2 | [Google Play, Vietnam](https://play.google.com/store/apps/details?id=com.mservice.momotransfer&hl=vi&gl=VN) | MoMo | official, reviews | 2026-12-10 |
| C03 S3 | [Announcement: Chia tiền](https://www.momo.vn/tin-tuc/thong-bao/tha-ho-an-choi-cung-hoi-ban-chia-tien-da-co-momo-2965) | MoMo | official | 2022-07-06 |
| C03 S4 | [Announcement: Chia tiền với QR](https://www.momo.vn/tin-tuc/thong-bao/ra-mat-tinh-nang-chia-tien-voi-qr-nhan-tu-moi-app-6952) | MoMo | official | 2024-12-04 |
| C03 S5 | [Quỹ Nhóm product page](https://www.momo.vn/quy-nhom) | MoMo | official | unknown |
| C03 S6 | [Announcement: Quỹ Nhóm renamed Quỹ](https://www.momo.vn/tin-tuc/thong-bao/quy-nhom-nay-la-quy-dung-chung-dung-rieng-deu-tien-7641) | MoMo | official | 2025-07-09 |
| C03 S7 | [Promotion with Chia tiền steps](https://www.momo.vn/tin-tuc/khuyen-mai/sai-gon-oi-ru-nhau-chia-tien-an-trua-momo-khao-4638) | MoMo | official | 2023-07-19 |
| C03 S8 | [Overview of ways to receive money](https://www.momo.vn/tin-tuc/thong-bao/gioi-thieu-chung-dich-vu-nhan-tien-usp-nhan-tien-5229) | MoMo | official | 2023-11-30 |
| C03 S9 | [MoMo blog: Group splitting apps](https://www.momo.vn/tai-chinh/blog/app-chia-tien-5307) | MoMo | official (promotes Quỹ) | 2026-11-16 |
| C03 S10 | [Announcement: Nhắc trả tiền](https://www.momo.vn/tin-tuc/thong-bao/mach-ban-cach-nhac-no-tinh-te-nhan-tien-hieu-qua-5349) | MoMo | official | 2023-12-22 |
| C03 S11 | [Help: Owner and member rights](https://www.momo.vn/hoi-dap/quyen-loi-cua-chu-quy-va-thanh-vien-trong-quy-nhom-la-gi) | MoMo | official | unknown |
| C03 S12 | [Help: Who can create a Quỹ](https://www.momo.vn/hoi-dap/tai-khoan-momo-nao-co-the-tao-quy-nhom) | MoMo | official | unknown |
| C03 S13 | [Announcement: Paying in by QR](https://www.momo.vn/tin-tuc/thong-bao/ra-mat-tinh-nang-gop-quy-nhom-qua-qr-nhan-tien-tu-7009) | MoMo | official | 2024-12-11 |
| C03 S14 | [Thế Giới Di Động: Using Quỹ Nhóm](https://www.thegioididong.com/tin-tuc/cach-su-dung-quy-nhom-momo-1573476) | MoMo | independent (retailer, user-contributed) | 2025-01-07 |
| C03 S15 | [Điện Thoại Vui: Creating a Quỹ Nhóm](https://dienthoaivui.com.vn/cach-tao-quy-nhom-chung-tren-momo) | MoMo | independent (retailer) | 2025-07-31 |
| C03 S16 | [Announcement: Paying by VietQR from a Quỹ](https://www.momo.vn/tin-tuc/thong-bao/quet-vietqr-qr-ngan-hang-bang-nguon-tien-quy-de-8372) | MoMo | official | 2026-01-14 |
| C03 S17 | [Help: Who can view and join](https://www.momo.vn/hoi-dap/ai-co-the-xem-va-tham-gia-quy-nhom) | MoMo | official | unknown |
| C03 S18 | [Help: Leaving or closing a Quỹ](https://www.momo.vn/hoi-dap/lam-sao-de-roi-khoi-hoac-dung-hoat-dong-quy-nhom) | MoMo | official | unknown |
| C03 S19 | [Privacy policy](https://www.momo.vn/chinh-sach-quyen-rieng-tu) | MoMo | official | 2026-04-01 |
| C03 S20 | [Announcement: Free transfer limit](https://www.momo.vn/tin-tuc/thong-bao/tang-han-muc-chuyen-tien-mien-phi-den-ngan-hang-9103) | MoMo | official | 2026-10-29 |
| C03 S21 | [Help: Quỹ limits](https://www.momo.vn/hoi-dap/han-muc-cua-quy-nhom-la-bao-nhieu) | MoMo | official | unknown |
| C03 S22 | [Help: How many Quỹ per account](https://www.momo.vn/hoi-dap/moi-tai-khoan-momo-duoc-tao-va-tham-gia-bao-nhieu-quy-nhom) | MoMo | official | unknown |
| C03 S23 | [Feature news, October 2025](https://www.momo.vn/tin-tuc/thong-bao/ban-tin-gop-y-va-tinh-nang-moi-thang-10-2025-8097) | MoMo | official | 2025-11-03 |
| C04 S1 | [Google Sheets, App Store, Vietnam](https://apps.apple.com/vn/app/id842849113?l=vi) | Spreadsheet | official, reviews | Version 1.2026.50104, about 2026-12-15 |
| C04 S2 | [Google Sheets, Google Play, Vietnam](https://play.google.com/store/apps/details?id=com.google.android.apps.docs.editors.sheets&hl=en&gl=VN) | Spreadsheet | official, reviews | 2026-12-15 |
| C04 S3 | [Google Help: Sharing files](https://support.google.com/drive/answer/7166529?hl=en&co=GENIE.Platform=Desktop) | Spreadsheet | official | unknown |
| C04 S4 | [Tiller Community: Group vacation expense sheet](https://community.tiller.com/t/multi-dimensional-google-sheet-calculations-for-group-vacation-expense-tracking/27583) | Spreadsheet | independent (forum) | Started 2024-08-05 |
| C04 S5 | [Split Maadi: Apps vs spreadsheets](https://split-maadi-landing.pages.dev/blog/expense-splitting-apps-vs-spreadsheets) | Spreadsheet | independent (competing app) | 2026-10-19 |
| C04 S6 | [SplitSheet add-on](https://workspace.google.com/marketplace/app/splitsheet/704628576470) | Spreadsheet | official (add-on maker, not Google) | 2026-07-24 |
| C04 S7 | [Google Help: Protect, hide and edit sheets](https://support.google.com/docs/answer/1218656?hl=en) | Spreadsheet | official | unknown |
| C04 S8 | [SplitExpense add-on](https://workspace.google.com/marketplace/app/splitexpense/485818569615) | Spreadsheet | official (add-on maker, not Google) | unknown |
| C04 S9 | [Map Happy: Group travel expenses](https://maphappy.org/best-group-travel-expenses-calculator-ever-try-splitwise/) | Spreadsheet | independent | First published 2014-07-31, updated 2025-08-08 |
| C04 S10 | [SplitExpense help](https://sites.google.com/view/splitexpense/help) | Spreadsheet | official (add-on maker, not Google) | unknown |
| C04 S11 | [Google Help: ROUND](https://support.google.com/docs/answer/3093440?hl=en) | Spreadsheet | official | unknown |
| C04 S12 | [Google Help: GOOGLEFINANCE](https://support.google.com/docs/answer/3093281?hl=en) | Spreadsheet | official | unknown |
| C04 S13 | [Google Help: Version history](https://support.google.com/docs/answer/190843?hl=en) | Spreadsheet | official | unknown |
| C04 S14 | [MoMo blog: Group splitting apps](https://www.momo.vn/tai-chinh/blog/app-chia-tien-5307) | Spreadsheet | independent (promotes MoMo's own product) | 2026-11-16 |
| Extra | [Billmate, App Store, Vietnam](https://apps.apple.com/vn/app/id6469167381?l=vi) | Not studied | official | unknown |
