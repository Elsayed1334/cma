#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني الامتحان التجريبي بالوقت لقسم FMAA (٨٠ سؤالًا / ساعتان)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B, fmaa_cso as F
ROOT = os.path.dirname(os.path.abspath(__file__)); SITE = 'https://cma.itqan-ifrs.com'
esc = B.esc

def load():
    qs = []
    for slug in F.ORDER:
        d = json.load(open(os.path.join(ROOT, 'data', slug + '.json'), encoding='utf-8'))
        n, letter, ar, en, pct, areas = F.AREAS[slug]
        for qa, qe in zip(d['ar']['mcq'], d['en']['mcq']):
            qs.append({'area': letter, 'area_ar': ar, 'area_en': en,
                       'q_ar': qa['q'], 'q_en': qe['q'], 'a': qa['a'],
                       'o_ar': qa['opts'], 'o_en': qe['opts'],
                       'why_ar': qa['why'], 'why_en': qe['why']})
    return qs

def build():
    qs = load()
    items = []
    for i, q in enumerate(qs, 1):
        opts = ''.join('<label class="o"><input type="radio" name="q%d" value="%d"> <span class="ar">%s) %s</span><span class="en">%s) %s</span></label>'
                       % (i, k, 'ABCD'[k], esc(q['o_ar'][k]), 'ABCD'[k], esc(q['o_en'][k])) for k in range(4))
        items.append('<div class="q" data-i="%d" data-area="%s"><p class="qn">%d. <span class="ar">%s</span><span class="en">%s</span> '
                     '<span class="tag"><span class="ar">%s</span><span class="en">%s</span></span></p>%s</div>'
                     % (i, q['area'], i, esc(q['q_ar']), esc(q['q_en']), q['area_ar'], q['area_en'], opts))
    bank = json.dumps([{'a': q['a'], 'area': q['area'], 'why_ar': q['why_ar'], 'why_en': q['why_en']} for q in qs], ensure_ascii=False)
    style = ('<style>.q{padding:14px 0;border-bottom:1px solid #e6edf3}.qn{font-weight:700;margin:0 0 6px;line-height:1.8}'
             '.o{display:block;padding:4px 0;cursor:pointer}.tag{font-size:12px;color:#6b7a8d;font-weight:700;border:1px solid #dbe4ee;border-radius:6px;padding:1px 6px}'
             '.bar{position:sticky;top:0;background:#fff;border-bottom:1px solid #e6edf3;padding:10px 0;display:flex;gap:14px;align-items:center;flex-wrap:wrap;z-index:5}'
             '#clock{font-weight:800;font-size:20px;font-variant-numeric:tabular-nums}'
             '.b{font:inherit;font-weight:800;padding:10px 18px;border-radius:10px;border:1px solid #0b6b4f;background:#0b6b4f;color:#fff;cursor:pointer;margin:6px 8px 6px 0}'
             '.res{padding:10px 0;border-bottom:1px solid #eef2f6}</style>')
    body = []
    body.append('<h1><span class="ar">الامتحان التجريبي — FMAA</span><span class="en">Timed mock exam — FMAA</span></h1>')
    body.append('<p class="sub"><span class="ar">٨٠ سؤال اختيار من متعدد في ساعتين، بنفس صيغة امتحان FMAA الرسمي (ساعتان · ٨٠ سؤالًا). الأسئلة مسحوبة من بنك الموقع كله موزعة على الأقسام الخمسة، والتصحيح آلي مع تفسير كل إجابة.</span>'
                '<span class="en">80 multiple-choice questions in two hours, matching the official FMAA format (two hours, 80 questions). Questions come from the whole site bank across the five areas, marked automatically with an explanation for every answer.</span></p>')
    body.append('<p class="fine"><span class="ar">الوقت يبدأ أول ما تضغط «ابدأ»، ومفيش إيقاف مؤقت. IMA تعلن النتيجة نجاحًا أو رسوبًا؛ النسبة هنا للتدريب فقط، و٧٠٪ أو أكثر مؤشر مطمئن قبل الموعد.</span>'
                '<span class="en">The clock starts when you press start, with no pause. IMA reports a pass or fail; the percentage here is for practice only, and 70% or more is a reassuring sign before the date.</span></p>')
    body.append('<p><button class="b" id="start"><span class="ar">ابدأ الامتحان</span><span class="en">Start the exam</span></button></p>')
    body.append('<div class="bar"><span id="clock">02:00:00</span><span id="prog"></span>'
                '<button class="b" id="submit" style="margin-inline-start:auto"><span class="ar">سلّم واعرض النتيجة</span><span class="en">Submit and see the result</span></button></div>')
    body.append(style + '<section class="sec" id="qs">%s</section><section class="sec" id="out"></section>' % ''.join(items))
    body.append('<script>var BANK=%s;</script>' % bank)
    body.append('''<script>
(function(){
  var started=false, left=120*60, t=null;
  var clock=document.getElementById('clock'), prog=document.getElementById('prog'), out=document.getElementById('out');
  function fmt(s){var h=Math.floor(s/3600),m=Math.floor((s%3600)/60),x=s%60;function p(n){return (n<10?'0':'')+n}return p(h)+':'+p(m)+':'+p(x);}
  function count(){var n=0;BANK.forEach(function(_,i){if(document.querySelector('input[name="q'+(i+1)+'"]:checked'))n++;});return n;}
  function tick(){left--;clock.textContent=fmt(Math.max(0,left));if(left<=0){clearInterval(t);grade();}}
  function start(){if(started)return;started=true;t=setInterval(tick,1000);prog.textContent='';}
  document.getElementById('start').addEventListener('click',start);
  document.addEventListener('change',function(){if(started)prog.textContent=count()+' / '+BANK.length;});
  function grade(){
    clearInterval(t);
    var right=0, per={}, tot={};
    BANK.forEach(function(q,i){
      tot[q.area]=(tot[q.area]||0)+1;
      var el=document.querySelector('input[name="q'+(i+1)+'"]:checked');
      var ok=el && (+el.value===q.a);
      if(ok){right++;per[q.area]=(per[q.area]||0)+1;}
      var box=document.querySelector('.q[data-i="'+(i+1)+'"]');
      if(box && !ok){
        var div=document.createElement('div'); div.className='res';
        div.innerHTML='<b>'+(i+1)+'.</b> <span class="ar">الصحيح: '+'ABCD'[q.a]+') '+(q.why_ar||'')+'</span><span class="en">Correct: '+'ABCD'[q.a]+') '+(q.why_en||'')+'</span>';
        box.appendChild(div);
      }
    });
    var pct=Math.round(right*100/BANK.length);
    var rows=Object.keys(tot).sort().map(function(k){return '<li>'+k+': '+(per[k]||0)+' / '+tot[k]+'</li>';}).join('');
    out.innerHTML='<h2><span class="ar">النتيجة</span><span class="en">Result</span></h2><p style="font-size:20px;font-weight:800">'+right+' / '+BANK.length+' — '+pct+'%</p><ul>'+rows+'</ul><p class="fine"><span class="ar">الإجابات الصحيحة والتفسير ظهرت تحت كل سؤال أخطأت فيه.</span><span class="en">The correct answer and explanation now appear under every question you missed.</span></p>';
    out.scrollIntoView();
  }
  document.getElementById('submit').addEventListener('click',grade);
})();
</script>''')
    html = B.page('امتحان FMAA التجريبي — إتقان CMA', 'امتحان FMAA تجريبي بالوقت: ٨٠ سؤالًا في ساعتين بتصحيح آلي وتفسير كل إجابة.',
                  SITE + '/fmaa-exam.html', ''.join(body))
    open(os.path.join(ROOT, 'fmaa-exam.html'), 'w', encoding='utf-8').write(html)
    print('built fmaa-exam.html', len(html), 'questions', len(qs))

if __name__ == '__main__':
    build()
