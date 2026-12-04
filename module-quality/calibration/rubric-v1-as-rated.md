# Module rating (MQ) — draft v1, 4 Dec 2026

RATING-V2 (A–H) rates lessons. This sheet rates what only exists at the **module** level: whether the
lessons, labs and quiz add up to one job-shaped unit. Same rules as RATING-V2: gates are pass/fail and never
averaged; judged criteria are 1–5 (1, 3, 5 described), two blind raters, anchors first; report "about X, range A–B".

## Benchmark: what a SANS section does (our module is the phone-sized version of it)

Evidence: public SANS course pages via search summaries (sans.org itself was blocked from this session —
recheck before quoting). A SANS course is ~6 sections of ~6 hours. Across FOR508, FOR572, FOR509, SEC504,
SEC541, FOR578, SEC401, SEC450 the repeatable pattern is:

1. **One case runs through everything.** FOR508/FOR572 carry one enterprise intrusion dataset across every
   section; SEC401/SEC504 reuse one fictitious company; SEC541 opens each section with a real attack, then builds
   the detection, then labs it.
2. **Labs are the spine, not the garnish.** 20–45 labs a course, so 3–7 per section, each right after the idea it
   exercises, on that same case data.
3. **The end integrates.** The last section is a whole-day challenge that needs everything before it and ends in a
   deliverable (IOC list, timeline, remediation plan, presentation).
4. **Aligned to an outside competency list.** Each course is "built around" one GIAC certification's objectives.
5. **Practitioner-written, beta-tested lab by lab.**

Learning-design frameworks that make these checkable: Quality Matters alignment (every objective assessed,
every item traces to an objective), backward design (results → evidence → lessons; a transfer task), Merrill
(problem-centred: activate → demonstrate → apply → integrate), 4C/ID (whole tasks, simple → complex, support
fades), Dunlosky 2013 (spaced retrieval high-utility; interleaving moderate).

**Scale for a phone module (~60–120 min):** 5–9 lessons, 1 lab minimum and 2+ when the module teaches a
procedure, one integrating task at the end, a module quiz that reaches back into earlier modules.

## Gates (pass/fail, read from the export; a failed gate = not ready, never "rated lower")

| Gate | Passes when |
|---|---|
| G1 Outcomes stated | the module carries a question and 2–5 outcomes a learner can be checked on (verbs like rank, decide, find, write — not "understand") |
| G2 Every outcome assessed | each module outcome has ≥1 quiz item or graded lab step that needs it |
| G3 Every lesson assessed | each lesson has ≥1 quiz item or graded lab step (S8 in quality4 already counts the lessons with none) |
| G4 No forward use | no lesson uses a term or skill that the module first teaches in a later lesson |
| G5 Lab is answerable from the module | every graded lab step can be done with what lessons up to that point taught |

## Measured readings (numbers beside the anchors, never writer targets)

R1 lessons, labs, quiz items; R2 minutes per lesson (min/median/max) and hands-on share (lab + guided-practice
minutes ÷ total); R3 handoff chain — lesson n's ending names what lesson n+1 opens on (n of N−1); R4 case
continuity — share of lessons whose exhibits/examples use the module's case names; R5 outcome→item map
(items per outcome); R6 lesson→item map (items per lesson; lessons with 0); R7 items needing 2+ lessons;
R8 items from earlier modules; R9 near-duplicate sections across lessons; R10 Bloom spread of objectives
(first lesson vs last).

## Judged criteria (1–5)

### MQ1 Promise and alignment
- **1** No module question or outcomes, or "understand X". Lessons, labs and quiz cannot be traced to any outcome.
- **3** Outcomes exist and are mostly checkable; some lessons or quiz items trace to nothing, or one outcome is never assessed.
- **5** One question and a few checkable outcomes; every lesson, lab step and quiz item traces to an outcome and every outcome is assessed at its own level (a "rank" outcome is tested by ranking, not by recall).

### MQ2 Throughline and sequencing
- **1** Lessons could be shuffled; a lesson relies on something taught later; no shared case.
- **3** Sensible order and a shared setting, but lessons mostly stand alone; dependencies implicit; the case is decoration in some lessons.
- **5** One case runs through every lesson and each lesson uses what the one before produced (the boundary map feeds the tree, the tree feeds the ranking); foundations first; moving any lesson breaks something.

### MQ3 Coverage and economy
- **1** Big steps of the module's job are missing, or lessons repeat each other, or there is padding outside the promise.
- **3** The main steps are there; one gap the learner must fill alone, or some repetition/padding.
- **5** Scope is stated (what is in, what is left for later and why); every step the outcomes need is taught once, in one place, and nothing pads it.

### MQ4 Practice arc
- **1** No lab, or a lab on something the lessons did not teach, or on values that appear nowhere in the case.
- **3** A lab exists on the case, but it sits at the end only, does not escalate, or a wrong choice changes nothing.
- **5** Practice follows each procedure where it is taught; support fades from worked example → guided → independent; the module ends with a task that needs several lessons at once on the case's own records, where wrong choices visibly change the result.

### MQ5 Assessment as a whole
- **1** Recall only, cued keys, items on untaught things, nothing from earlier modules.
- **3** Items aligned to lessons with teaching feedback, but each item tests one lesson in isolation and earlier modules rarely return.
- **5** Items cover every outcome at the right level; a share need two or more lessons combined; a share reach back into earlier modules; the pass mark means "can do the outcomes", not "read the text".

### MQ6 Opening and close
- **1** The module starts with lesson 1 and stops after the last lesson.
- **3** An opening or a close exists but is generic (restates titles; summary of topics).
- **5** Opening: the case moment, the module question, a short roadmap of the steps and what the learner will produce. Close: the question answered with the learner's own work, what they can now do, what is still open, and the handoff to the next module.

### MQ7 Transfer
- **1** Nothing beyond the worked examples.
- **3** The final task repeats the same case with the same steps.
- **5** Before the module ends the learner applies the method to a changed situation (a new tenant, host, actor or constraint) and must decide what changes and what does not.

### MQ8 Job realism
- **1** Topics as a syllabus; no role, no work product.
- **3** Realistic content and a named role, but not in the order the job is done, or no work product.
- **5** The module is one piece of a real workflow in its real order; the learner acts in a named role with the real artifacts and finishes with the work product that job hands on (a ranked model, a baseline, a scoping memo).

### MQ9 Load and pacing
- **1** One giant lesson or several trivial ones; minutes wildly uneven; hands-on under ~15%.
- **3** Uneven but workable; hands-on ~15–30%.
- **5** Lessons of similar weight in phone sessions (≈7–13 min); difficulty rises through the module; hands-on/decision time ≥30%; time labels honest (RATING-V2 time gate).

## Overall
Report each MQ as "about X, range A–B", then the module line as the **median** MQ, with the **lowest** MQ named
beside it (a module is only as usable as its weakest structural property). A failed gate overrides both.
