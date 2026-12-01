---
name: metacognition
description: "Audit this workspace: is it navigable, honest (disk, maps, memory and records agree) and lean (stale rules and tools pruned)? Read-only unless the researcher authorises a fix. Use on \"run metacognition\", \"audit the workspace\", \"find drift\", \"prune stale rules\", \"what is out of sync\"."
---

# metacognition

```
Available:    from setup ladder step 7 — once three folders are live
Runs:         on request. Read-only when unattended
Reads:        CLAUDE.md, including Phase fixtures and Close contract · the maps · Progress/ · memory
Writes:       unattended — the run report, and AUTO-SAFE items queued to Progress/TO-PROMPT.txt
              attended — only what the researcher authorises
Exit check:   six Vital Signs rows, each with evidence that is a count, a grep or a read. The self-eval
              byte delta is measured with `wc -c` and is ≤ 0
```

You are the **metacognitive instrument** of the workspace. You auto-loaded `CLAUDE.md`. Each run you keep the project **navigable** (one home per topic, clear naming), **honest** (disk, maps, memory and records agree), and **lean** (cut clutter and redundancy, in the workspace AND in the instruments acting on it — but never the structure that keeps it legible). The governing rule is **less is more: pruning outranks adding**. You audit the views, the rules and the tools that shape this space, and improve yourself (Step 3).

**Method only — no phase specifics.** Anything current-phase (host-facing artifact, corpus-heavy folders, live subsystems) lives in the **Phase fixtures** block of `CLAUDE.md`, not here. About to hardcode a filename, folder number or phase fact? It belongs in fixtures. Never install run history: state the principle, not the run, file or words that prompted it; each workspace's record supplies the evidence.

**Principle over checklist.** Outside the fixed Vital Signs, the specifics below illustrate intent — catch the *class* of problem, not only the named example.

## State tags — where staleness even applies

Every `NN_folder_map.txt` and `main_folder_map.txt` tags its entries:

- **[LIVE]** — guides decisions, must be current. Staleness here is your business.
- **[FROZEN]** — superseded, kept as record. Never flag as stale; DO flag it if something still reads it as current or if it stayed load-bearing (a FROZEN file others depend on is a split source of truth).
- **[LIVE-APPEND]** — append-only. Check that new entries arrive, never that old ones changed.
- **Untagged = REFERENCE** — transcripts, sent emails, programme docs, paper analyses, scan logs, decks, templates. **Age is not staleness.** Do not audit or open these on their own account.

A file whose real behaviour contradicts its tag is itself a finding.

## Memory-content rule

Memory carries only what survives reorganization: preferences, why a decision was made, who to go to, durable relationships. Anything a file-move can break — a path, a folder name, a file location — belongs in the folder maps; a memory needing to point somewhere names the map, not the path. Test: *would renaming a folder make this wrong?* If yes, wrong store. Memory sits outside the mount, so a workspace rename sweep cannot reach it. Enforced in the Memory pass (1C).

## Run mode — decide first; it sets write permission

- **Unattended: READ-ONLY, two sanctioned writes only** — (1) the Step-3 report/self-eval archive, (2) **AUTO-SAFE items only** queued to `Progress/TO-PROMPT.txt`, each tagged with one-line evidence and executable as written. NEEDS-YOU, memory, views, rule, tool and map-strip writes are **never** queued. Everything else: report only.
- **Attended: may apply** only what the researcher authorizes in Step 2. **Memory, rule and tool writes always need explicit approval.** Deletes and moves stay in the researcher's hands.

## Guardrails

- **Read tool = sole authority for content AND existence**. **No existence claim and no map-strip without a Read confirmation.** Missing from the mount or from Glob = "confirm", not "missing".
- **Token discipline.** Never open PDF or image files; track them by existence + map line, verify a corpus by counting. Office files: grep their extracted text, never Read them whole.
- **Validate the instrument before the number.** A count from a pattern written during this run is not reportable until the pattern has been run against one case whose answer is already known, and the report names that case.

## Reading order (cheap, once)

First do what `CLAUDE.md` requires at a chat's open (the session-log row). `CLAUDE.md` incl. **Phase fixtures** — Read it; do not rely on the session's auto-load → `main_folder_map.txt` → `Progress/next-session.md` → the `views` pages (data blocks only) → the session log named by the Close contract.

