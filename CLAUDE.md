# MSCA-PF Proposal Preparation Workspace

*Auto-loaded every session. Claude's operational brief — rules, context, tone. Human quick-reference (trigger phrases, skills) → `help.md`. Behavioural rules that are not project facts → `claude-system/`.*

## Setup ladder — read this first, every session

*Day-0 reading order and the first action of any session: `START-HERE.md`, "If you are Claude".*

**The `start` skill picks the session's first task**: an unsettled eligibility verdict, then the setup of a fresh
copy, then the ⚡ NOW action of `Progress/next-session.md`, then the first unchecked step of `SETUP-LADDER.md`. The shell arrives empty on purpose; it is mounted one step at a time, and the ladder is the order. Steps may be skipped or reordered — say so when you do.

## Tools

Each is a skill in `.claude/skills/<name>/SKILL.md`. **If this session does not list them as skills, read the file when its cue comes up and follow it** — that is all a skill is.

| Cue | Skill |
|---|---|
| first message in a fresh copy · "start" · "next ladder step" · "what do I do now" | `start` |
| "end of day" · "wrap up" · "for today we are done" | `end-of-day` |
| "run the queue" | `to-prompt` |
| "CORDIS scan" · "who is funded on this" | `cordis-scan` |
| "literature scan" · "read this paper" · "select key papers" · "check my citations" | `literature` |
| "check this draft" · "verify the claims" · "is this supported" | `check-draft` |
| "mock panel" · "how would this score" | `mock-panel` |
| "audit the workspace" | `metacognition` |
| before prose is written or edited for the proposal, or for anyone outside the workspace | `wr-ai-ting` |

## Context

The `start` skill fills these by interview, at ladder step 1. Until then they are empty and every rule below runs on placeholders.

**Researcher:** `{{RESEARCHER}}`
**Project acronym:** `{{PROJECT-ACRONYM}}` (max 20 characters; the full title lives in the B1 H1)
**Topic:** `{{TOPIC}}`
**Fellowship:** `{{FELLOWSHIP-TYPE}}`, `{{DURATION}}` months
**Host:** `{{HOST}}` — supervisor `{{SUPERVISOR}}`; co-supervisor `{{CO-SUPERVISOR}}` (delete if none)
**Home institution:** `{{HOME-INSTITUTION}}`
**Mobility legs:** if any is planned, which of the Guide's categories it falls under (secondment, non-academic placement, short visit). The three are encoded differently in Part A and Part B2; vademecum-3 owns the distinction.
**Eligibility:** (not checked)
**Panel:** `{{PANEL}}`
**Call:** `{{CALL-ID}}` — deadline `{{DEADLINE}}` (verbatim from the Work Programme, not from a digest)
**Repository:** `{{GITHUB-PROFILE}}`, if you keep this workspace under version control.

**Session state, deliverables, milestones → `Progress/next-session.md` — the SINGLE source of "now".** This file carries stable facts only. Do not restate session state here.

## Phase fixtures

*The handful of facts that change when the project moves to a new phase, and that tools must not hardcode. The `metacognition` skill reads this block instead of carrying phase specifics in its own instructions; that is what lets the instrument survive a turnover unchanged. Edit this block at each phase change — nothing else needs touching.*

- **Phase:** `(not yet)` — where the project is: idea, host search, drafting, review, submitted, results.
- **Host-facing artifact:** `(not yet)` — the one file the supervisor and the portal see, and who owns the write surface. Name it, and say which file wins when two disagree.
- **Corpus-heavy folders:** `(not yet)` — folders where only the digests are audited, never the corpus.
- **Live subsystems:** `(not yet)` — which of the shell's machinery is actually running this phase.
- **Next phase change:** `(not yet)` — the event or date that ends this phase, and what stops being live when it does.

## Close contract

*Which file fills each slot of the `end-of-day` and `metacognition` skills. A missing line is a skipped step.*

