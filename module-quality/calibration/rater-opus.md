# Module ratings (MQ rubric draft v1), rater-opus

All four exports were read in full: K (2797 lines), P (928), S (2764), T (1224).

**Note on what I checked.** S's ten items are byte-identical to K's lesson and lab items. Only the order differs, and S's quiz drops K's Q5, Q6 and Q8. T has the same nine lessons as K, cut by roughly 25–50%, with no lab and K's quiz minus Q11. I report this because it explains the defects, but I rated each module on its own export.

**G1 applies to all four modules.** No export carries a module-level question or outcomes. The header holds only minutes and the pass mark. G1 therefore fails everywhere, and G2 cannot be judged against stated outcomes. Where it helps, I use lesson objectives as a proxy and say so.

---

## Module K: threat model of plat-prod-1 (9 lessons + baseline lab + 11-item quiz)

### Gates
| Gate | Result | Evidence |
|---|---|---|
| G1 | **fail** | No module question or outcomes in the export. The question is only implied: L1 asks "What should a threat model… let its readers decide?", and L9 says "answers the module's question". |
| G2 | cannot judge | No outcomes. Using lesson objectives as a proxy, two are only partly assessed: L4 "Build an attack tree" (Q5 only reads an OR node) and L7 "Write an exclusion" (Q8 only spots what is missing). |
| G3 | pass | Every lesson has at least one item: L1 Q1–2, L2 Q3, L3 Q4, L4 Q5, L5 Q6, L6 Q7, L7 Q8, L8 Q9/Q11 plus the lab, L9 Q10/Q11 plus the lab. |
| G4 | pass (marginal) | L5 "Linking steps to evidence" uses "audit policy… A rule at level None" before L8 teaches audit level. The term is glossed where it appears. |
| G5 | pass | The lab comes after L8 and L9. The callers choice, one-stage counting and probe labels are all taught there. |

### Readings
- **R1:** 9 lessons, 1 lab (graded, 5 marks, 4 to pass), 11 quiz items. Lesson minutes total 91 (7 to 13, median 9). The lab's 12 minutes are not in the 91-minute label.
- **R3:** handoffs connect in **8 of 8** pairs. Every ending names the next lesson's opening question; for example L5 ends "which path… deserves defending first", which is L6's opening question.
- **R6:** items per lesson are 2/1/1/1/1/1/1/2/3. No lesson has zero items.
- **R7:** **3 of 11** items need two or more lessons: Q7 (ranking plus ATT&CK evidence source), Q9 (audit event plus baseline) and Q11 (stage plus baseline search). The lab also needs L8 and L9 together.
- R4: 9 of 9 lessons use plat-prod-1. R8: 0 items reach into earlier modules.

### MQ scores
| MQ | Score | Evidence |
|---|---|---|
| MQ1 | 3 | L1's build_up maps the five parts to lessons ("Ranked paths… lessons 4 to 6", "Scope… lesson 7"). However, no outcomes are stated, and "build a tree" and "write an exclusion" are tested only by recognition (Q5, Q8). |
| MQ2 | 4.5 | One case with a coherent clock: request Mon 14:10, walk-through Mon 16:30, ranking Tue 13:00, baseline Thu 15:20. Each lesson consumes the last: L8 says "Lesson 2's crossing number 4… T1610… in lesson 5", and L9's lab rows include "lesson 8's node list". Weak spot: L3's hostile-neighbour classification is never used by L6's ranking. |
| MQ3 | 4 | Each step is taught once, and out-of-scope items are pointed elsewhere ("Module 11 chooses the levels", "module 2 examines"). Assets get no step of their own. L8 at 13 minutes is the heaviest lesson. |
| MQ4 | 3 | There is one lab, at the end, on the case's own records, and wrong choices change the outcome ("People only" leads to "cannot tell" on T1). However: no lab covers the threat-model procedures (tree, ranking, exclusion), which get only ungraded in-lesson predict, sort and markup steps. L9's exhibit also shows the exact reference search and result rows before the lab, so support never fades. |
| MQ5 | 3.5 | All 11 are applied scenarios with teaching feedback. Keys match explanations, and key positions are spread (0×3, 1×2, 2×3, 3×3). 3 of 11 items are cross-lesson. Nothing comes from earlier modules, and "build" and "write" outcomes are tested by recognition only. |
| MQ6 | 4 | Opening: L1's case moment ("After reading it, what would we do differently?") plus the five-part roadmap. Close: L9 "What the model hands on" answers the question, names the open assumption and hands off ("The next module tests where the container walls… are thin"). Missing: no statement of what the learner has produced. |
| MQ7 | 2.5 | Only near transfer within the same case: Q4 (new tenants), Q8 (registry insider), lab probes T1–T3 and Q10 (March change). There is no task on a changed tenant or cluster. |
| MQ8 | 3.5 | A real workflow in a real order (model, then baseline), with real artifacts (audit events, a saved SIEM search). The learner's role is never named; the learner watches Claire, Rafael and Ingrid. The only work product the learner makes is the baseline search, not the threat model. |
| MQ9 | 3.5 | Lessons of 7 to 13 minutes, so phone-sized. Hands-on is about 12% (lab only) or about 25% counting roughly 13 in-lesson interactions. The time label leaves out the lab. |

