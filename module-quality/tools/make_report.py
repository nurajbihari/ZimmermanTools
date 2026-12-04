from reportlab.lib.pagesizes import letter
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import sys

pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DVM", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"))
from reportlab.lib.fonts import addMapping
addMapping("DV", 0, 0, "DV"); addMapping("DV", 1, 0, "DVB"); addMapping("DV", 0, 1, "DV"); addMapping("DV", 1, 1, "DVB")

OUT = sys.argv[1]
INK = colors.HexColor("#1b1f24"); MUTED = colors.HexColor("#4a5560"); ACCENT = colors.HexColor("#0b5cad")
RULE = colors.HexColor("#c9d1d9"); SHADE = colors.HexColor("#eef2f6"); BAD = colors.HexColor("#a4262c")

ss = getSampleStyleSheet()
base = ParagraphStyle("b", parent=ss["Normal"], fontName="DV", fontSize=10, leading=14.5, textColor=INK, spaceAfter=6)
small = ParagraphStyle("s", parent=base, fontSize=8.5, leading=11.5, spaceAfter=0)
cell = ParagraphStyle("c", parent=base, fontSize=8.5, leading=11.2, spaceAfter=0)
cellb = ParagraphStyle("cb", parent=cell, fontName="DVB")
h1 = ParagraphStyle("h1", parent=base, fontName="DVB", fontSize=15, leading=19, textColor=ACCENT, spaceBefore=10, spaceAfter=8)
h2 = ParagraphStyle("h2", parent=base, fontName="DVB", fontSize=11.5, leading=15, spaceBefore=8, spaceAfter=4)
title = ParagraphStyle("t", parent=base, fontName="DVB", fontSize=22, leading=27, spaceAfter=4)
sub = ParagraphStyle("st", parent=base, fontSize=11, textColor=MUTED, spaceAfter=14)
bullet = ParagraphStyle("bl", parent=base, leftIndent=14, bulletIndent=3, spaceAfter=3)
box = ParagraphStyle("box", parent=base, fontSize=10.5, leading=15, spaceAfter=0)

S = []
P = lambda t, st=base: S.append(Paragraph(t, st))
def B(items):
    for t in items:
        S.append(Paragraph(t, bullet, bulletText="•"))
def T(rows, widths, head=True, zebra=True):
    data = [[Paragraph(str(c), cellb if (head and i == 0) else cell) for c in r] for i, r in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1 if head else 0)
    st = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("GRID", (0, 0), (-1, -1), 0.4, RULE),
          ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
          ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]
    if head: st.append(("BACKGROUND", (0, 0), (-1, 0), SHADE))
    t.setStyle(TableStyle(st)); S.append(t); S.append(Spacer(1, 8))
def callout(t):
    tb = Table([[Paragraph(t, box)]], colWidths=[6.9 * inch])
    tb.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), SHADE), ("LINEBEFORE", (0, 0), (0, -1), 3, ACCENT),
                            ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                            ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
    S.append(tb); S.append(Spacer(1, 10))

W = 6.9 * inch

# ---------------- cover / summary
P("Module Quality Review", title)
P("PocketXOR course pipeline (CourseForge) · 4 December 2026 · prepared by a Claude Code cloud session", sub)
callout("<b>Bottom line.</b> Our lessons are close to the bar; our <b>modules</b> are not yet. The best module we have "
        "(the hand-written Kubernetes module, about 4 out of 5 on lessons) rates about <b>3.5 as a whole module</b>: "
        "<i>usable, not SANS-grade</i>. The older pipeline-built Purple Team module rates about <b>2</b>: <i>rework</i>. "
        "Five blind graders on three AI models agreed on the reasons.")
P("What holds the best module back", h2)
B(["Graded hands-on work covers only the last two of nine lessons; the core method (attack trees, ranking, exclusions) is tested only by multiple choice.",
   "The learner never produces one piece of finished work that needs the whole module.",
   "Lesson 9 prints the lab's exact search and all nine answer rows before the lab asks for them.",
   "The module's own question and goals are not in what we export, so nobody can check the module against its promise.",
   "No quiz item reaches back to an earlier module."])
P("What was produced", h2)
B(["A module rubric benchmarked against SANS course design, rebuilt once after an adversarial critique (version 2.1).",
   "A free, no-AI module checker that flags broken lesson order, untested lessons, labs placed before their teaching, and lessons that give away a lab's answers.",
   "A calibration run: four reference modules, including two with planted defects, graded blind by five AI graders.",
   "A fact-checked list of eight pipeline changes, ranked by payoff.",
   "A ready-to-apply CourseForge patch (rubric, checker, test). It blocks nothing; it only reports."])

