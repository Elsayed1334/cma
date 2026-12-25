# -*- coding: utf-8 -*-
"""يدمج بنك الأسئلة الموسّع في ملف الموضوع ويخلط مواضع الإجابات."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
slug = sys.argv[1]
offset = int(sys.argv[2]) if len(sys.argv) > 2 else 1

bank = json.load(open(os.path.join(HERE, 'bank', slug + '.json'), encoding='utf-8'))
topic_path = os.path.join(HERE, slug + '.json')
d = json.load(open(topic_path, encoding='utf-8'))

for lang in ('ar', 'en'):
    items = bank[lang]
    for i, q in enumerate(items):
        target = (i * 3 + offset + (i // 5) * 2 + (i // 7)) % 4
        opts = list(q['opts'])
        why = list(q['whyopt'])
        idx = q['a']
        correct = opts.pop(idx)
        correct_why = why.pop(idx)
        opts.insert(target, correct)
        why.insert(target, correct_why)
        q['opts'] = opts
        q['whyopt'] = why
        q['a'] = target
    d[lang]['mcq'] = items

json.dump(d, open(topic_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(slug, 'mcq now', len(d['ar']['mcq']), '| positions:', [q['a'] for q in d['ar']['mcq']])
