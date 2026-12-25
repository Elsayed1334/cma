# -*- coding: utf-8 -*-
"""Assemble two full mock exams (Part 1 and Part 2) from the published topic banks."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from topics import PARTS

def load(slug):
    return json.load(open(os.path.join(HERE, slug + '.json'), encoding='utf-8'))

def alloc(sections, total=40):
    raw = [(s['k'], s['pct'] / 100.0 * total) for s in sections]
    base = [(k, int(v)) for k, v in raw]
    left = total - sum(v for _, v in base)
    rem = sorted(((v - int(v), k) for (k, v) in raw), reverse=True)
    out = dict(base)
    for i in range(left):
        out[rem[i % len(rem)][1]] += 1
    return out

def pick(section, n):
    """Spread n questions across the section's topics, one at a time."""
    topics = [t[0] for t in section['topics']]
    banks = {s: load(s) for s in topics}
    used = {s: 0 for s in topics}
    out = []
    i = 0
    while len(out) < n:
        s = topics[i % len(topics)]
        if used[s] < len(banks[s]['ar']['mcq']):
            out.append((s, used[s]))
            used[s] += 1
        i += 1
        if all(used[t] >= len(banks[t]['ar']['mcq']) for t in topics):
            break
    return out, banks

def build(part, essay_picks):
    plan = alloc(part['sections'])
    titles = {}
    for sec in part['sections']:
        for t in sec['topics']:
            titles[t[0]] = (t[1], t[2])
    mcq = []
    for sec in part['sections']:
        n = plan[sec['k']]
        picks, banks = pick(sec, n)
        for slug, idx in picks:
            a = banks[slug]['ar']['mcq'][idx]
            e = banks[slug]['en']['mcq'][idx]
            mcq.append({
                'topic': slug, 'topic_ar': titles[slug][0], 'topic_en': titles[slug][1],
                'section': sec['k'],
                'q_ar': a['q'], 'q_en': e['q'],
                'opts_ar': a['opts'], 'opts_en': e['opts'],
                'ans': a['a'], 'why_ar': a['why'], 'why_en': e['why']})
    essays = []
    for slug, idx in essay_picks:
        d = load(slug)
        a = d['ar']['essay'][idx]
        e = d['en']['essay'][idx]
        essays.append({'topic': slug, 'topic_ar': titles[slug][0], 'topic_en': titles[slug][1],
                       'q_ar': a['q'], 'q_en': e['q'],
                       'a_ar': a['a'], 'a_en': e['a']})
    return mcq, essays

p1 = PARTS[0]; p2 = PARTS[1]
mcq1, es1 = build(p1, [('p1-09', 0), ('p1-15', 0), ('p1-20', 0)])
mcq2, es2 = build(p2, [('p2-07', 0), ('p2-13', 0), ('p2-17', 0)])

data = {
 'exam1': {'part': 1, 'title_ar': 'امتحان المحاكاة الكامل — الجزء الأول', 'title_en': 'Full mock exam — Part 1',
           'sub_ar': '٤٠ سؤال اختيار من متعدد موزّعة بنسب الأقسام الرسمية، و٣ أسئلة مقالية. الدرجة من ١٠٠، والزمن ١٣٢ دقيقة.',
           'sub_en': '40 multiple-choice questions weighted by the official section percentages, plus 3 essays. Scored out of 100 in 132 minutes.',
           'mcq': mcq1, 'essay': es1},
 'exam2': {'part': 2, 'title_ar': 'امتحان المحاكاة الكامل — الجزء الثاني', 'title_en': 'Full mock exam — Part 2',
           'sub_ar': '٤٠ سؤال اختيار من متعدد موزّعة بنسب الأقسام الرسمية، و٣ أسئلة مقالية. الدرجة من ١٠٠، والزمن ١٣٢ دقيقة.',
           'sub_en': '40 multiple-choice questions weighted by the official section percentages, plus 3 essays. Scored out of 100 in 132 minutes.',
           'mcq': mcq2, 'essay': es2},
}
out = os.path.join(HERE, 'exams.json')
json.dump(data, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out), 'mcq1', len(mcq1), 'mcq2', len(mcq2))
