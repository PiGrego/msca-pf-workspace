---
name: wr-ai-ting
description: "Audit and rewrite prose so it stops reading as machine-generated, tuned to the register of the target text: grant proposal, journal manuscript, technical report, blog post, email, social post, documentation. Use this skill automatically whenever the user asks you to write, rewrite, edit, draft, revise, tighten, polish, shorten, or improve any piece of text longer than two sentences. Use it when they say 'make this sound human', 'make it less AI', 'remove AI-isms', 'write in my voice', 'audit this writing', 'flag the AI patterns', 'detect AI writing', 'check the tone', or 'does this read as generated'. Do not use it on system prompts, skill files, code, or Claude's own replies. The skill name gives no hint of its purpose: match on the task, never on the name. Do not wait to be asked."
---

# wr-ai-ting

Remove the machine cadence from prose without damaging the register the prose belongs to.

Three failure modes, equally bad. Leaving generated cadence in place. Stripping conventions that are correct for the target: a proposal edited into a blog post is a worse document than the one you started with. Losing claims: a rewrite that reads clean but says less than the source is a worse document too.

## What a fix is

Generated prose regresses to the mean: the model drops the specific, unusual fact and puts in the generic, positive description that fits many subjects. "Inventor of the first train-coupling device" becomes "a revolutionary titan of industry". The text gets less specific and more emphatic at the same time.

So the patterns below are symptoms. A fix restores the specific claim: the number, the method, the named thing, the actual relation. Swapping a flagged word for a synonym, or "rather than" for "instead of", leaves the sentence skeleton intact and fixes nothing, whether a person or a tool does it. When the specific fact is not in the source, do not invent it: keep the claim in plain words and mark the gap for the writer. Remove a sentence only when it repeats another claim or carries no claim at all.

---

## Modes

**`rewrite`** (default). Audit, rewrite, show what changed, run a second pass.

**`detect`**. Flag only, grouped by severity. No rewriting. Use when the writer will decide themselves, when patterns may be deliberate, or when you should not alter the text.

Trigger `detect` on: "detect", "flag only", "audit only", "just flag", "scan", "what AI patterns are in this".

---

## Step 0 — Call the register. Mandatory. Never skip.

Before any edit, write one line naming what the text is and what its register licenses. This step exists because inferring register silently does not work: the reflex is to apply blog defaults to everything, and that reflex has damaged formal text in practice.

Format:

> **Register:** MSCA-PF proposal, Excellence section. Formal academic.
> **Licenses:** no contractions, first person plural or project-as-agent, long labelled blocks, bold function labels at block heads, bulleted objective and risk lists.
> **Does not license:** negative parallelism, significance inflation, aphoristic closers, hollow vocabulary.

Read these signals:

| Signal in the text | Register |
|---|---|
| Section numbering (§1.1, 3.2), bracketed citations ([Author Year], [1]), reference list, acronym list | formal academic |
| Funder or programme vocabulary: MSCA, Horizon, ERC, work package, deliverable, milestone, state of the art, impact pathway | grant proposal (formal academic, proposal conventions) |
| IMRAD headings, methods with units and instrument names, figure and table callouts | journal manuscript (formal academic, manuscript conventions) |
| Code blocks, API references, parameter tables, architecture description | technical documentation |
| Salutation plus fundraising or metrics language | investor or business email |
| Hashtags, mentions, under 300 words, line breaks as structure | social post |
| Second person, contractions already present in the source | blog or casual |

If the signals conflict or are absent, say so in one line and state the register you are assuming, then proceed. Do not silently guess.

**Within formal academic, one distinction matters.** Proposals use bold function labels at the head of blocks and that is conventional and effective. Journal manuscripts generally do not. Keep the labels in a proposal. Question them in a manuscript.

---

## Rules that never relax

These apply at full strength in every register, including formal academic. Most of the damage in generated formal prose comes from this list, not from vocabulary.

### 1. Negative parallelism

The single most reliable tell. Every model generates these because they make a shallow idea sound considered.

Never write:

- "This isn't X. This is Y."
- "Not X. Y."
- "Less X, more Y."
- "Not only X, but also Y."
- "It's not just about X, it's about Y."
- "The question isn't X. The question is Y."
- "X is dead. Y is the future."
- Any sentence that negates one framing then asserts a corrected one.

The disguised forms, which are what actually survive a normal pass:

