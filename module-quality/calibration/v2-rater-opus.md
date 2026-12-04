# MODULE-RATING v2: blind rater (Opus)

**Notes.** S is K's lessons, lab and records reordered (lesson bodies match K at 0.99). T is a trimmed K with no lab and no in-lesson practice. None of the four exports has a module question, outcomes or CO ids. So G1 fails for all four and G2 cannot be judged. P's reading says G1 passes with "outcomes 3", but there are no outcomes in the P export.

## K: Not ready (G1, G8). With the gates fixed: Usable, not SANS-grade
**Gates.** G1 fail. G2 cannot judge. G3 pass on the lesson-objective proxy (every lesson has an item; the lab is graded). G4 pass: the lexical hits are signposted previews ("lesson 2", "Lesson 6 does that"). G5 pass: I solved the lab from L8–L9. 33 events; people+nodes with ResponseComplete gives rmoreau 3 and WK0011 4, matching the key. G6 pass (dates, 16:30:52 event, IPs and eleven tenants all agree). G7 pass: 103 vs 91 (+13%). G8 fail: the close is good, but L1 never names what the learner will produce. Handoffs: 8 of 8.

| C | Score | Cross-lesson evidence |
|---|---|---|
| C1 | 3 | The lab does the search on case data. Tree-building (L4) is tested only by reading an OR node (Q5). Ranking (L6) is tested by a tie-break rule (Q7). Writing an exclusion (L7) is tested by spotting missing parts (Q8). |
| C2 | 4.5 | L5 "Each leaf of the tree from lesson 4". L6 "blast radius from lesson 2". L9 "walk-through call from lesson 8 is one of them". L7 and L8 could swap without breaking anything. |
| C3 | 4 | Stage counting is taught in L8 and reused in L9 with a "(lesson 8)" pointer. Module boundaries are stated ("module 2 examines", "Module 11 chooses"). There is no in/out scope statement for this module. |
| C4 | 3 | Predicts and sorts follow their teaching (L2, L4, L5, L7 markup). The only case lab is at the end. L9 prints the lab's exact expected rows ("search run on the lab's extract"), so support never fades. |
| C5 | 3.5 | 33 noisy raw events (controller service accounts, double watch events), with source and times. Single source, and no adversary action (the probes are "written for this lab only"). |
| C6 | 4 | Named product: the reference search. It is checked against a key, and a wrong choice changes the result ("people only" gives "cannot tell"). It needs only L8–L9; the model from L2–L7 is never produced by the learner. |
| C7 | 4 | Lab probes use new values. Q10 changes a condition (new tenants), but the answer is recall of L9. |
| C8 | 3.5 | 4 of 11 items need 2+ lessons (Q1, Q7, Q9, Q11). This is not module 1, and no item revisits an earlier module. |

Lowest: C1 and C4 (3). Four criteria score below 4.
**Fixes:** (1) Export the module question and 2–4 outcomes with CO ids, and have L1 state the deliverable. (2) Add a learner-built ranked model with an exclusion, spanning L2–L7, checked against a model answer. (3) Add guided practice after L4/L6, remove the answer rows from L9, and add 2 items on earlier modules.

## S: Not ready (G1, G3, G4, G5, G8). On criteria: Rework
**Gates.** G1 fail. G2 cannot judge. G3 fail: Trees, ATT&CK and Leaves-out have no item. G4 fail: Ranking (item 5) uses "blast radius from lesson 2" and "lesson 5's question", which are taught later (items 7 and 6). G5 fail: I tried the lab with only "Reading one audit event" before it. The callers step depends on the baseline lesson, which comes later (the feedback says "lesson 9 baselines them later"). G6 pass. G7 pass. G8 fail: the last item ends "The next lesson asks what one Kubernetes audit event…". Handoffs: 0 of 8.

| C | Score | Evidence |
|---|---|---|
| C1 | 2 | Tree, tagging and exclusion objectives have no item. |
| C2 | 2 | 4 of 9 lessons depend on artifacts that come later (audit event→"crossing number 4"; Ranking→boundaries and ATT&CK). |
| C3 | 3.5 | Content is taught once. "What the model hands on" sits at item 8, with two lessons after it. |
| C4 | 2 | The lab comes after one lesson, before the baseline is taught. |
| C5 | 3.5 | Same records as K. |
| C6 | 1.5 | No end task (the last item is a lesson). The graded product sits at position 2. |
| C7 | 4 | Same probes as K; Q7 asks about new tenants. |
| C8 | 3.5 | 4 of 8 items combine lessons. No earlier-module items. |

Lowest: C6 (1.5). Seven criteria score below 4.
**Fixes:** (1) Restore K's order with the lab last. That fixes G4, G5, G8, C2, C4 and C6. (2) Restore items for Trees, ATT&CK and Leaves-out. (3) The G1 opening and K's deliverable fix.

