#!/usr/bin/env python3
"""Module-level readings for docs/MODULE-RATING.md, plus free gate proxies (G1, G3, G5, G9) and readings.

Free: no model, no network, no database. Reads one module export (the shape of
content/rating-anchors/*/module.json or published-*.json). Readings are numbers to hold
beside the anchors, never writer targets. Proxies only: lexical, so a reading can miss
or over-flag; the gates printed here are LEADS for a rater, not verdicts.

usage: python3 -I scripts/quality/module_measure.py module.json [--order 0,1,..] [--drop-quiz-matching "a|b"] [--json out.json]
"""
import argparse, json, re, statistics, sys
from collections import Counter

STOP = set("""a an the and or but if then than that this these those of to in on at by for from with without into onto
over under as is are was were be been being it its they them their there here what which who whom whose when where why how
not no can could should would will may might must do does did done has have had you your we our us he she his her one two
three each every any some all more most less least very just only also so such same other another first next last lesson
module question asks page step steps case before after while until between because about through out up down off again
new now still yet ever never often usually make makes made use uses used using need needs needed read reads see shows show
says say said tell tells told know knows known way ways part parts thing things time times""".split())
WORD = re.compile(r"[A-Za-z][A-Za-z0-9_.:/-]*[A-Za-z0-9]|[A-Za-z]")
NEXT_LINE = re.compile(r"(?:the next lesson|next,? we|next you|next:)\s+(?:asks|shows|looks at|turns to|starts|covers)?\s*(.*)", re.I)


def words(s):
    return [w.lower().strip(".:/-") for w in WORD.findall(s or "")]


def content_words(s):
    return [w for w in words(s) if len(w) > 2 and w not in STOP]


def flat(v):
    if v is None:
        return ""
    if isinstance(v, str):
        return v
    if isinstance(v, (int, float, bool)):
        return ""
    if isinstance(v, list):
        return "\n".join(flat(x) for x in v)
    if isinstance(v, dict):
        return "\n".join(flat(x) for k, x in v.items() if k not in ("id", "stable_id", "status", "order", "sources"))
    return ""


def lesson_text(d):
    return flat({k: v for k, v in d.items() if not k.startswith("reading_")})