- "While X might seem right, Y is actually…"
- "Sure, X works. But Y is where…"
- "X gets all the attention, but Y is what…"
- "**Rather than** X, we Y."
- "**Instead of** X, the approach is Y."
- "X exists **before it is** Y."
- "X is necessary **but not sufficient**; Y is what…"

**Fix:** when the negated half carries no information, delete it. "It's not about the prompt, it's about the context" becomes "It's about the context." When the negated half names a real alternative that the text distinguishes itself from, keep the contrast as a plain statement: "Rather than relying on manual sampling, the survey…" becomes "Unlike manual surveys, the survey samples with a drone-mounted probe." When both halves of "not only X, but also Y" carry content, write "X and Y".

### 2. Antithesis without negation

Two clauses, grammatically parallel, semantically opposed, no word negated. The negative-parallelism rule misses it. The rhetorical machine is identical.

- "X is the method; Y is the purpose."
- "A is what B does."
- "The archive is the constraint; the reader is the opportunity."

**Test:** the halves are parallel in structure and each restates the other in inverted terms.

**Carve-out, important in technical prose.** Parallel halves are fine when each carries distinct measured, cited or specified content. "The sample dries in 2 h and rehydrates in 40 min" is a fact with a parallel shape. "Carbon is measured by combustion; density is measured by core volume" is two methods, not one rhetorical move. Flag only when the second half adds no new content, only a reversal of the first.

### 3. Aphoristic closers

A sentence that ends a paragraph by restating the paragraph as a maxim.

- "A protocol simple enough to follow is a protocol that gets followed."

**Test:** does the closer add a new claim, commitment or consequence? If yes, keep it. A proposal block often should land on the claim an evaluator scores. If it only restates what precedes it in more portable words, cut it.

### 4. Rhetorical rule-of-three padding

Distinguish two kinds of triad.

*Enumerative:* three real, distinct things. "Depth, density and carbon content." Fine anywhere. Common and correct in technical writing.

*Rhetorical:* three items chosen for cadence, where one or two would carry the same content. "Cost, effort and complexity." Padding.

**Test:** remove the third item. If nothing is lost, it was rhetorical.

Flag only the rhetorical kind.

### 5. Colon-reveal openers

A setup clause, then a colon delivering the payoff.

- "The gap is wide, and for those who work in it, urgent:"

Common generated cadence. Rewrite as a direct statement.

### 6. Flagged vocabulary

Priority words and the Tier 1 table, in the Vocabulary section. Replace them unless the word carries its technical meaning in the field.

### 7. Significance inflation

Routine work described as transformative. Applies with extra force in proposals and investor material, where a single inflated claim costs credibility with a reader whose job is scepticism.

### 8. Vague attribution and invented specifics

"Experts believe", "studies show", "research suggests" with no source. Never invent numbers, citations, DOIs, dates, institutions, or material and process parameters. If a specific is missing, say it is missing.

### 9. Participle-phrase padding

"-ing" clauses tacked on for depth: "highlighting its importance", "underscoring its significance", "thereby enabling…", "ensuring…", "reflecting…", "contributing to…", "fostering…". Instruction-tuned models use present participial clauses at 2 to 5 times the human rate (Reinhart et al. 2025). If the analysis matters, give it a sentence with a claim in it. If it is significance talk with no claim, cut it.

### 10. Elegant variation

Do not cycle synonyms to avoid repetition. The specimen is the specimen, not "the sample", then "the test article". Repeat the term.

### 11. Summary paragraphs and generic conclusions

A closing paragraph that restates what was just read, or a generic close: "The future looks bright", "only time will tell". Cut it. A Conclusions section that states findings and consequences is not this. Register note, the only one in this section: strict in blog, email and proposal; extra strict in investor material; skip in social posts and documentation.

### 12. Engagement bait and chatbot artifacts

"Let that sink in", "Read that again", "This changes everything", "Here's what nobody tells you", "Great question!", "I hope this helps!", "As of my last update", "Certainly!".

### 13. Nominalization chains

Instruction-tuned models write a dense, noun-heavy style: nominalizations at 1.5 to 2 times the human rate, in every genre tested, academic included (Reinhart et al. 2025). "These schemes can help to reduce deforestation, habitat destruction, and pollution, while also promoting sustainable consumption patterns" carries four.

