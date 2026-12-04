# Module quality review — 4 Dec 2026

**Bottom line.** Our lessons are close to the bar; our *modules* are not. The best module we have (the
hand-written Kubernetes anchor-4, ~4/5 on lessons) rates about **3.5 at module level: "usable, not
SANS-grade"**. Five blind raters on three models agree why: graded practice covers only the last two lessons,
the module's core method is only tested by multiple choice, nothing makes the learner produce a work product
that needs the whole module, and the export hides the module's own goals. Pipeline-built modules sit lower
(Purple Team M1: about 2, "rework").

## What is in this folder

| Path | What |
|---|---|
| `research/SANS-benchmark-and-pipeline-map.md` | What a SANS section does, the learning-design frameworks, and a verified map of how CourseForge plans and checks modules (with the gaps) |
| `courseforge-patch/0001-module-rating-v2.1.patch` | Ready to apply to CourseForge (`git am`): `docs/MODULE-RATING.md`, `scripts/quality/module_measure.py`, its test, `npm run rating:module`. Report-only; blocks nothing |
| `tools/module_measure.py`, `tools/render.py` | The free module checker, and the renderer that turns an export into a blind rater pack |
| `calibration/` | Both rubric versions as rated, all five blind ratings, the rubric critique, the answer key |

## How the rubric was built and checked

1. **Benchmark.** Public SANS course pages (FOR508, FOR509, FOR572, FOR578, SEC401, SEC450, SEC504, SEC541) via
   search summaries — sans.org was blocked from this session, so recheck counts before quoting. Pattern: one
   running case, attack → evidence → lab, several labs per section, integrating challenge at the end, built
   around a certification's objectives; no per-section quiz seen in the summaries.
2. **Scaled to a phone.** A 60–110 minute module is about a quarter of a SANS section, so each module needs a
   small culminating deliverable; the full integrating challenge belongs to the course.
3. **Draft v1 (9 criteria)** → blind-rated by Opus, Sonnet and Fable → **adversarial critique** by a fourth run
   (Fable as a SANS-style author): four criteria double-counted, "capstone per module" overreached, median
   overall hid weak spots.
4. **v2 (8 gates, 8 criteria, verdict rule instead of an average)** → blind-rated again by fresh Opus and Sonnet
   raters. Both within 1 point on every criterion of every module.
5. **A module-level trap (MTRAP)** — the best module with lessons shuffled and three quiz items removed,
   lesson text identical — was caught by all five raters and by the free checker (handoffs 8/8 → 0/7, three
   lessons unassessed, lab before its lesson).

**Limit:** every rater was a Claude model. RATING-V2 asks for two model families; run one GPT or Gemini rater
on the four anchors before treating the numbers as final. And no module built by the pipeline *this week* was
available here (they live in your local database), so the current Cloud IR pilot modules still need rating:
`npm run rating:module -- published-<module>.json` and a blind pair on `docs/MODULE-RATING.md`.

## What to change in the pipeline, in order of payoff

Each item names the module criterion it lifts and where in CourseForge it goes. Nothing here has been applied
to the pipeline except the report-only patch.

1. **Ship the module's promise in the export (G1, G2, C1).** The rating export and the app module carry no module
   `question`, no `Module.objectives` and no `servesOutcomeIds`; learner outcomes ship only inside
   `opening.outcomes` (phone_v2), and anchor-4 has no `opening` at all. Export `question`, the 2–4 outcomes and their
   `servesOutcomeIds` (`appExport/types.ts` `AppModule`, `assembleModuleDetail.ts`). Then **one outcome list**:
   the opening's learner-facing outcomes (`modulePlanner.ts` `moduleOpeningSchema`) are free-written with
   `Module.objectives` as prompt context, with nothing checking that they agree; only `Module.objectives` is mapped
   to quiz and lab items by the publish objective map (`objectiveAssessment.ts`). Generate the
   opening outcomes *from* the objectives, so what the learner is promised is what gets assessed.
2. **Plan a culminating deliverable per module (C6, C1).** Add to the module plan a `deliverable`: the work
   product this job step hands on (ranked threat model, baseline, scoping memo, RoE draft), which lessons it
   needs (most of them), and a checklist or model answer. Place one end lab that builds it on the case records,
   where wrong choices change the result. Today labs are matched to one lesson's skill at a time
   (`labArchetypes/labPlan.ts`, wired in `courseLabPlan.ts`); the module's story lab (`moduleShape.ts`) closes the
   case, but nothing requires it to need several lessons or to produce a work product.
3. **Spread practice through the module (C4).** Practise each procedure within one lesson of teaching it, with
   support fading (worked → guided → unaided). Anchor-4's only task-style graded practice is the lab on lessons
   8–9; lessons 1–7 (the threat-model method itself) have in-lesson widgets and multiple-choice quiz items only.
   Per-module hands-on share is computed only inside the course-level, warn-only report (`handsOnWarnings` in
   `courseShapeWarnings.ts`); the module plan never uses it. Add it to the module plan check.
4. **Never print the lab's answer in a lesson (G9).** Anchor-4's lesson 9 shows the lab's exact search and all
   nine expected rows. `module_measure.py` now finds this for free; move the check into the build
   (`moduleShapeChecks.ts`) as a warn, then a send-back once measured.
5. **Compare plan to result (C2, G8).** `lessonSequence.setsUp/handOff`, `carriesForward` and the roadmap steps
   are planned but never checked against what was written. Run the free handoff-vs-real-order reading on every
   built module (it already distinguishes the good order from a shuffle 8/8 vs 0/7), and check the last lesson
   answers the module question and names the next module's need.
6. **Evidence realism (C5).** Follow SEC541's pattern inside each module: show the adversary action, then the
   evidence it leaves, then the lab; give at least one pivot across two record sources. Anchor-4's lab is one
   clean source with no adversary action.
7. **Fix the contradicting sizing instructions.** The phone outline prompt (`courseSizing.ts`
   `SIZING_GUIDANCE`) still tells the planner "2–8 lessons" per module and "most courses land at 12–16 modules,
   never more than 20", against your 20 Nov decisions in `contentFormat.ts` and `knowledgeMap/bands.ts` (6–10
   lessons, 18–20 modules, floor 15). Your call which is current; the prompt and the bands should say the same.
8. **Quiz written against the lesson that shipped (C1, C8).** In Purple Team M1 at least two items test things no
   lesson teaches (the "open exercise" secrecy level, items 1–2; the charter driver settling disputes, item 7), and
   the naming-convention options in items 3 and 5 conflict with each other. Run the no-key pre-check
   (`moduleNoKeyPrecheck.ts`, off unless `NOKEY_PRECHECK=on`); scoping it to the lessons before each item would be
   new work, and add one reach-back item
   to module 1 from the course introduction.

## How to rate a module from now on

1. `npm run rating:module -- <module.json>` (free) and `npm run rating:measure` (existing sheet).
2. Two blind raters from two model families get the export (rendered with `tools/render.py`), the story, the
   world and `docs/MODULE-RATING.md`; HIGH, LOW, TRAP and MTRAP first.
3. Report gates, each criterion as "about X, range A–B", and the verdict: **SANS-grade, phone-scaled** = all
   criteria ≥3 on the lower rater and C1, C2, C4, C6 ≥4. Never average into one number.
