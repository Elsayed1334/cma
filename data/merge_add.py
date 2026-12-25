# -*- coding: utf-8 -*-
"""يضيف أسئلة جديدة لموضوع موجود بدون استبدال القديم، ويخلط مواضع الإجابات.

الاستخدام: python3 data/merge_add.py <slug> <offset>
يقرأ data/add_<slug>.json (قائمة ar/en فيها الحقول q/opts/why/whyopt وa=0
وقد يوجد exam=True للسؤال بصيغة امتحان سابق) ويضيفها إلى data/<slug>.json.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
slug = sys.argv[1]
offset = int(sys.argv[2]) if len(sys.argv) > 2 else 1

src = json.load(open(os.path.join(HERE, 'add', slug + '.json'), encoding='utf-8'))
path = os.path.join(HERE, slug + '.json')
d = json.load(open(path, encoding='utf-8'))

for lang in ('ar', 'en'):
    new_items = src[lang]
    existing = d[lang]['mcq']
    start = len(existing)
    for i, q in enumerate(new_items):
        target = (i * 3 + offset + (i // 4) * 2 + (i // 6)) % 4
        opts = list(q['opts'])
        why = list(q['whyopt'])
        idx = q['a']
        correct = opts.pop(idx)
        correct_why = why.pop(idx)
        opts.insert(target, correct)
        why.insert(target, correct_why)
        item = {
            'q': q['q'],
            'opts': opts,
            'a': target,
            'why': q['why'],
            'whyopt': why,
        }
        if q.get('exam'):
            item['exam'] = True
        existing.append(item)

json.dump(d, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(slug, 'mcq now', len(d['ar']['mcq']), '| positions:',
      [q['a'] for q in d['ar']['mcq'][-len(src['ar']):]])
