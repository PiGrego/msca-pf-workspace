# 04-literature — the evidence base

**What lives here.** Three paper corpora, one index over them, one method that turns a paper into a
form, and two living files at the root that carry the argument.

**When it starts filling.** Ladder step 6, once you know whose prior art you are standing next to.
Reading before that produces a pile, not a corpus.

## The chain, in one line

**paper → form → index row → backbone.** Each stage answers a different question, and the reason to keep
them apart is that collapsing any two costs you the other's answer.

| Stage | Where | The question it answers |
|---|---|---|
| The paper | `corpus-*/pdf/` | — |
| The form | `corpus-*/analysis/` | What does this paper say, and how good is it? |
| The index row | `index/*.csv` | Which papers inform theme X at rating 4 or 5? |
| The backbone | `key-papers-and-prior-art.md` | Which papers hold up my claim? |

Forms are the corpus. The index is retrieval. The backbone is the argument, and it stays short — a
backbone that lists everything you read has become a second index and stopped being an argument.

## Why three corpora

The same form, three different questions. **`corpus-related/`** is the field: what is known, and where
the gap is. **`corpus-host/`** is the group you are applying to: what they are investing in, where their
trajectory goes, what you can honestly claim about complementarity in §1.3. **`corpus-own/`** is your own
work read as an outsider would: what it licenses you to claim in §1.4, and what it does not. Keeping them
apart is what stops "papers I like" from becoming the evidence base.

Only `corpus-related/` has domain folders, because only it is large enough to get lost in. Host and own
corpora are read end to end. **Promotion is a CSV status, not a folder**: when a paper earns a full read,
its upgraded form is written beside the original and the index row's `Status` becomes `selected`.

## Getting started

1. Clone `04-literature/analysis-form-seed.md` once per corpus and fill each one's context block.
2. Name your domain folders under `corpus-related/analysis/` **before the first form**, not after the
   fiftieth. Numbered, so they sort: `corpus-related/analysis/00_reviews-and-standards/`
   ships as an example, with an example form inside it. Delete the example when you have a real one.
3. Add the index row in the same turn as the form. A form with no row is invisible.
4. Start the backbone the day a paper first does work for a claim, not before.
