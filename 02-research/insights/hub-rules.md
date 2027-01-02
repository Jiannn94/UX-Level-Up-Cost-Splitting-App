# Insight hub rules

> **Note:** The rule AI follows every time insights go into the hub. Based on the course's `insight-hub-rules.md`, fitted to this project. Changes from the course version are listed at the end.

**Status:** v1 · 2027-01-02, fitted by AI, waiting for the owner to confirm

## How to use it

1. Save a checkpoint: commit, or copy the `insights/` folder.
2. Put each new insight in its own file, in the same format as the others here.
3. Ask: "Run hub-rules.md on the new insights. Follow every step, write the log, and stop wherever the rule says stop."

## Step 0 · Gate

An insight needs **all** of these to enter the hub. If one is missing, don't add or merge it. Log it as `REJECTED`, with the reason.

| # | It has | How it's checked |
|---|---|---|
| G1 | A Decision it helps with, an insight that says who needs what, and a strength | Script |
| G2 | Real quote codes, and quotes that match the transcript word for word | Script, against the published transcripts |
| G3 | A "What the data doesn't tell us" section | Script |
| G4 | Answers to all five Challenge questions, and any opposing views | Script |
| G5 | Anything without an insight behind it is marked `assumption`, not written as an insight | Read it |
| G6 | The owner's check: **Checked** starts with "Yes" | Script |

The script is `Knowledge hub/build-insight-hub.py`. Insights that fail stay out of the page, and it prints why.

## Step 1 · Compare with the insights already here

Compare the new insight with each existing one on three things:

- **User:** the same people, in the same situation?
- **Problem:** the same behaviour or difficulty?
- **Decision:** does it help with the same decision?

Then choose **one** result:

| Result | When |
|---|---|
| `REINFORCE` | All three match, and it has at least one quote code the existing insight doesn't |
| `NEW` | No existing insight matches on two or more |
| `CONTRADICT` | Same user and situation, but the opposite conclusion |
| `UNSURE` | Everything else, such as two of three matching |

If it's between `REINFORCE` and `UNSURE`, choose `UNSURE`.

## Step 2 · Act

| Result | What AI does | Stop and ask the owner? |
|---|---|---|
| `REINFORCE` | Adds the new quotes to the existing insight's Evidence table and Sources. Works out the strength again. **Doesn't change the insight's wording.** | No |
| `NEW` | Gives it the next free ID. Retired IDs, such as IN-06, are never reused. | No |
| `CONTRADICT` | **Doesn't merge.** Adds it as a new insight and notes the conflict in the Challenge section of both. | **Yes.** The owner decides which is right, or whether both are, for different people |
| `UNSURE` | Changes nothing. Logs the closest insights, what matches and what doesn't. | **Yes** |

**Strength** uses the scale in [insights.md](../insights.md). Raise it only when a new participant describes their own experience of the need. More quotes from the same person don't raise it. Desk research never counts as user evidence.

## Always

- Use only quote codes listed in [quote-index.md](quote-index.md). A new interview's quotes get the next free codes there first.
- Use only the tags listed in [themes.md](themes.md).
- Log every result, even when nothing changes.
- Keep opposing views in the same file as the insight.
- Quote word for word.

## Never

- Merge two insights into one new sentence. Merging only means adding sources.
- Delete or soften an opposing view.
- Mark an insight as checked, mark a decision as accepted, or rank opportunities. Those are the owner's.
- Change an existing insight beyond its Evidence, Sources, strength and Challenge.
- Add an insight that fails the gate, however reasonable it sounds.

## Log

One line per insight, in [project-log.md](project-log.md):

`YYYY-MM-DD · IN-xx · RESULT · insight affected · reason · new sources`

## After a run

1. The owner reads the log and decides every `UNSURE` and `CONTRADICT`.
2. The owner opens any two insights and checks them against the log.
3. Update the table in [insights.md](../insights.md), then run `python3 "Knowledge hub/build-all-pages.py"`. It rebuilds the [Insight hub](<../../Knowledge hub/insight-hub.html>) too.
4. If a new insight isn't linked to any opportunity, log that. Don't drop it.

A research round is finished only when its insights are in the hub.

## Changed from the course version

| Course version | Here | Why |
|---|---|---|
| `new-item.py`, `build-report.py` and the `check-…` files | `build-insight-hub.py` | This project doesn't have those tools |
| Strong = four or more notes from three or more kinds of source | The scale in `insights.md`, which counts participants | We only have interviews, so nothing could be strong on the course scale. IN-01 is strong here |
| "[Who] does or needs [what] when [situation]" | "[Who] needs [what], so that [why]" | The owner already checked the insights in this wording |
| `source-notes.md` | `quote-index.md` | Same job, different name |
| — | G6, the owner's check | The slides say the hub accepts checked insights only |
