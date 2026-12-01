# literature · scan

```
Writes:       one appended block in 04-literature/corpus-related/scan-log.md. Never the queue
Exit check:   every paper presented is in the appended block with its number and a working link, and none
              was already in the dedup set. Report both counts
```

Find new, relevant papers since the last run, triaged on title and abstract, reported in chat.

1. **Profile.** Read the queries, the priority axis and the out-of-scope log in `literature-profile.md`. No
   queries → say so and stop: query design is the researcher's. If the research-idea file moved past the
   profile's last sync, run anyway and open the report with what moved.
2. **State.** Read `scan-log.md`. The newest block's cutoff is the cutoff; every title in the log, the
   queue and the index is the dedup set.
3. **Search** every declared lane, at most three concepts per query, bounded by year. A lane whose engine is
   not available is named as skipped, never reported as "nothing new".
4. **Triage** on title and abstract against the profile. Keep evidence on the priority axis even from a
   remote field. Record every discard by name.
5. **Report.** One line naming the engines that ran, then one numbered line per paper, no bullets:

   `1.1 — [Title](working link) · First author et al., venue year · why it matters, mapped to a theme`

   First number = tier: 1 core · 2 evidence for Impact · 3 supporting methodology. Add ` — NOVELTY` to
   anything that touches the novelty claim. Close by asking for the numbers to keep; those, with their
   links, go to `literature-queue.md` after the answer.
6. **Log.** Append one block: cutoff, presented, rejected, engines run and skipped. Never rewrite an old one.

**Citation chasing**, on request: from a deep-read paper or one the researcher names, backward through its
reference list (from the PDF) and forward through papers citing it (name the engine). Same dedup, triage,
report and log, with the lane written `chase: <paper>`.