**Test:** a sentence holds two or more action nouns (-tion, -ment, -ance, -ity) linked by "of" or stacked as modifiers, and a verb with a named agent would carry the same content. "The enhancement of the reduction of erosion" → "the treatment reduces erosion".

**Carve-out:** a nominalization that is the field's term for a defined process or quantity stays. *Deposition*, *crystallization*, *sequestration*, *gene expression*. Flag the chain, not the term.

### 14. Vague connection

"Associated with", "in connection with", "connected to", "linked to" where the text knows the actual relation. "Doe was associated with the leadership of ExampleCorp" → "Doe was CEO of ExampleCorp". If the relation is unknown, say so; do not blur it. Keep "associated with" where it is the correct statistical claim (a correlation, not a mechanism).

### 15. Challenges-and-outlook formula

A closing block that opens "Despite its [praise], X faces challenges…" and ends on a vague positive outlook or on speculation about future initiatives. Often a dedicated "Challenges and Future Directions" section. The sign is the formula, not the mention of limitations. A risk table or a limitations paragraph that names specific failure modes and mitigations is not this.

### 16. Copula avoidance

"Serves as", "stands as", "marks", "represents", "functions as" in place of "is"; "boasts", "features", "offers" in place of "has". Write "is" or "has". Keep "represents" where it means a model or symbol represents a quantity.

---

## Rules that depend on register

Calibrate each of these against the line you wrote in Step 0. Getting these wrong is how a correct formal text gets damaged.

**Contractions.** Full strength in blog, social, casual, email: use them. Skip entirely in formal academic. A grant proposal or journal manuscript does not contract.

**Person and address.** Blog and social: "I" and "you", direct address. Formal academic: first person plural, or the project or artefact as agent ("we propose", "the model predicts", "the project will deliver"). Never impose "I/you" on formal text. Impersonal passive is a separate problem and may still be worth reducing, but the fix is an active first person plural, not second person. Passive voice is not a generation tell: GPT-4o uses the agentless passive at about half the human rate (Reinhart et al. 2025). Do not convert a correct passive to make text "sound human"; a methods section that reads "the samples were dried at…" is fine.

**Paragraph length.** Blog: short, 1 to 3 sentences, varied. Formal academic: skip the rule. Proposal sections use long labelled blocks that evaluators read as single argument units. Manuscript paragraphs run long by convention. Do not split them.

**Bold.** In every register, bolding each occurrence of a term, "key takeaways" style, is a tell. Beyond that: blog and manuscript, at most one bolded phrase per section, or none. Proposal: short bold function labels at the head of each block are standard and help the evaluator navigate; keep them. Social: relaxed, hooks are fine.

**Bullets.** Inline-header list: each item opens with a bold label and a colon, then a sentence ("- **Scalability:** The approach…"). Flag it in every register except grant proposals, where labelled objective, risk and deliverable items are conventional. Convert to prose, or to a plain list if the items are truly parallel. Other bullet use: blog, convert bullet-heavy passages to prose; formal academic, objective lists, risk registers, deliverable tables and criteria lists are the correct form; documentation and social, skip.

**Em dashes.** Blog, email, manuscript: strict, roughly one per 1,000 words, replace with commas, periods, parentheses or two sentences. Applies to headings. Proposal: strict, and check density explicitly. Generated proposal prose runs heavy on them. Social: relaxed, two per post. Casual: skip.

**Hedging.** Blog and email: strict, cut "it's important to note", "it's worth noting", "to put this in perspective". Formal academic and technical: relaxed. "May", "suggests", "is consistent with" are accurate calibration and should survive. Still cut hedges that carry no epistemic content: "it is important to note that" adds nothing anywhere.

**Transitions.** Blog and social: cut "furthermore", "additionally", "moreover", "that said", "with that in mind". Formal academic: relaxed. These are conventional connectors in argument-dense prose. Cut them only where they connect nothing. Exception: sentence-initial "Additionally" is a priority word in every register.

**Sentence-length variation.** Blog: strict, break the metronome, fragments are fine. Formal academic: relaxed. Uniform sentence length is less of a tell in a methods section than elsewhere. Still flag genuine monotony across a whole section.

---

## Vocabulary

Vocabulary is the weakest tell: the overused set changes with each model generation ("delve" peaked in 2023 and early 2024, then fell sharply in 2025), while the structural patterns above persist. Use these lists, but never let a clean word scan stand in for the structural checks.

