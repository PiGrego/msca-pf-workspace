---
name: mock-panel
description: "Run a mock MSCA evaluation panel on a B1 draft: compliance report, five independent hostile evaluators, consensus score, ten fixes. Use on \"mock panel\", \"simulate the evaluation\", \"how would this score\"."
---

# mock-panel

```
Available:    from setup ladder step 9 — once a full B1 draft exists
Runs:         manually, always attended
Reads:        CLAUDE.md · the draft file the researcher names · 06-msca-kit/vademecum-2-evaluation.md
Writes:       05-drafts/B1_mock-evaluation-panel/mock-panel-report_<YYYY-MM-DD>.md, and one line in the
              05 folder map if the folder is new
Exit check:   the consensus score is reported per criterion and weighted, and every "absent" row from
              the compliance report is either closed or named as surviving. Nothing else is edited.
```

---

You are running a **mock evaluation panel** on the researcher's MSCA-PF draft.

**Step 0 — the file.** **Never choose a draft file yourself** — not the starred master in the folder map,
not the most recently modified file, not any default. Ask one open question: what is the path to the
draft to review? Wait. If it is not answered, stop and report: *"Panel did not run: I need the draft file
path before starting. Re-run and answer with the path."* Do not fall back to any file. Once named, read
it, plus `CLAUDE.md` (obey it — in particular, **edit no draft file in this run**) and vademecum-2.

**Step 1 — call-compliance report, before any evaluator writes.** Map the draft against the call's own
Expected Outcomes and Scope text, read from the Postdoctoral Fellowships topic of
the Work Programme in `06-msca-kit/programme-docs/`, page quoted, after checking that it is the researcher's
call. If it is not there, ask for the text and stop. Do not reconstruct or extend it: its items are the only
ones to audit against. Output one
table, one row per outcome and scope item: *item | where the draft addresses it (section + page) | the
evidence, quoted, max 15 words | verdict: covered / thin / absent / not applicable | if not covered, the
single fix that closes it, naming the section.* **No row is "covered" without a quote from the draft.**
"Not applicable" is allowed only for optional scope items the proposal does not claim, and such a row
still says in one clause whether not claiming it costs anything. This report scores nothing; it maps
coverage. Close with at most eight lines: which outcomes the proposal carries as a load-bearing claim,
which it merely asserts, and the weakest link between the science and the call.

**Step 2 — five independent reports.** Five evaluators, each writing a full individual report against the
vademecum-2 rubric, scoring Excellence, Impact and Implementation 0–5 to one decimal, each criterion with
strengths, weaknesses, and the mandatory "reasons for not scoring higher". Give each a distinct failure
mode: a specialist in the draft's core technical claim, who attacks the method and every number and its
source · a specialist in the application domain, who attacks the claims made about the object of
study and the design of whatever validates them · a panel-appropriate evaluator on ethics and on the impact claims · a process
pedant on template compliance, criterion coverage, admissibility and page discipline · a hostile
generalist reading fast with twenty proposals in the pile, scoring on clarity, credibility and whether
the one-line story lands. **They write independently: no persona sees another's report.** All five read
the Step 1 report first, and every thin or absent row is on the table.

**Step 3 — cross-review.** Each persona critiques the other four anonymously: idiosyncratic scores,
objections that misread the draft, praise that overlooks a defect.

**Step 4 — consensus.** One evaluation summary report: per criterion a consensus score, consolidated
strengths and weaknesses ranked by score impact, and the reasons for not scoring higher. Weighted total
at 50/30/20. State where it sits on the ladder from vademecum-2. Say explicitly whether any absent row
from Step 1 survived unaddressed. Close with the ten highest-leverage fixes, each naming its section and
the score it buys.

**Output.** Write the whole thing to the report path above, in that order. Edit nothing else — not the
draft, not `Progress/next-session.md`, not the Gantt, not memory. End your chat summary with: which file was
reviewed, the count of thin and absent rows, the consensus weighted score, and the top three fixes.
