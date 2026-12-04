# Module rating (rater-sonnet), blind, rubric MQ draft v1

Preface. K, T and S carry the same nine lessons on one case (plat-prod-1). K is the ordered, corrected version with a lab and 11 items. T is an earlier text with no lab. S is K's lessons shuffled, with the lab in slot 2 and 8 quiz items. P is a separate purple-team module (4 lessons). No export carries a module-level question or outcomes block, so G1 fails for all four. That is an export gap shared by all, so it does not separate them.

## Gates

| Gate | K | T | P | S |
|---|---|---|---|---|
| G1 | FAIL: no module outcomes; question only implied ("answers the module's question", L9) | FAIL, same | FAIL: only per-lesson objectives | FAIL, same |
| G2 | cannot-judge (no outcomes). By proxy: "build/score/write" objectives are tested by recognition only | cannot-judge, same proxy | cannot-judge. Proxy: "Draft a charter... attacker and defender roles" has no item | cannot-judge |
| G3 | PASS: every lesson has at least 1 item | PASS | PASS (L3 only via weak Q3 and the chart lab) | FAIL: attack trees, ATT&CK and exclusions have 0 items (Q5/Q6/Q8 dropped); lab's relatedLessons "8,9" now points at baseline and soft/hard |
| G4 | PASS (borderline: L5 uses "audit policy... level None" before L8; signposted "Lesson 8 reads one") | PASS | FAIL: L2 table has "halt code" and L3 says "halt the exercise" before L5 teaches knock-it-off; L2 says "already selecting ASM-TA-17" though L1 never names it | FAIL: S1 uses T1610/T1552.007 and "crossing number 4" before S6/S7; S5 ranking uses "lesson 5's question" (visibility) taught in S6, after it |
| G5 | PASS: lab needs people/nodes (L9) and the stage filter (L8), both taught before it | n/a (no lab) | FAIL: chart lab asks for the "required deconfliction marker", never taught (L3 teaches only a procedure). Two workstation labs "Test one draft detection rule" need rule-writing, which no lesson teaches | FAIL: lab is slot 2; its method (baseline, S8) comes six lessons later |

## Readings

| | K | T | P | S |
|---|---|---|---|---|
| R1 lessons / labs / quiz items | 9 / 1 / 11 | 9 / 0 / 10 | 4 / 1 chart lab + 2 workstation lab stubs with no content / 8 | 9 / 1 / 8 |
| R3 handoffs | 8 of 8 (L9 also points to the lab and the next module) | 8 of 8 | 0 of 4 explicit (case clock only; L5 ends "Read the threat intelligence report") | 0 of 9 (see S defects) |
| R6 items per lesson | 2,1,1,1,1,1,1,2,3; zero-item lessons: 0 | 2,1,1,1,1,1,1,1,2; 0 | L1 3, L2 3, L3 1, L5 3; 0 | audit 2, trees 0, model-for 2, ranking 1, ATT&CK 0, boundaries 1, baseline 3, soft/hard 1, exclusions 0; zero-item lessons: 3 |
| R7 items needing 2+ lessons | 4 (Q6, Q7, Q9, Q11) | 3 (Q6, Q7, Q9) | 4 (Q2, Q4, Q6, Q7) | 3 (Q5, Q6, Q8) |
| R8 items from earlier modules | 0 | 0 | 0 | 0 |

## MQ scores (about X, range A–B)

### K
- **MQ1 3 (2.5–3.5).** Each lesson has an objective list and an opening question, but no module outcomes. "Build/score/write" objectives are tested by recognition (Q7 is only the tie-break rule; no item has the learner rank paths).
- **MQ2 4.5 (4–5).** Every lesson uses the same case, and each lesson's output feeds the next: tree → "Each leaf of the tree from lesson 4 can carry a technique" → ranking → exclusion. The lab T2 reuses "lesson 8's event". The audit/baseline pivot (L8–9) is the only softer join.
- **MQ3 3.5 (3–4).** The main steps are present and taught once. Scope is partly stated ("Module 11 chooses the levels"). There is no module scope statement. Assets and assumptions are taught only in L1, with no practice. L8 and L9 sit slightly outside "threat model" proper.
- **MQ4 3 (2.5–3.5).** The 12-min lab comes after L9 only and covers L8–9 (2 of 9 lessons). Wrong choices visibly change the output (six outcome tables, "cannot tell" for people-only). Lessons 1–7 have only in-lesson predict/sort/markup widgets, and there is no integrating task.
- **MQ5 3.5 (3–4).** All keys match their explanations and the feedback names the closest wrong idea. Four items combine lessons (Q6, Q7, Q9, Q11). The lab adds a graded task (5 marks, 4 to pass). No item reaches into earlier modules, and the "rank" outcome is never tested by ranking.
- **MQ6 3.5 (3–4).** L1 opens on the case moment, the question and a five-part roadmap. L9 closes with "What the model hands on", answers the module's question and hands off an open item ("nobody has tested that on the print node group"). The lab follows after the close, and nothing says what the learner will produce.
- **MQ7 2.5 (2–3).** The lab's T1–T3 probes are new events, but the method is identical. Q10 asks what changes when three tenants join. There is no new tenant, cluster or actor task.
- **MQ8 3.5 (3–4).** Named roles (Claire, Ingrid, Rafael) and real artifacts (audit event, SIEM search, ATT&CK tags), in realistic order. The learner's only work product is a reference search, not a ranked model.
- **MQ9 3 (2.5–3.5).** Lessons run 7–13 min and difficulty rises. L8 (13) and L5 (11) are heavy. The label says 91, but the lessons sum to 91 and the 12-min lab is extra (103). Hands-on is about 12% by minutes, nearer 25% counting widgets.
- **Module line: median 3.5; lowest MQ7 (2.5).**

