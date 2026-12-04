# Critique of Module rating (MQ) draft v1

**Verdict:** not ready to sign off. The draft has the right ingredients, but four of nine criteria restate gates or readings, most anchors are compound, and it asks a 90-minute module to carry properties SANS delivers at course level. A tighter 8-criterion version is in section 4.

**What I checked (web search, 4 Dec 2026; sans.org pages reached only through search summaries, so recheck before quoting):**
- FOR508: 35 labs, six sections, the last a capstone "APT Threat Group Incident Response Challenge"; "built around" the GCFA objectives. Confirmed.
- SEC541: each section opens with a real attack-campaign case study; 21-22 labs. Confirmed. But it is **5 sections / 30 hours**, so "~6 sections" is not universal.
- Dunlosky 2013: practice testing and distributed practice high, interleaving moderate. Confirmed.
- Not verified: per-section lab counts and hours, SANS beta-testing practice, tiered lab hints, hands-on time share, and the Quality Matters, Merrill and 4C/ID summaries. Those summaries match my working knowledge of the frameworks.

## 1. What is wrong, missing, double-counted or unmeasurable

**Gates**
- **G2/G3 "needs it"** is a judgement, not a reading. The outcome-to-item map is presumably the generator's own tagging, so the gate passes on self-report unless a rater re-derives a sample.
- **G3** is perverse: it forces an item onto opening and close lessons and invites one trivial recall item per lesson. Drop it; G2 plus a count of unassessed teaching lessons is enough.
- **G4** is unmeasurable without a first-use index of terms and skills. Require the export to carry one.
- **G5** cannot be read from an export. It needs a solve-run: a blind solver, given only the lessons before the lab, completes every graded step and reproduces the key.
- **Missing gates:**
  - lab key reproducible (the phone equivalent of beta-testing);
  - case facts consistent across lessons (hosts, accounts, timestamps, hashes agree) — a defect that exists only at module level and that nothing here catches;
  - every outcome mapped to a named external objective;
  - stated minutes sum to the module label.

**Readings**
- **R3** rewards a formulaic "next up" sentence, and **R4** rewards name-dropping the case. Replace both with artifact dependency: the share of lessons that consume an artifact an earlier lesson produced.
- **R7** has no definition of "needs". **R8** is undefined for the first module. **R9** has no similarity threshold.
- **R10** (Bloom by verb) is unreliable between raters and gameable by verb choice. Drop it.
- **R2** hands-on share is built from the generator's own time labels.
- **Missing:** the lesson position of each lab, the gap between teaching a procedure and first practising it, the pass mark, the count of raw evidence exhibits, and the count of case-fact contradictions.

**Double-counting inside the sheet**

| Criterion | Already counted by |
|---|---|
| MQ1 | G1 + G2 + G3, and MQ5's "every outcome at the right level" |
| MQ2 anchor 1 | G4 |
| MQ4 anchor 1 | G5 |
| MQ4 anchor 5 (final task) | MQ7 and MQ8 (work product) |
| MQ9 | R1/R2 entirely, plus the RATING-V2 time gate; hands-on share also sits in MQ4 |
| MQ3 repetition | R9 |
| MQ6 handoff | R3 |

One missing lab therefore lowers MQ4, MQ7, MQ8 and MQ9 at once, which also distorts the median.

**Double-counting with lesson ratings**
- MQ5 "cued keys, teaching feedback, untaught items" is lesson-level assessment.
- MQ5 "earlier modules return" is retention.
- MQ4 is hands-on.
- MQ2 "foundations first" is progression.
- MQ3 "padding" is depth and clarity.
- MQ8 role and decisions is judgement.
- MQ9 is clarity and time.

Rule to add: an MQ criterion may only cite evidence that spans two or more lessons.

**Descriptors two raters will read differently**
- Every anchor 1 is an "or" list and every anchor 5 an "and" list. A module with strict order but no shared case (MQ2) has no home, and there is no rule for 2 and 4.
- MQ3 "big steps of the job" has no reference task list.
- MQ8 "real workflow in its real order" needs a subject expert.
- MQ5 "a share" is unquantified, and "pass mark means can do" is unobservable.
- MQ7 does not say how changed a "changed situation" must be.
- MQ6 "generic" is undefined.
- MQ9 "wildly uneven" is undefined, and its 15% and 30% thresholds contradict "never writer targets".

## 2. Is the SANS-to-phone scaling right?

No. A 90-minute module is about a quarter of a section, which is one or two SANS lab blocks, not a miniature course. Three consequences:

- **The capstone is a course property.** FOR508's integrating challenge is a whole section, not something each section ends with. Requiring an integrating task, a transfer task, an opening and close, and a cumulative quiz in every module adds ceremony that eats the practice time. Keep a small culminating deliverable per module; rate full integration and far transfer at pack level.
- **The arithmetic does not close.** Nine lessons of about 10 minutes is 90 minutes with no lab time. At 30% hands-on, a 90-minute module holds roughly six lessons plus two labs. State lesson count as 4-7 with labs counted separately.
- **SANS has no section quiz.** Its evidence of learning is the lab and the external exam. The module quiz is this app's addition, so it should carry the retrieval and spacing job, and the lab should carry the proof of skill.

