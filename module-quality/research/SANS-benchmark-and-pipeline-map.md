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
4. The course ends in an integrating challenge with a deliverable; individual sections do not.
5. Each course is built around an external competency list (GIAC objectives).
6. There is no per-section quiz; skill is proven in labs, knowledge in the external exam.
7. Courses are practitioner-written and beta-tested lab by lab.

**Scale:** a phone module (60–110 min) is about a quarter of a SANS section. So: a small culminating
deliverable per module; the full integrating challenge and far transfer belong to the course.

## Learning-design frameworks used to make it checkable
Quality Matters (objectives measurable; assessments measure them; activities support them) · backward design
(outcomes → evidence → lessons; a transfer task) · Merrill's First Principles (problem-centred; activate,
demonstrate, apply, integrate) · 4C/ID (whole tasks, simple → complex, support fades) · Dunlosky et al. 2013
(practice testing and spacing high-utility; interleaving moderate).

## Where the CourseForge pipeline stands (code survey, branch content/edr-process-bloodline-chain)

**Already planned at module level (good):** outline module has `question`, `objectives`, `servesOutcomeIds`,
`buildsOn`, `handsOff`, `isCloser`; module planner writes `lessonSequence` (teaches / buildsOn / setsUp /
handOff), `runningCase`, an opening (incident + outcomes) and, for map-built modules, roadmap steps; plan checks
stop an idea taught twice or used before taught (P1/P2); quiz must hit every lesson and, from module 2, reach
back 1–2 items into earlier modules; a publish gate maps `Module.objectives` to quiz/lab items.

**Gaps (each verified in code):**
1. The module export a rater sees carries **no module question, objectives, plan or roadmap**; the HIGH anchor
   has no `opening` either. A rater cannot judge the module promise (G1 failed for every module).
2. Opening outcomes (`modulePlanner.ts` opening) and `Module.objectives` are written separately; nothing
   reconciles them, and only the latter is mapped to quiz/labs.
3. Plan vs result is never compared: `setsUp` / `handOff` / `carriesForward` are not checked against what was written.
4. Labs are chosen per lesson; nothing asks for a lab that needs several lessons (a culminating deliverable),
   or for practice spread across the module.
5. Per-module hands-on share exists only as a course-level warning (`courseShapeWarnings.ts`).
6. Lesson-to-lab answer leak: nothing stops a lesson exhibit from printing the lab's solution
   (the HIGH anchor's lesson 9 shows the lab's search and result rows).
7. **Contradicting sizing instructions:** the phone outline prompt (`courseSizing.ts` `SIZING_GUIDANCE`) still
   tells the planner "2–8 lessons" and "most courses land at 12–16 modules, never more than 20", while the owner
   decisions of 20 Nov 2026 in `contentFormat.ts` / `knowledgeMap/bands.ts` say 6–10 lessons and 18–20 modules
   (floor 15).
8. Almost every module-level check is warn/report-only; only `exportProblems`, the objective map, quiz lesson
   coverage, earlier-module items and progression can hold a build.
