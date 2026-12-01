# 06-msca-kit — filing guide

**Where a new file goes.** What each document *is* and whether it goes stale → `README.md`, the
acquisition list. This page answers only the filing question, so the two never disagree.

The rule behind the layout: **official funder documents and your own institution's templates go stale on
different clocks, so they never share a folder.** Every filing mistake in this kit is a version of that
one.

| It is… | It goes in |
|---|---|
| An official document issued by the funder or the agency | `programme-docs/` |
| Something that *explains* an official document — a handbook, a walkthrough, a checklist, a how-to | `guides-handbooks/` |
| A drafting aid for one B1 section | `guides-handbooks/section-guides/excellence\|impact\|implementation/` |
| Background reading you will consult once, when its section comes up | that section's `other-insights/`, one subfolder per theme |
| A slide deck from an info day, a webinar, or a contact point | `info-sessions/` |
| A form, roadmap or template belonging to your own institution | `home-institution-templates/` |
| Career-planning material | `career-tools/` |
| A note you derived yourself from any of the above | beside the source, named for what it *is*, not what it came from |

**Two things that do not go here.**

*Benchmark proposals from other applicants.* They belong to their authors, they are usually shared in
confidence, and a repository is the wrong place for them. Keep them outside the workspace and ask before
adding one.

*A budget folder.* Create it when the numbers first matter — country correction coefficients, the
unit-contribution table, your own estimate — and not before.

**Two habits worth keeping.** Put the working template at the top of a section-guide folder and the
reading below it; a guide you have to hunt for is a guide you will skip. And add a README ranking the
decks in `info-sessions/` once it holds more than three or four — they are uneven, and the ranking is
the useful part.
