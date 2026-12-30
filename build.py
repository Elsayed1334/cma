#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني صفحات إتقان CMA من ملفات JSON."""
import json, os, re, html, subprocess, glob, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cso

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cma.itqan-ifrs.com'

def esc(t): return html.escape(str(t), quote=False)

HEAD = '''<!doctype html>
<html lang="ar" dir="rtl"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="article">
<link rel="icon" href="assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="assets/favicon-192.png" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png" sizes="180x180">
<meta property="og:image" content="https://cma.itqan-ifrs.com/assets/logo-cma-200.jpg">
<link rel="stylesheet" href="assets/explain.css?v=3">
</head><body>
<header class="top"><div class="nav">
<a class="brand" href="index.html"><img src="assets/logo-cma-200.jpg" alt="إتقان CMA" width="46" height="48" class="lgcma"><span class="ar">إتقان CMA</span><span class="en">Itqan CMA</span></a>
<span class="sp"></span>
<a class="l" href="fmaa.html"><span class="ar">FMAA</span><span class="en">FMAA</span></a>
<a class="l" href="part1.html"><span class="ar">الجزء الأول</span><span class="en">Part 1</span></a>
<a class="l" href="part2.html"><span class="ar">الجزء الثاني</span><span class="en">Part 2</span></a>
<a class="l" href="plan.html"><span class="ar">خطة المذاكرة</span><span class="en">Study plan</span></a>
<a class="l" href="exams.html"><span class="ar">امتحانات</span><span class="en">Exams</span></a>
<a class="l" href="simulator.html"><span class="ar">محاكي بالوقت</span><span class="en">Simulator</span></a>
<button class="lang" id="lg" type="button">English</button>
</div></header>
<main>
'''

FOOT = '''</main>
<footer><div class="in">
<p><b><span class="ar">إتقان CMA</span><span class="en">Itqan CMA</span></b> — <span class="ar">موقع مجاني لدراسة شهادة CMA: شرح، أمثلة بالأرقام، أسئلة، وامتحانات.</span><span class="en">A free CMA study site: explanations, worked numbers, questions and full exams.</span></p>
<p style="margin:0 0 10px;display:flex;gap:14px;flex-wrap:wrap"><a href="index.html"><span class="ar">إتقان CMA</span><span class="en">Itqan CMA</span></a><a href="fmaa.html"><span class="ar">FMAA</span><span class="en">FMAA</span></a><a href="part1.html"><span class="ar">الجزء الأول</span><span class="en">Part 1</span></a><a href="part2.html"><span class="ar">الجزء الثاني</span><span class="en">Part 2</span></a><a href="plan.html"><span class="ar">خطة المذاكرة</span><span class="en">Study plan</span></a><a href="exams.html"><span class="ar">الامتحان</span><span class="en">Exam</span></a><a href="simulator.html"><span class="ar">محاكي الامتحان</span><span class="en">Exam simulator</span></a><a href="registration.html"><span class="ar">التسجيل والرسوم</span><span class="en">Registration and fees</span></a><a href="formulas.html"><span class="ar">المعادلات</span><span class="en">Formulas</span></a><a href="https://www.itqan-ifrs.com/"><span class="ar">إتقان IFRS</span><span class="en">Itqan IFRS</span></a><a href="https://zomala.itqan-ifrs.com/"><span class="ar">إتقان SOCPA</span><span class="en">Itqan SOCPA</span></a><a href="https://mizan.itqan-ifrs.com/"><span class="ar">ميزان</span><span class="en">Mizan</span></a><a href="https://sites.itqan-ifrs.com/"><span class="ar">شبكة إتقان</span><span class="en">Itqan network</span></a></p><p class="fine"><span class="ar">من إعداد <a href="index.html" style="color:inherit;text-decoration:underline">إتقان CMA</a> — المحاسب: السيد إبراهيم. المحتوى من تأليفنا ومبني على منهج CMA الرسمي، وليس منقولًا من كتب محمية الحقوق.</span><span class="en">Prepared by <a href="index.html" style="color:inherit;text-decoration:underline">Itqan CMA</a> — Accountant: Elsayed Ibrahim. Original content built on the official CMA content outline; no copyrighted textbooks reproduced.</span></p>
</div></footer>
<script>
(function(){
  var K='cma-lang';
  function setLang(l){
    document.documentElement.lang=l;
    document.documentElement.dir = l==='ar' ? 'rtl' : 'ltr';
    var b=document.getElementById('lg');
    if(b) b.textContent = l==='ar' ? 'English' : 'العربية';
    try{localStorage.setItem(K,l)}catch(e){}
  }
  var saved='ar'; try{saved=localStorage.getItem(K)||'ar'}catch(e){}
  setLang(saved);
  document.addEventListener('click',function(e){
    if(e.target && e.target.id==='lg'){ setLang(document.documentElement.lang==='ar'?'en':'ar'); }
  });
})();
</script>
</body></html>
'''

