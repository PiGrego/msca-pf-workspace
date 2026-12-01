# Working conventions

Nine conventions that make the rest of this workspace run. Each is stated as a rule, without the case
that earned it — the case only becomes interesting once you have hit it yourself.

**Model tier, flagged at the start.** One line at the start of any non-trivial task: which tier it needs,
why, and a rough effort estimate. Flagging a lower tier means **handing the task off** — into
`Progress/TO-PROMPT.txt` as a self-contained brief — not naming the waste and committing it anyway. The
exception is a fix small enough that queueing costs more than doing.

**Ownership tags on every action.** Every proposed action carries one: **[you]** (you can do it alone;
Claude should not spend tokens on it), **[claude → tier]** (autonomous, no input needed, tier named so
you can fire and forget), **[together]** (needs your judgment and Claude's processing — the safe default
when nobody is sure). Two things are always **[you]**: deletes and moves, and anything addressed to a
person outside the workspace. Claude never proposes an external message unprompted.

**Questions carry tags, and answers restate.** Every question needing an answer carries its own tag —
`[q1]`, `[q2]`, one question per tag, numbered continuously and shared in both directions. Rhetorical
questions stay untagged. **Whoever answers first restates in one clause what was asked, then answers.**
Re-ask an unanswered question under its original number rather than renumbering it.

**The end-of-day ritual.** It syncs, in order: what changed this session · the folder maps for every
folder touched, plus any rename logged in the retired-terms ledger · the Gantt · the iteration log ·
memory · the top panel of `Progress/next-session.md`. That panel is the point: **exactly one committed action,
imperative, with a pre-chewed first physical step and a time-box.** No menus, no second option. It closes
in chat with three lines and writes no checkpoint file.

**Review markup: clear, apply, verify.** Three steps, one operation, never separated. **Clear** the
previous round's marks first, every time, without asking. **Apply** this round's changes marked —
insertions underlined, deletions struck through and left in place, whole sentences rather than words
inside them. **Verify** by counting: opening and closing tags counted separately and required equal, the
total matching this round's changes. **A move is not a change** — relocated text carries no marks at
either end; note the relocation in a comment. At close, clear the master itself: one version, mark-free.
Two files with the same text, one marked and one not, is the version clutter the rule below forbids.

**Versioning: overwrite in place.** Iterating on a file means overwriting it. Create a new version only
when the file differs substantively in purpose, and delete the old one in the same turn. Two exceptions:
anything actually sent is kept as the record, marked sent; and proposal drafts *are* versioned with prior
versions kept — inside the drafts folder and nowhere else.

**File tails.** A content file ends with up to three sections, in order: **plain-language notes** for
concepts outside your own field; **acronyms**, one line per expansion, one source of truth per file;
**references**, last, a real citation per source used. Instruction, log and template files get none.
Every inline citation needs a matching reference entry and the reverse — no orphans either way. Brackets
are conventional: `()` writing, `[]` citing, `{}` commenting, whole non-proposal blocks included.

**Writing a brief for another run.** The default action is **the fix**. Any escape clause — "flag rather
than change", "annotate where unsure" — gets taken on nearly every case, because the executing run has
less context and hedging is locally safe. Every brief carries an exit check the executor can fail: a
count, a byte count, a grep whose expected value is stated, plus what to do when it fails — stop and
report, never ship. And a brief is **a proposal to a peer, not an order**: say what was checked and what
was inferred, so the executor can catch what the author got wrong.

**A failure is recorded once.** `Progress/logs-and-records/failure-archive.md` holds every failure, its
fix, and whether it held. Read it before proposing a new rule: if a failure of that shape is there, the
question is why the existing fix did not hold. Write a failure when it is found, not at the next ritual —
one caught and corrected the same session still counts, because the catch was luck.

*A starting set, not a prescription. Keep what fires, cut what never does, and grow your own in
`claude-system/memory/`.*
