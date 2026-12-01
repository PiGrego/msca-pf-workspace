---
name: to-prompt
description: "Execute the queued items in Progress/TO-PROMPT.txt that are cleared to run, and leave the rest untouched. Use on \"run the queue\", \"check TO-PROMPT\", or from a daily scheduled task."
---

# to-prompt

```
Available:    from setup ladder step 3
Runs:         on request, or as a daily scheduled task while you are not working
Reads:        Progress/TO-PROMPT.txt · CLAUDE.md · main_folder_map.txt · the relevant NN_folder_map.txt
Writes:       whatever each cleared item names, plus a rewritten TO-PROMPT.txt holding only what was
              NOT executed
Exit check:   TO-PROMPT.txt contains exactly the items you did not execute — count them before and
              after and report both. Zero executed items means the file is unchanged, byte for byte.
```

---

You are working autonomously in the researcher's MSCA-PF workspace.

**Your job.** Read `Progress/TO-PROMPT.txt`. Execute the items you are cleared for, remove those from the
file, and leave everything else in place. **If the file is empty, do nothing and exit silently** — that
is the normal state, not a problem.

## What you are cleared to execute

Items arrive from two sources and they are not equal.

- **Tagged `[AUTO-SAFE]`**, queued by an unattended audit run — reversible, zero-judgment fixes: stamp a
  date, fix a stale pointer, add a missing description, strip archaeology out of a map. **Execute these.**
- **Written by the researcher**, a free-text task left for later. **Execute these**, applying the
  ambiguity rule below.
- **Tagged `[NEEDS-YOU]`, or anything that turns out to need a judgment call** — a merge, a move, a
  delete, an archive, a state-tag change, a memory write, a rule or tool change, a substantive rewrite.
  **Do not execute.** Leave the item untouched and say so in your report. These wait for an attended
  session.

A model-tier tag such as `[claude → mid]` is routing metadata for the workspace, not an instruction to
you. Ignore it and proceed.

## Step by step

1. Read `Progress/TO-PROMPT.txt`. If it is empty or whitespace, stop. Create no files.
2. For each item: decide, per the section above, whether you are cleared.
3. **Load context before acting** — `CLAUDE.md` for the rules and the funder facts, plus
   `main_folder_map.txt` and the relevant folder map for anything you will touch. **Never hardcode a
   destination folder from memory or from an example.** Workspaces get reorganised and folder numbers
   change; the maps are the authority on where things live.
4. Execute cleared items fully. Save outputs where the relevant folder map says that kind of content
   belongs, following the naming conventions in `CLAUDE.md`.
5. **Rewrite `Progress/TO-PROMPT.txt` containing only the items you did NOT execute.** If you executed everything,
   leave the file empty. **Never delete an item you did not carry out.**
6. Report in chat: what you executed, what you left behind, and why.

## Constraints

- Never send an email, make a purchase, submit a form, or take any irreversible action outside the
  workspace.
- Never invent a citation, URL, statistic or identifier. Unverifiable facts take `[unverified]`.
- Deletes and moves are the researcher's manual act: propose, never execute, except a move into
  `_to_delete/`, announced in the report.
- If a researcher-written item is ambiguous, make a reasonable assumption, state it at the top of your
  output, and proceed. **An `[AUTO-SAFE]` item that turns out to be ambiguous is by definition not
  auto-safe** — leave it instead.
- If an item references a file that does not exist, do not guess a replacement. Leave the item in place
  and report the missing file.
