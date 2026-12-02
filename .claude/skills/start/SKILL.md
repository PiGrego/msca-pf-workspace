---
name: start
description: "Set up a fresh copy of this MSCA-PF workspace by interview, or resume where it stands. Use on the first message in a new copy, and on \"start\", \"set up\", \"next ladder step\", \"what do I do now\", \"where was I\"."
---

# start

```
Available:    from the first minute
Runs:         on request
Writes:       the Context block and the placeholder tokens, the Gantt deadline, the ladder, next-session.md,
              and, on a yes, the eligibility record in 01-me/
Exit check:   no `{{` token is left outside PLACEHOLDERS.md, README.md and .claude/ (count them with `grep -rlI`, which skips the PDFs); every field the researcher did not know reads `not yet`, and none was guessed
```

## Where are we?

Take the first line that applies, and serve that one thing: the step, its first physical action, its
time-box. No menu.

1. `CLAUDE.md`'s Eligibility line reads *looks ineligible* or *unclear* and does not say *researcher continues*
   → that comes first: what is still open, and the one decision that would settle it.
2. Its Context block still holds `{{` tokens → **Setup**, below.
3. `Progress/next-session.md` has a ⚡ NOW action written by a close → serve it.
4. The first unchecked step of `SETUP-LADDER.md`. If it is tagged `[you]`, say it in one line and offer the
   next `[together]` step in the same reply.

## Setup — one conversation

**1 · Privacy, before any answer is written.** Two questions, one message. Is this copy on GitHub, and is
that repository private? If it is public or they are not sure, say that everything committed becomes
public, and wait; never change a repository's visibility yourself. And: what they type here leaves their
computer. Have they checked their Claude account's data setting, and does their institution have a rule on
AI tools and unpublished work? If they have not checked, say where (the privacy settings of
their Claude account) and go on: the decision is theirs.

**2 · Eligibility, before everything else.** It can end the application, so it costs the first five minutes.
Ask only: European or Global; which call; the host country; the date the PhD was awarded; every country
where they lived or worked in the 36 months before the deadline, with dates; periods outside research.

- The call identifier and the deadline come from the Work Programme in `06-msca-kit/programme-docs/`: quote
  the line and the page, and check it is the researcher's call. Not there → `[unverified]`, and say where to
  look. The shipped documents may be older than the call: say which edition you read.
- Mobility: no more than 12 months of residence or main activity (work, studies) in the host country in the
  36 months immediately before the deadline. Read the rule and its exceptions in the Guide, count the days,
  show the arithmetic.
- Experience: the cap in the Work Programme, from the PhD award date to the deadline, less what the rules
  deduct. The shipped spreadsheet has the 2026 deadline locked in: for another call, compute by hand.

Give one verdict, with the sentence each part rests on: **looks eligible · looks ineligible · unclear**. It is
a check, not a ruling. Write it with today's date on the Eligibility line of the Context block, and offer to
record the arithmetic in `01-me/`.

**If it looks ineligible**, stop here and say so plainly. Name what would change it, checked against the
rules: another host country, a later call, an exception that may apply, the other fellowship type. The
⚡ NOW action becomes that decision; asking their national contact point is one route, and the
researcher writes to them (draft the message only if asked). Ladder step 1 stays unticked. If the
researcher wants to go on anyway, add *— researcher continues, YYYY-MM-DD* to the Eligibility line and
continue. **If unclear**, the same, and the setup goes on.

**3 · The rest, in two short groups.** "Don't know yet" is a full answer: write `not yet`, or `—` in a
map's header line. *You*: name as it
goes on the proposal, current institution, GitHub account if any. *The project*: the topic in one clause,
acronym, host, supervisor, co-supervisor, months, panel.

**4 · Write.** Replace every token in the `.md`, `.txt` and `.html` files that carry it, except
`PLACEHOLDERS.md`, the root `README.md` and anything under `.claude/`. Delete the co-supervisor clause if
there is none. Set `const DEADLINE` in `Progress/gantt.html` to the date as `YYYY-MM-DD`. A field filled
later: `PLACEHOLDERS.md` says which files hold it.

**5 · Close.** Tick ladder step 1 unless the verdict is *looks ineligible*, rewrite the top panel of
`Progress/next-session.md`, and list in chat the fields that read `not yet`.

**Never** invent a name, a date, an identifier or an institution to fill a field.
