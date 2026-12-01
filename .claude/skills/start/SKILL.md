---
name: start
description: "Set up a fresh copy of this MSCA-PF workspace by interview, or resume where it stands. Use on the first message in a new copy, and on \"start\", \"set up\", \"next ladder step\", \"what do I do now\", \"where was I\"."
---

# start

```
Available:    from the first minute
Runs:         on request
Writes:       the Context block and the placeholder tokens, the Gantt deadline, the ladder, next-session.md
Exit check:   the tokens still unfilled are listed by name, counted with a grep, and none was guessed
```

**Where are we?** If `CLAUDE.md`'s Context block still holds `{{` tokens and the researcher has not said
they are unknown, run **Setup**. Otherwise serve one thing only: the first unchecked step of
`SETUP-LADDER.md`, or — ladder finished — the ⚡ NOW action in `Progress/next-session.md`. Say which, its
first physical step, and its time-box. No menu.

## Setup — one conversation, about twenty minutes

**1 · Privacy, before any answer is written.** This workspace will hold personal data and unpublished
ideas. Ask whether the researcher's copy is on GitHub and whether that repository is private. If it is
public or they are not sure, say plainly that everything committed becomes public, and wait. Never change
a repository's visibility yourself.

**2 · Ask, in three short groups.** Accept "don't know yet" for any field and leave its token in place.

- *You* — name as it goes on the proposal; current institution; GitHub account, if any.
- *The call* — European or Global; months requested; panel; call identifier and deadline. **Take the last
  two from the Work Programme**, not from memory: read them in `06-msca-kit/programme-docs/`, quote the
  line and the page, and check with the researcher that it is the edition for their call. Not found there
  → leave the token, tag it `[unverified]`, and say where to look.
- *The project* — the topic in one clause; acronym; host; supervisor; co-supervisor. All may be empty.

**3 · Write.** Replace each answered token in every `.md`, `.txt` and `.html` file that carries it, except
`PLACEHOLDERS.md`, the root `README.md` and anything under `.claude/`. Delete the co-supervisor clause if
there is none. Set `const DEADLINE` in `Progress/gantt.html` to the date as `YYYY-MM-DD`.

**4 · Eligibility, the check that can end the application.** Work through the mobility rule and the
experience cap with `06-msca-kit/vademecum-3-submission-admin.md`, the Guide for Applicants and the
eligibility spreadsheet in `programme-docs/`. Ask for the dates the rules need and compute in front of the
researcher. Give one of three verdicts — *looks eligible* · *looks ineligible* · *unclear* — with the
sentence of the Guide each rests on. It is a check, not a ruling: an unclear case goes to their national
contact point. Offer to record it in `01-me/`.

**5 · Close.** Tick ladder step 1, rewrite the top panel of `Progress/next-session.md` with the next
step as its one committed action, and list in chat the tokens still empty.

**Never** invent a name, a date, an identifier or an institution to fill a field.
