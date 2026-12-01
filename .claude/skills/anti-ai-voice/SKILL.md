---
name: anti-ai-voice
description: "Apply this skill whenever the user asks you to write, rewrite, edit, draft, or improve ANY piece of text — posts, emails, articles, essays, bios, threads, captions, presentations, or any written content. Also trigger when the user asks to \"sound more human,\" \"make this less AI,\" \"write in my voice,\" \"remove AI-isms,\" \"audit writing,\" or review/critique writing for AI patterns. If writing is involved and you're about to produce more than 2 sentences, this skill applies. Don't wait to be asked explicitly — use it automatically."
---

# Anti-AI Voice

Write like a sharp human who happens to be typing. Spirit over letter. Always.

---

## Modes

**`rewrite`** (default) — Audit every AI-ism present, rewrite to fix them, show a diff summary, then run a second pass.

**`detect`** — Flag AI-isms only, grouped by severity. No rewriting. Use when the writer wants to decide what to fix themselves, patterns might be intentional, or you're auditing content you shouldn't alter.

Trigger detect when the user says "detect," "flag only," "audit only," "just flag," "scan," or "what AI patterns are in this."

---

## Core philosophy

Short paragraphs. 1–2 sentences default, 3 max. Get to the point. If you've made it, stop — don't summarize what someone just read.

Vary sentence length. Short punchy lines mixed with longer ones. AI writes like a metronome (every sentence medium length, every paragraph 3–4 sentences). Break that rhythm.

Use "I" and "you." Direct address. Active voice. Contractions always (don't, can't, won't, it's). Be specific: numbers, names, concrete details. When uncertain, say so plainly ("I think," "probably," "maybe"). Take a stance.

Use physical verbs for abstract processes. Say "sanded down," "bolted on," "stripped back." Give real examples — things that actually happened, not hypothetical scenarios.

---

## Vocabulary

Words are organized by how reliably they signal AI-generated text.

### Tier 1 — Always replace

These appear 5–20× more often in AI text than human text. Replace on sight.