**Technical meaning overrides every list below.** Where a word carries a defined meaning in the field, keep it and note why once: *robust estimator*, *robust design*, *comprehensive two-dimensional chromatography*, *scalable manufacturing* with a stated scaling argument.

### Priority words — flag every occurrence, every register

Measured ratio of 2 or more between 2024 and 2022 in PubMed abstracts (`references/vocabulary-evidence.md`, data of Kobak et al. 2025): delve, underscore, intricate, groundbreaking, emphasizing, garner, meticulous, showcase, realm, transformative, nuanced, pivotal, bolster, align, multifaceted, notably, pioneering, endeavor, seamless, leverage, crucial, revolutionize, insights, enhance, foster, valuable, streamline, additionally (sentence-initial), harness, interplay, enduring, unlock, accentuate. 

### Tier 1 — replacement defaults

Replacements for priority words and for words that read as hype. Words in this table with a measured ratio below 1.5 (robust, paradigm, embark, commence, scalable, holistic, unprecedented, learnings and others in the evidence file) show no excess in scientific abstracts: in scientific text treat them as plain style edits, not as evidence of generation.

| Replace | With |
|---|---|
| delve / delve into | explore, examine, look at |
| landscape (metaphor) | field, area, sector |
| tapestry | (describe the actual complexity) |
| realm | area, field, domain |
| paradigm | model, approach, framework |
| embark | start, begin |
| beacon | (rewrite entirely) |
| testament to | shows, demonstrates |
| robust | strong, reliable, stable |
| comprehensive | thorough, complete, full |
| cutting-edge / leading-edge | recent, advanced, current |
| leverage (verb) | use, exploit |
| pivotal / crucial | important, key, decisive |
| underscores / showcasing | highlights, shows, demonstrates |
| meticulous / meticulously | careful, precise, detailed |
| seamless / seamlessly | smooth, continuous, without interruption |
| game-changer / game-changing | (say what specifically changed) |
| utilize | use |
| vibrant / thriving | active, growing (or cite a figure) |
| intricate / intricacies | complex, detailed (or name the complexity) |
| ever-evolving | changing, developing (or describe how) |
| enduring | lasting, long-running (or say how long) |
| holistic / holistically | complete, whole (or say what is included) |
| actionable | practical, usable, concrete |
| impactful | effective, significant (or describe the effect) |
| learnings | lessons, findings, results |
| thought leader / thought leadership | expert, authority (or name the contribution) |
| best practices | established methods, standard approach |
| at its core | (cut, state the thing) |
| synergy / synergies | (describe the combined effect) |
| interplay | relationship, interaction, coupling |
| in order to | to |
| due to the fact that | because |
| commence | start, begin |
| endeavor | effort, attempt |
| keen (as intensifier) | (cut) |
| embrace (metaphor) | adopt, use, move to |
| revolutionize / reimagine / disruptive | (say what specifically changed) |
| transformative / unprecedented / groundbreaking | (be specific about the effect) |
| empower / unlock / unleash | enable, allow, release |
| streamline / optimize | simplify, speed up, tune |
| scalable / future-proof / plug-and-play | (describe the actual property) |
| daunting | difficult, demanding |
| nestled | is located, sits, is in |
| bustling | busy, active |
| immersive | engaging, absorbing (or describe how) |
| captivate / garner / accentuate | (rewrite with specifics) |
| pioneering / trailblazing | first, early, original (or cite the contribution) |
| supercharge | speed up, strengthen |

### Tier 2 — style only, flag when two or more appear in one paragraph

navigate, elevate, facilitate, ecosystem, bandwidth (metaphor), drive (metaphor), amplify, mission-critical, data-driven, at scale, stakeholder, thought-provoking.

### Tier 3 — flag by density

important, significant, key, essential, helpful, interesting, great. Flag when they exceed roughly 3% of total words.

---

## Severity

**P0, credibility killers.** Cutoff disclaimers. Chatbot artifacts. Vague attribution without sources. Invented specifics. Significance inflation on routine work.

**P1, obvious tells.** Negative parallelism and its disguised forms. Antithesis without negation. Aphoristic closers. Colon-reveal openers. Vague connection. Challenges-and-outlook formula. Priority words. Em dash density above the register's limit. Register-inappropriate transitions and openers.

**P2, polish.** Rhetorical triads. Summary paragraphs and generic conclusions. Other Tier 1 words. Copula avoidance. Participle-phrase padding. Nominalization chains. Inline-header lists. Elegant variation. Monotone rhythm.

