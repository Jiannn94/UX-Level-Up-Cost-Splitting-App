# Competitor research

> **Note:** Desk research from public sources by AI, not user research. Use it to sharpen interview questions, not to replace interviews.

**Date:** 2026-12-16

## Summary

Recording shared costs and splitting them in different ways is well covered by Splitwise, Tricount and, with more effort, a shared spreadsheet `[C01, C02, C04]`. Two things look less well covered: going from "who owes whom" to actually paying in Vietnam, and keeping one person's spending private from the rest of the group. MoMo can move the money, but no source describes it keeping a record of debts across a whole trip `[C03]`. The evidence is solid for official features, but thin on real use: no app was opened, few reviews were read, and the spreadsheet evidence is weak.

## Scope

- **Key tasks:** log an expense on the go, split fairly, settle fast, keep each person's spending private.
- **Hard cases:** the eight listed in `README.md`.
- **Market:** Vietnam `[to confirm]`.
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
