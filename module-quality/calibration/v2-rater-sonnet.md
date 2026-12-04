# MODULE-RATING v2: blind rater (sonnet)

Method notes. I read all four exports in full. Readings are leads; I re-checked each. Finding that shapes the whole read: S's nine lessons and its lab are byte-identical to K's, only reordered. T is a shortened K (same order, no lab) with edits that introduce errors. P is a different module (4 lessons, purple-team charter).

## Module K (9 lessons, 1 lab, 11 quiz items, label 91)
**Gates**
- G1 FAIL: no module-level question or outcomes in the export, only per-lesson objectives. L9 says "answers the module's question", which is never stated.
- G2 cannot judge: no servesOutcomeIds in the export.
- G3 PASS (soft): every lesson has an item. Sample: "write a SIEM search" -> lab; "read OR/AND" -> Q5; "write an exclusion" -> Q8. "Build a tree" is tested by reading only.
- G4 PASS with notes: forward mentions are signposted ("lesson 5 helps to mark"). L5 touches audit policy/level before L8 teaches it.
- G5 PASS (my solve): from lessons 1-9 I got people+nodes, one stage, Moreau=3, T1 node-wrong-place, T2 usual, T3 known name new place, "differs, ask Jonas Weber". This matches the key.
- G6 PASS: the lab rows match L9 and Q11 (Moreau 4 events, 3 requests). Minor: Q8 uses "Jonas Weber's team", who appears only in the lab.
- G7 PASS, borderline: 91 lesson min + 12 lab = 103 vs label 91 (+13%).
- G8 PASS: L1 states the case moment and question. L9 "What the model hands on" answers the question and names the next module's need.

Handoff chain is 8/8; I checked every "next lesson" line. The lab sits after L8-9, which it needs. Every lesson has an item; L8 and L9 have two each.

**Judged**
- C1 3.5. Items are applied scenarios, but they are hypothetical ("Suppose...") rather than case data. Q5 tests "build a tree" only by reading OR/AND. Ranking is tested only by tie-break (Q7). The lab does the "write search" verb, though by option selection.
- C2 4.5. Each lesson consumes an earlier artifact. L5 tags "each leaf of the tree from lesson 4". L6 uses "the blast radius from lesson 2" and "lesson 5's question". L7 excludes a threat out of the L6 ranking. L9 reuses L8's Moreau event ("lesson 8's node list is one of these").
- C3 4. Each step is taught once and all serve outcomes. Scope is stated in L7, not up front. L8 (13 min) is long.
- C4 3. Procedures in L1-7 get only in-lesson predict/sort widgets. The one real lab covers L8-9, and its options are given. Support never fades to unaided work (tree, ranking and exclusion are never built by the learner).
- C5 3. The lab has 33 noisy raw audit records (watch double-events, service accounts) with source and time. It is single-source, there is no adversary action, and the pivot is only to the L8 event.
- C6 3. The baseline plus a three-probe judgement is graded (4 of 5 marks, and "people only" changes the result). It needs L8-9 (plus node knowledge from L2), not most lessons. There is no model-level deliverable.
- C7 3.5. Probes use new values. Q10 (new tenants -> renew), Q4 (batch vs public tenant) and the "people only" branch change conditions.
- C8 3.5. About 5 of 11 items need 2+ lessons: Q6 (L5+L8 blind log), Q7 (L5+L6), Q9 (L8+L9), Q11 (L8+L9), Q4 (L2+L3). No earlier-module items.

Verdict: **Not ready** (G1). If G1 is only an export gap, the criteria alone give "Usable, not SANS-grade". Lowest criteria: C4, C5, C6 (3). Six of eight are below 4. Fixes:
1. Export a module question and 2-4 outcome verbs.
2. Add a mid-module lab where the learner builds a tree and ranks it (L4/L6), with a checklist, so a lab sits within one lesson of each procedure.
3. Make a closing deliverable (a scored ranked model with exclusion and assumption list) and add items that return to the introduction module.

