---
name: literature
description: "The state-of-the-art routine for this proposal, in three modes: scan (find new papers), analyse (turn one PDF into a form and an index row), select (choose key papers for the citation backbone). Use on \"literature scan\", \"analyse this paper\", \"select key papers\", \"state of the art\"."
---

# literature

```
Available:    from setup ladder step 6
Runs:         on request
Exit check:   the mode that ran is named first in the reply, and its own exit check is reported
```

Three modes, one chain: **paper → form → index row → backbone** (`04-literature/README.md` says why).
Pick the mode from the request. If it names none, show this table with counts measured now — papers in
`04-literature/*/pdf/` without a form, rows pending in `04-literature/index/*.csv`, the date of the last
scan block — and ask.

| Mode | Say | Load |
|---|---|---|
| **scan** | "literature scan" | `scan.md`, beside this file |
| **analyse** | "analyse *this PDF*" | `04-literature/analysis-form-seed.md`, or the corpus's own clone of it |
| **select** | "select key papers" | `select.md`, beside this file |

Load the one file the mode names, never all three.

**First run.** If `04-literature/scan-profile.md` still has empty fields, fill it with the researcher before
anything else. Both scans read it, and neither guesses.

**Analyse, in four lines.** One paper per conversation. Read the PDF in full. Follow the form's two-step
protocol: draft in chat, stop for revisions, then write it. The index row goes in the same turn as the
form — a form with no row is invisible.

**Hard rules, every mode.** Never invent a paper, quote, page number, rating or identifier. Ratings, themes
and promotions are the researcher's decisions: propose them numbered, record them only on an answer.