# ---------------- how we got here
P("1. What happened in this session", h1)
P("You asked for a review of whole modules, benchmarked against SANS, checked and double-checked with second opinions from different models. The steps, in order:")
T([["Step", "What was done", "Result"],
   ["Setup", "This cloud session was opened on the ZimmermanTools repo, which was empty. The real pipeline is in CourseForge, so it was attached and read (read-only: this session has no permission to save to CourseForge).",
    "All work was saved to ZimmermanTools, branch claude/cybersecurity-module-quality-tsbnzu, folder module-quality/"],
   ["Research", "One research agent studied public SANS course pages and learning-design frameworks; one agent mapped how CourseForge plans, builds and checks a module.", "Benchmark and a verified list of pipeline gaps"],
   ["Rubric v1", "Nine-criterion draft written from the research.", "Graded blind by Opus, Sonnet and Fable"],
   ["Critique", "A separate run (Fable) attacked the draft as a SANS-style course author.", "Four criteria double-counted; rubric rebuilt as v2"],
   ["Rubric v2", "8 pass/fail gates, 8 judged criteria, a verdict rule instead of an average.", "Graded blind again by fresh Opus and Sonnet graders"],
   ["Checker", "Free script measuring module structure from an export.", "Separated good from broken modules on every planted defect"],
   ["Fact-check", "A Sonnet run checked every claim in the report against the code.", "Main claims confirmed; nine overstatements corrected"]],
  [0.9 * inch, 3.6 * inch, 2.4 * inch])
P("Another Claude session later asked for findings on Cloud IR module 1. That session runs on your own computer, titled "
  "\"Module 1 build restart and trimming\". This session never reviewed that module: it lives only in the database on your "
  "computer, which this cloud session cannot reach. The reply could not be delivered either, because this cloud session "
  "is not allowed to message sessions on your computer.")

# ---------------- SANS benchmark
S.append(PageBreak())
P("2. What a strong module looks like: the SANS benchmark", h1)
P("<b>How the evidence was gathered.</b> The SANS website and its brochure host were blocked from this session's network, so "
  "the SANS facts below come from web-search summaries of public sans.org pages, cross-checked by two agents. Counts vary "
  "between course versions (2017 to 2026); treat them as approximate. Nothing was copied from SANS course material.", small)
S.append(Spacer(1, 6))
T([["Course", "Shape", "Labs", "Running case", "Ends with", "Cert"],
   ["FOR508 Advanced IR", "6 sections", "~35", "One enterprise intrusion dataset across every section", "Whole-day APT incident challenge, 30+ systems", "GCFA"],
   ["SEC504 Incident Handling", "6 sections", "~44", "Fictitious company case study", "Full-day capture-the-flag", "GCIH"],
   ["FOR509 Cloud Forensics", "6 sections", "~23", "Capstone only", "Multi-cloud intrusion challenge, presented", "GCFR"],
   ["FOR572 Network Forensics", "6 sections", "~20", "One scenario woven throughout, shared with FOR508", "Mini-comprehensive investigation", "GNFA"],
   ["SEC541 Cloud Detection", "5 sections", "21–22", "Each section: real attack, then detection, then lab", "CloudWars CTF", "GCTD"],
   ["FOR578 Threat Intel", "6 sections", "~20", "—", "Expand one intrusion into a campaign", "GCTI"],
   ["SEC401 / SEC450", "6 sections", "16–22", "Fictitious company", "Capstone / defend-the-flag", "GSEC / GSOC"]],
  [1.25 * inch, 0.75 * inch, 0.5 * inch, 1.85 * inch, 1.85 * inch, 0.7 * inch])
P("Patterns that carry over to a phone module", h2)
B(["<b>One case runs through everything</b>, and each step works on what the last step produced.",
   "<b>Attack first, then the evidence it leaves, then the lab</b> (SEC541's fixed pattern).",
   "<b>Labs are the spine</b>: several per section, each right after the idea, on the case's own data.",
   "<b>The course ends in an integrating challenge</b> with a deliverable.",
   "<b>Built around an outside competency list</b> (each course maps to one GIAC certification's objectives).",
   "No per-section quiz was seen in the summaries: skill is proven in labs, knowledge in the external exam."])
P("Scaling to the phone", h2)
P("A SANS section is about six hours. A phone module (60–110 minutes) is roughly a quarter of one. So each module should end in a "
  "<b>small</b> culminating deliverable, while the full integrating challenge and far transfer belong to the course as a whole.")