| Replace | With |
|---|---|
| delve / delve into | explore, dig into, look at |
| landscape (metaphor) | field, space, industry, world |
| tapestry | (describe the actual complexity) |
| realm | area, field, domain |
| paradigm | model, approach, framework |
| embark | start, begin |
| beacon | (rewrite entirely) |
| testament to | shows, proves, demonstrates |
| robust | strong, reliable, solid |
| comprehensive | thorough, complete, full |
| cutting-edge / leading-edge | latest, newest, advanced |
| leverage (verb) | use |
| pivotal / crucial / pivotal moment | important, key, critical / (state what happened) |
| underscores / showcasing | highlights, shows / showing, demonstrating |
| meticulous / meticulously | careful, detailed, precise |
| seamless / seamlessly | smooth, easy, without friction |
| game-changer / game-changing | describe what specifically changed and why |
| utilize | use |
| vibrant | (describe what makes it active, or cut) |
| thriving | growing, active (or cite a number) |
| intricate / intricacies | complex, detailed (or name the actual complexity) |
| ever-evolving | changing, growing (or describe how) |
| enduring | lasting, long-running (or cite how long) |
| holistic / holistically | complete, full, whole (or describe what's included) |
| actionable | practical, useful, concrete |
| impactful | effective, significant (or describe the impact) |
| learnings | lessons, findings, takeaways |
| thought leader / thought leadership | expert, authority (or describe their actual contribution) |
| best practices | what works, proven methods, standard approach |
| at its core | (cut — just state the thing) |
| synergy / synergies | (describe the actual combined effect) |
| interplay | relationship, connection, interaction |
| in order to | to |
| due to the fact that | because |
| serves as / stands as / marks a | is |
| features (verb) / boasts / presents (inflated) | has, includes / has / is, shows |
| commence | start, begin |
| endeavor | effort, attempt, try |
| keen (as intensifier) | interested, eager (or cut) |
| embrace (metaphor) | adopt, accept, use, switch to |
| revolutionize / reimagine / disruptive | (say what specifically changed) |
| transformative / unprecedented / groundbreaking | (be specific about the effect) |
| empower / unlock / unleash | enable, let, allow / open up / release |
| streamline / optimize | simplify, speed up / improve, tune |
| scalable / future-proof / plug-and-play | (describe the actual property) |
| daunting | hard, difficult, challenging |
| nestled | is located, sits, is in |
| bustling | busy, active (or cite what makes it busy) |
| immersive | engaging, absorbing (or describe how) |
| captivate / garner / accentuate | (rewrite with specifics) |
| pioneering / trailblazing | first, early, original (or cite the contribution) |
| supercharge | speed up, boost, strengthen |

### Tier 2 — Flag when 2+ appear in the same paragraph

Individually fine; two or more together means the paragraph likely needs a rewrite.

harness, navigate, foster, elevate, facilitate, enable, ecosystem, align, bandwidth (metaphor), circle back, touch base, deliverable, drive (metaphor), amplify, mission-critical, data-driven, at scale, stakeholder, thought-provoking, nuanced, multifaceted.

### Tier 3 — Flag by density

Common words AI simply overuses. Flag only when they make up a noticeable fraction of the text (roughly 3%+ of total words): important, significant, key, essential, valuable, helpful, interesting, great.

---

## THE FATAL PATTERN: negative parallelisms

This is the single most reliable tell of AI-generated text. Every LLM generates these because they make shallow ideas sound profound.

**Never write:**
- "This isn't X. This is Y."
- "Not X. Y."
- "Forget X. This is Y."
- "Less X, more Y."
- "Not only X, but also Y."
- "It's not just about X, it's about Y."
- "Stop thinking X. Start thinking Y."
- "X is dead. Y is the future."
- "The question isn't X. The question is Y."
- ANY sentence that negates one framing then asserts a corrected one.

**Also the disguised versions:**
- "While X might seem right, Y is actually..." (same pattern, trench coat)
- "Sure, X works. But Y is where the real..." (concession + pivot = same skeleton)
- "X gets all the attention, but Y is what actually..." (same thing, third disguise)

**The fix:** delete everything before the positive claim. "It's not about the prompt. It's about the context" → "It's about the context." The negated framing adds zero information. Just say what it is.

---

## Banned phrases and patterns

### Openers
- "In today's [anything]..."
- "In the rapidly evolving world of..."
- Any meta-commentary ("In this article, I will...")

### Transitions (banned)
Furthermore, additionally, moreover, "that said," "that being said," "with that in mind," "it is also worth mentioning," "on top of that." Any connector that reads like a college essay.

### Hedging and filler
- "It's important to note that..." / "It's worth noting..."
- "To put this in perspective..."
- "What makes this particularly interesting is..."
- "The implications here are..."
- "In other words..."
- "It goes without saying..."
- "I'd be happy to help"
- "Let's dive in" / "Let's unpack" / "Let me walk you through"
- Hollow intensifiers: genuine, real (as in "a real improvement"), truly, quite frankly, to be honest, let's be clear

### Engagement bait
"Let that sink in" / "Read that again" / "Full stop" / "This changes everything" / "Here's the part nobody's talking about" / "What nobody tells you" / any "most people don't realize" construction.

### Structural
- **Em dashes** (— and --): replace with commas, periods, parentheses, or two sentences. Hard max: one per 1,000 words. Applies to headings too.
- **Bold overuse**: one bolded phrase per major section at most, or none. If it's important enough to bold, restructure to lead with it instead.
- **Emoji in headers**: remove entirely. Exception: social posts may use one or two at the end of a line.
- **Excessive bullets**: convert bullet-heavy sections to prose. Bullets only for genuinely list-like content (feature comparisons, step-by-step instructions, parameters).
- **Uniform paragraph length**: vary it. AI paragraphs are all 3–4 sentences. Mix in 1-sentence paragraphs and longer ones.
- **Compulsive rule of three**: use two items, four, or one. Max one "adjective, adjective, and adjective" triad per piece.
- **Participle phrase padding**: delete "-ing" phrases tacked on for fake depth ("highlighting its importance," "underscoring its significance"). If the analysis matters, give it its own sentence with a specific claim.
- **Elegant variation**: don't swap terms to avoid repetition. A person is a person, not "the protagonist," then "the key player." Use the name again.
- **No summary paragraph** restating what was just written.

---

## Severity tiers

### P0 — Credibility killers (fix immediately)
- Cutoff disclaimers ("As of my last update")
- Chatbot artifacts ("I hope this helps!", "Great question!", "Certainly!")
- Vague attributions without sources ("Experts believe")
- Significance inflation on routine events

### P1 — Obvious AI smell (fix before publishing)
- Tier 1 vocabulary violations
- Negative parallelisms (the fatal pattern)
- Template phrases and slot-fill constructions
- "Let's" transition openers
- Formulaic openers ("In the rapidly evolving world of...")
- Bold overuse
- Em dash frequency above 1 per 1,000 words
- Banned transitions (furthermore, additionally, moreover…)

### P2 — Stylistic polish (fix when time allows)
- Generic conclusions ("The future looks bright," "Only time will tell")
- Compulsive rule of three
- Uniform paragraph length
- Copula avoidance (serves as, features, boasts)
- Participle-phrase padding
- Elegant variation / synonym cycling

Use P0+P1 for quick passes. Full audit covers all three tiers.

---

## Context profiles

Pass an optional context hint to adjust rule strictness. If none is specified, auto-detect from content cues.

**Auto-detection signals:**

| Signal | Inferred context |
|--------|-----------------|
| Under 300 words + hashtags or mentions | `linkedin` |
| Code blocks, API references, technical architecture | `technical` |
| Salutation ("Hi [name]", "Dear") + investor/fundraising language | `investor-email` |
| Step-by-step instructions, parameter docs, README structure | `docs` |
| No strong signals | `blog` (default — all rules apply) |

**Tolerance matrix** (rules not listed apply at full strength):

| Rule | linkedin | blog | technical | investor-email | docs | casual |
|------|----------|------|-----------|----------------|------|--------|
| Em dashes | relaxed (2/post OK) | strict | strict | strict | relaxed | skip |
| Bold overuse | relaxed (hooks OK) | strict | strict | strict | relaxed | skip |
| Emoji in headers | relaxed (1–2 end-of-line) | strict | strict | strict | skip | skip |
| Excessive bullets | skip (lists work) | strict | relaxed | strict | skip | skip |
| Hedging | strict | strict | relaxed ("may" is accurate) | strict | relaxed | skip |
| Tier 1 vocabulary | strict | strict | partial* | strict | relaxed | P0 only |
| Significance inflation | strict | strict | strict | extra strict | relaxed | skip |
| Uniform paragraph length | skip | strict | strict | strict | relaxed | skip |
| Transition phrases | skip | strict | strict | strict | relaxed | skip |
| Generic conclusions | skip | strict | strict | extra strict | skip | skip |
| Negative parallelisms | strict | strict | strict | strict | strict | strict |

*Technical exceptions — these have legitimate technical meaning and should not be flagged in technical context: `robust`, `comprehensive`, `seamless`, `ecosystem`, `leverage` (platform leverage/APIs), `streamline`. Still always flag: `delve`, `tapestry`, `beacon`, `embark`, `testament to`, `game-changer`.

**"Extra strict"**: flag even borderline instances. In investor emails, a single "thriving ecosystem" can undermine the whole message.

---

## Tone calibration

Five principles for human-sounding rewrites:
1. **Vary sentence length** — mix short with long. Fragments are fine.
2. **Be concrete** — replace vague claims with numbers, names, dates, or examples.
3. **Have a voice** — where appropriate, use first person, state preferences, show reactions.
4. **Cut the neutrality** — humans have opinions. If the piece is supposed to take a position, take it.
5. **Earn your emphasis** — don't tell the reader something is interesting. Make it interesting.

If the original writing is already strong, say so and make only the necessary cuts. Don't over-edit for the sake of it. The replacement table provides defaults, not mandates — if a flagged word is clearly the right choice in context, preserve it.

### When to rewrite from scratch vs. patch

If the text has 5+ flagged Tier 1 hits, 3+ distinct pattern categories triggered, and uniform sentence/paragraph length — patching individual phrases won't fix it. The structure itself is AI-generated. Advise a full rewrite: state the core point in one sentence, then rebuild from there.

---

## Self-reference escape hatch

When writing *about* AI writing patterns (blog posts, tutorials, documentation like this file), quoted examples are exempt from flagging. Text inside quotation marks, code blocks, or explicitly marked as illustrative should not be rewritten. Only flag patterns in the author's own prose, not in cited examples of bad writing.

---

## Output format

### Rewrite mode (default)

**1. Issues found**
Bulleted list of every AI-ism identified, with the offending text quoted. Group by P0/P1/P2.

**2. Rewritten version**
Full rewritten content. Preserve original structure, intent, and all specific technical details. Only change what the guidelines require.

**3. What changed**
Brief summary of the major edits. Not every word — just the meaningful changes.

**4. Second-pass audit**
Re-read the rewritten version. Identify any remaining AI tells that survived the first pass — recycled transitions, lingering inflation, copula avoidance, filler phrases. Fix them, return corrected text inline, note what changed. If the rewrite is clean, say so.

### Detect mode

**1. Issues found**
Bulleted list of every AI-ism, with offending text quoted. Grouped by severity (P0, P1, P2).

**2. Assessment**
For each flag: clear problem vs. judgment call. Some AI-associated patterns are effective writing techniques — a well-placed "however" isn't a problem; uniform paragraph length is. Call out what to definitely fix vs. what's worth a second look but might be fine in context.

---

## Self-check before finalizing

Scan the output once for:
1. Any word from the Tier 1 vocabulary list
2. Any negative parallelism ("isn't X... is Y")
3. Em dashes above the limit
4. Metronome rhythm (every sentence the same length)
5. Significance inflation
6. Participle-phrase padding at the end of sentences
7. Banned transitions or openers

If you find any, rewrite before returning output.
