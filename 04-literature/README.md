# 04-literature — the evidence base

**What lives here.** Three paper corpora, one index over them, one profile that says what
the proposal needs from them, and the living files that carry the argument. `/literature` runs the chain.

**When it starts filling.** Ladder step 6, once you know whose prior art you are standing next to.
Reading before that produces a pile, not a corpus.

## The chain, in one line

**paper → analysis → index row → backbone.** Each stage answers a different question, and the reason to keep
them apart is that collapsing any two costs you the other's answer.

| Stage | Where | The question it answers |
|---|---|---|
| The paper | `corpus-*/pdf/` | — |
| The analysis | `corpus-*/analysis/` | What does this paper say, how good is it, what may be claimed from it? |
| The index row | `index/*.csv` | Which papers inform theme X at rating 4 or 5? |
| The backbone | `key-papers-and-prior-art.md` | Which papers hold up my claim? |

Analyses are the corpus. The index is retrieval. The backbone is the argument, and it stays short — a
backbone that lists everything you read has become a second index and stopped being an argument.

## Why three corpora

The same analysis, three different questions. **`corpus-related/`** is the field: what is known, and where
the gap is. **`corpus-host/`** is the group you are applying to: what they are investing in, where their
trajectory goes, what you can honestly claim about complementarity in §1.3. **`corpus-own/`** is your own
work read as an outsider would: what it licenses you to claim in §1.4, and what it does not. Keeping them
apart is what stops "papers I like" from becoming the evidence base.

Only `corpus-related/` has theme folders, because only it is large enough to get lost in. Host and own
corpora are read end to end. **Promotion is a CSV status, not a folder**: when a paper earns a deep read, its
analysis is deepened in place and, on your answer, the index row's `Status` becomes `selected`.

## Getting started

1. Run `/literature` and choose *frame*: it fills `literature-profile.md` with you. Write `claims.md` yourself,
   when you know them; no reading ever opens it.
2. Name your theme folders under `corpus-related/analysis/` **before the first analysis**, not after the
   fiftieth. Numbered, so they sort: `corpus-related/analysis/00_reviews-and-standards/` ships
   as an example. What an analysis looks like: `.claude/skills/literature/references/example-analysis.md`.
3. Read light first, deep when it pays: a number you will cite, a claim, a doubt only the figures settle.
   The index row is written in the same turn. An analysis with no row is invisible.
4. Start the backbone the day a paper first does work for a claim, not before.