### T
- **MQ1 3 (2.5–3).** Same objectives and the same absent outcomes. Q1 is keyed to a wrong answer ("More attacks"), so L1's first outcome is effectively unassessed.
- **MQ2 4 (3.5–4.5).** Same chain as K. Chronology slips: L2 walk-through is 11:05, but the request that starts the model is 14:10 in L1.
- **MQ3 3.5 (3–4).** The same coverage. It has no counting-requests step, so a defender would double-count watches. There is no scope statement.
- **MQ4 1.5 (1–2).** There is no lab and no practice beyond demonstrations. The learner never builds a tree or runs the baseline search, though L9's objective is "Write a SIEM search".
- **MQ5 2.5 (2–3).** Q1 key opt-2 "More attacks" contradicts its own explanation and feedback. L4 text says "An OR node fails if any one child is blocked", reversed. Q5 is keyed to the opposite, so a learner who learned the lesson misses it. All 10 items are single-select, with no item needing earlier modules.
- **MQ6 3.5 (3–4).** Same L1 opening and L9 close as K.
- **MQ7 2 (1.5–2.5).** Nothing is applied to a changed situation. Q10 is recall of "baseline ages".
- **MQ8 3 (2.5–3.5).** Same roles and artifacts, but the learner produces nothing.
- **MQ9 2 (1.5–3).** Lessons run 5–8 min and the label (55) honestly equals the lesson sum. Hands-on is 0%.
- **Module line: median 3; lowest MQ4 (1.5).**

### P
- **MQ1 2.5 (2–3).** No module question or outcomes. Per-lesson verbs are checkable, but "Draft a testing charter that assigns clear attacker and defender roles" has no item.
- **MQ2 3 (2.5–3.5).** One case (EX-2029-03, ASM-LAB-BN0055) and one day's clock. The order is weak: L3 sets the ROE, L5 "Finalizing the Rules of Engagement" re-covers it, and the lab sits before L5.
- **MQ3 2.5 (2–3).** The ROE and the isolated-lab-directory idea appear in L2, L3 and L5. Missing: how atomic tests are executed, rule writing (the workstation labs need it) and the deconfliction marker (the lab and Q3 need it).
- **MQ4 2.5 (2–3).** The chart-outlier lab is on case data and placed after L3, but it asks for a "marker" that was not taught. It tests spotting an outlier, not RoE decisions. The two workstation labs have no visible content. There is no escalation or end task.
- **MQ5 3 (2.5–3.5).** Scenario items with distractor feedback, and the keys match their explanations. Q3's key (embedded "deconfliction marker") and Q7's key ("name the driver in the first section") are untaught. Q8 introduces "Sarah Jenkins". Q1/Q2 distractors use "secrecy level", taught only in L2.
- **MQ6 2.5 (2–3).** L1 opens on a case moment, but there is no question or roadmap. The close is only L5's "What to check next", a pointer to a threat intel report.
- **MQ7 1.5 (1–2).** Nothing is applied to a changed host, actor or constraint.
- **MQ8 3 (2.5–3.5).** Named roles (Claire, Elias, Marcus) and real artifacts (charter, ROE, alert). The learner drafts nothing.
- **MQ9 3 (2–3.5).** Lessons are 5–6 min and the lab is 10 min, so hands-on is about 31%. The label says 22 but the labelled parts sum to 32, plus two unlabelled labs.
- **Module line: median 2.5; lowest MQ7 (1.5).**

