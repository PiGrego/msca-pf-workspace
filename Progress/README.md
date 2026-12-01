# Progress — the live surface

Four files and three folders. Everything else in the workspace is material; this is state.

- **`next-session.md`** — the single source of "now". Its top panel is the dashboard you open cold:
  where you left off, ONE committed action, the deadlines, your open items. Density lives below the
  fold, never above it.
- **`gantt.html`** — the schedule. Open it in a browser. Set `DEADLINE` in the script once; every other
  date is derived from it. It is also the single source for work packages, milestones and the risk
  register when §3.1 gets drafted.
- **`TO-PROMPT.txt`** — the async scratchpad. Work handed off to a cheaper model or a later run goes
  here as a self-contained brief. Empty means nothing is queued.
- **`project-brain.md`** — the flow map: what feeds what, what blocks what. Topology only, no dates.
  **`project-brain.html`** is its rendered twin: click a node and its own edges come forward. Edit the
  markdown tables first, regenerate the HTML in the same turn — two files, one source of truth.
- **`logs-and-records/`** — five append-only records you consult and never act from.
- **`chat-exports/`** — exported old conversations awaiting reconciliation.
- **`metacognition-reports/`** — one report per audit run.

## The end-of-day ritual, in five lines

1. Detect what changed this session — new files, decisions, feedback not yet written down.
2. Update the folder maps for every folder that changed, in the same turn, and log any rename.
3. Tick the Gantt; append this session's decisions to `logs-and-records/iteration-log.md`.
4. Save what survives a reorganisation to memory: preferences, reasons, relationships. Never paths.
5. Rewrite the top panel of `next-session.md` — **exactly one committed action, with a pre-chewed first
   physical step and a time-box.** No menus. Then close in chat with three lines: what was done, what
   moved on the critical path, what to do first next time.

The ritual is a sync, not a report. If a step needed no change, say so, so it is visible that it was
checked.
