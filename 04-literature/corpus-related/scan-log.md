# Scan log — related corpus

*Append-only, one block per weekly-scan run, newest last. This file is the scan's own memory: the most
recent cutoff date, everything already presented, and everything already rejected as noise. Without it
the scan re-surfaces the same papers every week.*

*One file, not one file per run: the scan has to read the whole history to build its dedup set, and
reading one file is simpler than listing a folder. Never rewrite a past block — append.*

---

## Run template

**Date:** YYYY-MM-DD · **New cutoff:** YYYY-MM-DD · **Engines:** which ran, which did not

**Presented** — reference number · title · working link · any cross-reference note

**Rejected as noise** — title, one clause of why, so it is not surfaced again

---