def page(title, desc, url, body):
    return HEAD.format(title=esc(title), desc=esc(desc), url=url) + body + FOOT

def block(b, lang):
    t = b.get('type')
    if t == 'p':
        return '<p>%s</p>' % esc(b['t'])
    if t == 'h':
        return '<h3>%s</h3>' % esc(b['t'])
    if t == 'ul':
        return '<ul>%s</ul>' % ''.join('<li>%s</li>' % esc(x) for x in b['items'])
    if t == 'ol':
        return '<ol>%s</ol>' % ''.join('<li>%s</li>' % esc(x) for x in b['items'])
    if t == 'note':
        return '<div class="note">%s</div>' % esc(b['t'])
    if t == 'table':
        head = ''.join('<th>%s</th>' % esc(h) for h in b['head'])
        rows = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % esc(c) for c in r) for r in b['rows'])
        cap = '<div class="muted" style="font-size:13.5px;margin:10px 0 2px;font-weight:700">%s</div>' % esc(b['title']) if b.get('title') else ''
        return '%s<div class="tw"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (cap, head, rows)
    if t == 'calc':
        lines = ''.join('<div class="cl"><span>%s</span><b>%s</b></div>' % (esc(a), esc(c)) for a, c in b['lines'])
        cap = '<div style="font-weight:800;margin:0 0 6px">%s</div>' % esc(b['title']) if b.get('title') else ''
        return '<div class="calc">%s%s</div>' % (cap, lines)
    if t == 'tree':
        def node(n):
            if isinstance(n, str):
                return '<li>%s</li>' % esc(n)
            kids = ''.join(node(k) for k in n.get('kids', []))
            return '<li><span class="tn">%s</span>%s</li>' % (esc(n['t']), ('<ul>%s</ul>' % kids) if kids else '')
        return '<ul class="tree">%s</ul>' % ''.join(node(n) for n in b['items'])
    return ''


def _mcq_opts(opts, ans):
    rows = []
    for k, o in enumerate(opts):
        ok = (k == ans)
        style = 'margin:4px 0;' + ('color:#0b6b4f;font-weight:700' if ok else '')
        rows.append('<div style="%s">%s) %s%s</div>' % (style, 'ABCD'[k], esc(o), '  ✓' if ok else ''))
    return ''.join(rows)

def _whyopt(q, ar=True):
    wo = q.get('whyopt')
    if not wo:
        return ''
    head = 'لماذا كل اختيار:' if ar else 'Why each option:'
    items = ''.join('<li><b>%s)</b> %s</li>' % ('ABCD'[k], esc(x)) for k, x in enumerate(wo))
    return '<div style="margin-top:8px"><b>%s</b><ul style="margin:6px 0 0;padding-inline-start:22px">%s</ul></div>' % (head, items)