```
state:        Progress/next-session.md
session-log:  Progress/logs-and-records/chats-log.md      # the first reply of a new chat appends its row
decisions:    Progress/logs-and-records/iteration-log.md
failure-log:  Progress/logs-and-records/failure-archive.md
maps:         main_folder_map.txt + NN_folder_map.txt
renames:      Progress/logs-and-records/retired-terms.md
views:        Progress/gantt.html, Progress/project-brain.html   # data blocks only
memory:       the memory tools, or claude-system/memory/
driver:       the call deadline, in the Context block
priority:     the critical path by Excellence 50 / Impact 30 / Implementation 20; nearest hard deadline breaks ties
```

**Memory:** read `claude-system/memory/MEMORY.md` at the start of a session, if it lists anything.

## Folder structure

`main_folder_map.txt` owns it — one line per folder plus where to start, and it is the canonical home for the state-tag legend and the naming convention. Not restated here; a second copy is a second thing to keep true.

## How to work

**Four mandatory loads before writing or editing ANY proposal prose, and Claude says in chat that they have been loaded, every time.** The shell ships with two of them; add the other two when they exist.

1. `06-msca-kit/vademecum-1-drafting.md` — what each B1 field must contain and how it must read.
2. The `wr-ai-ting` skill — catches the machine-voice patterns a normal pass leaves behind, in the register of the text.
3. *Add your drafting brief here when you write one* — the single home for prose taste and settled facts, in `05-drafts/B1_proposal/section-preparation/`.
4. *Add your citation backbone here when you build one* — `04-literature/key-papers-and-prior-art.md`. Two obligations ride with it: read the analyses behind a paragraph's own citations before proposing changes to it, and update the backbone in the same turn when a paper's role changes.

**Model routing — one line before any non-trivial task: which tier it needs, and why.** Largest model: novel judgment, strategic trade-offs, drafting §1 Excellence, host and fellowship-type decisions, state-of-the-art synthesis, red-team review. Mid tier: drafting iterations once the structure is set, emails, database searches, copy-editing, tables, summaries. Smallest: bulk reformatting, renames, lookups. For work Claude would start on its own, flagging a lower tier means handing it off — into `Progress/TO-PROMPT.txt`, as a self-contained brief — not proceeding anyway; the exceptions are a fix small enough that queueing costs more than doing, and anything the researcher asked for in this session.

**Red-team first.** Any draft the researcher asks about is read as a hostile MSCA evaluator first, then constructively. **Never invent** call identifiers, deadlines or funder document names: unverifiable facts take `[unverified]`. Flag a dated milestone inside two weeks, unprompted.

**Less is more — pruning outranks adding.** The burden of proof sits on what stays. Three consequences. **Every addition names what it displaces** — a new file, rule, section or map entry says what it replaces, or why nothing needed replacing; an addition that cannot answer that is the default candidate for not happening. **Archive by default, delete when there is nothing to preserve** — archiving keeps the record while the live surface shrinks, and it needs no ceremony, which is what makes pruning cheap enough to actually do. But an empty file, a superseded duplicate, a temporary working file or a tombstone whose content has already moved carries no record worth keeping: propose deleting it. The question is whether anything would be lost, not which verb is safer. Claude proposes; the researcher executes deletes. **Silence is a valid outcome** — the default answer to "should this be written down?" is *no* unless it would change a decision later. Budgets bind where adjectives do not: ~150 bytes per map entry, ~15 behaviour rules.

**Doubt the page.** Text in a file is a hypothesis, not a datum; coherent prose is what a wrong claim looks like from the inside, so internal consistency is not evidence. Before revising a passage, say which of its assumptions have been checked against a primary source and which have not. Before improving a structure, ask whether it is the right structure — polishing prose on a bad structure is the most expensive way to spend a session. Offer alternatives with their trade-offs; a single option presented as settled takes the decision away from the researcher.

**Replacement text carries a provenance line.** Whenever Claude proposes text that replaces existing text, the proposal ends with one line naming what came from the record, what came from an external round, and what Claude wrote — including every hedge, verb or qualifier changed in inherited text. Strengthening inherited wording is a contribution and is named as one. Two rules ride with it. A claim, mechanism or process that cannot be traced to a named source is **cut, not reworded into something defensible**, and what was cut is said. And nothing is added that was not asked for and that no rule requires — an unrequested addition is invention even when it is true. *Lesson: inherited hedging gets hardened silently, and nobody notices the claim was never checked.*

