---
name: end-of-day
description: "Close a work session in this MSCA-PF workspace: session and failure logs, folder maps, memory, the next-session panel, the Gantt and the flow map, and a checkpoint in chat. Use on \"end of day\", \"wrap up\", \"for today we are done\", \"call it a day\", or any clear session-ending signal."
---

# end-of-day

```
Available:    from setup ladder step 3
Runs:         on any end-of-session phrase
Reads:        CLAUDE.md, including its Close contract · Progress/next-session.md · tail of the session log
Writes:       The files the Close contract names, memory notes, the ladder
Exit check:   next-session.md's top panel holds exactly ONE committed action, and every folder changed
              this session has a map whose entries match its disk contents. Report both, measured.
```

Close a work session. This skill holds the procedure; the Close contract in `CLAUDE.md` holds the names.

Run it fully and autonomously. Do not ask for permission, make the reasonable choice, name the choice, and report once at the end.

## Writes no new file

Every file this ritual touches already exists and is named in the contract below, with two exceptions: a new memory note, and the box of the ladder step that this close completes. The close produces no checkpoint file, no dated summary, no report file. **The report is the chat message.**

## 0 — Resolve the contract

Read `CLAUDE.md` first. Its **Close contract** declares which file fills each slot. A slot with no file is a **skipped step**, named as skipped in the final report. Never invent a file to fill a slot, and never guess a path.

| Slot | What it holds | Common name |
|---|---|---|
| rules | stable facts and rules, auto-loaded | `CLAUDE.md` |
| state | the single source of "now", rewritten each close | `Progress/next-session.md` |
| session log | one row per session, append-only | `Progress/logs-and-records/chats-log.md` |
| decisions | decisions and changes of direction, newest first, append-only, each with its author | `Progress/logs-and-records/iteration-log.md` |
| failure log | what went wrong, the fix, whether it held | `Progress/logs-and-records/failure-archive.md` |
| maps | tree + one-line purpose per entry | `main_folder_map.txt`, `NN_folder_map.txt` |
| renames | old name → new name, date, `watch` | `Progress/logs-and-records/retired-terms.md` |
| views | pages drawn from the state file; only their data blocks change | declared in rules |
| memory | what survives reorganization | the memory tools, or `claude-system/memory/` |
| driver | the date or milestone the project is steered by | declared in rules |
| priority | how to pick the one committed action | declared in rules |

If the workspace declares none of this, the ritual is one step: say in chat that it has no close contract, and stop.

## Steps, in order

Order matters. Failures come before state, because a failure changes what the next session should do. Views come after state, because they are drawn from it. Maps come last, because every step before them can move a file.

**1 — Load.** Read rules, state, and the tail of the session log. Say in chat which were read.

**2 — Scope.** List what *this* session changed: files created, renamed, moved, deleted; decisions taken; questions opened and closed; anything decided but not yet written down. The last closed row in the session log is the boundary — only work after it is in scope.

**3 — Session row.** If the session log has no open row for this session, write it now **and** record the missing row as a failure in step 4. A log written only at the close loses every session that ends abruptly, which is most of them.

**4 — Decisions and failures.** Append this session's decisions to the decisions log, newest first, each with its author tag; a correction goes above the entry it corrects, never over it. Then append this session's failures to the failure log in its own row format, including the ones caught and corrected in the same session. Catching one is luck; the log is what turns luck into process. Read the log before proposing any new rule: if a failure of that shape is already there, the question is not what rule to add, it is why the existing fix did not hold.

**5 — Memory.** File only what survives reorganization: preferences, why a decision was made, who to ask for what, durable relationships. Test every line — *would renaming a folder make this wrong?* If yes, it belongs in a map, not in memory. Convert relative dates to absolute. Light consolidation only; flag it in the report if memory feels overgrown. A method (steps, checks, a document format, how a kind of task runs) is not memory: propose the edit to the skill that covers it, or a new skill, and name it in the report.

**6 — Rules.** Update the rules file only if a procedural rule actually changed this session. If nothing changed, say so. A rule already carried somewhere else is not added here: one rule, one home, because the stale copy is the one that gets enforced.

**7 — State.** Rewrite the state file in two layers.