### S
- **MQ1 2 (1.5–2.5).** No module outcomes. Three lessons trace to no item. The lab's relatedLessons "8,9" is wrong in this order.
- **MQ2 1.5 (1–2).** Same case but shuffled. L1 audit event says "Lesson 2's crossing number 4, and every step tagged T1610 in lesson 5", but lesson 2 is the lab. S4 says boundaries are "lesson 2" and paths "lessons 4 to 6"; all the numbers are wrong.
- **MQ3 3 (2.5–3.5).** The content is the same as K, but the order makes L8 "close the module's threat model" mid-module, followed by two more lessons.
- **MQ4 2 (1.5–2).** The lab sits at slot 2, before its method. Its own design is good.
- **MQ5 2.5 (2–3).** Eight sound items, but the quiz drops the tree, ATT&CK and exclusion items, so those three lessons have nothing.
- **MQ6 1.5 (1–2).** The module starts at the audit-event lesson. The case moment (Claire's request) is lesson 4. The last lesson (exclusions) says "The next lesson asks what one audit event tells", which loops to lesson 1.
- **MQ7 2 (1.5–2.5).** Same lab probes as K, and no new tenant task.
- **MQ8 2 (1.5–2.5).** The job order is reversed: evidence and baseline before the model, paths before boundaries.
- **MQ9 2.5 (2–3).** The hardest, hands-on lab comes right after lesson 1, so difficulty does not rise. Labels and unevenness are as in K.
- **Module line: median 2; lowest MQ2 and MQ6 (1.5).**

## Top 3 defects per module

**K**
1. No module question or outcomes block, and no learner product. The first seven lessons (the threat-model core) have no graded practice.
2. The only lab comes after L9, covers two lessons, and has no integrating task or changed-tenant transfer. The label is 91 min, but the work is 103.
3. The quiz never asks the learner to rank, build or write. Q7 only checks the visibility tie-break rule.

**T**
1. A wrong key (Q1 = "More attacks") and a reversed OR/AND rule in L4 (the lesson says an OR node falls to one blocked child, but Q5 and the takeaways say the opposite).
2. No lab and no practice at all: no tree built, no baseline search run.
3. Teaching errors: L8 says Metadata records "the full contents of the object" (contradicting its own key term), and L5 swaps audit log and runtime sensor for T1611 and uses T1090 for Exploit Public-Facing Application.

**P**
1. The labs and some items need untaught content: deconfliction marker (lab, Q3), detection-rule testing (two workstation labs), DORA "first section" (Q7).
2. Zero explicit handoffs, and the order is muddled (ROE in L3, knock-it-off in L5, "Finalizing the ROE" in L5). There is no opening roadmap or close.
3. Only 4 lessons, with no transfer task. The label is 22 min against 32 labelled.

**S**
1. The lesson order is shuffled: 0 of 9 handoffs match, every "lesson N" cross-reference is wrong, and terms are used before they are taught.
2. The lab sits in slot 2, before the baseline lesson (slot 8) that teaches its method.
3. Three lessons (attack trees, ATT&CK, exclusions) have no quiz item, and the module starts at audit events with the case moment in lesson 4.

## Top 3 fixes (highest leverage)

**K**
1. Add a module header with the question and 3–4 outcomes (rank, decide, write). Add an end task on the case: tag and rank three paths, then write one exclusion with reason, owner and trigger.
2. Add a mid-module lab (tree, tag, rank) after L6 and a changed-tenant transfer (a March tenant). Count the lab in the label.
3. Replace two recall items with a ranking item (order three paths with reasons) and add one reach-back item from the introduction module.

**T**
1. Fix Q1's key to opt-1. Fix L4 so an OR node needs every child blocked and an AND node falls to one blocked child. Fix the L8 Metadata sentence, the L5 T1611 audit/sensor swap and the T1090 ID.
2. Port K's lab and stage fix (siem lab after L9; add stage/auditID counting).
3. Add K's interactives and a transfer task.

**P**
1. Teach, or remove from the lab and quiz, the deconfliction marker. Move the chart lab after L5, or move knock-it-off before the ROE.
2. Merge L3 and L5's ROE content. Add explicit end-of-lesson handoffs and a module opening and close.
3. Add an integrating task and a changed-target transfer (a new host or actor).

**S**
1. Restore K's order. This repairs every cross-reference and handoff.
2. Move the lab to the end, after the baseline lesson.
3. Restore the three missing quiz items (Q5/Q6/Q8 of K) and fix the lab's relatedLessons.

## Overall ranking

1. **K**: passes G3–G5, 8 of 8 handoffs, a working lab, median 3.5.
2. **T**: the same sound structure with no practice, plus a wrong key and a reversed OR/AND rule in L4. Median 3, but the graded errors hurt.
3. **P**: has practice and a case, but the lab and quiz use untaught content. It fails G4 and G5, and is small. Median 2.5.
4. **S**: K's content, but the order breaks gates G3, G4 and G5 and zeroes the handoffs. Median 2.

Note on T versus P: T's gates are cleaner but its learner does nothing hands-on. P's practice is broken. I would ship neither as is.
