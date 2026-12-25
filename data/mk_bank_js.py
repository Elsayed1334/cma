# -*- coding: utf-8 -*-
"""يصدّر بنك أسئلة CMA كامل إلى ملفات JS في assets/ بنفس شكل بنك CIA و CPA.

المخرجات:
  assets/bank-p1.js  -> window.BANK_P1
  assets/bank-p2.js  -> window.BANK_P2
  assets/bank-meta.js -> window.BANK_META

كل سجل يجمع الحقول المطلوبة من موقع الكويز (id, part, topic, question_ar,
options_ar, answer_index, explanation_ar, option_why_ar, difficulty) مع
مفاتيح CIA/CPA المتوافقة (p, s, d, q, o, a, w, x, lv, df, src).
"""
import json, glob, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, 'assets')
os.makedirs(OUT, exist_ok=True)

DIGITS = re.compile(r'[0-9\u0660-\u0669]')
NUMTOK = re.compile(r'[0-9\u0660-\u0669][0-9\u0660-\u0669\u066b\u066c.,٫٬]*')
CALC_HINT = re.compile(r'[٪%]|نسبة|لكل|معدل|احتمال|تقريب|متوسط|فرق|صافي')
INTERP = re.compile(r'لماذا|التفسير|القراءة|الاستنتاج|دلالة|الفرق|أنسب|أفضل|مقارنة|أثر|كيف|معالجة|معنى|ماذا يحدث|التصرف|القرار|التصنيف|الأهم|يُفضل|يفضل|سبب')


def difficulty(ar_q):
    """قاعدة تصنيف واضحة:
    hard   = حساب متعدد الخطوات (عدة أرقام أو نسبة/معدل مع أرقام)،
    medium = تطبيق أو مقارنة أو تفسير (حساب خطوة واحدة أو سؤال تفسيري)،
    easy   = تعريف أو مصطلح أو اختيار مباشر من النص.
    """
    nums = len(NUMTOK.findall(ar_q))
    if nums:
        if nums >= 3 or (CALC_HINT.search(ar_q) and nums >= 2):
            return 'hard'
        return 'medium'
    if INTERP.search(ar_q):
        return 'medium'
    return 'easy'


LEVEL = {'easy': 1, 'medium': 2, 'hard': 3}


missing_whyopt = set()


def build_part(part):
    pnum = int(part[1])
    recs = []
    topics = []
    for path in sorted(glob.glob(os.path.join(HERE, part + '-*.json'))):
        d = json.load(open(path, encoding='utf-8'))
        slug = d['slug']
        tar, ten = d['ar']['title'], d['en']['title']
        ar_list, en_list = d['ar']['mcq'], d['en']['mcq']
        assert len(ar_list) == len(en_list), slug
        for i, (aq, eq) in enumerate(zip(ar_list, en_list), 1):
            assert len(aq['opts']) == 4 and len(eq['opts']) == 4, (slug, i)
            assert aq['a'] == eq['a'], (slug, i)
            # موضوعات لم تُوسَّع بعد ليس فيها شرح لكل اختيار
            wa = list(aq.get('whyopt') or [''] * 4)
            we = list(eq.get('whyopt') or [''] * 4)
            while len(wa) < 4:
                wa.append('')
            while len(we) < 4:
                we.append('')
            if not all(wa):
                missing_whyopt.add(slug)
            df = difficulty(aq['q'])
            recs.append({
                # ---- الحقول المطلوبة لموقع الكويز ----
                'id': 'cma-%s-q%02d' % (slug, i),
                'part': pnum,
                'topic': {'num': slug, 'ar': tar, 'en': ten},
                'topic_no': slug,
                'topic_ar': tar,
                'topic_en': ten,
                'question_ar': aq['q'],
                'question_en': eq['q'],
                'options_ar': list(aq['opts']),
                'options_en': list(eq['opts']),
                'answer_index': aq['a'],
                'explanation_ar': aq['why'],
                'explanation_en': eq['why'],
                'option_why_ar': wa,
                'option_why_en': we,
                'difficulty': df,
                # ---- مفاتيح متوافقة مع شكل بنك CIA و CPA ----
                'p': pnum,
                's': slug,
                'd': {'ar': tar, 'en': ten},
                'q': {'ar': aq['q'], 'en': eq['q']},
                'o': [{'ar': a, 'en': b} for a, b in zip(aq['opts'], eq['opts'])],
                'a': aq['a'],
                'w': {'ar': aq['why'], 'en': eq['why']},
                'x': [{'ar': a, 'en': b} for a, b in zip(wa, we)],
                'lv': LEVEL[df],
                'df': df,
                'src': 'exam' if aq.get('exam') else 'topic',
            })
        topics.append({'no': slug, 'part': pnum, 'ar': tar, 'en': ten, 'count': len(ar_list)})
    return recs, topics


def dump(name, var, obj):
    body = json.dumps(obj, ensure_ascii=False, separators=(',', ':'))
    path = os.path.join(OUT, name)
    with open(path, 'w', encoding='utf-8') as f:
        f.write('window.%s = %s;\n' % (var, body))
    return path, len(body.encode('utf-8'))


p1, t1 = build_part('p1')
p2, t2 = build_part('p2')

meta = {
    'counts': {'1': len(p1), '2': len(p2)},
    'total': len(p1) + len(p2),
    'parts': {
        '1': {'topics': len(t1), 'questions': len(p1)},
        '2': {'topics': len(t2), 'questions': len(p2)},
    },
    'topics': t1 + t2,
    'schema': 'cma-mcq-v1',
}

for name, var, obj in (('bank-p1.js', 'BANK_P1', p1),
                       ('bank-p2.js', 'BANK_P2', p2),
                       ('bank-meta.js', 'BANK_META', meta)):
    path, size = dump(name, var, obj)
    print('wrote', path, size, 'bytes')

print('p1', len(p1), 'p2', len(p2), 'total', len(p1) + len(p2))
print('topics', len(t1), len(t2))
if missing_whyopt:
    print('WARNING: topics without per-option explanations:', sorted(missing_whyopt))
