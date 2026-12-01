---
name: literature
description: "The state-of-the-art routine for this proposal, from a PDF to a sentence you can defend: frame, scan, intake, read (light or deep), select, audit. Use on \"literature scan\", \"read this paper\", \"analyse this PDF\", \"select key papers\", \"check my citations\", \"state of the art\"."
---

# literature

```
Available:    from setup ladder step 6
Runs:         on request; scan also as a weekly scheduled task
Reads:        CLAUDE.md · 04-literature/literature-profile.md · then one mode file, never all of them
Writes:       what the mode names, under 04-literature/ and nowhere else
Exit check:   the reply opens with the mode that ran, and closes with that mode's own exit check
```

**paper → analysis → index row → backbone.** A paper in `corpus-*/pdf/` becomes one analysis in
`corpus-*/analysis/`, one row in `index/`, and, if it earns it, one line in `key-papers-and-prior-art.md`.

## Pick the mode

If the request names one, run it. If not, show this table with counts measured now (PDFs without an
analysis, index rows `pending`, the date of the last scan block) and ask.

| Mode | Say | Does | Load | Tier |
|---|---|---|---|---|
| **frame** | "set up the literature" | fills or changes the profile, with the researcher | — | largest |
| **scan** | "literature scan" | new papers since the last scan; citation chasing on request | `references/scan.md` | mid |
| **intake** | "file these PDFs" | names and files PDFs, proposes their index rows | — | mid |
| **read light** | "read *paper*" | the main parts, every table and caption | `references/read.md` | mid |
| **read deep** | "deep-read *paper*" | every page, citation-grade | `references/read.md` | largest |
| **select** | "select key papers" | proposes what enters the backbone, what to read next, what to drop | `references/select.md` | mid |
| **audit** | "check my citations" | every citation of a draft against its analysis | `references/audit.md` | mid |

**frame.** Fill `literature-profile.md` with the researcher, from what they say here and from their own documents;
nothing invented. The framing, the priority axis and the themes come first. *Scan* and *select* stop without
them. *Read* does not: with no profile it writes `profile-version: 0`, leaves relevance as `n/a`, files the
analysis directly under `corpus-*/analysis/`, and the paper is placed when the profile exists. When
one of those three, or the relevance scale, changes, raise `profile-version` by one and list the analyses
written under an older version. They are stale until re-read against the new profile, the most important
first. Do not ask for the claims here: they go in `claims.md`, when the researcher states them.

**intake.** For each PDF the researcher dropped in a `corpus-*/pdf/` folder: read the title page, propose
the name `YYYY - Authors - Title.pdf` and the index row (theme, priority, next reading), numbered. A paper
outside the topic is filed all the same, with the proposal to drop it. Rename
nothing and write no row before the answer.

## Rules for every mode

- **Decisions are the researcher's**: theme, priority, rating, status, what to read next, what is out of
  scope. Propose them numbered in chat ("1 ok, 2 no, 3 T4" is a full answer) and record only what was
  answered. Relevance (H, M, L by the profile's scale) is Claude's.
- **One paper, one context.** Two readings in one context leak into each other. Where the session can start
  subagents, give each paper its own, at most five at a time; where it cannot, one paper per conversation.
- **No reading sees the hypothesis.** `claims.md` is opened by *audit* only, so that no analysis is bent
  towards what the proposal hopes is true.
- **Every number carries its page and a verbatim quote, in the same cell**: `"…" (p. 4)`. `p. 4` is the PDF
  page; `p. 4/514` when the printed page differs. A value read by eye is `(read from Fig. 3, p. 5)`. A value
  Claude computed is `[derived]`, with the arithmetic.
- **Whose number is it?** Measured in this paper, or cited from another? A cited number is credited to the
  paper that measured it. Before a limitation becomes a gap, look for later work that closed it.
- **Never** invent a paper, quote, page, number or identifier; fill anything from memory or from the
  abstract alone; delete a file. An analysis is corrected in place, with one `history` line.
- **The routine checks facts. It cannot tell what matters, and a missing paper raises no error.** The
  researcher reading the paper is the relevance check: when they have, ask what the analysis missed.
