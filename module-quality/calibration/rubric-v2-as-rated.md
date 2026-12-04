# Module rating (MODULE-RATING v2, 4 Dec 2026)

RATING-V2 (A–H) rates lessons. This sheet rates only what exists at the **module** level: whether the
lessons, labs and quiz add up to one job-shaped unit. **Rule: a module criterion may only cite evidence that
spans two or more lessons** (otherwise it is a lesson defect and belongs to RATING-V2; nothing is counted twice).

Three parts, never added together: gates (pass/fail), readings (numbers, never targets), judged criteria
(C1–C8, 1–5, two blind raters from different model families, anchors first).

## Why this shape: the SANS benchmark, scaled to a phone

Checked 4 Dec 2026 from public SANS course pages (reached through search summaries; sans.org was blocked from
the research session, so recheck any count before quoting it):

- **One case runs through the course.** FOR508 and FOR572 carry one enterprise intrusion dataset through every
  section; SEC401/SEC504 reuse one fictitious company.
- **Attack first, then the evidence, then the lab.** SEC541 opens each section with a real attack, then builds the
  detection, then labs it.
- **Labs are the spine.** 20–45 labs a course (FOR508: 35), so several per section, each on the case data.
- **Integration and far transfer are course-level.** The last section is a whole-day challenge (FOR508's
  "APT Threat Group Incident Response Challenge", FOR509's multi-cloud challenge) ending in a deliverable.
- **Built around external objectives.** Each course is "built around" one GIAC certification's objectives.
- **There is no section quiz.** Proof of skill is the lab; the external exam is separate. Our module quiz is our own
  addition, so here it carries retrieval and spacing (Dunlosky 2013: practice testing and spaced practice are
  high-utility; interleaving only moderate).

A phone module (~60–110 min) is about **a quarter of a SANS section** — one or two lab blocks, not a mini-course.
So each module gets a small culminating deliverable; the full integrating challenge and far transfer are rated for
the course (RATING-V2 "Capstone" and "loop count"), not for every module.

Frameworks behind the criteria: Quality Matters alignment (every outcome assessed; materials and activities
support it), backward design (outcomes → evidence → lessons), Merrill (problem-centred; activate → demonstrate →
apply → integrate), 4C/ID (whole tasks simple → complex; support fades).

## 1. Gates (pass/fail; a failed gate means "not ready", never "rated lower")

| Gate | Passes when | Where it is read |
|---|---|---|
| G1 Promise shipped | the export carries the module question and 2–4 outcomes, each an observable verb + object ("rank the paths into plat-prod-1", not "understand threat models") | `opening.outcomes` + module question in the export |
| G2 Outcomes trace up | every module outcome names the course outcome (CO-xx) it serves; cert courses also name the exam objective | `servesOutcomeIds` / cert plan |
| G3 Outcomes assessed | every outcome has ≥1 quiz item or graded lab step that needs it; a rater re-derives the map for a sample of 3 and agrees | publish objective map (`objectiveAssessment.ts`) + rater sample |
| G4 No forward use | no idea is used before the lesson that teaches it (plan check P2 passed **and** the built lessons still hold to it) | knowledge-map `teaches/uses`; rater spot-check |
| G5 Solve-run | a blind solver given only the lessons before each lab completes every graded step and reproduces the key | `moduleNoKeyPrecheck` scoped to prior lessons |
| G6 One fact, one value | case facts (names, hosts, accounts, times, hashes) agree wherever they recur in lessons, labs and quiz | `moduleConsistency.ts`, quality4 C1–C4 |
| G7 Honest time | lesson + lab minutes sum to the module label within 15% | RATING-V2 time gate |
| G8 Open and close | the opening states the case moment, the question and what the learner will produce; the last lesson states what was produced, answers the question, and what the next module needs | export + `module_measure.py` R-close |

## 2. Readings (reported beside the anchors; never writer targets)

From `module_measure.py` (free, lexical; leads, not verdicts) and `measure.ts`:
lessons / labs / quiz items · minutes per lesson (min/median/max) · hands-on share · lesson position of each lab ·
teach-to-practice gap (lessons between teaching a procedure and first practising it) · handoff chain (lesson n's
"next lesson" line matches the lesson that really follows, n of N−1) · artifact chain (lessons that consume
something an earlier lesson produced; rater count until the plan's `buildsOn/setsUp` is exported) · items per
lesson and lessons with none · items per outcome · items needing two or more lessons · items from earlier modules
(n/a for module 1) · raw evidence exhibits · near-duplicate section pairs (≥25% shared 6-word runs) · terms used
before their teaching lesson · pass mark.

## 3. Judged criteria (1–5; 1, 3, 5 described; 2 and 4 between; cite cross-lesson evidence only)

When a module fits between anchors (e.g. strict order but no shared case on C2), score the lower anchor that is
fully met plus one half point per extra property met.

| | 1 | 3 | 5 |
|---|---|---|---|
| **C1 Evidence matches outcome** (core) | Most outcomes are tested by recall only | Every outcome is tested, but at least one below its verb (a "rank" outcome tested by "name") | Every outcome is tested by doing its verb on the case's data |
| **C2 Case chain** (core) | Lessons share no artifacts; lessons could be shuffled | A shared setting, but fewer than half the teaching lessons use something an earlier lesson produced | Every teaching lesson uses an artifact an earlier one produced (the boundary map feeds the tree, the tree feeds the ranking); swapping any two lessons breaks a named dependency |
| **C3 Scope and economy** | A step the outcomes need is never taught | All steps taught; one is repeated across lessons, or one lesson serves no outcome | In/out scope stated; each needed step taught once; every lesson serves an outcome |
| **C4 Practice placement and fading** (core) | No practice on the case, or only a single block at the very end | Practice follows some procedures; support is the same throughout | Each procedure is practised within one lesson of being taught; support falls from worked example → guided → unaided across the module |
| **C5 Evidence realism** | The case exists only in prose | Raw records exist but are clean, single-source or pre-highlighted | Raw records with noise, a stated source and time, at least one pivot across two sources; the adversary action is shown before the detection |
| **C6 Culminating deliverable** (core) | No end task, or it needs one lesson only | An end task needs two or more lessons, but has no standard and wrong choices change nothing | The learner produces a named work product (ranked model, baseline, scoping memo) that needs most lessons, checked against a model answer or checklist; wrong choices change the result |
| **C7 Variation** | All practice reuses the worked example's values | New values, same structure | At least one task changes a condition (host, actor, constraint) and asks what changes in the method |
| **C8 Cumulative retrieval** | Quiz tests one lesson per item, nothing earlier | Some items combine lessons, or some return to earlier modules, not both | ≥ a quarter of items need two or more lessons, and ≥2 items revisit earlier modules (module 1: the combining test only) |

## 4. Verdict (no averaged number)

1. Any failed gate → **Not ready**.
2. **SANS-grade, phone-scaled**: every criterion ≥3 on the *lower* rater's score, and the four core criteria
   (C1, C2, C4, C6) ≥4.
3. **Usable, not SANS-grade**: every criterion ≥3, a core criterion below 4.
4. **Rework**: any criterion below 3.

Always print the lowest criterion and the count below 4. A rater gap of 2 or more goes to a third read, never to an average.

## 5. Rating procedure

As RATING-V2 §4: two raters from two model families, blind (export + story + world only), anchors first.
Anchor set for modules: HIGH (anchor-4), LOW (Purple Team M1), TRAP (lesson damage) and **MTRAP** (anchor-4 with
lessons reordered and three lessons' quiz items removed — identical lesson text, so only module-level criteria
may drop). A rater is dropped if MTRAP does not score clearly below HIGH on C2, C4 and C8 while staying within
0.5 of HIGH on criteria the reorder cannot touch (C5).
