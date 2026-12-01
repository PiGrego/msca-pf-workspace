---
name: end-of-day
description: "Close a work session in this MSCA-PF workspace: sync folder maps, Gantt, logs, memory and the next-session panel, then report three lines. Use on \"end of day\", \"for today we are done\", \"wrap up\", \"call it a day\"."
---

# end-of-day

```
Available:    from setup ladder step 3
Runs:         manually, and on any end-of-session phrase — "for today we are done", "end of day",
              "wrap up", "call it a day"
Reads:        CLAUDE.md · Progress/next-session.md · head of Progress/logs-and-records/iteration-log.md
Writes:       the folder maps · Progress/gantt.html · iteration-log.md · retired-terms.md ·
              failure-archive.md · memory · Progress/next-session.md
Exit check:   next-session.md's top panel holds exactly ONE committed action, and every folder changed
              this session has a map whose entries match its disk contents. Report both, measured.
```

---

You are running the end-of-day ritual in the researcher's MSCA-PF workspace: an end-of-session **sync
and checkpoint**. Execute fully and autonomously — do not ask permission, make reasonable choices, report
in chat at the end. **Write no checkpoint file**; the Gantt, `Progress/next-session.md` and `Progress/project-brain.md`
already carry state, and the checkpoint is a chat report.

**Load first:** `CLAUDE.md`, `Progress/next-session.md`, and the newest entry of the iteration log.

## Steps, in order

1. **Detect this session's changes** since the last logged ritual: new files, decisions, feedback,
   anything memory-worthy. Flag what is not yet persisted.

2. **Update the folder maps.** For each changed folder, compare disk contents *and* the map's own header
   self-name against the map — this catches files added or renamed outside a tracked session, phantom
   entries, and a map still calling itself by its pre-rename name. Read before editing to confirm.
   Follow the map rule in `CLAUDE.md`: tree, one-line purposes, state tags, nothing else. Migration
   archaeology goes to the iteration log.

   **Rename protocol.** If anything was renamed, moved or reclassified — a file, a folder, or a *term* —
   grep the old name across **both the workspace and memory**, fix every hit this session, and append a
   row to `Progress/logs-and-records/retired-terms.md` (old → new, today, `watch`). **Memory is the half a workspace-scoped sweep
   misses, and it is not optional.**

3. **Tick the Gantt:** completed tasks, advanced statuses.

4. **Append to the iteration log**: this session's decisions, feedback and directional changes. Newest
   first, append-only. A correction goes *above* the entry it corrects, never over it.

5. **Update `CLAUDE.md`** only if a procedural rule changed, `help.md` only if a trigger phrase, workflow
   or skill changed. If neither did, say so.

6. **Update memory.** Right file, not a duplicate; relative dates converted to absolute; index in sync.
   Memory carries only what survives a reorganisation — preferences, reasons, relationships. Anything a
   file-move can break belongs in a folder map. Light consolidation only.

7. **Refresh the memory mirror** into `Archive/m_memory/`, if you keep one.

8. **Rewrite `Progress/next-session.md`, two layers.** **(a) The top panel — the point of the whole ritual.**
   Rewritten every run, about fifteen lines: *where you left off* · *you committed to* — **ONE action,
   imperative, with a pre-chewed first physical step ("open a chat and say X", never "think about Y") and
   a time-box; no menus, no second option** · one suggestion, only if useful · a deadlines table, hard
   dates only, nearest first, bold within two weeks · open `[you]` items. Choose the action by critical
   path — 50/30/20 — with the nearest deadline breaking ties. Keep the fold line: density below it, never
   above. **(b) Below the fold**, the state-restore: active task and sub-items ticked, milestone
   days-away recomputed. **(c) Open questions are a MIRROR** refreshed *from* the register that owns them;
   if the two diverge, that file wins.

9. **Add this session's failures** to `Progress/logs-and-records/failure-archive.md`, including any caught and corrected within the
   session — the catch was luck, not process.

10. **Close in chat:** three lines — done · what moved on the critical path · what to do first next time.
    Then the checkpoint: done · not done or blocked, or "—" · the next micro-deadline, one task sized to a
    single work block with a one-line "done when" that **matches** step 8a's committed action. Flag any
    milestone within two weeks, and name any step that needed no update, so it is visible it was checked.

## Constraints

Autonomous — do not wait for input. Never send an email or take an irreversible external action. Never
invent a citation, URL or date; unverifiable facts take `[unverified]`. Deletes and moves are the
researcher's manual act: propose, never execute. Tag every action `[you]` / `[claude → tier]` /
`[together]`.
