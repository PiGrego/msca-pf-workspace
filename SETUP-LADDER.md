# Setup ladder

The shell arrives empty. It is mounted step by step, and this is the order.

**How Claude uses it.** The `start` skill serves the first unchecked step as a session's opening task. One
step at a time, never a batch: starting machinery before you have anything for it to act on is how a
workspace fills with tools nobody runs.

**How you use it.** Tick a box when a step is done, or let Claude tick it. The order is plausible, not
tested — your project may need the host before the idea. Say when you reorder and Claude follows your
order. `[you]` is yours alone; `[together]` is where your judgment and Claude's processing both matter.
No step is Claude's alone, because every step is a decision.

There is nothing to install: every tool is a skill already in `.claude/skills/`. A step says when a tool
*starts being useful*. If a skill's own `Available:` line ever disagrees with this page, this page wins.

---

- [ ] **1 · Set up.** Type `/start`: a private copy, the fields filled by interview, the eligibility
  check. · **[together]** · Unlocks everything: until this is done, every rule in the shell runs on empty
  tokens.

- [ ] **2 · Read the rules once.** Open `CLAUDE.md` and strike what you disagree with — they are yours
  now. · **[you]** · Unlocks model routing, the red-team default, and the writing pass.

- [ ] **3 · Start the session rhythm.** Close your first session with `/end-of-day`. Leave work for later
  in `Progress/TO-PROMPT.txt` and run it with `/to-prompt`. · **[together]** · Unlocks the daily loop: a
  session that closes itself, and a scratchpad that empties itself.

- [ ] **4 · Start yourself and your idea.** `01-me/` — record the eligibility check, then the CV and the
  evidence. Then `02-project/`, the idea in your own words. · **[together]**

- [ ] **5 · Start the host track.** Open `03-host-and-network/` when a host conversation begins, fill the
  CORDIS lists of `04-literature/literature-profile.md`, and run `/cordis-scan`. · **[together]**

- [ ] **6 · Start the literature.** Run `/literature` and choose *frame*: Claude fills the profile with you.
  Then scan, read, and select the papers that carry the argument. ·
  **[together]** · Unlocks the citation backbone.

- [ ] **7 · Turn on the audit.** Run `/metacognition` once three folders are live and there is something
  for it to find. · **[together]**

- [ ] **8 · Start drafting.** Open `05-drafts/` with vademecum-1 beside you. Write your own drafting
  brief in `05-drafts/B1_proposal/section-preparation/` and add it to the mandatory-load list in
  `CLAUDE.md`. Run `/check-draft` on each section as it stabilises: is it true? · **[together]**

- [ ] **9 · Test the draft.** Run `/mock-panel` once a full B1 draft exists: how does it score? Then the
  vademecum-2 self-review, before anyone outside sees it. · **[together]**

- [ ] **10 · Submit.** Work the vademecum-3 checklist, then archive the workspace state so the next
  call starts from a record rather than a memory. · **[you]**
