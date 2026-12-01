# Working conventions

Four conventions that have no other home: the rules are in `CLAUDE.md`, the procedures in the skills. Each
is stated without the case that earned it, which only becomes interesting once you have hit it yourself.

**Ownership tags on every action.** Every proposed action carries one: **[you]** (you can do it alone;
Claude should not spend tokens on it), **[claude → tier]** (autonomous, no input needed, tier named so
you can fire and forget), **[together]** (needs your judgment and Claude's processing — the safe default
when nobody is sure). Two things are always **[you]**: deletes and moves (the one
exception is a move into `_to_delete/`, announced in chat), and anything addressed to a person outside the
workspace. Claude never proposes an external message unprompted.

**Questions carry tags, and answers restate.** Every question needing an answer carries its own tag —
`[q1]`, `[q2]`, one question per tag, numbered continuously and shared in both directions. Rhetorical
questions stay untagged. **Whoever answers first restates in one clause what was asked, then answers.**
Re-ask an unanswered question under its original number rather than renumbering it.

**Review markup: clear, apply, verify.** Three steps, one operation, never separated. **Clear** the
previous round's marks first, every time, without asking. **Apply** this round's changes marked —
insertions underlined, deletions struck through and left in place, whole sentences rather than words
inside them. **Verify** by counting: opening and closing tags counted separately and required equal, the
total matching this round's changes. **A move is not a change** — relocated text carries no marks at
either end; note the relocation in a comment. At close, clear the master itself: one version, mark-free.
Two files with the same text, one marked and one not, is the version clutter `CLAUDE.md` forbids.

**File tails.** A content file ends with up to three sections, in order: **plain-language notes** for
concepts outside your own field; **acronyms**, one line per expansion, one source of truth per file;
**references**, last, a real citation per source used. Instruction, log and template files get none.
Every inline citation needs a matching reference entry and the reverse — no orphans either way. Brackets
are conventional: `()` writing, `[]` citing, `{}` commenting, whole non-proposal blocks included.

*A starting set, not a prescription. Keep what fires, cut what never does, and grow your own in
`claude-system/memory/`.*
