# Module ratings — rater "fable" (blind, RUBRIC.md draft v1)

Method: read all four exports in full (lab event records in K/S summarised by script). A line-diff showed S's nine lessons and lab are byte-identical to K's; only the order and the quiz differ. T is a shortened K with no lab. Time labels exclude the lab in every module (K/S 91 = lessons only, 103 with lab; P 22 vs 32).

**Ranking: K > T > P ≈ S (S last). No module passes all gates; none is ready.** G1 fails everywhere because no export carries a module question plus outcomes block.

| | K | T | P | S |
|---|---|---|---|---|
| Gates failed | G1 | G1, G2 | G1, G2, G4, G5 | G1, G3, G4, G5 |
| Median MQ (lowest) | 3.5 (MQ7 = 2) | 2.5 (MQ4 = 1) | 2 (MQ7 = 1) | 2 (MQ2 = 1) |

---

## Module K — about 3.5 (range 2–4.5)

**Gates**
- G1 FAIL: no module question or outcomes in the export; item 9 says "This lesson also answers the module's question", which is never stated.
- G2 cannot judge (no outcomes). Proxy: every lesson objective has an item, but "build", "score", "write" objectives are tested by recognition only.
- G3 PASS: Q1–2→L1, Q3→L2, Q4→L3, Q5→L4, Q6→L5, Q7→L6, Q8→L7, Q9/Q11→L8, Q10→L9, plus the lab.
- G4 PASS: forward mentions are signposted ("Lesson 8 reads one of these records").
- G5 PASS: lab follows L9; caller choice is from L9, stage filter from L8.

**Readings**: R1 = 9 lessons, 1 lab, 11 items. R3 = 8 of 8 lesson handoffs correct; L9 hands to the next module before the lab. R6 = 1–2 items per lesson, 0 lessons with none. R7 = 2 (Q9, Q11 need L8 + L9).

| MQ | Score | Evidence |
|---|---|---|
| 1 Promise | 3 | No outcomes block. L6 "Score each path's likelihood and payoff" tested only by Q7, a tie-break MCQ. |
| 2 Throughline | 4.5 | One case and timeline (Mon 14:10 request → Tue 13:00 ranking → Thu 15:20 baseline). L6 reuses "the blast radius from lesson 2". L3 is absent from L1's five-part roadmap. |
| 3 Coverage | 4 | Deferrals are named ("Module 11 chooses the levels"). L9's exhibit prints the lab's expected rows and search before the lab. |
| 4 Practice | 3 | One lab, at the end, on L8–9 only. Wrong choices do change the result (people-only → "cannot tell" on T1). Tree, tagging and ranking have predict/sort blocks but no lab. |
| 5 Assessment | 3 | One single-select per lesson with teaching feedback; 2 of 11 cross-lesson; 0 from earlier modules; Q11 repeats lab step 2. |
| 6 Opening/close | 4 | L1 case moment ("After reading it, what would we do differently?") plus roadmap; L9 "What the model hands on" names an open item and the next module. The close precedes the lab and uses the case's work, not the learner's. |
| 7 Transfer | 2 | Lab probes are "written for this lab only" on the same cluster. The March tenants are never modelled. Only Q3, Q4, Q8 vary the situation. |
| 8 Job realism | 3.5 | Real order and artefacts, but the learner watches Claire, Rafael and Ingrid and holds no role. The only product made is the reference search. |
| 9 Load | 3.5 | 7–13 min, median 10; hands-on roughly 20–25% including in-lesson predicts; label omits the 12-minute lab. |

**Defects**: (1) no stated module question or outcomes; (2) practice covers only the baseline, never the tree, ranking or exclusion that the model consists of; (3) no integrating or transfer task, and the lab's answers are pre-shown in L9.

**Fixes**: (1) add a module opener with the question and 3–4 outcomes (map, rank, exclude, baseline); (2) add a short graded build/rank lab after L6 on plat-prod-1; (3) end with a capstone that applies the model to the three March tenants, and move the lab's result rows out of L9.

---

## Module T — about 2.5 (range 1–4)

**Gates**
- G1 FAIL: as K.
- G2 FAIL by proxy: L9's objective "Write a SIEM search" has no item or lab step.
- G3 PASS: Q1–2→L1, then one item per lesson through Q10→L9.
- G4 PASS.
- G5 cannot judge: there is no lab.

**Readings**: R1 = 9 lessons, 0 labs, 10 items. R3 = 8 of 8. R6 = 0 lessons with no item. R7 = 1 (Q9).

| MQ | Score | Evidence |
|---|---|---|
| 1 | 2.5 | No outcomes; Q1 is keyed opt-2 ("More attacks") while its explanation says "ranking with reasons does". |
| 2 | 4 | Same chain as K, but the case contradicts itself: walk-through "at 11:05" in L2 and "at 16:30" in L8; "eleven tenants" in L2, "fourteen tenants" in L4. |
| 3 | 3 | Steps present, but lesson bodies invert facts the quiz relies on (below). |
| 4 | 1 | No lab and no guided practice; the predict/sort/build blocks are gone. |
| 5 | 2 | Q5's key contradicts L4 ("An OR node fails if any one child is blocked"). Q9's feedback contradicts L8 ("exactly what the Secret held"). Q6's "runtime sensor" contradicts L5's body. |
| 6 | 3.5 | Same opening and close as K; "the module's question" is still unstated. |
| 7 | 1.5 | Only Q3, Q4, Q8 vary the situation. |
| 8 | 3 | Realistic order; no role, no product made. |
| 9 | 2 | Even 5–8 min lessons and an honest label, but 55 min total and about 0% hands-on. |

**Defects**: (1) Q1 is mis-keyed and three more keys contradict lesson text; (2) zero labs for a module that teaches a search procedure; (3) inverted statements and timeline slips break the case.