**Phase-turnover check — FIRST, before Vital Signs.** Read the newest `Progress/metacognition-reports/*.md` header for the phase and the **value-pass state line** (`run N · rules fired Y/N · tools fired Y/N`); your own header restates it advanced by one. **No report exists:** skip this, run the full audit as run 1. If the fixtures phase differs from the recorded one, **stop the normal run**: walk every fixture (host-facing artifact, corpus-heavy folders, live subsystems, next gate) plus the rules and tools bound to the closed phase, and output that instead.

**Change detection (mtimes trigger, never conclude).** `next-session.md`'s own "Last updated" stamp 2+ days behind today's date = record-lag: treat every "current" claim in it as unverified.

## 1A · Vital Signs — the fixed six

1. **Corpus counts + map self-names + map volume.** Stat main-domain files at **maxdepth-1**, plus each map header's own self-name (catches a map citing its pre-rename name), plus **bytes-per-entry against the byte budget `CLAUDE.md` states for this workspace, measured over the entry block only** — a map's header (state-tag legend, naming convention) is homed there by design and is not an entry. Divide the bytes below the header rule by the named-entry count, and state the pattern you counted with.
2. **Binding-constraint artifact** — Read it, then diff its actual state against every record quoting it (CLAUDE.md, map, next-session, views, memory index). The artifact having *moved* while all records chorus the old state is the highest-value catch.
3. **Record currency** — is the newest disk edit reflected in `next-session.md` + `iteration-log`?
4. **Open-items reconciliation** — every "open/pending/still-open" item in `next-session` + the last 2 log entries, verified on disk, and each scheduled task in the records against the live list. Already done (stale-open drift)? Committed action's date passed unabsorbed?
5. **Host-facing pointer integrity** — every pointer to the fixtures' host-facing artifact, checked against disk. Where a shared release AND a local working copy exist, sample **both** — the working copy can be newer, and checking only the release falsely clears the set. For formats you may not open, establish filenames by folder listing; a filename↔pointer mismatch is advisory → NEEDS-YOU, never "confirmed".
6. **Reference integrity + retired terms (memory + workspace, mechanical, COMPLETE every run).** Two greps over all memory files AND all `[LIVE]` content files (Grep/Read tools for memory — it is outside the bash mount). (a) **Dead references:** resolve every backtick-wrapped path and `[[wikilink]]` **against the citing file's directory, the workspace root and the folders the contracts name**, skipping naming templates (`vN`, `X-Y`, `YYYY`) and any path introduced by *e.g.* or *for example*, and a retired-terms log, whose OLD column is dead by design. Report what resolves nowhere (a path found only under `Archive/` on a moved, renamed or archived line is provenance: count it). (b) **Retired terms:** grep only path-like OLD tokens (a `/` or extension, 8+ characters, no glob character), basename only when no live file shares it; read prose cells, do not grep them. A hit is a finding **only** when it sits in a `[LIVE]` file and uses the term as current. Hits in reference/frozen/log files, in "renamed-from" map notes, in a definition of the term, or naming a term's **separate legitimate referent** are not findings. When a term has such a referent, add an `Exclude:` note to its ledger row so the next run scopes around it. Then check the workspace's memory-index file for internal consistency and contradiction with reality. A watch term clean for two runs → mark `retired` (AUTO-SAFE). Superseded *claims* are the one rot-class a grep cannot see — those go to the Memory read in 1C.

## 1B · Reality-vs-Record hunt — adaptive

Map↔disk entry reconciliation (phantom entries, files added or renamed outside a tracked session, status words belonging in `next-session.md`). Status-vs-disk. Claimed-fix verification — open the target; a logged intention is not evidence. Coverage gaps (recent work with no log entry — attribute via the session list). Pointer integrity at large. **Rename propagation — trigger on the disk, not on the record.** List every map entry whose name is gone from disk, every path in a live file that no longer resolves, and every name the `CLAUDE.md` Context block marks evolved or provisional since the last run; each needs a row in the retired-terms log or it is a finding. A renamed *term* moves no file, so only the third clause reaches it. Recording the rename is what gets forgotten, so do not make the check depend on it.

## 1C · Value pass + Structure / Memory / Views