**Section properties the rubric misses**
- **Attack, then detection, then lab.** SEC541's confirmed pattern. The draft asks for "a case", not for the adversary action shown first and the defender's evidence second.
- **Evidence handling.** Raw artifacts with noise, a stated source and collection time, and fields the learner must pivot on. A case told in prose passes MQ2 and MQ8 today.
- **Deliverable reviewed against a standard.** MQ8 asks for a work product but not a model answer or checklist.
- **Exam-objective alignment.** Listed in the benchmark, then absent from every gate and criterion.
- **Beta-testing.** Listed in the benchmark, then absent. Hence the solve-run gate.
- **Tiered lab support** (hints, then walkthrough). From my authoring experience; not verified today.

## 3. Is "median MQ with the lowest named" the right overall?

No.
- With nine correlated criteria, a median of 4 can hide four scores of 2.
- A median treats ordinal anchors as interval data.
- Naming the lowest helps, but the headline is still the median.
- Two raters' ranges do not compose into a median range.

**Proposed:** report a profile plus a conjunctive verdict, with no single averaged number.

1. Any failed gate: *Not ready*.
2. *SANS-grade, phone-scaled*: every criterion at 3 or above on the lower rater's score, and the four core criteria (C1, C2, C4, C6 below) at 4 or above.
3. *Usable, not SANS-grade*: every criterion at 3 or above, but a core criterion below 4.
4. *Rework*: any criterion below 3.

Always print the lowest criterion and the count below 4. A rater gap of 2 or more goes to adjudication, not averaging.

## 4. Revised rubric

**Gates (pass/fail, from the export)**

| Gate | Passes when |
|---|---|
| G1 | A module question and 2-4 outcomes, each with an observable verb and an object |
| G2 | Every outcome maps to a named external objective (cert objective or job-task ID) |
| G3 | Every outcome has at least one graded item or lab step; a rater re-derives the map for a sample and agrees |
| G4 | First-use index shows no term or skill used before the lesson that teaches it |
| G5 | Solve-run: a blind solver with only prior lessons completes every graded lab step and reproduces the key |
| G6 | Case facts (names, hosts, times, hashes) are identical wherever they recur |
| G7 | Stated minutes sum to the module label within 15% |
| G8 | Opening states the case, question and product; close states what was produced and what comes next |

**Readings (reported, never scored):** lesson and lab counts; minutes per lesson (min/median/max); hands-on share; lesson position of each lab; teach-to-practice gap in lessons; share of lessons consuming an earlier artifact; items per outcome; items needing two or more lessons; items from earlier modules (n/a for the first module); raw evidence exhibits; near-duplicate passages above a stated threshold; pass mark.

**Judged criteria (1-5; 2 and 4 fall between anchors; cite only cross-lesson evidence)**

| Criterion | 1 | 3 | 5 |
|---|---|---|---|
| **C1 Evidence matches outcome** (core) | Most outcomes are tested by recall only | Every outcome is tested, but at least one at a lower level than its verb | Every outcome is tested by doing its verb on case data |
| **C2 Case chain** (core) | Lessons share no artifacts | A shared setting, but fewer than half the lessons consume an earlier artifact | Every teaching lesson consumes an artifact an earlier one produced; reordering any pair breaks a named dependency |
| **C3 Scope and economy** | A step the outcomes need is never taught | All steps are taught; one is repeated across lessons, or one lesson maps to no outcome | A stated in/out scope; each needed step is taught once; every lesson maps to an outcome |
| **C4 Practice placement and fading** (core) | Practice only at the end, or none | Practice follows some procedures; support is the same throughout | Each procedure is practised within one lesson of being taught; support falls from worked to guided to unaided |
| **C5 Evidence realism** | The case exists only in prose | Raw exhibits exist but are clean, single-source or pre-highlighted | Raw exhibits with noise, a stated source and time, and at least one pivot across two sources; the attack is shown before the detection |
| **C6 Culminating deliverable** (core) | No end task, or it needs one lesson only | An end task needing two or more lessons, with no standard and no consequence for wrong choices | The learner produces a named work product needing most lessons, checked against a model answer or checklist; wrong choices change the result |
| **C7 Variation** | All practice reuses the worked example's values | New values, same structure | At least one task changes a condition (host, actor, constraint) and asks what changes in the method |
| **C8 Cumulative retrieval** | The quiz tests only this module, one lesson per item | Some items combine lessons, or return to earlier modules, but not both | At least a quarter of items need two or more lessons and at least two revisit earlier modules (first module: the first test only) |

**Overall:** the verdict rule in section 3.

**Sources**
- [SANS FOR508 course page](https://www.sans.org/course/advanced-incident-response-threat-hunting-training)
- [SANS SEC541 course page](https://www.sans.org/sec541)
- [SANS blog on SEC541](https://www.sans.org/blog/cloud-attacks-threat-detection-SEC541)
- [Dunlosky et al. 2013, PubMed](https://www.pubmed.gov/26173288/)
- [APS summary of Dunlosky et al.](https://www.psychologicalscience.org/news/releases/which-study-strategies-make-the-grade.html)