*(a) The panel at the very top.* This is the one output that matters, because it is read cold, alone, days later. Hard cap about 15 lines. Exactly these parts:

- **Where you left off** — one line.
- **⚡ NOW (you committed to)** — ONE action, imperative, carrying a pre-chewed first physical step ("open a chat and say X", never "think about Y") and a time-box. No menu. No second option.
- **Next, probably** — at most one line, and only if it is genuinely useful.
- **Deadlines** — a table, at most 6 rows, hard dates only, nearest first, bold anything inside two weeks.
- **Open [you]** — one line.

Pick the committed action by the workspace's declared priority rule; the nearest hard deadline breaks ties. Keep the fold line below the panel intact — density lives below it, never above it.

*(b) Below the fold.* The state restore: remove what closed — the session log already records it, so the state file keeps only what is open. Name each open item by a short title, never a number, and group the items by what they serve. Advance the active task. Recompute every days-away figure from today’s date.

*(c) Open questions here are a MIRROR, not the source.* Their home is the live artifact where they are used. Refresh the copy from those artifacts, mark it as a mirror, and when the two disagree the live artifact wins.

**8 — Views.** If the contract has a `views` slot, refresh each listed page from the state file you just wrote: the as-of date where the page has one, what closed, dates that moved, rows or nodes added or retired. Change the page's data block only — never its code, layout or styles. The state file wins wherever the two disagree. Do not invent a date. A date the state file does not carry stays as it was. A row that needs a date the state file does not carry is not added; the report names it. Confirm the edit: the block parses (evaluate it in a script runtime when one is available, else re-read it), no edge or predecessor points at a retired id, and the file still ends with its closing tags. Name in the report which pages were refreshed.

**9 — Maps.** For every folder that changed, run a disk-against-map pass. Compare the actual contents, and compare the map's own header against its own name — a renamed map often still calls itself by the old one. Read-confirm each candidate mismatch before editing. Then update that map, and the top-level map if the folder-level picture changed.

A map is the file tree, one line of purpose per entry, and state tags. Nothing else. No status words (*pending, draft v2, TODO, not yet sent*), no bare dates, no key-facts, workflow, scoring or versioning blocks, no migration history. Each of those has one home elsewhere: rules → the rules file · status → the state file · how a record is structured → that record's own README · what changed → the session log.

Never write a map from an inventory, a seed record, or an earlier map. Write it from the disk. A map built from a representation of the workspace instead of the workspace is the same failure as a number read off a rendering instead of out of the file that produced it.

**10 — Rename protocol.** If this session renamed, moved, or reclassified anything — a file, a folder, or a term:

1. grep the OLD name across the workspace **and** across memory. Memory is the half a workspace-scoped sweep misses, and it is not optional.
2. fix every hit in this same session.
3. add a row to the renames register: old → new, today's date, `watch`.

**11 — Close in chat.** If the session started with stated objectives, report each first: ✅ hit · ⬜ missed (reason, carried to the state file) · ➕ unplanned. Then three lines: what was done · what moved on the critical path · what to do first next session. Then the checkpoint:

- **Done** — 1 to 3 lines.
- **Not done / blocked** — 1 to 3 lines, or "—".
- **Next** — ONE task, sized to the next working block, with a one-line *done when*. It must be the same action as "You committed to".
- A flag if a milestone falls inside two weeks.

Name any step that needed no update, so a skip reads as a check rather than as an omission.

Last: fill the session log row's close columns and set its status.

## Constraints

- Autonomous. Do not wait for input.
- The close is a judgement pass over what the day meant. It runs in the researcher's own chat, never queued for another run (`Progress/TO-PROMPT.txt`) and never handed to a cheaper model. If a session ends with the records unsynced, say so and leave it for the researcher.
- Deletes and moves are the researcher's act: propose, never execute, except a move into `_to_delete/`, announced in chat.
- No irreversible external action: no mail, no submission, no deletion outside the workspace.
- Never invent a date, a citation, a URL or a count. Anything unchecked is tagged `[unverified]`; any number not measured is tagged `[estimate]`.
- Follow the workspace's own naming and tone conventions, not this file's.