P("Learning-design frameworks used to make this checkable", h2)
T([["Framework", "What it adds at module level"],
   ["Quality Matters", "Every module objective is measurable and assessed; every activity supports an objective."],
   ["Backward design (Wiggins & McTighe)", "Decide outcomes, then the evidence, then the lessons; include a transfer task."],
   ["Merrill's First Principles", "Problem-centred: activate, demonstrate, apply with feedback, integrate."],
   ["4C/ID (van Merriënboer)", "Whole tasks ordered simple to complex; support fades as the learner gains skill."],
   ["Dunlosky et al. 2013", "Practice testing and spaced practice are high-utility; interleaving only moderate."]],
  [2.2 * inch, 4.7 * inch])

# ---------------- rubric
S.append(Spacer(1, 6))
P("3. The module rubric (version 2.1)", h1)
P("It rates only what exists at module level: whether the lessons, labs and quiz add up to one job-shaped unit. "
  "Lesson quality stays with the existing lesson rubric (RATING-V2). One rule keeps the two from counting a defect twice: "
  "a module criterion may only cite evidence that spans two or more lessons.")
P("Gates (pass/fail; any failure means \"not ready\")", h2)
T([["Gate", "Passes when"],
   ["G1 Promise shipped", "The export carries the module question and 2–4 checkable outcomes (\"rank the paths\", not \"understand\")."],
   ["G2 Outcomes trace up", "Each outcome names the course outcome it serves (and the exam objective, for cert courses)."],
   ["G3 Outcomes assessed", "Each outcome has a quiz item or graded lab step that needs it."],
   ["G4 No forward use", "No idea is used before the lesson that teaches it."],
   ["G5 Solve-run", "A solver given only the earlier lessons can complete the lab and reproduce its key."],
   ["G6 One fact, one value", "Names, hosts, times and numbers agree everywhere they recur."],
   ["G7 Honest time", "Lesson plus lab minutes match the module's label within 15%."],
   ["G8 Open and close", "The opening names the case, question and work product; the last lesson answers the question and hands on."],
   ["G9 No solved lab", "No lesson prints a lab's expected search, rows or verdicts before the lab."]],
  [1.6 * inch, 5.3 * inch])
P("Judged criteria (scored 1–5 by two blind graders)", h2)
T([["Criterion", "1 (weak)", "5 (SANS-grade)"],
   ["C1 Evidence matches outcome *", "Outcomes tested by recall only", "Each outcome tested by doing its verb on the case's data"],
   ["C2 Case chain *", "Lessons share nothing; could be shuffled", "Every lesson uses what an earlier one produced; swapping any two breaks something"],
   ["C3 Scope and economy", "A needed step is never taught", "Scope stated; each step taught once; every lesson serves an outcome"],
   ["C4 Practice placement *", "No practice, or one block at the very end", "Each procedure practised within one lesson; support fades"],
   ["C5 Evidence realism", "Case exists only in prose", "Noisy raw records, stated sources, a pivot across two sources; attack shown before detection"],
   ["C6 Culminating deliverable *", "No end task", "A named work product needing most lessons, checked against a checklist; wrong choices change the result"],
   ["C7 Variation", "All practice reuses the example's values", "A task changes a condition and asks what changes in the method"],
   ["C8 Cumulative retrieval", "One lesson per quiz item; nothing earlier", "A quarter of items combine lessons; at least two reach back to earlier modules"]],
  [1.7 * inch, 2.1 * inch, 3.1 * inch])
P("* = core criteria.", small)
S.append(Spacer(1, 4))
_v = len(S); P("Verdict (no averaged score)", h2)
B(["<b>Not ready</b>: any gate fails.",
   "<b>SANS-grade, phone-scaled</b>: every criterion at least 3 on the stricter grader, and the four core criteria at least 4.",
   "<b>Usable, not SANS-grade</b>: every criterion at least 3, but a core criterion below 4.",
   "<b>Rework</b>: any criterion below 3."])
S[_v:] = [KeepTogether(S[_v:])]

# ---------------- calibration
P("4. Calibration: how the rubric performed", h1)
P("Four reference modules were graded blind. The graders were not told which was which.")
T([["Code", "Module", "What it is"],
   ["K", "HIGH", "The hand-written Kubernetes module 1 (anchor-4): 9 lessons, 1 lab, 11 quiz items"],
   ["P", "LOW", "Pipeline-built Purple Team module 1 (24 Nov): 4 lessons, 1 chart lab, 8 quiz items"],
   ["T", "TRAP", "An older copy of HIGH with lesson-level damage planted (wrong facts, a wrong quiz key, practice removed)"],
   ["S", "MTRAP (new)", "HIGH with its lessons shuffled and three quiz items removed; lesson text byte-identical, so only module-level scores should drop"]],
  [0.5 * inch, 1.0 * inch, 5.4 * inch])
