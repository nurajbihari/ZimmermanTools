# What a strong module looks like — SANS benchmark and where CourseForge stands (4 Dec 2026)

## How the evidence was gathered (read first)
- sans.org and the SANS brochure host were **blocked from this session's network**, so every SANS fact below
  comes from web-search summaries of public sans.org course pages, cross-checked by two separate research
  agents. Counts differ between course versions (2017–2026): treat them as approximate and recheck before quoting.
- Everything is paraphrased. Nothing is copied from SANS course material (Copyright Rule Zero).

## SANS course anatomy (a SANS "section" ≈ one day ≈ 6 CPE)

| Course | Shape | Labs | Running case | Ends with | Aligned to |
|---|---|---|---|---|---|
| FOR508 Advanced IR | 6 sections | ~35 | one enterprise intrusion dataset across every section | whole-day APT incident challenge over 30+ systems, team findings | GCFA |
| SEC504 Incident Handling | 6 sections | ~44 | fictitious company case study | full-day CTF as consultants to a compromised company | GCIH ("built around the exam objectives") |
| FOR509 Cloud Forensics | 6 sections | ~23 | capstone only | multi-cloud intrusion challenge, presented on day 6 | GCFR |
| FOR572 Network Forensics | 6 sections | ~20 | one enterprise scenario "woven throughout", shared with FOR508 | mini-comprehensive investigation | GNFA |
| SEC541 Cloud Threat Detection | 5 sections | 21–22 | each section: real attack → detection → lab | CloudWars CTF | GCTD |
| FOR578 CTI | 6 sections | ~20 | — | expand one intrusion into a campaign assessment | GCTI |
| SEC401 / SEC450 | 6 sections | 16–22 | fictitious company | capstone / defend-the-flag | GSEC / GSOC |

Patterns that transfer to a phone module:
1. One case (dataset, organisation) carries through; each step works on what the last produced.
2. Attack first, then the evidence it leaves, then the lab (SEC541's fixed section pattern).
3. Labs are the spine: several per section, each right after the idea, on the case data.
4. The course ends in an integrating challenge with a deliverable (the summaries show no per-section equivalent).
5. Each course is built around an external competency list (GIAC objectives).
6. No per-section quiz was seen in the summaries; skill is proven in labs, knowledge in the external exam.
7. SANS says its courses are practitioner-written and reviewed/beta-tested (marketing claim; not checkable from summaries).

**Scale:** a phone module (60–110 min) is about a quarter of a SANS section. So: a small culminating
deliverable per module; the full integrating challenge and far transfer belong to the course.

## Learning-design frameworks used to make it checkable
Quality Matters (objectives measurable; assessments measure them; activities support them) · backward design
(outcomes → evidence → lessons; a transfer task) · Merrill's First Principles (problem-centred; activate,
demonstrate, apply, integrate) · 4C/ID (whole tasks, simple → complex, support fades) · Dunlosky et al. 2013
(practice testing and spacing high-utility; interleaving moderate).

## Where the CourseForge pipeline stands (code survey of branch content/edr-process-bloodline-chain at dbc5a65)

**Already planned at module level (good):** outline module has `question`, `objectives`, `servesOutcomeIds`,
`buildsOn`, `handsOff`, `isCloser`; module planner writes `lessonSequence` (teaches / buildsOn / setsUp /
handOff), `runningCase`, an opening (incident + outcomes) and, for map-built modules, roadmap steps; plan checks
stop an idea taught twice or used before taught (P1/P2); quiz must hit every lesson and, from module 2, reach
back 1–2 items into earlier modules; a publish gate maps `Module.objectives` to quiz/lab items.

**Gaps (each verified in code):**
1. The module export a rater sees carries **no module `question`, no `Module.objectives`, no `servesOutcomeIds`**;
   learner outcomes ship only inside `opening.outcomes`, roadmap steps are deliberately not exported, and the HIGH
   anchor has no `opening` at all. A rater cannot judge the module promise (G1 failed for every module).
2. Opening outcomes (`modulePlanner.ts` opening) are free-written with `Module.objectives` as prompt context;
   nothing checks that they agree, and only `Module.objectives` is mapped to quiz/labs.
3. Plan vs result is never compared: `setsUp` / `handOff` / `carriesForward` are not checked against what was written.
4. Labs are matched to one lesson's skill at a time (`labArchetypes/labPlan.ts`); the story lab closes the case
   (`moduleShape.ts`) but nothing requires a lab that needs several lessons or produces a work product, or
   practice spread across the module.
5. Per-module hands-on share is computed only inside the course-level, warn-only report (`handsOnWarnings`, `courseShapeWarnings.ts`); the module plan never uses it.
6. Lesson-to-lab answer leak: nothing stops a lesson exhibit from printing the lab's solution
   (the HIGH anchor's lesson 9 shows the lab's search and result rows).
7. **Contradicting sizing instructions:** the phone outline prompt (`courseSizing.ts` `SIZING_GUIDANCE`) still
   tells the planner "2–8 lessons" and "most courses land at 12–16 modules, never more than 20", while the owner
   decisions of 20 Nov 2026 in `contentFormat.ts` / `knowledgeMap/bands.ts` say 6–10 lessons and 18–20 modules
   (floor 15), and `contentFormat.ts` says 20 is no longer a cap (sanity ceiling 30).
8. Almost every module-level check is warn/report-only; only `exportProblems`, the objective map, quiz lesson
   coverage, earlier-module items and progression can hold a build.
