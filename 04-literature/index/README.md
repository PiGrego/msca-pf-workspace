# index/ — the retrieval layer

One CSV per corpus, one row per paper, written when its analysis is written. The analyses hold the
reading; these hold the *finding*. Without them you re-open analyses to answer questions a filter answers.

- `index-related.csv` — the field's corpus.
- `index-host.csv` — the host group's corpus. Different columns, because you are asking a different
  question: not "what does this tell me" but "where is this group going".
- `index-own.csv` — your own publications, same columns as related.
- `index-bibliography.csv` — anything you will cite but never analyse: reports, standards, statistics.

They ship with headers and no rows. **Add the row in the same turn as the analysis**, never in a batch later:
an analysis without a row is invisible, and a batch pass is the one nobody does.

Two columns carry the weight. **`Path`** points at the analysis, so the CSV is a table of contents rather
than a list. **`Status`** is the pipeline state — `pending`, `selected`, `to-discard` — and it is the ONLY
place that state is recorded. There is deliberately no `selected/` folder: a folder saying the same thing
is a second place for it to go stale. `Priority` and `Next` are yours: P1 to P3, and the
reading that comes next. `Rating` is your 1–5 judgement, `Relevance` the analyst's H/M/L; keep
both, because a disagreement between them is a signal worth reading. `Read status` is the depth reached:
`none`, `light` or `deep`.