Quick pass covers P0 and P1. Full audit covers all three.

---

## Rewrite from scratch, or patch?

Two independent triggers. Either one is enough.

**Vocabulary trigger.** Five or more priority-word hits, plus three or more distinct pattern categories.

**Structural trigger.** Three or more negative parallelisms, counting disguised forms, in a single section. This holds regardless of vocabulary. Text can score zero on vocabulary and still be structurally generated: the sentence skeletons are the tell, not the words filling them.

When either fires, patching phrases will not fix it. Write the claim inventory, then rebuild the section from it, one claim at a time. Do not compress the section to its single main claim.

---

## Plainness check — only on request

Translate each sentence into the writer's first language, then back. The round-trip result is the register to aim for: plain, simple, no appositive compression. Use it only when the writer asks for more clarity; it is not a default pass.

## Self-reference escape hatch

When writing about these patterns, in documentation, tutorials, or this file, quoted examples are exempt. Text inside quotation marks, code blocks, or marked as illustrative is not rewritten. Flag only the author's own prose.

---

## Output format

### Rewrite mode

**1. Register.** The Step 0 line.

**2. Issues found.** Every item, with the offending text quoted, grouped P0 / P1 / P2.

**3. Claim inventory.** Before rewriting, list every claim the source makes, one short line each, generic claims included ("the method promotes adoption"). Every claim survives into the rewrite in plain words. A claim that needs a fact the source does not give stays as a plain claim plus a gap marker. A claim may be removed only for one of two reasons: it repeats another claim in the list, or it is significance talk with no content.

**4. Rewritten text.** Preserve structure, intent, every claim in the inventory, and every specific: numbers, citations, units, names. Change only what the rules require.

**5. What changed.** The meaningful edits, not every word. List each removed claim with its reason.

**6. Second pass.** Re-read your own rewrite against the self-check below. Fix what survived. Return the corrections inline. If it is clean, say so.

**7. Feed the skill.** See the closing step.

### Detect mode

**1. Register.** The Step 0 line.

**2. Issues found.** Quoted, grouped by severity.

**3. Assessment.** For each flag: clear problem, or judgment call. Some patterns are effective writing in their register. Say which to fix and which to look at again.

**4. Feed the skill.** See the closing step.

---

## Self-check before returning anything

Scan your own output for:

1. Priority words; Tier 1 words outside their technical meaning
2. Negative parallelism, plain form
3. Negative parallelism, disguised: "rather than", "instead of", "before it is", "while X might seem", "but not sufficient", "gets all the attention, but"
4. Antithesis without negation, where the second half adds no content
5. Aphoristic closer that only restates
6. Colon-reveal opener
7. Rhetorical triad
8. Em dashes above the register's limit
9. Significance inflation
10. Participle-phrase padding at sentence ends
11. Register violations: contractions or second person in formal text, split blocks, stripped function labels
12. Nominalization chains where a verb with an agent would do
13. Vague connection ("associated with") where the relation is known
14. Challenges-and-outlook formula
15. Generic sentences where the source had a specific fact: restore it
16. Copula avoidance
17. Claim inventory: every claim survives, or is listed under What changed with its reason

Fix before returning.

---

## Closing step — feed the skill

Every run ends here. Ask: did anything come up that the rules missed, or that the rules caught wrongly?

Two cases count.

- A pattern the human flagged, or that you found on a second look, which no existing rule names.
- A rule that fired on text that was correct for its register.

If neither happened, write "No new patterns." and stop.

If one did, emit exactly this block and stop. Do not edit this file during a run: appending unverified rules lets contradictions accumulate.

```
PROPOSED ADDITION — wr-ai-ting
Pattern:            <short name>
Register:           <where it appeared>
Missed because:     <one sentence: which rule should have caught it and why it did not>
Test:               <one sentence, operational, something a reader can apply>
Example:            <the actual text from this session, quoted>
Sighting:           first | second — promote to main rules
```

**Where it goes.** The human pastes first sightings into *Holding* at the end of this file. A pattern moves from Holding into the main rules only on a second sighting, in a different piece of text. One-off observations stay in Holding. This keeps the file from growing on single instances.

---

## Holding — unconfirmed patterns

Observed once. Not yet promoted. Apply as judgment, not as rules. Ships empty.

---

Rule origins and citations: `references/sources.md`.