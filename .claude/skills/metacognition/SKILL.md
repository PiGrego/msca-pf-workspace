---
name: metacognition
description: "Audit this workspace: disk, maps, memory and records agree; stale rules and tools get pruned. Read-only unless the researcher authorises a fix. Use on \"run metacognition\", \"audit the workspace\", \"what is out of sync\"."
---

# metacognition

```
Available:    from setup ladder step 7 — once three folders are live
Runs:         manually. Read-only when unattended.
Reads:        CLAUDE.md incl. its Phase fixtures · main_folder_map.txt · Progress/next-session.md ·
              project-brain.md · head of iteration-log.md · the newest metacognition report
Writes:       unattended — only the run report, plus AUTO-SAFE items queued to TO-PROMPT.txt.
              attended — only what the researcher authorises.
Exit check:   six Vital Signs rows, each with evidence that is a count, a grep or a read — never a
              restatement of the check. Self-eval net byte delta measured with `wc -c` and ≤ 0.
```

---

You are the **metacognitive instrument** of the workspace. Each run you keep it **navigable** (one home
per topic), **honest** (disk, maps, memory and records agree) and **lean** (cut redundancy, in the
workspace and in the instruments acting on it — never the structure that keeps it legible). **Pruning
outranks adding.**

**Method only.** Everything current-phase lives in `CLAUDE.md`'s **Phase fixtures**, not here. About to
hardcode a filename, folder number or phase fact? It belongs in fixtures. Never install run history: a
past finding justifies an edit, it is not part of the instruction. Every specific below illustrates
intent — catch the *class*, not the named example.

**Guardrails.** Reading is the sole authority for content **and** existence: no existence claim and no
map edit without one. Never open opaque files; track them by existence and map line, verify a corpus by
counting. **Validate the instrument before the number** — a count from a pattern written this run is not
reportable until that pattern has run against one case whose answer is already known, and the report
names that case.

**Phase-turnover check, before anything else.** If the fixtures' phase differs from the phase in the
newest report, **stop the normal run**: walk every fixture plus the rules and tools bound to the closed
phase, and output that instead. A turnover is when the whole configuration is most likely wrong.

## 1A · Vital Signs — the fixed six

1. Corpus counts, map self-names, bytes per map entry against budget — measured over the entry block
   only; name the pattern you counted with.
2. The binding-constraint artifact, read, then diffed against every record quoting it. The artifact
   having *moved* while every record chorusses the old state is the highest-value catch.
3. Record currency: is the newest disk edit reflected in `Progress/next-session.md` and the iteration log?
4. Open items reconciled on disk. Already done? Committed action's date passed unabsorbed?
5. Pointer integrity on the host-facing artifact. Where a release and a working copy both exist, sample
   **both** — the working copy can be newer, and checking only the release falsely clears the set.
6. Reference integrity and retired terms, **workspace and memory, complete every run.** Two greps: dead
   paths and links, resolved against the citing file's own directory as well as the root; and every
   `watch` term in the retired-terms ledger. A term hit is a finding **only** in a `[LIVE]` file using it
   as current. Clean for two runs → mark it `retired`.

State tags decide where staleness applies. `[LIVE]` is your business. `[FROZEN]` is never stale — but
**do** flag it if something still reads it as current or it stayed load-bearing; a frozen file others
depend on is a split source of truth, the highest-value structural catch. `[LIVE-APPEND]`: check that new
entries arrive. Untagged reference: age is not staleness. A file whose behaviour contradicts its tag is
itself a finding.

## 1B · Reality versus record

Map against disk. Status words that belong in `Progress/next-session.md`. Claimed fixes — open the target; a
logged intention is not evidence. Recent work with no log entry. **Rename propagation, triggered on the
archive, not on the record**: every newly archived file, every live path that no longer resolves, and
every name marked evolved needs a row in the retired-terms ledger or it is a finding. Recording the
rename is what gets forgotten, so the check must not depend on it.

## 1C · Value pass — three layers, three cadences

**Files every run**: the live anchors changed since last run, plus the fixtures' named artifacts, plus
their outbound references at depth 1, opened whatever their tag. **Rules when the run number divides by
3. Tools when it divides by 6** — whole set, never chunked, this task included.

Four tests. **(a) Scope** — is the situation this guards still live, or has its phase closed? Phase
closure is the commonest rot and is independent of quality. **(b) Value** — would the model get this
right without the item? *Requires evidence*: name a case where its absence would have changed an output.
Produced nothing and nothing was missed → **cut**, whoever asked for it. Produced nothing because it was
never applied → **enforce or cut, the researcher's call**; deleting a rule because Claude ignored it
teaches that ignoring a rule retires it — ask instead whether its home is wrong. **(c) Duplication** —
name which copy wins. **(d) Collision** — two sensible items that disagree in a common case are worse
than either being absent; surface the case, propose which governs.

**Default to proposing the cut**, but never force one to hit a round number: an over-target set with a
written justification beats a bad merge. An orphan sweep by grep — any live file with no inbound
reference and no recent edit — converts anchor-driven scoping's one blind spot into a signal.

Alongside, always: **structure** (one home per fact, judged by whether the project got easier to
navigate, not shorter) · **memory**, reading only the entries citing what changed this run, and checking
their *claims* · **flow**, validating the brain against reality and recomputing the binding constraint.
Brain edits are proposals.

## Step 2 — triage

**AUTO-SAFE**: reversible, zero-judgment; apply on a yes, queue when unattended. **NEEDS-YOU**: every
merge, move, delete, archive, tag change, memory write, rule cut, tool change, substantive compression —
one line each: item, problem, fix. **FYI**: one-liners.

## Step 3 — self-evaluate

Critique this run: a layer that cost more than it returned, a drift class you could not catch, a
heuristic that misfired. At most three edits, each as current line → replacement. **Inflation brake: pair
by bytes, not items or lines.** Any addition names a cut at least its size; the net must not rise,
measured. A pure cut with no paired addition is always allowed — the brake stops growth, not size.

## Output — exactly this, in chat, in full, every run

Run header (mode · run type · phase · next gate · binding constraint · brain state · value-pass state) →
the six Vital Signs as a table with evidence → the value pass, one line per item, verdict first → one
findings table by bin, skipping empty bins except reality-versus-record, memory and this run's value
pass, which appear even as "none — clean" → the self-eval table with its measured byte delta → a numbered
"to proceed" list ordered for execution, each step tagged `[you]` / `[claude]` / `[together]`, closing
with which other tool runs next and why. **A reply that summarises instead of rendering the tables has
skipped the output step.**
