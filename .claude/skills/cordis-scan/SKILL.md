---
name: cordis-scan
description: "Scan CORDIS for funded projects close to this proposal, track what known projects publish, and spot host calls. Use on \"run the CORDIS scan\", \"prior-art scan\", \"who is funded on this\"."
---

# cordis-scan

```
Available:    from setup ladder step 5
Runs:         on request, or as a weekly scheduled task
Reads:        CLAUDE.md · 04-literature/literature-profile.md · the newest 03-host-and-network/cordis-scans/cordis-scan-*.md
Writes:       03-host-and-network/cordis-scans/cordis-scan-<YYYY-MM-DD>.md — but ONLY when at least one
              section has something new
Exit check:   every project listed is absent from the previous scan file, and every publication hit is
              tied to a tracked project or its named investigator. Report both counts.
```

---

Run a weekly brief of about one and a half pages for the researcher's MSCA-PF proposal, on the topic and panel in `CLAUDE.md`'s Context block. Three sections. No programme updates, no adjacent intelligence, no institution sweeps.

**Research idea and lists.** They live in `04-literature/literature-profile.md`. If its framing is empty, stop and
fill it with the researcher first: a scan running on no framing, or a superseded one, is blind to the
thread that has become the lead.

## The no-new-results rule — important

Run all three sections as normal. **If all three come back empty, do not write a file.** A "nothing
changed" report adds no value sitting in a folder. Report one line per section in chat instead. Write the
dated file only when at least one section has something genuinely new.

## Source access

Some funder domains refuse automated fetching. Use search rather than direct fetching, present links as
they are for the researcher to open, and **do not pad the brief with "access blocked" caveats or
verify-directly reminders.** One line at the top is enough: *"Links listed; open in a browser to read the
fact sheets."*

## §A — Funded-project prior-art scan

Include a project only if it matches at least one of your INCLUDE bullets — write them narrow, one per
axis of your novelty claim, and add a bullet whenever the claim gains an axis. Write an EXCLUDE list too,
as a hard filter: the neighbouring fields that keep surfacing and never matter. Both lists live in the
literature profile, and both are the researcher's to change.

Compare hits against the most recent scan file. **List only projects new to the series.** If none, this
section counts as empty; add no diagnostic commentary. Table: *acronym | identifier | scheme | link |
relevance, one or two lines tied to the prior-art framing for §1.1*. Unknown fields stay blank — never
write "unknown".

## §B — Publication radar, tracked projects only

**Purpose: monitor what the known project corpus is actually producing.** This is not a general
literature sweep; that is the literature scan's job. The tracked-project list is in the literature profile; propose
additions as §A finds new entries.

Search by project acronym and by known investigator names, **never by topic keywords alone**. Include a
hit only if all three hold: it is new since the last scan; it touches at least one of your novelty
dimensions; and it is **genuinely tied to the tracked project or its named investigator, not merely
topically similar** — check authorship rather than counting a look-alike. One line per hit, no abstract
quotes. If a search tool hits a rate limit, say that project was not re-verified this run rather than
silently dropping it.

## §C — Host-call radar

Search for public calls and posts where a group is looking for an MSCA-PF candidate in your topic space.
Table: *host | topic | country | match | link*. Tag **CLOSE MATCH** only where the topic alignment is
strong; tag "generic" for institution-wide calls with no topic pitch. Nothing older than the current call
year unless directly relevant.

## Output rules

Write a file only per the no-new-results rule, at the path above. Target about a page and a half; a
section with nothing new gets one line. End the file with a references section listing every URL actually
opened or searched. End the chat reply with three lines: §A new hits · §B qualifying publications · §C
close matches, plus the single link worth five minutes in a browser.

**Do not include:** programme updates, webinars, contact-point bulletins, evaluator training, dumps of
funded-proposal examples, institution sweeps, speculative narrative, or access caveats. Hard filter.
