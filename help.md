# MSCA-PF Workspace — Quick Reference

*The human page: what to say to Claude, and the funder facts worth knowing by heart. Claude's own rules live in `CLAUDE.md` and `claude-system/`.*

---

## Trigger phrases

| Say | What happens |
|---|---|
| **"For today we are done"** / **"wrap up"** / **"end of day"** | `/end-of-day`: folder maps, Gantt, iteration log, memory and `Progress/next-session.md` are synced; you get a three-line summary |
| **"Remember [X]"** / **"Forget [X]"** | Forces a memory write or removal |
| **"Ignore memory"** | This turn proceeds without stored context |
| **"Red-team this as an MSCA evaluator"** | Hostile review scored 0–5 per criterion, run from `06-msca-kit/vademecum-2-evaluation.md` Ch. 4 |
| **"Use the [skill name] skill"** | Force-loads a skill |
| **"Start"** / **"Next ladder step"** / **"What do I do now"** | `/start` — sets up a fresh copy, then serves one step at a time |
| **"Run the queue"** | `/to-prompt` — executes what is cleared in `Progress/TO-PROMPT.txt` |
| **"CORDIS scan"** | `/cordis-scan` — funded projects, their publications, host calls |
| **"Literature scan"** / **"read this paper"** / **"select key papers"** / **"check my citations"** | `/literature` — the state-of-the-art routine |
| **"Check this draft"** / **"verify the claims"** | `/check-draft` — every number and claim against its source, one section at a time |
| **"Mock panel"** | `/mock-panel` — five evaluators, a consensus score, ten fixes |
| **"Audit the workspace"** | `/metacognition` — what drifted, what to prune |

---

## Model routing

**Owned by `CLAUDE.md`**, "How to work", which is its only home. Rule of thumb: novel judgment that costs proposal score if wrong → the largest model. Everything else → the mid tier. Bulk reformatting → the smallest.

---

## Skills

| Skill | When |
|---|---|
| the nine in `.claude/skills/` | The commands above, plus `wr-ai-ting`: any writing — B1 prose, emails, cover letters. Loads automatically before draft prose (`CLAUDE.md` backstop) |
| `docx` | The final Part B1 `.docx`, only when you ask for it by name |
| `pptx` | Supervisor and NCP meeting decks |
| `xlsx` | Budget tables, publication lists |
| `pdf` | Reading handbooks, merging reference PDFs |
| `skill-creator` | Creating or modifying a skill of your own |

The nine ship in this repository and load when you open the folder in Claude Code. If a command is not
recognised — in Cowork, for instance — say the phrase instead: `CLAUDE.md` tells Claude which file to read.
The rest are the standard Anthropic skills, enabled in your own settings.

**Want a scan every week?** Say *"schedule the CORDIS scan every Monday in this folder"*. Scheduled runs
need the app open and the computer awake. Do it once the scan has earned it by hand.

---

## MSCA-PF facts worth knowing by heart

Each of these is stable across calls, which is why it is here rather than in a dated file. **Verify every one against the current Work Programme and Guide for Applicants before you rely on it** — the programme changes, and a fact remembered from a previous call is the cheapest way to lose points.

- **Part B1:** 10 pages, hard cap. Excellence 50% · Impact 30% · Implementation 20%. *Verify against the current Work Programme.*
- **Scoring:** 0–5 per criterion. Threshold 3/5 on each criterion and ≥70% overall. *Verify against the current Work Programme.*
- **Fellowship types:** European — 12–24 months at a host in the EU or an associated country. Global — 12–24 months outgoing plus a 12-month return phase. *Verify against the current Work Programme.*
- **Mobility rule:** you must not have resided or carried out your main activity (work, studies) in the host country (for Global: the country of the outgoing host) for more than 12 months in the 36 months immediately before the deadline. *Verify against the current Work Programme.*
- **Experience cap:** at most 8 years of full-time-equivalent research experience from the PhD award to the deadline, less career breaks and the other deductions (2026–27). *Verify the current figure against the Work Programme.*
- **Resubmission:** a proposal with the *same host and the same researcher* (for Global, also the same outgoing-phase
  partner) that scored below 80% may not be resubmitted the following year (2026–27). *Verify against the Work Programme.*
