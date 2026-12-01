# The analysis form — seed

*One paper in, one structured form out, and the forms add up to something the proposal can cite. This
file is the template and its instructions in one. Clone it once per corpus, fill the context block, and
paste the result into whatever model reads the PDFs.*

## Three clones, three questions

The seed is generic. Copy it once per corpus and change only the context block:

- **related** — the field. Declares your priority axis and secondary axes, so a paper carrying evidence
  on the priority axis is never rated down for coming from a remote application. The largest corpus, and
  the only one with domain folders.
- **host** — the group you are applying to. Asks what it is investing in, where its trajectory goes, and
  what the paper lets you claim about complementarity in §1.3.
- **own** — your own publications, read as an outsider would: what each licenses you to claim in §1.4,
  and what it does not.

Name each clone after its corpus. When you edit one, re-paste it into whatever runs it and bump the date
in the name.

**Running it.** Any model that reads PDFs will do; the form is the contract, not the tool. Low
temperature, web search off so it reads the paper rather than its reputation, one paper per conversation
— a shared conversation leaks the last paper's framing into the next.

## 1 · Context block — you write this

Four short paragraphs at the top of every clone, and the only part that differs between them.

- **The project.** What you propose, in the words a non-specialist evaluator would use. No novelty claim.
- **The priority axis.** The one question the corpus exists to answer. A paper carrying original
  quantitative evidence on it scores at least medium *even when its field is remote from yours*, and the
  form names which item it carries. Without that floor you collect papers that look like yours and miss
  the ones that answer your question.
- **The secondary axes.** Three to six, named.
- **What not to do**, verbatim in every clone: never weight relevance by affiliation; never treat the
  priority axis as a hypothesis to confirm — **a paper that closes part of your gap is worth more than
  one that echoes it, and scores higher, not lower**; never infer what the paper does not state, write
  `n/a`; never reach for `other` when a listed tag fits.

## 2 · Facets — closed lists you define

Each facet is a closed vocabulary with a cardinality (**1** or *multi*), plus `n/a` (does not apply) and
`other` (applies, nothing fits). `other` makes `proposed-new-tag` mandatory:
`<facet>: <value> — <reason>` — that is how the vocabulary grows without drifting. Eight to ten facets is
the working range; a generic set to adapt:

`domain` (1) what the paper is fundamentally about · `method-focus` (multi) how the work was done ·
`maturity` (1) how far it got, on whatever ladder your field uses · `study-subject` (multi) who or what
was studied, if anyone · `informs-themes` (multi) which themes of *your* proposal it feeds ·
`priority-axis` (multi) split into the items you need.

**These names are placeholders.** Every field has its own ladder and its own units; write yours before
the first form, and do not inherit someone else's vocabulary because it was already typed.

**The domain trap, and it is the expensive one: application is not contribution.** A paper set in the
same application as yours, whose actual contribution is a method, is a method paper. Tag the primary
contribution, not the setting, and write two or three worked misclassifications into your clone — that
is the part that survives a real corpus.

## 3 · Rating and depth gates

Integer 1–5, no half steps. 1 tangential · 2 background · 3 informs a theme · 4 citable in the state of
the art or methodology · 5 shapes the positioning.

You rate the paper before the run and say whether that came from a **glance** or a **deep read**. The
analyst may shift it — ±2 after a glance, ±1 after a deep read — stating `From X to Y: reason`, and
clamps if it would go further. Without the clamp the model relitigates your triage instead of running it.

Body sections, each with its gate: **Assessment** (always) an independent verdict, never the authors' ·
**Key facts** (≥2) up to five verbatim quotes with page numbers, tagged · **Priority-axis evidence**
(gated on the facet, not the rating) · **Analysis** (≥3) summary, contribution, limitation, method —
all four or none · **Verbatim gap quotes** (≥4).

The priority-axis section is facet-gated on purpose: a paper can be a poor fit and still carry the one
number you need, and rating-gating loses exactly those.

## 4 · Output — filename and folder

Two lines above the form, so filing needs no thought:

```
Filename: <rating>_<year>_<first-author>_<short-title>_<lineage>.md
Folder:   corpus-related/analysis/<NN_domain-name>/
```

Domain folders are numbered so they sort, and named for *your* domains — decided before the first form,
not after the fiftieth. For example `02_measurement-protocols/` and `05_policy-context/`. If one bucket
routes by rule rather than by tag, state that rule beside the folder list.

**Promotion has no folder.** When a paper earns a full read, its upgraded citation-grade form is written
beside the original as `<same-name>_upgraded.md`, and the index CSV's `Status` column becomes `selected`.
The original stays untouched as the corpus record. The status lives in one place — the CSV — because a
folder saying the same thing is a second place for it to go stale.

## 5 · Two-step protocol

**Step 1 — draft.** Render the form to screen in its final structure, no code fence, no filename lines,
then stop and ask for revisions. **Step 2 — final.** Apply them, output the form in one code block with
the filename and folder above it. The stop is the point: a form written straight to file is one nobody
read before it became the corpus.

## 6 · Self-check before any output

Every tag is in the vocabulary · every `other` carries a `proposed-new-tag` · gated sections filled or
blank exactly as their gate says · the priority-axis facet populated whenever the paper carries anything
on it, never `n/a` out of convenience · quotes verbatim with page numbers · the date is the one supplied,
not the model's own.
