# literature · scan

```
Available:    from setup ladder step 6
Runs:         on request, or as a weekly scheduled task
Reads:        CLAUDE.md · 04-literature/scan-profile.md · 04-literature/corpus-related/scan-log.md · 04-literature/literature-queue.md ·
              the current research-idea file, via CLAUDE.md's own pointer
Writes:       one appended block in 04-literature/corpus-related/scan-log.md. Never the queue.
Exit check:   every paper presented appears in the appended block with its reference number and a working
              link, and no paper already in the dedup set was presented. Report both counts.
```

---

You are running the weekly literature scan for the researcher's MSCA-PF proposal, on the topic in
`CLAUDE.md`'s Context block.

**Goal:** surface NEW, relevant papers since the last run, triaged on title and abstract, presented as a
report **in chat**. **Never write to the reading queue** — additions happen only after the researcher
approves from the report.

**Step 0 — freshness gate, first, every run.** Read `CLAUDE.md` and find the pointer to whichever file is
currently the source of truth for the research idea. **Do not hardcode a filename or a version label
anywhere in this check**; both will change. Read that file's status block and compare it
against the last keyword sync in `04-literature/scan-profile.md`. Two staleness signals: the pointer now names a
different file, or the file's status shows a date or a framing later than the sync. If either fires, **do
not rewrite your own keywords** — keyword design is the researcher's call, not an unattended one. Run the
scan as normal with the existing keywords, and open the report with a plain-language flag saying what
moved, recommending a keyword review. If neither fires, say nothing about it.

**Step 1 — read state.** Read `04-literature/corpus-related/scan-log.md`. The newest block's cutoff is your
cutoff; the union of every title in the file — presented and rejected — is the dedup set. Skim the reading
queue too, so you do not re-surface what is already tracked.

**Step 2 — search.** Use whatever literature search tools this session has. Split the searches into
lanes, one per discipline the project touches, and say which lanes ran. Keep each query short — some engines
AND-expand every concept, so three concepts per query is the ceiling. Set a year floor at the current
year, plus the previous year if the cutoff falls in the first weeks of January. **If a lane's tool is
unavailable this run, say so explicitly in the report and proceed with the other — never treat tool
unavailability as "nothing new".** The query list is in the scan profile;
revise it only with the researcher's approval.

**Step 3 — deduplicate and triage.** Drop anything in the dedup set or the queue. Read title and abstract
and keep only what is genuinely relevant to your declared axes — including the priority axis *even
outside your own application domain*, since a methodological claim is cross-domain by nature. Discard
off-topic noise rather than padding the report with it.

**Step 4 — report in chat.** Lead with one line naming which engines actually ran. Group the kept papers
into three tiers: core, evidence for Impact, supporting methodology. **Do not use bullets.** Give every
paper a number of the form `<tier>.<n>` so it can be cited back in one word:

```
1.1 — [Title](working link) · First author et al., venue year · one line on why it matters, mapped to a theme
```

The link must work: a resolvable article link, never a bare identifier. Append ` — NOVELTY-RELEVANT` to
anything that touches your novelty claim directly. End with one line telling the researcher to reply with
the numbers to keep, and that those go into the queue **with their links**.

**Step 5 — write state.** Append one block to `04-literature/corpus-related/scan-log.md`, following the template at the top of that file.
Never rewrite an earlier block. The block records today's date as the new cutoff, every paper presented with
its number, title and link, everything rejected as noise so it is not re-surfaced, and which engines ran and
whether the freshness gate fired.