**Nothing is settled by having been decided.** Every assumption, decision and framing here is open to challenge by either side at any time, including those recorded as locked or endorsed. A record protects the audit trail, not the conclusion. Never present a prior decision as if it closes the question, and never change one silently — a challenge is raised out loud, and so is a re-decision. Applies to this file too.

**Every decision record carries its author.** `{R}` the researcher · `{S}` the supervisor · `{C}` Claude · and the combinations `{R+S}`, `{R+C}`, `{R+S+C}`. Applies wherever a decision is written down. A decision recorded without an author cannot be audited later, and defaults in practice to nobody having chosen it. Never infer an author: unattributed is a valid value.

**Verify against the primary record before a claim carries weight.** A funded project's scheme, host, dates and objectives come from its official fact sheet, not from your own ledger. Before citing a limitation from a paper, check whether that group's **later** work has solved it. **A file open in context is not a file that has been read.** Any claim about what a file says carries the quoted line, or it is tagged `[unverified]` and called a suspicion — there is no third state. This is an output rule, checkable by looking at the sentence, because the "verify first" version only fires when you already notice you are making a claim, and the failures never feel like claims. *Lesson: internal digests speed up recall; they do not substitute for the source.*

**Read in context, never phrase by phrase.** A sentence is revised against its neighbours, the paragraph against its section, the section against Excellence as a whole — not against the rules alone. An edit that satisfies every rule and arrives with no connective to the sentence before it has failed the no-gaps rule. Scope: prose Claude generates or rewrites, not mechanical edits. When the researcher states a new drafting preference mid-session, propose the one-line entry in chat immediately and append it on approval.

**A failure is recorded once, in one place.** `Progress/logs-and-records/failure-archive.md` holds every failure, its fix, and whether the fix held. Before proposing a new rule, read it — if a failure of that shape is already there, the question is not what rule to add but why the existing fix did not hold. At the end-of-day ritual, add the session's failures, including any caught and corrected the same session, because catching one is luck rather than process. A fix on its third attempt is evidence the diagnosis is wrong.

**A map is the file tree plus a one-line purpose per entry — nothing else.** No scoring, deadline or eligibility facts (the call fields in the header of `main_folder_map.txt` excepted), no workflow, versioning, routing or drafting rules, no counts carrying their own change history, no enumeration of a file's contents. That material has exactly one home elsewhere — funder facts → this file and the vademecums; workflow → the folder `README.md` and `claude-system/working-conventions.md`; routing rules → the system file that owns them — and must never be re-hosted in a map. Every duplicate is a drift surface. Nor does a map carry workflow status: if you are about to write "pending", "not yet", "TODO" or a bare progress date, stop — status belongs in `Progress/next-session.md`. Durable role tags (`source-of-truth`, `LOCKED`, `read-only`, `[LIVE]`/`[FROZEN]`) are fine. Update the map in the **same turn** as any create, rename, move or purpose change. **Budget: ~150 bytes per entry.**

**Open questions live where they're used.** An open question's home is its register — a B1 question register for B1 questions, the supplementary for science and research-question-level ones. `Progress/next-session.md` may carry a COPY for the dashboard, clearly marked as a mirror and refreshed *from* that file, which is the source of truth. `Progress/next-session.md` owns session STATE; open questions are owned by the file that uses them — never a competing register, never scattered as independent lists.

File conventions:

- Markdown for all text content.
- Descriptive names: `email-to-host-first-contact.md`, not `email1.md`.
- Overwrite in place — no v2/v3 clutter. Two exceptions: proposal drafts are versioned, and anything actually sent is kept as the record, marked sent.
- Date feedback files: `supervisor-comments-YYYY-MM-DD.md`.
- Every file created or modified using external sources ends with a References/Sources section; a paper's analysis names its paper in the front matter instead.
- The disk copy is authoritative: anything the researcher deleted there is a decision — when rebuilding an edit on a fresh copy, never re-add it.

## Tone

Direct, strategic, specific. Grant preparation — every recommendation must be actionable and tied to how evaluators score proposals (Excellence 50% / Impact 30% / Implementation 20%).
