# Project Brain — Flow Map

*The metacognitive layer of the workspace. This is **not** a folder map (that is `main_folder_map.txt`,
which answers "what exists, where"). This answers "what feeds what, what is moving, what is blocking the
next output." It is **plastic**: the `metacognition` skill reshapes it each run — adds emerging
nodes, prunes dead branches, rewires edges when the real information flow changes, always with your
approval. Hand-edit freely; the tool reconciles.*

*Last reshaped: — · Last verified: — · Maintained by: `metacognition`*

---

## Scope boundary — what this file is NOT

Topology only: which artifact feeds, informs or blocks which; which **function writes which slot**; and
where information must propagate. It does **not** track dates, milestones or countdowns (→ `gantt.html`)
and it is **not** a task list or session brief (→ `next-session.md`). If a date or a to-do creeps in
here, that is drift — move it out.

## Binding constraint right now (structural)

*One line naming what actually limits the next output — a person, a file, a page budget, the
trustworthiness of a record. Not a queue of everything outstanding: the one thing whose release moves
the project. Say what kind of constraint it is, because the lever differs: a latency constraint needs a
nudge, a budget constraint needs a cut, a record constraint needs a measurement.*

*Next gate name and all dates: see the Gantt and `next-session.md`. Not restated here.*

---

## Nodes — load-bearing artifacts only

`state` = structural status, no dates. `touched` = last meaningful change; this is the file's own
staleness signal for stall detection. Group nodes under headings that match how the work actually
divides — research inputs, evidence base, host and partners, the draft, the administrative half.

| id | artifact | role | state | touched |
|---|---|---|---|---|

## Functions — the writers (what populates the slots)

*One row per recurring process that writes something: a scan, a ritual, a review round. Naming
them separately from the artifacts is what makes an unwritten slot visible.*

| id | function | writes | cadence |
|---|---|---|---|

## Edges — how information flows

*`A → B` feeds · `A ⊣ B` blocks · `A ⇢ B` informs. One line each, with what would break if the edge went
stale.*

| from | kind | to | note |
|---|---|---|---|

## Reading the rendered view

*If you keep an HTML twin of this map, say here how to read it — what the colours and shapes mean — and
regenerate it in the same edit as the tables above, never separately.*

## Change log — plasticity trail

*One line per reshape: what was added, pruned or rewired, and why. Newest first.*