**Fixes**: (1) correct Q1's key and the inverted sentences in L3, L4, L5 and L8; (2) restore the baseline lab plus one guided step per lesson; (3) add the opener and capstone proposed for K.

---

## Module P — about 2 (range 1–3)

**Gates**
- G1 FAIL: no question or outcomes; lesson objectives only.
- G2 FAIL by proxy: L2's "Draft a testing charter" is never exercised.
- G3 PASS nominally: Q1, Q6→L1; Q2, Q7→L2; Q3 and lab→L3; Q4, Q5, Q8→L4. Q3 and Q7 test untaught content.
- G4 FAIL: L1 has a section "Formalizing the charter" before L2 defines the term; L2 says the team "already matched the threat ... by selecting ASM-TA-17", which L1 never names.
- G5 FAIL: the lab asks for traffic that "lack[s] the required deconfliction marker", a term no lesson teaches. The listed workstation lab, "Test one draft detection rule", is on an untaught skill.

**Readings**: R1 = 4 lessons, 1 chart lab (+2 workstation-lab entries), 8 items. R3 = 0 of 3 (endings are rules or checklists; only L4 points on, to the next module). R6 = 0 lessons with no item, but 3 of 8 items rest on untaught or contradicted content. R7 = 1 (Q2).

| MQ | Score | Evidence |
|---|---|---|
| 1 | 1.5 | L1 and L2 share the objective "Define the goals and boundaries of a purple team exercise". Q7 (DORA driver "to settle later disputes") traces to nothing. |
| 2 | 2.5 | Sensible order on one exercise (EX-2029-03), but the case conflicts: L3 pins admin logons to "asteriamed.example", L4 to "lab.asteria.test". |
| 3 | 2 | Charter and RoE are each taught twice (L1/L2, L3/L4 "Finalizing the Rules of Engagement"); adversary profile twice. |
| 4 | 2 | The lab is an outlier-spotting chart, flagged 15:00 in both charts, unrelated to L3's deconfliction check. One demonstration, no guided step. |
| 5 | 1.5 | Q8's explanation ("without actually executing the containment action") contradicts L4 ("defenders execute their containment steps"). Q2 uses "open exercise"; Q8 introduces Sarah Jenkins. No reach-back. |
| 6 | 2 | L1 opens on a case message; no question or roadmap. The close is a two-line "What to check next". |
| 7 | 1 | Nothing beyond the worked example. |
| 8 | 3 | Named roles and real artefacts in job order; the learner never drafts a charter or RoE. |
| 9 | 2.5 | Even 5–6 min lessons; 32 min total against a 60–120 min scale; the lab is 31% of time but trivial. |

**Defects**: (1) the quiz was written against different lesson text; (2) both labs are off-method; (3) no outcomes, heavy overlap, and too small to be a module.

**Fixes**: (1) rewrite Q3, Q7, Q8 to the taught content, or teach markers, drivers and the release order; (2) replace the lab with "deconflict five alerts against the RoE", ending in a signed-RoE product; (3) merge the duplicated sections, define charter and ASM-TA-17 on first use, add opener and close.

---

## Module S — about 2 (range 1–3)

**Gates**
- G1 FAIL: as K.
- G2 cannot judge.
- G3 FAIL: "Attack trees", "Naming steps with ATT&CK" and "What the model leaves out" have no quiz item or lab step.
- G4 FAIL: item 1 cites "Lesson 2's crossing number 4" and "T1610 ... in lesson 5" before either; item 5 uses "the blast radius from lesson 2" (taught in item 7) and "lesson 5's question" (item 6).
- G5 FAIL: the lab is item 2. Its caller-kind choice is taught in item 8, and its feedback says "lesson 9 baselines them later".

**Readings**: R1 = 9 lessons, 1 lab, 8 items. R3 = 0 of 9; for example item 4 ends "The next lesson asks which [boundaries]" and "Ranking the paths" follows. R6 = 3 lessons with 0 items. R7 = 2 (Q6, Q8).

| MQ | Score | Evidence |
|---|---|---|
| 1 | 2 | A third of the lessons trace to no assessment. |
| 2 | 1 | Shuffled order; every "lesson N" cross-reference is wrong; ranking precedes tagging and boundaries. |
| 3 | 3 | Same content as K, but the L1 roadmap ("lesson 2 ... lessons 4 to 6") points at the wrong items. |
| 4 | 1.5 | The lab comes before its method, straight after the hardest (13 min) lesson. |
| 5 | 2 | Eight items covering six lessons; 0 from earlier modules. |
| 6 | 1.5 | Opens mid-argument ("A threat model says which crossings matter"). The close sits in item 8 of 10; the final lesson ends "The next lesson asks what one Kubernetes audit event tells a defender". |
| 7 | 2 | As K. |
| 8 | 2 | Job order destroyed: baseline before the model, scope last. |
| 9 | 3 | Same loads as K, but difficulty falls: the densest lesson and the lab come first. |

**Defects**: (1) sequence broken, with forward references and 0 of 9 handoffs; (2) the lab precedes its lesson; (3) three lessons unassessed.

**Fixes**: (1) restore K's order with the lab last; (2) restore the three dropped quiz items; (3) then apply K's fixes.

---

## Overall

1. **K** — the only coherent, job-shaped unit; blocked by G1 and weak on practice breadth and transfer.
2. **T** — K's structure intact but with no practice and a mis-keyed, lesson-contradicting quiz.
3. **P** — followable order, but thin, repetitive, and its quiz and labs do not match the lessons.
4. **S** — strong content made unusable by ordering. It is the cheapest to fix, but worst as shipped.

P and S are close; I placed S last because a learner meets a graded lab before its method.