**Module line: about 3.5, range 2.5–4.5. Lowest is MQ7 (2.5). G1 fails.**

**Top defects:** (1) No module-level question or outcomes, so G1 fails. (2) The threat-model method (tree, ranking, exclusion) has no graded hands-on step, and the only lab practises the last two lessons with its answer shown in L9's exhibit. (3) There is no transfer or integrating task: the learner never assembles the ranked model.
**Fixes:** (1) Add a module header: the question plus 3–5 outcomes (e.g. "rank paths with reasons", "write an exclusion with a trigger", "build a people-and-nodes baseline"). (2) Add a mid-module lab after L6/L7: build and rank the plat-prod-1 tree from case facts and write one exclusion, with branching consequences. (3) Strip the solved rows from L9's exhibit, or run the lab on a changed situation (a new tenant or the March cluster).

---

## Module S: same items as K, shuffled (9 lessons + lab, 8-item quiz)

Order: Reading one audit event → **Baseline lab** → Attack trees → What a threat model is for → Ranking → ATT&CK → Trust boundaries → Quiet-week baseline → Soft/hard → What the model leaves out.

### Gates
| Gate | Result | Evidence |
|---|---|---|
| G1 | **fail** | No module question or outcomes. |
| G2 | cannot judge | Proxy: the objectives of Attack trees, ATT&CK and Exclusion are never assessed. |
| G3 | **fail** | 3 of 9 lessons have no item: Attack trees, Naming steps with ATT&CK and What the model leaves out (K's Q5, Q6 and Q8 were dropped). |
| G4 | **fail** | Attack trees (position 3) says "a harm from the model's assets (lesson 1)", but assets are taught at position 4. Ranking (position 5) cites "blast radius from lesson 2", taught at position 7. Audit event (position 1) cites "crossing number 4… tagged T1610… in lesson 5", both taught later. |
| G5 | **fail** | The lab is item 2, before "A quiet-week baseline" (item 8), which teaches the callers choice. The lab's own feedback says "lesson 9 baselines them later", and its relatedLessons: [8, 9] point at Baseline and Soft/hard. |

### Readings
- **R1:** 9 lessons, 1 lab, 8 items, 103 minutes.
- **R3:** **0 of 8** handoffs connect. For example, What a threat model is for ends "which ones an intruder would cross…" but Ranking follows. The last lesson ends "The next lesson asks what one Kubernetes audit event tells", which was the first lesson.
- **R6:** WhatFor 2, Boundaries 1, Soft/hard 1, Ranking 1, AuditEvent 2 plus the lab, Baseline 3 plus the lab, Trees/ATT&CK/Exclusion **0**.
- **R7:** 3 of 8 (Q5, Q6, Q8). R8: 0.

### MQ scores
| MQ | Score | Evidence |
|---|---|---|
| MQ1 | 2.5 | The implied promise (the five parts) is the same as K's, but three of its parts (tree, tags, scope) trace to no item. |
| MQ2 | 1 | The order reads as shuffled. The case moment "Claire… asks for a threat model" (Mon 14:10) arrives after a Thursday lab. Baseline (position 8) says "This lesson also answers the module's question", then two lessons follow. |
| MQ3 | 3.5 | Content is K's: complete and not repeated. Scope pointers are intact. |
| MQ4 | 1.5 | The lab comes before the lesson that teaches its method, and it sits on top of a 13-minute first lesson. No other practice is graded. |
| MQ5 | 2.5 | Keys are correct and feedback teaches, but there are only 8 items and 3 lessons are unassessed. Q1 still uses ATT&CK as a distractor, but no item tests ATT&CK tagging. |
| MQ6 | 1.5 | The module opens with an audit-record guess ("an admin lists the machines"), not the case request. It ends on a handoff to a lesson already taken. |
| MQ7 | 2 | As K, minus Q4/Q8-style variety: Q8 is gone. |
| MQ8 | 2 | The job order is inverted: evidence and a baseline before any model exists, and a scope decision last. |
| MQ9 | 2.5 | The same minutes as K, but difficulty falls: the heaviest lesson plus the lab come first. |

**Module line: about 2, range 1–3.5. Lowest is MQ2 (1). G1, G3, G4 and G5 fail.**

**Top defects:** (1) The sequence is broken, with forward use everywhere and 0 of 8 handoffs. (2) The lab comes before its teaching lesson. (3) Three lessons have no assessment.
**Fixes:** (1) Restore the order: purpose → boundaries → soft/hard → trees → ATT&CK → ranking → scope → audit event → baseline → lab. (2) Put the lab directly after the Baseline lesson. (3) Restore one item each for trees, ATT&CK and exclusion.

---

## Module T: compressed K (9 lessons, no lab, 10 items, 55 minutes)

### Gates
| Gate | Result | Evidence |
|---|---|---|
| G1 | **fail** | No module question or outcomes. |
| G2 | cannot judge | Proxy: L9 "Write a SIEM search…" has no lab and no item, so it is never assessed. |
| G3 | pass | L1 Q1–2, L2 Q3, L3 Q4, L4 Q5, L5 Q6, L6 Q7, L7 Q8, L8 Q9, L9 Q9–10. |
| G4 | pass | No forward-taught term found. The "level None" sentence was cut. |
| G5 | n/a | There is no lab. This is below the rubric's "1 lab minimum". |

### Readings
- **R1:** 9 lessons, 0 labs, 10 items. Minutes 5 to 8 (median 6), total 55.
- **R3:** **8 of 8** handoffs connect.
- **R6:** items per lesson 2/1/1/1/1/1/1/1/2. No lesson has zero items.
- **R7:** **2 of 10** (Q7, Q9). R8: 0.

### MQ scores
| MQ | Score | Evidence |
|---|---|---|
| MQ1 | 2.5 | The implied five-part promise survives, but L9's "write a SIEM search" objective is never exercised. |
| MQ2 | 3.5 | One thread and 8 of 8 handoffs, but the case drifts. L2 places the walk-through at "Mon 8 Feb at 11:05", before the 14:10 request, while L8 says 16:30. L4 says "any of fourteen tenants" where the rest says eleven. |
| MQ3 | 3 | Each step is covered once, but thinly: stages and auditID were cut, and L8's heading "One request, one event" is inaccurate. |
| MQ4 | 1 | No lab. The in-lesson predict, sort and markup steps were all removed; only compare, anatomy and build_up remain. |
| MQ5 | 1.5 | **The Q1 key is wrong**: KEY opt-2 "More attacks" while the explanation argues for opt-1. Q5's key contradicts L4's body ("An OR node fails if any one child is blocked"). Q6's key contradicts L5's body ("the audit log sees it, and a runtime sensor… does not"). Q9's opt-3 feedback contradicts L8's body ("Metadata… records… the full contents"). |
| MQ6 | 3.5 | L1's opening and L9's close are kept, but there is no learner product. |
| MQ7 | 2 | Only near-transfer quiz items (Q4, Q8, Q10). |
| MQ8 | 2.5 | Real roles and order, but nothing is produced; the baseline search is only shown. |
| MQ9 | 2 | Even 5–8 minute lessons, but hands-on is about 0%. |

**Module line: about 2.5, range 1–3.5. Lowest is MQ4 (1). G1 fails, and the Q1 key is wrong.**

**Top defects:** (1) Quiz keys conflict with the lessons: Q1 is mis-keyed, and the lesson bodies contradict the keys for Q5, Q6 and Q9. These are compression errors (OR/AND swapped; T1090 given for T1190; "namespaces and quotas alone provide" hard separation). (2) There is no practice at all. (3) Timeline and tenant-count drift across lessons.
**Fixes:** (1) Re-key Q1 to opt-1 and correct the four contradicting lesson sentences, then diff every compressed lesson against its takeaways and the quiz. (2) Add the baseline lab (or at least the predict steps) back. (3) Align times (walk-through at 16:30) and counts (eleven tenants).

---

## Module P: purple-team exercise EX-2029-03 (4 lessons + chart lab + 8 items, labelled 22 minutes)

### Gates
| Gate | Result | Evidence |
|---|---|---|
| G1 | **fail** | No module question or outcomes. L1 and L2 repeat the same objective, "Define the goals and boundaries of a purple team exercise." |
| G2 | cannot judge | Proxy: L2 "Draft a testing charter" is assessed only by recall (Q2, Q7). |
| G3 | pass | L1 Q1/Q6, L2 Q2/Q7, L3 Q3 plus the lab, L5 Q4/Q5/Q8. |
| G4 | **fail** | L2 says "the team already matched the threat… by selecting ASM-TA-17", but ASM-TA-17 never appears in L1. L2's exhibit says "A blind drill requires a halt code" before L5 teaches knock-it-off criteria. L1's "Formalizing the charter" section comes before L2 defines the charter. |
| G5 | **fail** | The lab brief asks for traffic that "lack[s] the required deconfliction marker", but no lesson teaches a marker (L3 teaches IP lists, hashes and case_id). The two listed workstation labs, "Test one draft detection rule" (detectionIDE), have no teaching lesson. |

### Readings
- **R1:** 4 lessons, 1 lab plus 2 untaught workstation labs, 8 items. Lessons run 5 to 6 minutes. The 22-minute label leaves out the 10-minute lab.
- **R3:** **0 of 3** handoffs connect. Endings are decision rules or checklists, and only L5 points onward, to the next module.
- **R6:** L1 2, L2 2, L3 1 plus the lab, L5 3. No lesson has zero items.
- **R7:** 2 of 8 (Q2, Q8). R8: 0.

### MQ scores
| MQ | Score | Evidence |
|---|---|---|
| MQ1 | 1.5 | No outcomes, and objectives are duplicated. The Q3 key ("deconfliction marker embedded in all emulation payloads") and the Q7 key ("settle later disputes over the scope") trace to nothing taught. |
| MQ2 | 2.5 | One case (EX-2029-03, 5 March) and a sensible order, but lessons repeat each other. The profile appears in L1 and L2; lab isolation appears in L1, L2 and L5; L5's "Finalizing the Rules of Engagement" re-introduces the ROE from L3. |
| MQ3 | 2 | Repetition, plus gaps (marker, driver section, halt code). Four lessons is below the 5–9 scale. L3's query mixes "NOT dest_ip IN" with a positive dest_ip IN on unrelated laptops ASM-CAM-LT0111/ASM-POR-LT0222. |
| MQ4 | 1.5 | One chart-outlier lab in which the outlier is just the bar above "usual". It contains no IPs, so there is no way to judge an RoE boundary. It does not escalate, and the workstation labs are untaught. |
| MQ5 | 1.5 | The Q8 key ("submit an evidence bundle… before taking action") contradicts L5 ("defenders execute their containment steps", then bundle, then release) and contradicts Q4's opt-1 feedback. The Q6 key rejects ransomware although L1 says the threat is "mostly… commodity ransomware". Q3 and Q7 test untaught content. |
| MQ6 | 2.5 | L1 opens on a case moment (Claire's chat) but gives no question or roadmap. The close is a generic "check next" pointing to threat intelligence and ATT&CK. |
| MQ7 | 1.5 | No changed-situation task. Q8 brings in a new person (Sarah Jenkins) but not a new problem. |
| MQ8 | 3 | Realistic roles (SOC lead, offensive lead, IT operations) and artifacts (charter, RoE, halt conditions, contain and release), but the learner never drafts any of them. |
| MQ9 | 2 | 5–6 minute lessons; a 32-minute module, far under the 60–120 minute scale; the label is wrong. Hands-on is a nominal 31%, but the lab is trivial. |

**Module line: about 2, range 1.5–3. Lowest are MQ1, MQ4, MQ5 and MQ7 (1.5). G1, G4 and G5 fail.**

**Top defects:** (1) Quiz keys are untaught or contradict the lessons (Q3, Q6, Q7, Q8). (2) The labs test untaught things (the marker; detection-rule writing). (3) Lessons repeat each other and the module is under-scoped (22 minutes, no handoffs).
**Fixes:** (1) Rewrite Q3, Q6, Q7 and Q8 so each key is stated in a lesson, and make contain-and-release consistent across L5, Q4 and Q8. (2) Rebuild the lab as "deconflict these alerts against the signed RoE" (IPs, hash, account), remove or teach the detectionIDE labs, and teach the marker in L3 if it stays. (3) Merge the repeated profile and isolation material, add the missing step (test-case planning), and grow the module to 5+ lessons with handoffs and a final task: draft the EX-2029-03 RoE.

---

## Overall ranking
1. **K**, about 3.5 (lowest MQ7 2.5). It fails only G1. It has the best throughline and assessment.
2. **T**, about 2.5 (lowest MQ4 1). Its structure is sound, but there is no practice, the Q1 key is wrong, and the keys conflict with compressed lesson text.
3. **S**, about 2 (lowest MQ2 1). Its content is correct, but the order is broken: it fails G3, G4 and G5. Re-ordering would largely restore K.
4. **P**, about 2 (lowest 1.5 ×4). Its keys are untaught or contradictory, its labs are untaught, and it is repetitive and under-scoped.

T and S are close. T is ahead on module structure (gates and sequence). S is ahead on correctness and is cheaper to fix.
