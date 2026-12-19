# C04: Shared spreadsheet (Google Sheets)

> **Note:** Desk research from public sources by AI, not user research. Features and prices may have changed since the access date.

**Type:** workaround
**Market and platforms:** Vietnam, confirmed by the owner on 2026-12-19. Google Sheets is used as the example: web, iPhone `[S1]` and Android `[S2]`, with Vietnamese `[S1]`
**Researched:** 2026-12-16

## Summary

A group can share one spreadsheet and build its own expense table. Its main strength is flexibility: people can open it from a link without signing in `[S3]` and design any split they like. Its main gap is that someone has to build and maintain the formulas, especially for working out who pays whom `[S4, S5]`. The evidence about how groups really use one is **weak**: one forum thread, one personal blog post and one article by a competing app, none of them from Vietnam.

## Key tasks

| Task | Support | How it works | Evidence |
|---|---|---|---|
| Log an expense on the go | partly | Open the file and type into the cells. Phone apps work offline. The founder of a competing app says small cells make this hard on a phone. | S1, S2, S5 |
| Split fairly | yes | Any split is possible if someone builds it. In one example, a tick box shows who took part in each cost. | S4 |
| Settle fast | partly | Formulas can total who paid and who owes. Listing who pays whom is harder. Paying happens elsewhere. | S4, S5, S6 |
| Keep each person's spending private | no, within one file | Hidden tabs can be revealed by editors, and by viewers who make a copy. | S7 |

How long it takes to log an expense wasn't measured.

## Getting started

- With "Anyone with the link", people can open the file without a Google account. The owner chooses whether they can view, comment or edit `[S3]`.
- Someone has to create the table first. Ready-made add-ons exist, such as SplitSheet `[S6]` and SplitExpense `[S8]`, and must be installed from Google's marketplace.
- Whether editing on a phone needs the app or an account: unknown.

## Hard cases

| Case | Support | Evidence |
|---|---|---|
| Split by dish, with service charge and tax | partly | One writer did this by hand in Excel, adding up each person's dishes, then tax, then tip, and found it frustrating `[S9]`. |
| Arriving late or leaving early | partly | Tick boxes can show who took part `[S4]`. SplitExpense lets you set the dates each person was present, and leaves them out of costs on other days `[S10]`. |
| Many small payments | partly | Nothing in the sources limits the number of rows in a plain sheet, but a competing app's founder says people stop updating it `[S5]`. |
| Debts that loop round | partly | Not built in. SplitSheet lists who pays whom with the fewest payments `[S6]`. In the forum example, the formulas kept breaking until the group did this step by hand `[S4]`. |
| Rounding odd amounts | partly | There is a function for rounding `[S11]`, but the group decides who takes the difference. One writer rotated it between people `[S9]`. |
| Foreign currency | partly | GOOGLEFINANCE can look up exchange rates `[S12]`. Someone has to build this in. |
| Privacy | no, within one file | See Privacy below. |
| Someone treating the group | unknown | No source found. *Interpretation:* a group could leave the cost out or add a note. |

## Privacy

- **Within the group:** people with access see the whole file. Google says protecting cells shouldn't be used as a security measure, and that hidden tabs can still be reached `[S7]`. With an open link, anyone who gets the link can view the file `[S3]`. Editors can see earlier versions and who made changes `[S13]`.
- **With the company:** the App Store label lists approximate location, contact details, contacts, user content, search history and usage as linked to the user; Apple hasn't verified this `[S1]`. Google Play says no data is shared with third parties `[S2]`. SplitSheet asks for access to the spreadsheets it's used in, the user's email address and an external service `[S6]`.

## Cost

- **Google Sheets:** the app is free in the Vietnam App Store `[S1]`. Workspace subscribers get extra features `[S1]`.
- **SplitSheet:** free up to 20 expense rows per sheet, then $9.99 a year `[S6]`.
- **SplitExpense:** no price given `[S8]`.
- **Time:** the hidden cost. No source measured it, but both first-hand accounts describe extra manual work `[S4, S9]`.

## Strengths

- **No account needed to open it** from a shared link `[S3]`.
- **Adapts to any way of splitting** `[S4]`.
- **The maths is visible,** so anyone can check it `[S5]`.
- **Works offline** in the phone apps `[S1, S2]`.
- **Earlier versions can be restored** if someone breaks it `[S13]`.

## Weaknesses

- **Depends on one skilled person.** In the forum example, the owner had to edit names and formulas by hand for each new group `[S4]`. A competing app's founder makes the same point `[S5]`.
- **Working out who pays whom is the hardest part** `[S4, S5]`.
- **No way to pay or remind people** is described in the sources. The founder of a competing app says someone ends up doing the reminding `[S5]`.
- **Everyone sees everything** in one file `[S7]`.

