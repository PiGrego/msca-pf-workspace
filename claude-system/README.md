# claude-system — how Claude behaves
Behaviour rules have **three homes, and a rule in two of them will eventually be enforced from the stale copy.** Before writing a rule anywhere, name the home that owns it and check the other two.
1. **Your Claude instruction set** (app settings, every conversation) — how Claude talks to you, when it stops and asks, your question and epistemic tags, personal overrides.
2. **`CLAUDE.md`** (workspace, auto-loads) — the project's facts and working rules: the tools and their cues, mandatory loads, model routing, the red-team default, doubt-the-page, decision authorship, map rules, where open questions live.
3. **`memory/`** — the cases that earned each rule, and process rules too detailed for the files above. `CLAUDE.md` states; memory evidences.

`working-conventions.md` is the one-page distillation of home 3 that a newcomer needs before memory holds anything. A fourth home appears once you write a drafting brief: prose taste lives there, and `CLAUDE.md`'s mandatory-load list carries its path.
Procedures are not rules: each lives in its own skill, in `.claude/skills/`, and its `Available:` line says from which ladder step it is worth running.
**The test, both directions: no file answers two questions, and no question is answered in two files.**
