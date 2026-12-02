# An MSCA-PF workspace, empty

A folder structure and a set of tools for writing a Marie Skłodowska-Curie Postdoctoral Fellowship
proposal with Claude, from the first idea to the portal upload. It contains no proposal, no science
and nobody's data: every field is a placeholder and every rule is written for whoever fills them in.
It was extracted from a real application after submission, which is why the tools are shaped the way
they are: each exists because something went wrong without it.

## Start in three steps

1. **Use this template** → *Create a new repository* → **Private** (or download the ZIP). Private,
   because you will fill it with personal data and unpublished ideas.
2. **Open the folder with Claude Code** — the Code tab of the desktop app, the terminal or an editor.
   Nothing to install beyond Claude itself. In Cowork, select the folder and say *"Read CLAUDE.md and START-HERE.md"* first.
3. **Type `/start`.** Claude checks your eligibility with you, then interviews you and fills in the workspace.

From then on a working session is: *"what do I do now?"* to open, the work, *"end of day"* to close. You
need a Claude plan that includes Claude Code or Cowork; no programming, and no git beyond step 1.
Python with a PDF reader (poppler, or the pypdf package) is optional: with it, every quote taken from a paper
is checked by a script; without it, Claude checks each one by re-reading the page.

## The process, day 0 to submission

Ten phases. Each names the folder it fills and the ladder step that turns it on.

1. **Set up.** Claude checks you are eligible, then fills the fields by interview. → `/start`, ladder 1
2. **Read the rules.** They are in `CLAUDE.md`, and they are yours to strike. → ladder 2
3. **Start the rhythm.** A ritual that closes each session, a scratchpad that empties itself. → `Progress/`, ladder 3
4. **Write the idea down.** In your own words, before a template shapes it. → `01-me/`, `02-project/`, ladder 4
5. **Find and court the host.** Profile, direction, meetings, prior-art radar. → `03-host-and-network/`, ladder 5
6. **Build the evidence.** Per-paper analysis, an index, a citation backbone. → `04-literature/`, ladder 6
7. **Turn on the audit.** One tool whose job is to keep the workspace honest and lean. → ladder 7
8. **Draft.** Field by field, with vademecum-1. → `05-drafts/`, ladder 8
9. **Attack the draft.** Check that it is true, then how it would score. → ladder 9
10. **Submit.** Portal mechanics, Part A, Part B2, the checklist. → `06-msca-kit/`, ladder 10

`07-alternative-funding/` runs alongside: the backup schemes you will want listed if this one misses.

## The tools

Each is a skill in `.claude/skills/`, loaded when you open the folder. Type the command, or say it in words.

| Command | What it does |
|---|---|
| `/start` | Sets up a fresh copy; on any other day, tells you the one thing to do now |
| `/end-of-day` | Syncs maps, Gantt, logs and memory, and leaves one committed action for next time |
| `/to-prompt` | Runs the work you queued in `Progress/TO-PROMPT.txt` |
| `/cordis-scan` | Funded projects near yours, what they publish, hosts looking for candidates |
| `/literature` | State of the art: find papers, read one with every quote checked, select the key ones, audit your citations |
| `/check-draft` | Every number and claim of a draft against its source, one section at a time |
| `/mock-panel` | Five hostile evaluators, a consensus score, ten fixes |
| `/metacognition` | Audits the workspace: what drifted, what to prune |
| `wr-ai-ting` | Loads by itself before prose is written: removes the machine cadence, keeps the proposal register |

## How the work is shared

Every action carries one of three tags. **[you]** — you can do it alone and Claude should not spend
tokens on it: reading a paper, sending an email, a strategic call. **[claude]** — autonomous, model tier
named, fire and forget. **[together]** — needs your judgment and Claude's processing at once. That is
what interactive sessions are for, and the safe default when nobody is sure.

Two things are always yours. **Deletes** — Claude moves a file to `_to_delete/` and tells you; you empty it. Every other move is proposed first. And **anyone outside
the workspace** — supervisors, offices, reviewers, anyone at all. Claude never drafts or suggests an
external message unprompted; you ask first, and the ask covers that one message.

## What is in here

- `START-HERE.md`, `CLAUDE.md`, `help.md`, `main_folder_map.txt` — the entry, the rules, the phrasebook, the map.
- `01-me/` … `07-alternative-funding/` — the structure, each folder with its own map and README.
- `06-msca-kit/` — three vademecums (how to write it, how it is scored, what to file and when) and 50 documents.
- `Progress/` — the dashboard, the Gantt, the flow map, five append-only records.
- `.claude/skills/` — the nine tools. `claude-system/` — working conventions and the memory taxonomy.

Each numbered folder has a README that says what lives there and when it starts filling.

## A warning worth reading

The funder facts here — page limits, weights, thresholds, mobility rules — were true for one call and
are marked *verify against the current Work Programme*. Do that. A rule remembered from a previous call
is the cheapest way to lose points. This is not an official European Commission resource.

## Attribution and licence

Built by Gregorio Pisaneschi — github.com/PiGrego — and emptied after his own submission.
The workspace's own text is licensed **CC BY 4.0**: use it, change it, ship it, keep the attribution. Full
text in `LICENSE`. The documents under `06-msca-kit/` belong to others and keep
their own terms: `THIRD-PARTY.md`.
