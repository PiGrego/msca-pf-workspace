# memory/ — what survives across sessions

Memory is a small set of notes that outlive a conversation. It is home 3 of the three in `../README.md`:
`CLAUDE.md` states a rule, memory holds the case that earned it.

## Four types

- **user** — who you are, your goals, your preferences and knowledge. Shapes how future work is pitched.
- **feedback** — corrections *and* confirmations of an approach. Save the rule, then `Why:` and
  `How to apply:`. Generalise across work; anything project-specific goes under **project** instead.
- **project** — ongoing work, decisions and deadlines not derivable from the files. Convert relative
  dates to absolute when saving.
- **reference** — where external information lives: dashboards, trackers, channels, documents.

## File format

```
---
name: short-name
description: one line — used to judge relevance in a later session
type: user | feedback | project | reference
---
The rule or the fact. Then Why: and How to apply:. Link others as [[name]].
```

`MEMORY.md` is an **index, not a memory**: one line per file, under about 150 characters, no bodies and
no frontmatter.

## The six tests, before anything is written

1. **Name the future answer it would change.** If you cannot, do not write it.
2. **It must not copy something already loaded every session.** A second copy of `CLAUDE.md` is a second
   thing to keep true.
3. **It must not be a quantity.** Counts go stale on their own and nobody notices.
4. **It must not be a decision about the contents of a file.** That belongs with the file.
5. **It must not be a personal detail about someone else**, unless a future answer needs it.
6. **It must not be a method.** Steps, checks and formats belong in the skill that runs them.

Two more rules earn their place. **Write state, never events** — "the host is locked" survives; "we met
on Tuesday" belongs in the iteration log. And **anything a file-move can break — a path, a folder name,
a location — belongs in a folder map, not here**, because memory
may sit outside the workspace, where a rename sweep cannot reach it. Test each line: *would renaming a folder make this wrong?* If yes, wrong store.

**Silence is a valid outcome.** The default answer to "should this go in memory" is no.

## The rules cap

Target about fifteen `feedback_*` files. Soft, because a hard number invites either gaming or a bad
merge — but the justification is not optional: whenever the set runs over target, either propose a cut or
write one line naming why the excess earns its place. Never silently over. **Folding a new lesson into an
existing file is the expected outcome; a new file is the exception that has to argue for itself.**