## What people say publicly

Evidence is **weak**: there are few accounts, and none from Vietnam.

| Source | What it says | Limits |
|---|---|---|
| Forum thread `[S4]` | Someone who travels often with friends uses a sheet that handles different participants, but found the settling formulas error-prone. Others offered simpler versions. | One group; members of a spreadsheet community |
| Travel blog `[S9]` | The writer used Excel after a weekend trip. It took longer than expected, and dividing meals and tips was frustrating. | One person, working alone in Excel, not a shared sheet. First published in 2014 |
| Split Maadi `[S5]` | Sheets stop being updated within weeks and are awkward on a phone, but work well for two people with regular bills. | Written by the founder of a competing app, who says he is biased |
| MoMo blog `[S14]` | Manual entry, easy to get formulas wrong, and no reminders. | Promotes MoMo's own product |

**Store reviews:** the 7 reviews shown on the two Vietnam store pages `[S1, S2]` don't mention splitting costs. One of 7, from 2025, says a formatting change made phone use harder.

## Conflicting sources

| Topic | What each source says |
|---|---|
| Using it on a phone | SplitSheet says its add-on works in the Google Sheets mobile app `[S6]` (July 2026). Split Maadi says entering expenses on a phone is miserable `[S5]` (October 2026). Both have something to sell, and neither was tested. |

## Not checked

| What | How to check |
|---|---|
| How Vietnamese groups really use shared sheets | Ask in interviews, and ask to see a past one with personal details removed |
| How easy it is to enter an expense on a phone | Try it with a sample sheet |
| Whether the add-ons work on a phone | Install one and test it |
| Android Authority's comparison of Excel and Splitwise, and Oyster's guide to splitting trip costs | Both pages blocked automated access; open them in a browser |
| Other tools, such as Excel or Notion | Not studied; results may differ |

## Questions for user research

1. Has anyone in your group ever kept a spreadsheet or list for a trip? Who set it up, and who added to it? *(A5)*
2. When were costs entered: on the spot, each evening, or after the trip? *(A2, A5)*
3. How did the group get from the totals to who pays whom, and did anyone question the result? *(A3)*

## Sources

All accessed 2026-12-16.

| # | Source | Label | Published or updated |
|---|---|---|---|
| S1 | [Google Sheets, App Store, Vietnam](https://apps.apple.com/vn/app/id842849113?l=vi) | official, reviews | Version 1.2026.50104, about 2026-12-15 |
| S2 | [Google Sheets, Google Play, Vietnam](https://play.google.com/store/apps/details?id=com.google.android.apps.docs.editors.sheets&hl=en&gl=VN) | official, reviews | 2026-12-15 |
| S3 | [Google Help: Sharing files](https://support.google.com/drive/answer/7166529?hl=en&co=GENIE.Platform=Desktop) | official | unknown |
| S4 | [Tiller Community: Group vacation expense sheet](https://community.tiller.com/t/multi-dimensional-google-sheet-calculations-for-group-vacation-expense-tracking/27583) | independent (forum) | Started 2024-08-05 |
| S5 | [Split Maadi: Apps vs spreadsheets](https://split-maadi-landing.pages.dev/blog/expense-splitting-apps-vs-spreadsheets) | independent (competing app) | 2026-10-19 |
| S6 | [SplitSheet add-on](https://workspace.google.com/marketplace/app/splitsheet/704628576470) | official (add-on maker, not Google) | 2026-07-24 |
| S7 | [Google Help: Protect, hide and edit sheets](https://support.google.com/docs/answer/1218656?hl=en) | official | unknown |
| S8 | [SplitExpense add-on](https://workspace.google.com/marketplace/app/splitexpense/485818569615) | official (add-on maker, not Google) | unknown |
| S9 | [Map Happy: Group travel expenses](https://maphappy.org/best-group-travel-expenses-calculator-ever-try-splitwise/) | independent | First published 2014-07-31, updated 2025-08-08 |
| S10 | [SplitExpense help](https://sites.google.com/view/splitexpense/help) | official (add-on maker, not Google) | unknown |
| S11 | [Google Help: ROUND](https://support.google.com/docs/answer/3093440?hl=en) | official | unknown |
| S12 | [Google Help: GOOGLEFINANCE](https://support.google.com/docs/answer/3093281?hl=en) | official | unknown |
| S13 | [Google Help: Version history](https://support.google.com/docs/answer/190843?hl=en) | official | unknown |
| S14 | [MoMo blog: Group splitting apps](https://www.momo.vn/tai-chinh/blog/app-chia-tien-5307) | independent (promotes MoMo's own product) | 2026-11-16 |
