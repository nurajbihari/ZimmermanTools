"""Render a CourseForge module export as plain learner-facing text for blind raters.
usage: render.py module.json out.txt [--order 0,1,...] [--drop-quiz-for i,j] [--label X]"""
import json,sys,argparse
ap=argparse.ArgumentParser();ap.add_argument('src');ap.add_argument('out')
ap.add_argument('--order');ap.add_argument('--drop-quiz-matching',default='');ap.add_argument('--label',default='Module')
a=ap.parse_args()
m=json.load(open(a.src))
items=m['content']
MODULE_LEVEL=('opening','phase_notes','case_file')
if a.order: items=[items[int(i)] for i in a.order.split(',')]
o=[]
w=o.append
w(f"# {a.label}\nEstimated minutes (label): {m.get('reading_minutes')}\nQuiz pass mark: {m.get('passing_score_percent')}%\n")
def txt(v,ind=''):
    if v is None or v==[] or v=='' : return
    if isinstance(v,str): w(ind+v)
    elif isinstance(v,list):
        for x in v:
            if isinstance(x,(dict,list)): txt(x,ind+'  ')
            else: w(ind+'- '+str(x))
    elif isinstance(v,dict):
        for k,x in v.items():
            if k in('id','stable_id','status','order','replaces_item_id','type_note','isBenignTwin','records_note','entityIds','package_id','order_ids'):continue
            if isinstance(x,(dict,list)): w(f"{ind}{k}:"); txt(x,ind+'  ')
            else: w(f"{ind}{k}: {x}")
for key in MODULE_LEVEL:
    if m.get(key):
        w(f"\n==================== MODULE {key.upper()} (shown before the first lesson) ===================="); txt(m[key])
LESSON_ORDER=['purpose','learning_objectives','prerequisites','opening','opening_scenario','opening_question','opening_exhibit','key_terms','sections','examples','demonstration','real_world_context','practical_application','guided_practice','independent_practice','common_mistakes','troubleshooting','knowledge_checks','summary','student_takeaways','ending','sources']
for n,it in enumerate(items,1):
    d=it['data']
    w(f"\n\n==================== ITEM {n}: [{it['type']}] {it['title']}  (label {it.get('estimated_time_minutes')} min) ====================")
    if it['type']=='lesson_body':
        for k in LESSON_ORDER:
            v=d.get(k)
            if v in (None,[],'',{}): continue
            w(f"\n--- {k} ---"); txt(v)
    else:
        txt({k:v for k,v in d.items() if k not in('answer_key',)})
        if 'answer_key' in d: w('\n--- answer_key (shown after submit) ---'); txt(d['answer_key'])
drops=[s for s in a.drop_quiz_matching.split('|') if s]
qs=[q for q in m['quizzes'] if not any(s.lower() in q['question'].lower() for s in drops)]
w(f"\n\n==================== MODULE QUIZ ({len(qs)} items) ====================")
for i,q in enumerate(qs,1):
    w(f"\nQ{i} [{q['question_type']}] {q['question']}")
    for j,op in enumerate(q.get('options',[])):
        t=op['text'] if isinstance(op,dict) else op
        w(f"   opt-{j}: {t}")
        if isinstance(op,dict) and op.get('feedback'): w(f"        feedback: {op['feedback']}")
    w(f"   KEY: {q.get('correct_answers')}\n   Explanation: {q.get('explanation')}")
if m.get('workstation_labs'):
    w("\n\n==================== WORKSTATION LABS (run in the app's practice tools) ===================="); txt(m['workstation_labs'])
open(a.out,'w').write('\n'.join(o)); print(a.out, len('\n'.join(o).split()),'words', len(qs),'quiz')