## T: Not ready (G1, G3, G6, G8). On criteria: Rework
**Gates.** G1 fail. G2 cannot judge. G3 fail: L9 "Write a SIEM search" has no item or lab. G4 pass. G5 cannot judge: there is no lab. G6 fail: L2 walk-through "at 11:05" vs L8 "at 16:30"; L4 "fourteen tenants" vs L2/L3 "eleven". G7 pass: 55 = 55. G8 fail, as for K. Handoffs: 8 of 8.

| C | Score | Evidence |
|---|---|---|
| C1 | 2 | No lab; all items are recognition. Q1 is miskeyed: KEY opt-2 "More attacks", while the explanation says "ranking with reasons does". |
| C2 | 4 | K's chain is intact. L9 cites "lesson 8" call rows that are not shown. |
| C3 | 3 | L5 "the audit log sees it [escape]" vs L8 "never sees what a process inside a container does". L5 "T1090" vs Q6/ATT&CK T1190. |
| C4 | 1 | 0 practice items (K has 14) and no lab. |
| C5 | 2 | One raw event (L8) and a query with no rows. The rest is prose. |
| C6 | 1 | No end task. |
| C7 | 3 | Only the quiz uses new values (WK0012, batch vs public tenant). |
| C8 | 3 | Only Q7 and Q9 combine lessons, since Q1 is miskeyed. Q5/Q9 contradict L4 (OR/AND swapped) and L8 ("Metadata…full contents"). |

Lowest: C4 and C6 (1). Seven criteria score below 4.
**Fixes:** (1) Fix the clashes (11:05/16:30, eleven/fourteen, OR/AND, audit vs sensor, T1090, Metadata contents, "namespaces and quotas alone") and re-key Q1 to opt-1. (2) Restore the practice and K's lab. (3) The G1 opening and a deliverable.

## P: Not ready (G1, G3, G4, G6, G7, G8). On criteria: Rework
**Gates.** G1 fail: no opening or outcomes in the export. G2 cannot judge. G3 fail: "Define strict network…boundaries" (L3) has no item; Q3 marks the exact-IP allow-list wrong. G4 fail: L1 "testing charter defines strict logistics" comes before L2 teaches it. L2 says "already…selecting ASM-TA-17", which L1 never names. The lab and Q3 rely on an untaught "deconfliction marker". G5 cannot judge: I solved the chart lab from L1–L3 by picking the 15:00 bars against "usual", but its rationale is untaught, and the 2 detectionIDE labs are not exported (no lesson teaches rule writing). G6 fail: L3 says admin logons stay in "Domain: asteriamed.example", but L5's lab directory is lab.asteria.test. G7 fail: 32 vs 22 (+45%). G8 fail: no next-lesson lines, and no recap or answer to the module question.

| C | Score | Evidence |
|---|---|---|
| C1 | 2 | The charter (L2) and deconfliction (L3) are tested only by naming mechanisms (Q4, Q8). The lab tests outlier spotting. |
| C2 | 3 | Shared EX-2029-03 case. L3 builds on L2's charter, and L5 on L2's directory. The ASM-TA-17 link from L1 to L2 is broken. |
| C3 | 2 | The RoE is taught twice (L3; L5 "Finalizing the Rules of Engagement"). The charter is split between L1 and L2. The marker is never taught. |
| C4 | 2 | One demo (L3), then an unrelated chart lab. L1, L2 and L5 have no practice. |
| C5 | 3 | The L2 alert to 198.51.100.82 matches L3's "Staging: 198.51.100.82:443", but the learner never makes the pivot. Records are clean and pre-marked. |
| C6 | 1 | No end task. L2's checklist is never applied. |
| C7 | 3 | Q4/Q8 introduce a new host and IP but ask for mechanism names. |
| C8 | 3.5 | 5 of 8 items combine lessons. Module position is unknown. Q8's explanation ("without actually executing the containment") contradicts L5. |

Lowest: C6 (1). Eight criteria score below 4.
**Fixes:** (1) Add the opening and outcomes, correct the time label, and add a closing lesson. (2) Teach the marker (or use case_id), and fix Q3, Q8, the domain clash and ASM-TA-17. (3) Replace the chart lab with a task: draft the EX-2029-03 RoE and deconflict 3 alerts against a checklist. Merge L3 and L5.

## Ranking
1. **K**: two gate failures, strong case chain, a real case lab.
2. **S**: K's material, broken by the shuffle; restoring the order recovers it.
3. **T**: chain intact, but no practice, contradictions and a miskeyed item.
4. **P**: six gate failures, untaught keyed content, no deliverable. Narrowly below T.