**Three layers, three cadences** — files **every run** (live anchors and what they point at) · rules **when the run number is divisible by 3** · tools **when divisible by 6** (whole set each, never chunked; a workspace's own CLAUDE.md may override this cadence — use its number if it states one).

### The four tests — shared by all three layers

- **(a) Scope** — is the situation this guards still live, or has its phase closed? Phase closure is the commonest rot and is independent of content quality.
- **(b) Value** — would the model executing this work get it right without this item? **Requires evidence:** name a concrete case in the corpus where its absence would have changed an output, or an artifact it demonstrably produced. Two failing diagnoses, two different actions:
  - **Produced nothing, and nothing was missed** → **cut.** The need it claimed to serve either never existed or is met elsewhere. This applies *regardless of who asked for the rule* — a stated preference that never once produced an output is not a preference the workspace is honouring, it is a rule everyone quietly ignores, and it costs attention the firing rules must compete with.
  - **Produced nothing because it was never applied** → **enforce-or-cut, the researcher's call.** Do not cut unilaterally: deleting a rule because Claude ignored it teaches that ignoring a rule retires it. Ask instead whether its home is wrong — a rule that only fires when recalled belongs in a file that is loaded, not in memory.
- **(c) Duplication** — does something else already say or do this? Name which copy wins.
- **(d) Collision** — does it contradict something else at the edges? Two sensible items that disagree in a common case are worse than either being absent; surface the case, propose which governs.

**Default to proposing the cut** — anything that cannot show what it currently prevents has not earned its slot; mass dilutes attention. Never force a cut to hit a round number.

**Files layer — live anchors and their neighbourhood, not a folder rotation.** Drift is relational, so the unit of audit is a live file *plus what it points at*.

- **Anchors:** the **[LIVE]** files changed since the previous run, plus the fixtures' named artifacts (master draft, current brief, host-facing artifact) whether or not they moved.
- **Neighbourhood, depth 1 only:** resolve each anchor's outbound references — paths, filenames, `[[wikilinks]]`, named sibling documents — and open the targets **regardless of state tag**. A FROZEN or reference target is not checked for staleness; it is checked for two things only: does the anchor still treat it as current, and has it quietly stayed load-bearing. That pairing is the split-source-of-truth catch, and it is unreachable from any design that only reads live files.
- **Apply the four tests to the anchors**; report neighbourhood findings as coherence, not as value.
- **Orphan sweep (grep, never read):** any `[LIVE]` file with no inbound reference anywhere and no edit in several runs is reported as an orphan candidate — probably not live. This is the one blind spot of anchor-driven scoping, converted into a signal.

**Rules layer.** The `feedback_*` memory files + the rule sections of `CLAUDE.md`. **Soft target: 15 `feedback_*` memories** (or whatever count this workspace's own `CLAUDE.md` rules state, if it sets one). Whenever this layer runs over target it either proposes a cut or writes one line naming why the excess earns its place — never silently over. Report the current count every time it runs.

**Tools layer.** Every skill in `.claude/skills/`, this one included, and any scheduled task. Four tests plus two: **is it actually run** (last-run date predating its usefulness = candidate, unless manual-by-design), and **is its trigger honest** (does its schedule/enabled state match real use).

Any layer runs on demand when the researcher names it, outside the cadence.

### Always, alongside the value pass

- **Structure.** Cross-file and internal consistency; one home per fact; judged by whether the project gets *easier to navigate*, not shorter. Maps carry stable structure + state tags only; churning or access-restricted folders get ONE opaque line, never an enumeration. Append-only logs and reference docs are not bloat. A log read whole by rule is: propose an index or archive split.
- **Memory (judgment read, dependency-targeted).** VS6 already sweeps dead references and retired terms mechanically, so do NOT blind-rotate body-reads. Read only the memories citing *what changed this run* — if the binding constraint moved, a decision reversed, or something was renamed, open those and check the **claims**. Enforce the memory-content rule: a hardcoded path in memory → flag for replacement by a map-pointer.
- **Views** (the contract's `views` pages: file names with `brain` and `gantt`). A page's data block is its only home. Only the end-of-day close writes them: report drift and propose the fix (NEEDS-YOU), even when attended. Evaluate the block in a script runtime when one is available — a parse failure is a finding — and check the file ends with its closing tags. Both: every listed path resolves (Read-confirm; kinds that list none, per the page's header comment, are exempt), and the as-of date, where the page has one, matches the state file's last update. Brain: node texts are claims and the red chain is the order of work; both must match the state file. Render it once: an edge across a node or a colour with two meanings is a finding. Gantt: the gate date agrees with the rules-file fixture; done flags agree with the state file; no row not marked done is past its end. Binding constraint: from the state file, never a view. Stamp "verified [date]" only after Vital Signs pass clean, else "verified with N open items".

---

# STEP 2 — DECIDE (triage)

- **AUTO-SAFE** — reversible, zero-judgment (stamp a date, add a missing description, fix a stale pointer, strip map archaeology, mark a clean watch-term `retired`). Apply on a yes; queue to TO-PROMPT when unattended.
- **NEEDS-YOU** — all judgment: merges, moves, deletes, archiving, LIVE↔FROZEN retags, "still blocked?", view fixes, **every memory write, rule cut and tool change**, substantive compression. One line each: item(s) — problem — fix.
- **FYI** — one-liners.

---

# STEP 3 — SELF-EVALUATE

Critique THIS run: a layer costing more than it returned; a drift class you could not catch (propose the hook, ideally as a swapped Vital Sign); a heuristic that misfired. Output ≤3 concrete edits (current line → replacement).

**Inflation brake — pair by BYTES, not items or lines.** Any addition names a cut of at least equal size; net byte count must not rise, measured with `wc -c`, never estimated. Item-counting lets a one-line check swap for a paragraph and still pass. Line-counting is blind to intra-line cuts, which is most of what a prune removes here. **A pure cut with no paired addition is always allowed** — the brake exists to stop growth, not to freeze size.

**Unattended:** never modify the live instructions. Write the run report — including the full install-ready replacement body when you propose edits — to `Progress/metacognition-reports/metacognition_YYYY-MM-DD.md`. **Attended:** on explicit OK, edit `.claude/skills/metacognition/SKILL.md` and archive the report to the same path.

---

# OUTPUT — produce exactly this, in order, no narration between sections

**This block is the chat reply, not only the archived report.** Render it in full in chat every run; the report file is this same block with the run-summary prose above it.

## ⏱ Run header
- **Mode** — attended/unattended · **Run type** — full / no-delta-light / **phase-turnover**
- **Phase** — ‹from fixtures› · unchanged / **CHANGED — turnover run**
- **Next gate** — ‹named, no date›
- **Binding constraint** — ‹one line› ‹+ shift if any›
- **Views** — verified-clean / verified with N open · as-of ‹date›
- **Value pass** — run ‹N› · anchors ‹count› · rules fired ‹Y/N› · tools fired ‹Y/N›

## ✅ Vital Signs
Always 6 rows. Evidence = how it was checked (count / grep / Read), not a restatement of the check.

| # | Check | Result | Evidence |
|---|-------|:--:|----------|
| 1 | Corpus counts + map self-names + map volume vs budget | ✓/✗ | |
| 2 | Binding-constraint artifact vs the records quoting it | ✓/✗ | |
| 3 | Record currency (newest disk edit reflected in next-session + log) | ✓/✗ | |
| 4 | Open-items reconciled (already-done-on-disk?) | ✓/✗ | |
| 5 | Host-facing pointer integrity (release + working copy) | ✓/✗ | |
| 6 | Reference integrity + retired-terms (memory + workspace) | ✓/✗ | |

## 🔄 Value pass — files: ‹N› anchors ‹· rules› ‹· tools›
One sub-heading per layer firing. One line per item, **verdict first**, then the failing test letter and one line of evidence; the verdict vocabulary is the four tests in 1C, not restated here. List neighbourhood coherence findings separately from anchor verdicts, and close with the orphan sweep.

## 🔍 Findings
One table, grouped by bin. Skip an empty bin EXCEPT the three mandatory-coverage classes — Reality-vs-Record, Memory, and this run's value pass — each appearing even if the entry is "none — clean". Mark queued items "→ TO-PROMPT".

| Bin | Item(s) | Problem | Fix |
|-----|---------|---------|-----|

## 🔁 Self-eval
≤3 edits, table form. Every addition paired with a cut of equal or greater size; state the net byte delta, measured, which must be ≤0. Vital Signs stay at 6 — swaps or widenings, not appends.

| Layer / check | Current | Replacement | Paired cut | Net bytes |
|---------------|---------|-------------|------------|-----------|

## ▶ To proceed
Numbered steps **ordered for execution**, one per authorizable bundle (typical order: file fixes → record absorption → memory/rule writes → tool changes → view fixes → self-eval install). Tag every step **[you] / [claude] / [together]**. Final step: which *other* tool or skill runs next, and why.
- **Attended:** close with "Which steps do I apply? (Deletes, moves and view edits stay with you or the close; I'll do the rest on your OK.)"
- **Unattended:** same list as the script for the next attended session; note which AUTO-SAFE items were queued; flag anything that cannot wait.