def render_topic(d):
    out = []
    slug = d['slug']
    ar, en = d['ar'], d['en']
    out.append('<div class="crumb"><span class="ar">%s</span><span class="en">%s</span></div>' % (esc(d['crumb_ar']), esc(d['crumb_en'])))
    out.append('<h1><span class="ar">%s</span><span class="en">%s</span></h1>' % (esc(ar['title']), esc(en['title'])))
    out.append('<p class="sub"><span class="ar">%s</span><span class="en">%s</span></p>' % (esc(ar['sub']), esc(en['sub'])))
    nsec = len(d['sections'])
    out.append('<div class="chips">' + ''.join(
        '<a class="chip" href="%s"><span class="ar">%s</span><span class="en">%s</span></a>' % ('#s%d' % i if i <= nsec else '#q', esc(a), esc(e))
        for i, (a, e) in enumerate(d['chips'], 1)) +
        '<a class="chip" href="pdfs/%s.pdf" target="_blank" rel="noopener"><span class="ar">تحميل PDF</span><span class="en">Download PDF</span></a></div>' % slug)
    # tree
    out.append('<section class="sec"><h2><span class="ar">شجرة الفهم</span><span class="en">Understanding tree</span></h2>'
               '<div class="ar">%s</div><div class="en">%s</div></section>' %
               (block({'type': 'tree', 'items': ar['tree']}, 'ar'), block({'type': 'tree', 'items': en['tree']}, 'en')))
    for i, sec in enumerate(d['sections'], 1):
        body_ar = ''.join(block(b, 'ar') for b in sec['ar'])
        body_en = ''.join(block(b, 'en') for b in sec['en'])
        out.append('<section class="sec" id="s%d"><h2><span class="ar">%s</span><span class="en">%s</span></h2>'
                   '<div class="ar">%s</div><div class="en">%s</div></section>' %
                   (i, esc(sec['h_ar']), esc(sec['h_en']), body_ar, body_en))
    # questions
    q_ar = []
    for j, q in enumerate(ar['mcq'], 1):
        opts = _mcq_opts(q['opts'], q['a'])
        q_ar.append('<details style="margin:0 0 8px;background:rgba(0,0,0,.03);border-radius:10px;padding:10px 12px">'
                    '<summary style="cursor:pointer;font-weight:700">س%d: %s</summary><div style="margin-top:8px;line-height:1.85">%s'
                    '<div style="margin-top:8px;color:#0b6b4f;font-weight:800">الإجابة: %s</div><div>%s</div>%s</div></details>'
                    % (j, esc(q['q']), opts, 'ABCD'[q['a']], esc(q['why']), _whyopt(q, True)))
    for j, q in enumerate(ar['essay'], 1):
        q_ar.append('<details style="margin:0 0 8px;background:rgba(0,0,0,.03);border-radius:10px;padding:10px 12px">'
                    '<summary style="cursor:pointer;font-weight:700">سؤال مقالي %d: %s</summary><div style="margin-top:8px;line-height:1.85">%s</div></details>'
                    % (j, esc(q['q']), ''.join('<p>%s</p>' % esc(p) for p in q['a'])))
    q_en = []
    for j, q in enumerate(en['mcq'], 1):
        opts = _mcq_opts(q['opts'], q['a'])
        q_en.append('<details style="margin:0 0 8px;background:rgba(0,0,0,.03);border-radius:10px;padding:10px 12px">'
                    '<summary style="cursor:pointer;font-weight:700">Q%d: %s</summary><div style="margin-top:8px;line-height:1.85">%s'
                    '<div style="margin-top:8px;color:#0b6b4f;font-weight:800">Answer: %s</div><div>%s</div>%s</div></details>'
                    % (j, esc(q['q']), opts, 'ABCD'[q['a']], esc(q['why']), _whyopt(q, False)))
    for j, q in enumerate(en['essay'], 1):
        q_en.append('<details style="margin:0 0 8px;background:rgba(0,0,0,.03);border-radius:10px;padding:10px 12px">'
                    '<summary style="cursor:pointer;font-weight:700">Essay %d: %s</summary><div style="margin-top:8px;line-height:1.85">%s</div></details>'
                    % (j, esc(q['q']), ''.join('<p>%s</p>' % esc(p) for p in q['a'])))
    out.append(cso.subs_html(slug))
    out.append(cso.source_html(slug))
    out.append('<section class="sec" id="q"><h2><span class="ar">أسئلة الفصل</span><span class="en">Chapter questions</span></h2>'
               '<div class="ar">%s</div><div class="en">%s</div></section>' % (''.join(q_ar), ''.join(q_en)))
    out.append('<div class="printfoot"><span class="ar">إتقان CMA — من إعداد شبكة إتقان — المحاسب: السيد إبراهيم</span>'
               '<span class="en">Itqan CMA — prepared by Itqan Network — Accountant: Elsayed Ibrahim</span></div>')
    return page('%s — إتقان CMA' % ar['title'], ar['sub'], '%s/%s.html' % (SITE, slug), ''.join(out))

def build_topic(path):
    d = json.load(open(path, encoding='utf-8'))
    htmlout = render_topic(d)
    out = os.path.join(ROOT, d['slug'] + '.html')
    open(out, 'w', encoding='utf-8').write(htmlout)
    # PDF
    pdf = os.path.join(ROOT, 'pdfs', d['slug'] + '.pdf')
    os.makedirs(os.path.dirname(pdf), exist_ok=True)
    subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--no-sandbox', '--no-pdf-header-footer',
                    '--virtual-time-budget=6000', '--print-to-pdf=' + pdf, 'file://' + out],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    print('built', out, os.path.getsize(out), 'pdf', os.path.getsize(pdf) if os.path.exists(pdf) else 0)

if __name__ == '__main__':
    import sys
    files = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, 'data', '*.json')))
    for f in files:
        build_topic(f)
