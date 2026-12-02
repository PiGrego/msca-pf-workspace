# literature · read

```
Writes:       one analysis in corpus-*/analysis/ (related: in its theme folder once
              the profile has themes; until then directly under corpus-related/analysis/) and its index row
Exit check:   every quote verified against the PDF, with the count; the index row written in the same turn
```

Light and deep run the same steps. Only the depth changes.

| Light | Deep |
|---|---|
| abstract, introduction, method, results, conclusions; every table; every figure caption | every page, every figure and table, appendices included |
| the facts that carry the verdict, usually up to eight | every fact the proposal may use |
| — | which statements are measured here and which are cited; inconsistencies between text, figures and tables; the authors' own limits, verbatim |

## Steps

1. **Profile.** Read `04-literature/literature-profile.md`. Not `claims.md`.
2. **Text.** `python .claude/skills/literature/scripts/pdf_text.py <pdf> <folder>` writes one text file per
   page into a temporary folder outside the workspace. No Python or no PDF tool on this computer → read the
   PDF directly, page by page. A page with no text layer, or a garbled table, is read from its image.
3. **Write** the analysis in the layout below. A paper already analysed is corrected in place; the old
   text is material to check, never a source.
4. **Check the quotes.** `python .claude/skills/literature/scripts/quote_check.py <analysis> <folder>` —
   exit code 0: every quote `exact`, and no fact row without one. Without Python, re-open each cited page and compare by eye, and
   write `quotes-checked: by eye`. A quote that fails is corrected from the page text and checked again; one that fails twice is cut and
   reported, never softened. Either way it goes in the failure log when found.
5. **Index row**, same turn: `index-related.csv`, `index-host.csv` or `index-own.csv`, with `Read status` =
   light or deep. A new row starts as `Status` = `pending`; promotion is the
   researcher's. `Path` is the analysis path from `04-literature/`.
6. **Report in chat:** relevance · the one fact that matters most · the proposals, numbered.

## Layout — verdict first, each fact once

File name: `YYYY_first-author_short-title.md`. A worked example, invented: `example-analysis.md`, beside this file.
Text that is not from the PDF goes in «guillemets». Facts carry an ID (F1, F2 …); other sections refer to it.

```
---
title · authors · year · venue · doi · version of the PDF read
corpus: related | host | own      profile-version: <n>      depth: light | deep
pages-read: "<a-b> of <n>"        quotes-checked: "<passed> of <total>"
written: <yyyy-mm-dd>, <model>    history: []
---
> Verdict. Relevance <H|M|L> — priority-axis items <or none>; floor <applied: why | not needed>.
> Use in the proposal: <one line>. Do not use for: <one line>.

## Ruling                     3–5 sentences: is the work sound (design, controls, overclaim, what the authors
                              admit), then what it can and cannot support here. Facts by ID.
## Key facts                  | ID | Fact | Conditions | Quote (p.) | Use |
                              Use: [method] · [benchmark] · [claim] · [context] · [gap]
## What does not transfer     | Condition | This paper | The proposal |
## What may be claimed        | Claim | Allowed: yes · with conditions · no | Why | Facts |
## Measured here or cited     deep
## Inconsistencies            deep; omit when none
## Limits, in their words     deep; verbatim, with page
## Papers to read             reviews only: the cited works that bear on the priority axis, chosen, not the
                              whole reference list; each with its reference as printed and why
## Proposals                  only changes, one line each: rating · theme · priority · next: deep — why
```

**Host corpus**, add: what the group is investing in, where its trajectory goes, what the paper lets you
claim about complementarity in §1.3. **Own corpus**, add: what it licenses you to claim in §1.4, and what
it does not. Read your own paper as an outsider would.

**Rating** (proposed, 1–5): 1 not relevant · 2 background · 3 informs a theme · 4 would be cited · 5 shapes
the positioning. **A paper that closes part of your gap is worth more than one that echoes it**, and
relevance is never weighted by affiliation. **Application is not contribution:** a paper set in your
application whose contribution is a method is a method paper.
