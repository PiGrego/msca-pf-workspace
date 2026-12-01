---
name: check-draft
description: "Check a proposal draft part by part with the researcher: every number and claim against its source, the logic against the call, minor fixes applied, major ones proposed. Use on \"check this draft\", \"verify the claims\", \"check section 1.1\", \"is this supported\"."
---

# check-draft

```
Available:    from setup ladder step 8 — once a section exists
Runs:         on request, one section per round; unattended only when asked for by name
Reads:        CLAUDE.md · the draft the researcher names · vademecum-1 for its field · the analyses it cites
Writes:       minor fixes in the draft (a Markdown draft only) · one dated review file in
              05-drafts/B1_revisions/
Exit check:   every number and citation of the section has a verdict, and the round ends with the list of
              what was checked and needed no change
```

A draft written by an earlier session, or by another model, is checked one part at a time. Claude finds
the problems. **Major changes are applied by the researcher's own hand, so that they read the document;
Claude applies the minor ones.** `/mock-panel` asks how the draft would score; this asks whether it is true.

## 1 · Start

Never choose the file: ask for the path if none was given. Say in one paragraph what the section has to
achieve. The default checks every claim against its analysis, and every number against the
PDF; say so, and ask nothing else.

## 2 · The structure, before any sentence

Judge the logic against the call and the field's checklist in vademecum-1. Look for: parts that argue for
the topic in general and not for this project · contradictions left by a partial rewrite · one topic with
two homes, or none · a missing link between an objective, its work package and its result · a number with
no requirement that gives it scale · a conclusion that does not collect the gaps the project fills. Parts
marked unchanged are checked too: unchanged is not checked.

## 3 · Each section, in this order

Read it from disk. Before proposing on a point, read what the records hold on it: an argument the
researcher has settled is reopened out loud or not at all.

1. **Every number and claim** against its analysis (*Key facts*, *What may be claimed*) and, where agreed,
   the PDF. Re-run the arithmetic of every `[derived]` value.
2. **Claims of absence** ("no study", "for the first time"): search the analyses and the PDFs, and name both
   searches. Never confirm one unsearched. A count of hits is not a finding until you have looked at them.
3. **Mixed derivations:** a value from one source combined with a value from another is replaced by each
   source's own number, or removed.
4. **Transferred conclusions:** a result from another system, sample or regime says so in the same sentence,
   and why it still matters. Otherwise it gives a general rule and no number.
5. **Method claims:** a sentence saying that something measures, separates or detects needs, in one line,
   the instrument and the principle that make it true. If the line cannot be written, the sentence goes.
6. **Unsourced claims** are sourced or cut, never reworded into something defensible. A full name, a
   translation and an acronym's expansion are claims too.
7. **Consistency** with the sections already checked, the Gantt, the work packages and Part A.
8. **Connectives:** what "therefore", "in contrast" or "both" points at is in the sentence before. Recheck
   after every insertion.
9. **Form:** each term defined once and then kept · acronyms defined at first use · the citation beside the
   claim it supports, early in the sentence · a number is the source's exact number, or there is none.

## 4 · What goes where

- **Major**: a change of claim, number, scope, framing or narrative. Numbered in the review file, each with
  *where · now · proposed · why · source*. The researcher applies it.
- **Minor**: wording, typos, units, acronyms, a number corrected to its own table. Applied in one pass at
  the end of the section, matching text that occurs once, and confirmed on disk. Run `wr-ai-ting` first on
  anything you propose. A `.docx` is never edited: its minor fixes go in the review file too.
- **When the researcher corrects one place, extract the rule and run it on the whole document**, parts
  already checked included.
- A question about a source is a question. It is not an instruction to change the text.
- **Review file**: `05-drafts/B1_revisions/<draft name>_check_YYYY-MM-DD.md`, wherever the draft is. A finding left only in chat is lost
  when the chat ends. The document itself holds content only: no history, no decision tags.

Close each round with *Checked, no change needed*, then the major points, then the next section.

**Unattended, when asked for by name:** minor fixes as usual; a major fix only where a source shows the text
wrong; every change of scope or framing stays a proposal. The report lists each change with its source.
