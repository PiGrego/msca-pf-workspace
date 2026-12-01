# Progress — the live surface

Four files and three folders. Everything else in the workspace is material; this is state.

- **`next-session.md`** — the single source of "now". Its top panel is the dashboard you open cold:
  where you left off, ONE committed action, the deadlines, your open items. Density lives below the
  fold, never above it.
- **`gantt.html`** — the schedule. Open it in a browser. Set `DEADLINE` in the script once; every other
  date is derived from it. It is your calendar up to the deadline. The Gantt of §3.1 is another thing: months from
  the start of the action, with no actual dates, as the template asks.
- **`TO-PROMPT.txt`** — the async scratchpad. Work handed off to a cheaper model or a later run goes
  here as a self-contained brief. Empty means nothing is queued.
- **`project-brain.html`** — the flow map: what feeds what, what blocks what. Topology only, no dates. Open it
  in a browser and click a node: its own edges come forward. Its data block is the only copy; `/end-of-day`
  refreshes it.
- **`logs-and-records/`** — five append-only records you consult and never act from.
- **`chat-exports/`** — exported old conversations awaiting reconciliation.
- **`metacognition-reports/`** — one report per audit run.

## Closing a session

Say *"end of day"*. The procedure lives in the `end-of-day` skill, and the files it writes in the Close
contract of `CLAUDE.md`. If a step needed no change it says so, so that you can see it was checked.