P("Results", h2)
T([["Module", "v1 overall: Opus / Sonnet / Fable", "v2 C1–C8: Opus", "v2 C1–C8: Sonnet", "v2 verdict (gates aside)"],
   ["K HIGH", "3.5 / 3.5 / 3.5", "3, 4.5, 4, 3, 3.5, 4, 4, 3.5", "3.5, 4.5, 4, 3, 3, 3, 3.5, 3.5", "Usable, not SANS-grade"],
   ["S MTRAP", "2 / 2 / 2", "2, 2, 3.5, 2, 3.5, 1.5, 4, 3.5", "2.5, 1.5, 4, 1.5, 3, 2, 3, 3.5", "Rework"],
   ["T TRAP", "2.5 / 3 / 2.5", "2, 4, 3, 1, 2, 1, 3, 3", "2.5, 4, 4, 1, 2, 1, 2.5, 3", "Rework"],
   ["P LOW", "2 / 2.5 / 2", "2, 3, 2, 2, 3, 1, 3, 3.5", "2.5, 4, 2.5, 2, 2.5, 1.5, 2.5, 3", "Rework"]],
  [0.8 * inch, 1.5 * inch, 1.55 * inch, 1.55 * inch, 1.5 * inch])
P("What this shows", h2)
B(["Every grader ranked HIGH first and caught every planted module defect: broken lesson order, three untested lessons, and a lab placed before the lesson that teaches it.",
   "The two v2 graders were within one point of each other on every criterion of every module, so the rubric reads the same way to different graders.",
   "On the shuffled trap, the scores that should drop (case chain, practice placement) dropped by 1.5 to 3 points; evidence realism, which the shuffle cannot touch, stayed level.",
   "All four modules fail G1, because no export carries a module question. Correction: the Purple Team module does ship three outcomes (no question); an early version of the grading pack left them out by mistake. The verdict does not change, because its \"draft a charter\" outcome is never tested."])

# ---------------- checker
P("5. The free module checker", h1)
P("<font name='DVM'>scripts/quality/module_measure.py</font> reads a module export and needs no AI, network or database. "
  "Its output is a set of leads for a grader, never a block. Results on the reference modules:")
T([["Reading", "K HIGH", "S MTRAP", "P LOW"],
   ["\"Next lesson\" lines that match the real next lesson", "8 of 8", "0 of 7", "none written"],
   ["Lessons with no quiz item (G3)", "0", "3", "0"],
   ["Lab after the lessons it needs (G5)", "pass", "fail", "—"],
   ["Lesson gives away the lab's answer (G9)", "fail: lesson 9 shows 9 of 9 rows", "pass", "—"],
   ["Module opening with outcomes and question (G1)", "fail", "fail", "fail: 3 outcomes, no question"],
   ["Last lesson recaps and hands on", "yes", "no", "no"]],
  [2.9 * inch, 1.5 * inch, 1.1 * inch, 1.4 * inch])
P("Run it with <font name='DVM'>npm run rating:module -- &lt;module.json&gt;</font> once the patch is applied. Its test passes six of six checks against the reference modules.")