def shingles(s, n=6):
    w = words(s)
    return {" ".join(w[i:i + n]) for i in range(max(0, len(w) - n + 1))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("module")
    ap.add_argument("--order")
    ap.add_argument("--drop-quiz-matching", default="")
    ap.add_argument("--json")
    a = ap.parse_args()
    m = json.load(open(a.module))
    items = m.get("content", [])
    if a.order:
        items = [items[int(i)] for i in a.order.split(",")]
    drops = [s.lower() for s in a.drop_quiz_matching.split("|") if s]
    quiz = [q for q in m.get("quizzes", []) if not any(s in q.get("question", "").lower() for s in drops)]
    lessons = [(i, it) for i, it in enumerate(items) if it.get("type") == "lesson_body"]
    labs = [(i, it) for i, it in enumerate(items) if it.get("type") != "lesson_body"]
    ws_labs = m.get("workstation_labs") or []
    out = []  # (id, status, text)

    def add(i, s, t):
        out.append((i, s, t))

    # ---------------- R1 counts
    add("R1", "number", f"lessons {len(lessons)}, in-list labs {len(labs)}, workstation labs {len(ws_labs)}, quiz items {len(quiz)}")

    # ---------------- R2 minutes and hands-on share
    mins = [it.get("estimated_time_minutes") or 0 for _, it in lessons]
    lab_min = sum((it.get("estimated_time_minutes") or 0) for _, it in labs)
    total = sum(mins) + lab_min
    if mins:
        add("R2-minutes", "number", f"lesson minutes min {min(mins)} / median {statistics.median(mins)} / max {max(mins)}; labs {lab_min}; total {total}; module label {m.get('reading_minutes')}")
    share = (lab_min / total) if total else 0
    add("R2-hands-on", "number" if share >= 0.15 else "warn", f"in-list lab minutes / total = {share:.0%} (workstation labs not timed here; guided practice inside lessons not counted)")

    # ---------------- module promise visible to a rater/learner
    op = m.get("opening") or {}
    outcomes = op.get("outcomes") or []
    q = op.get("question") or m.get("question")
    add("G1-promise", "pass" if (op.get("incident") and 2 <= len(outcomes) <= 4 and q) else "fail",
        f"module opening in export: incident {'yes' if op.get('incident') else 'no'}, outcomes {len(outcomes)} (needs 2-4), "
        f"module question {'yes' if q else 'no (not an export field yet)'}")

    # per-lesson data
    L = []
    for pos, (idx, it) in enumerate(lessons):
        d = it.get("data", {})
        text = lesson_text(d)
        terms = [str(k.get("term") if isinstance(k, dict) else k).strip() for k in (d.get("key_terms") or [])]
        terms = [t for t in terms if t and t.lower() != "none"]
        secs = d.get("sections") or []
        last = flat(secs[-1]) if secs else ""
        ending = flat(d.get("ending")) or last
        L.append(dict(pos=pos, idx=idx, title=it.get("title", ""), d=d, text=text, terms=terms,
                      oq=d.get("opening_question") or "", ending=ending + "\n" + flat(d.get("summary"))))

    # ---------------- R3 handoff chain: lesson n's "next lesson asks X" vs lesson n+1's opening question/title
    ok, checked, bad = 0, 0, []
    for a_, b_ in zip(L, L[1:]):
        mt = NEXT_LINE.search(a_["ending"])
        if not mt:
            continue
        checked += 1
        # the promise plus the sentence before it ("... how far tenants trust each other. The next lesson asks that question.")
        before = re.split(r"(?<=[.!?])\s+", a_["ending"][:mt.start()].strip())
        promised = set(content_words(mt.group(1) + " " + (before[-1] if before else "")))
        target = set(content_words(b_["oq"] + " " + b_["title"]))
        others = [set(content_words(x["oq"] + " " + x["title"])) for x in L if x is not b_ and x is not a_]
        hit = len(promised & target)
        best_other = max((len(promised & o) for o in others), default=0)
        if hit >= 2 and hit >= best_other:
            ok += 1
        else:
            bad.append(f"{a_['pos']+1}->{b_['pos']+1}")
    n_pairs = max(0, len(L) - 1)
    add("R3-handoff", "number" if not bad else "warn",
        f"'next lesson' lines that match the lesson that really follows: {ok} of {checked} found (of {n_pairs} pairs)" + (f"; mismatched {', '.join(bad)}" if bad else ""))

    # ---------------- R4 case continuity: proper names / ids shared across lessons
    ent = re.compile(r"\b(?:[A-Z][a-z]+ [A-Z][a-z]+|[A-Z]{2,}[-_][A-Z0-9-]{2,}|[a-z]+-[a-z]+-\d+)\b")
    per = [set(ent.findall(x["text"])) for x in L]
    cnt = Counter(e for s in per for e in s)
    common = [e for e, c in cnt.most_common(8) if c >= 2]
    with_case = sum(1 for s in per if s & set(common))
    add("R4-case", "number", f"lessons using the module's recurring case names {with_case} of {len(L)}; top names: {', '.join(common[:6]) or 'none'}")

    # ---------------- G4 forward use: a lesson's key term used in an EARLIER lesson (outside its own key terms)
    fwd = []
    for j, x in enumerate(L):
        for t in x["terms"]:
            tl = t.lower()
            if len(tl) < 5 or tl in STOP:
                continue
            pat = re.compile(r"\b" + re.escape(tl) + r"s?\b", re.I)
            for i in range(j):
                body = flat({k: v for k, v in L[i]["d"].items() if k not in ("key_terms",) and not k.startswith("reading_")})
                if pat.search(body):
                    # used earlier: fine only if that earlier lesson also defines it
                    if not any(tl == u.lower() for u in L[i]["terms"]):
                        fwd.append(f"'{t}' (taught in {j+1}) used in {i+1}")
                    break
    add("R11-forward-use", "number",
        f"key terms used in an earlier lesson before the lesson that teaches them: {len(fwd)}" + (f" ({'; '.join(fwd[:8])})" if fwd else ""))

    # ---------------- R6 / G3 lesson -> quiz map (related_content_id if present, else distinctive-term match)
    df = Counter()
    lw = []
    for x in L:
        s = set(content_words(x["text"]))
        lw.append(s)
        df.update(s)
    n = len(L)
    distinct = [{w for w in s if df[w] <= max(1, n // 3)} for s in lw]
    uniq = [{w for w in s if df[w] == 1} for s in lw]
    ids = {str(it.get("id")): pos for pos, (idx, it) in enumerate(lessons) if it.get("id")}
    hits = [0] * n
    multi = 0
    for q in quiz:
        rid = str(q.get("related_content_id") or "")
        qtext = q.get("question", "") + " " + flat(q.get("options")) + " " + (q.get("explanation") or "")
        qs = set(content_words(qtext))
        scores = [len(qs & d) for d in distinct]
        if rid in ids:
            hits[ids[rid]] += 1
        elif scores and max(scores) > 0:
            hits[scores.index(max(scores))] += 1
        strong = [1 for u in uniq if len(qs & u) >= 2]
        if len(strong) >= 2:
            multi += 1
    zero = [f"{i+1} {L[i]['title']}" for i, h in enumerate(hits) if h == 0]
    add("R6-items-per-lesson", "number", "items per lesson: " + ", ".join(str(h) for h in hits))
    add("G3-every-lesson-assessed", "pass" if not zero else "fail", f"lessons with no quiz item (graded labs not counted): {len(zero)}" + (f" ({'; '.join(zero)})" if zero else ""))
    add("R7-cross-lesson", "number", f"items touching 2+ lessons' distinctive words: {multi} of {len(quiz)}")

    # ---------------- G5 lab placement: a lab before the last lesson it relates to
    for idx, it in labs:
        rel = (it.get("data") or {}).get("relatedLessons") or []
        before = [r for r in rel if isinstance(r, int)]
        if not before:
            continue
        lab_pos = sum(1 for i2, _ in lessons if i2 < idx)  # lessons the learner has met
        # relatedLessons are numbers in ORIGINAL order; map titles
        orig = [it2.get("title") for it2 in m.get("content", []) if it2.get("type") == "lesson_body"]
        need = [orig[r - 1] for r in before if 0 < r <= len(orig)]
        met = {x["title"] for x in L[:lab_pos]}
        missing = [t for t in need if t not in met]
        add("G5-lab-after-teaching", "fail" if missing else "pass",
            f"lab '{it.get('title')}' comes after {lab_pos} lessons" + (f"; it needs lessons not yet met: {', '.join(missing)}" if missing else "; every lesson it relies on comes first"))

    # ---------------- G9 solved lab: a lesson the learner meets BEFORE a lab prints that lab's solution
    def norm(s):
        return re.sub(r"\s+", " ", str(s)).strip().lower()

    for idx, it in labs:
        key = (it.get("data") or {}).get("answer_key")
        if not key:
            continue
        long_strings, rows = [], []

        def walk(v, k=""):
            if isinstance(v, dict):
                for kk, vv in v.items():
                    walk(vv, kk)
            elif isinstance(v, list):
                if v and all(isinstance(r, list) for r in v):
                    rows.extend(v)
                else:
                    for vv in v:
                        walk(vv, k)
            elif isinstance(v, str) and len(v) >= 30 and k not in ("pass", "feedback", "explanation"):
                long_strings.append(v)
        walk(key)
        before = [x for x in L if x["idx"] < idx]
        leaks = []
        for x in before:
            body = norm(x["text"])
            for s in long_strings:
                if norm(s) in body:
                    leaks.append(f"lesson {x['pos']+1} prints '{s[:50]}...'")
            if rows:
                shown = sum(1 for r in rows if all(norm(c) in body for c in r))
                if shown >= max(2, len(rows) // 2):
                    leaks.append(f"lesson {x['pos']+1} shows {shown} of {len(rows)} expected result rows")
        add("G9-solved-lab", "fail" if leaks else "pass",
            f"lab '{it.get('title')}': " + ("; ".join(leaks[:4]) if leaks else "no earlier lesson prints its expected search or rows (verbatim check)"))

    # ---------------- R9 near-duplicate sections across lessons
    sec = []
    for x in L:
        for s in x["d"].get("sections") or []:
            sec.append((x["pos"], shingles(flat(s))))
    dup = 0
    for i in range(len(sec)):
        for j in range(i + 1, len(sec)):
            if sec[i][0] == sec[j][0] or not sec[i][1] or not sec[j][1]:
                continue
            jac = len(sec[i][1] & sec[j][1]) / len(sec[i][1] | sec[j][1])
            if jac >= 0.25:
                dup += 1
    add("R9-repeats", "number" if dup == 0 else "warn", f"section pairs in different lessons sharing >=25% of 6-word runs: {dup}")

    # ---------------- R10 climb: objective verbs, first vs last third
    LOW = {"name", "define", "list", "say", "recall", "identify", "describe", "explain", "recognise", "recognize", "state"}
    HIGH = {"rank", "decide", "judge", "build", "write", "design", "compare", "justify", "choose", "prioritise", "prioritize", "evaluate", "plan", "assess", "weigh", "draft"}

    def climb(xs):
        v = [w.lower() for x in xs for o in (x["d"].get("learning_objectives") or []) for w in words(str(o))[:1]]
        return sum(1 for w in v if w in HIGH), sum(1 for w in v if w in LOW), len(v)
    k = max(1, len(L) // 3)
    h1, l1, n1 = climb(L[:k])
    h2, l2, n2 = climb(L[-k:])
    add("R10-climb", "number", f"objective verbs higher-order/recall: first third {h1}/{l1} of {n1}, last third {h2}/{l2} of {n2}")

    # ---------------- close: last lesson answers/recaps and hands on
    if L:
        last = L[-1]
        recap = bool(re.search(r"\b(recap|this module|so far|together|you can now|answer(?:s|ed)? the module)\b", last["ending"], re.I))
        nextmod = bool(re.search(r"\bnext module|module after|what comes next|next part\b", last["ending"] + flat(m.get("phase_notes")), re.I))
        add("R-close", "number", f"last lesson recaps the module: {'yes' if recap else 'no'}; names what the next module needs: {'yes' if nextmod else 'no'} (lexical)")

    w = max(len(i) for i, _, _ in out)
    for i, s, t in out:
        print(f"{i:<{w}}  {s.upper():<6}  {t}")
    if a.json:
        json.dump([dict(id=i, status=s, text=t) for i, s, t in out], open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