## Module P (4 lessons, 1 chart lab + 2 workstation labs, 8 items, label 22)
**Gates**
- G1 FAIL: no module-level question or outcomes in the export. L1 and L2 repeat the identical objective "Define the goals and boundaries...". (The reading's "pass" seems to count lesson objectives.)
- G2 cannot judge.
- G3 FAIL: "Draft a charter assigning roles" has no item that needs drafting. Q7 (name the DORA driver as mandate) and Q3 (deconfliction marker) rest on ideas no lesson teaches.
- G4 FAIL (minor): L2's secrecy table uses "Halt" before L5 teaches knock-it-off. L1 uses "testing charter" before L2.
- G5 FAIL: the chart lab is solvable by eyeballing the single 15:00 outlier. The charts show no destination, so a boundary violation cannot be shown. "Deconfliction marker" is never taught. Both workstation labs ("Test one draft detection rule") need detection-rule writing that no lesson covers.
- G6 FAIL: Sarah Jenkins, 203.0.113.250, 192.0.2.30 and account 123456789012 appear in Q8, Q4 and the L3 demo but not in the RoE exhibit. L2's mail already confirms the lab is isolated, yet in L3 (14:00) Marcus is still asking for firewall rules. The RoE restricts the bench to staging addresses, but the lab shows 5 MB sync batches as normal.
- G7 FAIL: 22 lesson min + 10 lab = 32 vs label 22 (+45%), and the workstation labs are untimed.
- G8 FAIL: no module question, no recap. Only L5's "check_next" points on.

There are no "next lesson" lines at all. Lesson order is fine. The lab (after L3) is before L5, which it does not need.

**Judged**
- C1 2.5. "Draft a charter" is tested by Q7 (recall of why). "Define boundaries" is tested by option-picking. Q8's explanation says the SOC proves containment "without actually executing" it, but L5 says defenders do execute then release.
- C2 4. L2 uses L1's atomic-then-scenario model and the ASM-TA-17 choice. L3 turns the L2 charter into the RoE. L5 "Finalizing the Rules of Engagement" signs L3's RoE.
- C3 2.5. L3 "Setting the RoE" and L5 "Finalizing the RoE" overlap. Three tested ideas are untaught (marker, driver, detection rule).
- C4 2. A single 10-min lab sits after L3. L1, L2 and L5 have no practice, and the workstation labs are off-topic.
- C5 2.5. The records are clean cards, with answer-giving notes in the chart ("Agent sequence initiated"). The L3 SIEM query is garbled (NOT IN plus IN).
- C6 1.5. No named work product (a charter or RoE draft) is produced.
- C7 2.5. Q4 and Q8 change the host and event, but no lab does.
- C8 3. About 4 of 8 items combine lessons (Q2, Q4, Q6, Q8). None return to earlier modules.

Verdict: **Not ready** (G1, G3-G8). Criteria alone: Rework (C1, C3, C4, C5, C6, C7 below 3). Lowest: C6 (1.5). Fixes:
1. Make the end task "draft the EX-2029-03 RoE", graded against a checklist.
2. Teach, or remove from the quiz, the deconfliction marker and the regulatory driver. Replace the detection-rule labs.
3. Merge L3/L5's RoE content, and fix the case facts and the Q8 explanation.

## Module S (same 9 lessons + lab as K, shuffled; 8 items)
Order: Audit event -> [lab] -> Attack trees -> Threat model -> Ranking -> ATT&CK -> Boundaries -> Baseline -> Multitenancy -> Exclusion.

**Gates**
- G1 FAIL: same as K.
- G2 cannot judge.
- G3 FAIL: no item for Attack trees, ATT&CK or Exclusion (the quiz drops K's Q5, Q6 and Q8).
- G4 FAIL.
  - The Audit event lesson cites "Lesson 2's crossing number 4... lesson 5" (Boundaries and ATT&CK come later).
  - Attack trees uses "the model's assets (lesson 1)", but the audit lesson is lesson 1 and assets are taught in the Threat model lesson.
  - Ranking uses "the blast radius from lesson 2" and "lesson 5's question" before Boundaries and ATT&CK.
  - ATT&CK says "the tree from lesson 4" and "Lesson 8 reads one of these records", but audit comes first.
- G5 FAIL: the lab sits after one lesson. I cannot know which callers to baseline (people and nodes), what a node identity or "reference search" is, or the "differs, ask" lesson. Only the counting rule is taught.
- G6 PASS on facts. The timeline runs backwards (Mon 16:30 audit lesson before the Mon 14:10 request lesson).
- G7 PASS (+13%).
- G8 FAIL. The first lesson opens with "A threat model says which crossings matter" before the model is introduced. The last lesson ends with "the next lesson asks what one audit event tells" (already taught first). The closing answer sits in lesson 7.

Handoff: 0 of 7 "next lesson" lines match. Examples: Audit event says "next: normal week" but a lab and Attack trees follow; Attack trees says "next: ATT&CK" but the Threat model follows; Multitenancy says "next: paths" but Exclusion follows.

**Judged**
- C1 2.5. Three lessons' outcomes have no item.
- C2 1.5. The same dependencies run backwards (see G4). Swapping lessons already broke every named link.
- C3 4. Content is identical to K, so each step is taught once. Order defects are not counted here.
- C4 1.5. The only lab is a single block at position 2, before its teaching.
- C5 3. Same lab records as K.
- C6 2. The lab is not culminating and cannot be solved from earlier lessons.
- C7 3.
- C8 3. About 4 of 8 items combine (Q1, Q5, Q6, Q8); none are from earlier modules.

Verdict: **Not ready** (G1, G3, G4, G5, G8). Rework on criteria (C2, C4 below 3). Lowest: C2 and C4 (1.5). Fixes:
1. Restore K's order. It is the single largest defect, and the "next lesson" lines and G4 then pass.
2. Restore K's Q5/Q6/Q8 items.
3. Move the lab after the baseline lesson, then add G1 outcomes.

## Module T (9 lessons, 0 labs, 10 items, label 55)
T keeps K's order and handoffs (8/8). It removes the lab, the predict/sort/build widgets and the demonstration, and adds content errors.

**Gates**
- G1 FAIL.
- G2 cannot judge.
- G3 FAIL: "Write a SIEM search" (L9 objective) has no lab and no item. "Build a tree" is read-tested only.
- G4 PASS with notes (as K).
- G5 cannot judge: no lab.
- G6 FAIL.
  - L2 walk-through at 11:05, but L8 says 16:30 and the event is 16:30:52, and L1's request is 14:10.
  - L4 says "any of fourteen tenants" vs eleven now.
  - T1090 for Exploit Public-Facing Application (K has T1190).
- Integrity defects that mislead learners:
  - **Q1 key is opt-2 ("More attacks")**, but its own explanation argues for opt-1 (ranking with reasons).
  - L4 inverts OR/AND ("An OR node fails if any one child is blocked") against its own definitions, takeaway and Q5.
  - L8 says Metadata records "the full contents of the object... exactly what the Secret held", against its own summary and callout.
  - L5 prose says the audit log sees T1611 and the sensor does not, against its own grid and Q6.
  - L3 says "namespaces and quotas alone provide" hard separation, against its own table.
- G7 PASS (55 = 55).
- G8 PASS (L1 case moment and question; L9 answers and hands on).

**Judged**
- C1 2.5. One outcome is untested, and Q1's key is wrong.
- C2 4. Same dependency chain as K, but it holds less firmly because L5 and L8 contradict each other on T1611.
- C3 4. The module is tight.
- C4 1. No practice at all: no labs, predicts, sorts or builds.
- C5 2. One clean audit event with callouts, and no result table.
- C6 1. No end task.
- C7 2.5. Quiz-only variation (Q3 WK0012, Q4 batch tenant).
- C8 3. About 4 of 10 combine (Q1, Q6, Q7, Q9); none are from earlier modules.

Verdict: **Not ready** (G1, G3, G6, plus the wrong key). Criteria alone: Rework. Lowest: C4 and C6 (1). Fixes:
1. Correct the Q1 key, the OR/AND swap, the Metadata-contents sentence and the T1611 sentence. Fix T1190, the tenant count and the times.
2. Restore the lab and the in-lesson predict/sort widgets from K.
3. Add an item that needs "write the search", or drop that objective.

## Ranking (best to worst, as shipped)
1. **K**: only G1 fails, and it has one graded lab on raw records. It is closest to usable, with a strong chain (C2 4.5).
2. **S**: content is right and repairable by reordering, but as shipped it fails five gates, the lab can't be solved, and the references point to the wrong lessons.
3. **P**: coherent order, but it fails seven gates. Its quiz tests untaught ideas, its labs don't match, and there is no deliverable.
4. **T**: teaches falsehoods (OR/AND, Secret contents, T1611) and has a wrong quiz key. It has no practice, no end task, and three failed gates.