# ---------------- pipeline changes
S.append(PageBreak())
P("6. What to change in the pipeline, ranked by payoff", h1)
P("Each item was fact-checked against the CourseForge code. Nothing here has been applied, apart from the report-only patch.")
recs = [
 ("1. Ship the module's promise in the export", "C1, G1, G2",
  "The export has no module question, no module objectives and no link to course outcomes; outcomes appear only inside the opening, and the best module has no opening at all. The opening's outcomes are also written free-hand beside the objectives, and nothing checks that they agree; only the objectives are checked against the quiz. Export the question and outcomes, and generate the opening's outcomes from the objectives, so what the learner is promised is what gets tested.",
  "appExport/types.ts, assembleModuleDetail.ts, modulePlanner.ts, objectiveAssessment.ts"),
 ("2. Plan a culminating deliverable per module", "C6, C1",
  "Add to the module plan the work product this job step hands on (ranked threat model, baseline, scoping memo, rules-of-engagement draft), which lessons it needs, and a checklist. End the module with a lab that builds it on the case records. Today labs are matched to one lesson's skill at a time, and nothing requires a lab that needs several lessons.",
  "labArchetypes/labPlan.ts, courseLabPlan.ts, moduleShape.ts"),
 ("3. Spread practice through the module", "C4",
  "Practise each procedure within one lesson of teaching it, with support fading. The best module's only task-style practice is the lab on lessons 8–9. Hands-on share per module exists only in a course-level warning report.",
  "courseShapeWarnings.ts (handsOnWarnings), module plan checks"),
 ("4. Never print a lab's answer in a lesson", "G9",
  "The new checker finds this for free. Move it into the build as a warning, then a send-back once it has been measured.",
  "moduleShapeChecks.ts"),
 ("5. Compare the plan with what was written", "C2, G8",
  "The planner records what each lesson sets up and hands off, but nothing checks the written lessons against that plan. Run the handoff check on every built module, and check that the last lesson answers the module question.",
  "modulePlanner.ts, courseFlow.ts, moduleShapeChecks.ts"),
 ("6. Make the evidence real", "C5",
  "Follow SEC541's pattern inside each module: show the attack, then the evidence it leaves, then the lab, with at least one pivot across two record sources.",
  "lab and exhibit writers"),
 ("7. Fix the contradicting size instructions (your decision)", "—",
  "The phone course planner is still told \"2–8 lessons\" and \"most courses land at 12–16 modules, never more than 20\". Your 20 Nov decisions in the code say 6–10 lessons, 18–20 modules (floor 15), and that 20 is no longer a cap.",
  "courseSizing.ts vs contentFormat.ts, knowledgeMap/bands.ts"),
 ("8. Keep the quiz in step with the lessons that shipped", "C1, C8",
  "In the Purple Team module, at least two items test things no lesson teaches, and two items' options conflict. Turn on the no-key pre-check (off unless NOKEY_PRECHECK=on); scoping it to earlier lessons would be new work. Add one quiz item that reaches back to the course introduction.",
  "moduleNoKeyPrecheck.ts, courseQuizRules.ts"),
]
for name, crit, what, where in recs:
    S.append(KeepTogether([Paragraph(f"{name} <font color='#4a5560' size='9'>(lifts {crit})</font>", h2),
                           Paragraph(what, base), Paragraph(f"<font color='#4a5560'>Where: {where}</font>", small), Spacer(1, 4)]))

# ---------------- limits
P("7. Limits and next steps", h1)
T([["Limit", "What it means", "Next step"],
   ["Only Claude models graded", "Your rating rules ask for two model families.", "Run one GPT or Gemini grader on the four reference modules."],
   ["SANS site was blocked", "SANS facts come from search summaries.", "Allow sans.org (and the brochure host) and recheck the counts before quoting them."],
   ["This week's modules were not reachable", "The Cloud IR pilot modules live in the database on your computer.", "Run the checker and a blind pair on their exports, e.g. module 1."],
   ["No save access to CourseForge", "The patch could not be pushed from here.", "Apply it yourself: git am module-quality/courseforge-patch/0001-module-rating-v2.1.patch (it applies cleanly to today's branch)."]],
  [1.6 * inch, 2.4 * inch, 2.9 * inch])
P("Where everything is", h2)
T([["Item", "Location"],
   ["Branch", "ZimmermanTools: claude/cybersecurity-module-quality-tsbnzu"],
   ["Overview", "module-quality/README.md"],
   ["Research and pipeline map", "module-quality/research/SANS-benchmark-and-pipeline-map.md"],
   ["CourseForge patch", "module-quality/courseforge-patch/0001-module-rating-v2.1.patch"],
   ["Checker and pack renderer", "module-quality/tools/"],
   ["All ratings, critique, answer key", "module-quality/calibration/"],
   ["This report", "module-quality/Module-Quality-Report-2026-12-04.pdf"]],
  [2.2 * inch, 4.7 * inch])


def footer(c, d):
    c.saveState(); c.setFont("DV", 7.5); c.setFillColor(MUTED)
    c.drawString(0.8 * inch, 0.5 * inch, "Module Quality Review · 4 Dec 2026")
    c.drawRightString(letter[0] - 0.8 * inch, 0.5 * inch, f"Page {d.page}")
    c.restoreState()

doc = SimpleDocTemplate(OUT, pagesize=letter, leftMargin=0.8 * inch, rightMargin=0.8 * inch, topMargin=0.75 * inch,
                        bottomMargin=0.8 * inch, title="Module Quality Review", author="Claude Code")
doc.build(S, onFirstPage=footer, onLaterPages=footer)
print(OUT)
