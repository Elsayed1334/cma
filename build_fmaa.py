#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني صفحات قسم FMAA داخل موقع إتقان CMA."""
import json, os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B
import fmaa_cso as F

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cma.itqan-ifrs.com'
esc = B.esc

def render_area(d):
    out = []
    slug = d['slug']; ar, en = d['ar'], d['en']
    out.append('<div class="crumb"><span class="ar">%s</span><span class="en">%s</span></div>' % (esc(d['crumb_ar']), esc(d['crumb_en'])))
    out.append('<h1><span class="ar">%s</span><span class="en">%s</span></h1>' % (esc(ar['title']), esc(en['title'])))
    out.append('<p class="sub"><span class="ar">%s</span><span class="en">%s</span></p>' % (esc(ar['sub']), esc(en['sub'])))
    nsec = len(d['sections'])
    out.append('<div class="chips">' + ''.join(
        '<a class="chip" href="%s"><span class="ar">%s</span><span class="en">%s</span></a>' % ('#s%d' % i if i <= nsec else '#q', esc(a), esc(e))
        for i, (a, e) in enumerate(d['chips'], 1)) +
        '<a class="chip" href="pdfs/%s.pdf" target="_blank" rel="noopener"><span class="ar">تحميل PDF</span><span class="en">Download PDF</span></a></div>' % slug)
    out.append('<section class="sec"><h2><span class="ar">شجرة الفهم</span><span class="en">Understanding tree</span></h2>'
               '<div class="ar">%s</div><div class="en">%s</div></section>' %
               (B.block({'type':'tree','items':ar['tree']},'ar'), B.block({'type':'tree','items':en['tree']},'en')))
    for i, sec in enumerate(d['sections'], 1):
        out.append('<section class="sec" id="s%d"><h2><span class="ar">%s</span><span class="en">%s</span></h2>'
                   '<div class="ar">%s</div><div class="en">%s</div></section>' %
                   (i, esc(sec['h_ar']), esc(sec['h_en']),
                    ''.join(B.block(b,'ar') for b in sec['ar']), ''.join(B.block(b,'en') for b in sec['en'])))
    q_ar, q_en = [], []
    for j, q in enumerate(ar['mcq'], 1):
        q_ar.append('<details style="margin:0 0 8px;background:rgba(0,0,0,.03);border-radius:10px;padding:10px 12px">'
                    '<summary style="cursor:pointer;font-weight:700">س%d: %s</summary><div style="margin-top:8px;line-height:1.85">%s'
                    '<div style="margin-top:8px;color:#0b6b4f;font-weight:800">الإجابة: %s</div><div>%s</div>%s</div></details>'
                    % (j, esc(q['q']), B._mcq_opts(q['opts'], q['a']), 'ABCD'[q['a']], esc(q['why']), B._whyopt(q, True)))
    for j, q in enumerate(ar.get('essay', []), 1):
        q_ar.append('<details style="margin:0 0 8px;background:rgba(0,0,0,.03);border-radius:10px;padding:10px 12px">'
                    '<summary style="cursor:pointer;font-weight:700">سؤال مقالي %d: %s</summary><div style="margin-top:8px;line-height:1.85">%s</div></details>'
                    % (j, esc(q['q']), ''.join('<p>%s</p>' % esc(p) for p in q['a'])))
    for j, q in enumerate(en['mcq'], 1):
        q_en.append('<details style="margin:0 0 8px;background:rgba(0,0,0,.03);border-radius:10px;padding:10px 12px">'
                    '<summary style="cursor:pointer;font-weight:700">Q%d: %s</summary><div style="margin-top:8px;line-height:1.85">%s'
                    '<div style="margin-top:8px;color:#0b6b4f;font-weight:800">Answer: %s</div><div>%s</div>%s</div></details>'
                    % (j, esc(q['q']), B._mcq_opts(q['opts'], q['a']), 'ABCD'[q['a']], esc(q['why']), B._whyopt(q, False)))
    for j, q in enumerate(en.get('essay', []), 1):
        q_en.append('<details style="margin:0 0 8px;background:rgba(0,0,0,.03);border-radius:10px;padding:10px 12px">'
                    '<summary style="cursor:pointer;font-weight:700">Essay %d: %s</summary><div style="margin-top:8px;line-height:1.85">%s</div></details>'
                    % (j, esc(q['q']), ''.join('<p>%s</p>' % esc(p) for p in q['a'])))
    out.append(F.subs_html(slug))
    out.append(F.source_html(slug))
    out.append('<section class="sec" id="q"><h2><span class="ar">أسئلة الفصل</span><span class="en">Chapter questions</span></h2>'
               '<div class="ar">%s</div><div class="en">%s</div></section>' % (''.join(q_ar), ''.join(q_en)))
    out.append('<div class="printfoot"><span class="ar">إتقان CMA — قسم FMAA — من إعداد شبكة إتقان — المحاسب: السيد إبراهيم</span>'
               '<span class="en">Itqan CMA — FMAA section — prepared by Itqan Network — Accountant: Elsayed Ibrahim</span></div>')
    return B.page('%s — FMAA — إتقان CMA' % ar['title'], ar['sub'], '%s/%s.html' % (SITE, slug), ''.join(out))

def build_area(path):
    d = json.load(open(path, encoding='utf-8'))
    out = os.path.join(ROOT, d['slug'] + '.html')
    open(out, 'w', encoding='utf-8').write(render_area(d))
    pdf = os.path.join(ROOT, 'pdfs', d['slug'] + '.pdf')
    os.makedirs(os.path.dirname(pdf), exist_ok=True)
    subprocess.run(['google-chrome','--headless','--disable-gpu','--no-sandbox','--no-pdf-header-footer',
                    '--virtual-time-budget=6000','--print-to-pdf='+pdf,'file://'+out],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    print('built', out, os.path.getsize(out), 'pdf', os.path.getsize(pdf) if os.path.exists(pdf) else 0)

if __name__ == '__main__':
    files = sys.argv[1:] or sorted(f for f in os.listdir(os.path.join(ROOT,'data')) if f.startswith('fmaa-'))
    for f in files:
        build_area(f if os.path.isabs(f) else os.path.join(ROOT,'data',f))

def gen_landing():
    import fmaa_cso as F
    cards = []
    for slug in F.ORDER:
        n, letter, ar, en, pct, areas = F.AREAS[slug]
        subs = sum(len(a[2]) for a in areas)
        cards.append('<a class="card" href="%s.html"><b><span class="ar">%s. %s</span><span class="en">%s. %s</span></b>'
                     '<span><span class="ar">%s٪ من الامتحان · %s موضوعًا رسميًا · %s بندًا فرعيًا</span>'
                     '<span class="en">%d%% of the exam · %d official areas · %d sub-items</span></span></a>'
                     % (slug, letter, ar, letter, en, F.ar_num(pct), F.ar_num(len(areas)), F.ar_num(subs), pct, len(areas), subs))
    body = []
    body.append('<h1><span class="ar">FMAA — أساس المحاسبة والإدارة المالية</span><span class="en">FMAA — the foundation in accounting and finance</span></h1>')
    body.append('<p class="sub"><span class="ar">قسم كامل داخل إتقان CMA لشهادة <b>FMAA</b> من IMA: شرح عربي وإنجليزي لكل بند رسمي، أمثلة بالأرقام، أسئلة مشروحة، امتحان تجريبي بالوقت، وPDF لكل بند.</span>'
                '<span class="en">A full section inside Itqan CMA for the IMA <b>FMAA</b>: Arabic and English explanations of every official item, worked numbers, explained questions, a timed mock and a PDF per chapter.</span></p>')

    body.append('<section class="sec" id="what"><h2><span class="ar">ما هي FMAA؟</span><span class="en">What is FMAA?</span></h2>'
      '<p><span class="ar">FMAA اختصار <b>Financial and Managerial Accounting Associate</b>، وهي شهادة من <b>IMA</b> — نفس الجهة اللي بتمنح CMA — لمستوى الأساس في المحاسبة المالية والإدارية. امتحان واحد، بلا شروط مسبقة ولا خبرة عملية، واختبار مستمر للنسخة الإنجليزية على مدار السنة. الهدف منها إثبات أنك تعرف الأساس المحاسبي والمالي قبل ما تدخل سوق العمل أو قبل ما تبدأ CMA.</span>'
      '<span class="en">FMAA stands for <b>Financial and Managerial Accounting Associate</b>, an <b>IMA</b> credential — the body behind the CMA — at the foundational level of financial and managerial accounting. One exam, no prerequisites and no experience requirement, with continuous testing for the English version. It proves you know the accounting and finance basics before entering the job market or starting the CMA.</span></p>'
      '<div class="tw"><table><thead><tr><th><span class="ar">البند</span><span class="en">Item</span></th><th><span class="ar">التفصيل الرسمي</span><span class="en">Official detail</span></th></tr></thead><tbody>'
      '<tr><td><span class="ar">عدد الامتحانات</span><span class="en">Exams</span></td><td><span class="ar">امتحان واحد</span><span class="en">One exam</span></td></tr>'
      '<tr><td><span class="ar">المدة وعدد الأسئلة</span><span class="en">Length and questions</span></td><td><span class="ar">ساعتان · ٨٠ سؤال اختيار من متعدد (بعضها تجريبي لا يُحتسب في الدرجة)</span><span class="en">Two hours · 80 multiple-choice questions (a few are pretest items and do not count)</span></td></tr>'
      '<tr><td><span class="ar">الشروط المسبقة</span><span class="en">Prerequisites</span></td><td><span class="ar">لا شيء: لا درجة جامعية ولا خبرة عملية</span><span class="en">None: no degree and no experience required</span></td></tr>'
      '<tr><td><span class="ar">مستوى التغطية</span><span class="en">Coverage levels</span></td><td><span class="ar">المستويان A وB (معرفة وفهم وتطبيق)</span><span class="en">Levels A and B (knowledge, comprehension, application)</span></td></tr>'
      '<tr><td><span class="ar">مكان الامتحان</span><span class="en">Where</span></td><td><span class="ar">حاسوبي في مراكز Prometric حول العالم</span><span class="en">Computer-based at Prometric centres worldwide</span></td></tr>'
      '<tr><td><span class="ar">المواعيد</span><span class="en">Scheduling</span></td><td><span class="ar">اختبار مستمر للنسخة الإنجليزية، ولازم تمتحن خلال ٦ أشهر من التسجيل. النسخة العربية تُقدَّم في نوافذ محددة</span><span class="en">Continuous testing in English, and you must sit within six months of registering. The Arabic version runs in specific windows</span></td></tr>'
      '<tr><td><span class="ar">المذاكرة الموصى بها</span><span class="en">Recommended study</span></td><td><span class="ar">نحو ٥٠ ساعة</span><span class="en">About 50 hours</span></td></tr>'
      '<tr><td><span class="ar">رسوم الامتحان</span><span class="en">Exam fee</span></td><td><span class="ar">٢٩٩ دولارًا للنسخة الإنجليزية (السعر المعلن على IMA، ويُتحقق منه قبل الشراء)</span><span class="en">$299 for the English exam (the price published by IMA; verify it before purchase)</span></td></tr>'
      '<tr><td><span class="ar">التجديد السنوي</span><span class="en">Annual renewal</span></td><td><span class="ar">٤٩ دولارًا + ١٥ ساعة تعليم مهني مستمر سنويًا</span><span class="en">$49 plus 15 CPE hours a year</span></td></tr>'
      '</tbody></table></div>'
      '<p class="fine"><span class="ar">الأرقام دي من صفحات IMA الرسمية، والمصادر في آخر الصفحة. راجعها قبل التسجيل لأن الرسوم والمواعيد بتتغير.</span>'
      '<span class="en">These figures come from IMA official pages, listed at the end of this page. Check them before registering, since fees and windows change.</span></p></section>')

    body.append('<section class="sec" id="who"><h2><span class="ar">لمن تناسب؟</span><span class="en">Who is it for?</span></h2>'
      '<ul><li><span class="ar">طالب محاسبة أو إدارة أعمال عايز شهادة مهنية قبل التخرج.</span><span class="en">An accounting or business student who wants a professional credential before graduating.</span></li>'
      '<li><span class="ar">محاسب مبتدئ في أول سنتين، عايز يثبت الأساس لأصحاب العمل.</span><span class="en">A junior accountant in the first two years, proving the fundamentals to employers.</span></li>'
      '<li><span class="ar">غير محاسب (مبيعات، عمليات، تقنية) بيحتاج يفهم القوائم والتكلفة والموازنة.</span><span class="en">A non-accountant in sales, operations or technology who needs to read statements, cost and budgets.</span></li>'
      '<li><span class="ar">أي حد ناوي CMA لكن حابب يبني الأساس الأول بخطوة أصغر.</span><span class="en">Anyone aiming at the CMA who wants to build the base first with a smaller step.</span></li></ul>'
      '<p><span class="ar">والعكس صحيح: لو عندك خبرة سنوات في المحاسبة أو بتستهدف وظيفة محاسب إداري أو مالي متقدم، FMAA مش هتضيف لك كثير — CMA هي المسار.</span>'
      '<span class="en">The reverse also holds: with years of accounting experience, or a target of a senior management or financial accounting role, FMAA adds little and the CMA is the route.</span></p></section>')

    body.append('<section class="sec" id="vs"><h2><span class="ar">FMAA مقابل CMA</span><span class="en">FMAA versus CMA</span></h2>'
      '<div class="tw"><table><thead><tr><th><span class="ar">الوجه</span><span class="en">Point</span></th><th>FMAA</th><th>CMA</th></tr></thead><tbody>'
      '<tr><td><span class="ar">المستوى</span><span class="en">Level</span></td><td><span class="ar">أساسي (A وB)</span><span class="en">Foundational (A and B)</span></td><td><span class="ar">متقدم (C) — إدارة وتقارير وقرارات</span><span class="en">Advanced (C): management, reporting, decisions</span></td></tr>'
      '<tr><td><span class="ar">عدد الامتحانات</span><span class="en">Exams</span></td><td><span class="ar">امتحان واحد</span><span class="en">One</span></td><td><span class="ar">جزءان (١ و٢) بأي ترتيب</span><span class="en">Two parts, in any order</span></td></tr>'
      '<tr><td><span class="ar">مدة الامتحان</span><span class="en">Length</span></td><td><span class="ar">ساعتان · ٨٠ سؤالًا</span><span class="en">Two hours, 80 questions</span></td><td><span class="ar">٤ ساعات لكل جزء (١٠٠ سؤال + CBQ)</span><span class="en">Four hours per part (100 questions plus a CBQ set)</span></td></tr>'
      '<tr><td><span class="ar">الشروط</span><span class="en">Requirements</span></td><td><span class="ar">بلا شروط</span><span class="en">None</span></td><td><span class="ar">عضوية IMA + درجة جامعية + سنتان خبرة عملية</span><span class="en">IMA membership, a bachelor degree and two years of relevant experience</span></td></tr>'
      '<tr><td><span class="ar">مدة الإنجاز</span><span class="en">Completion window</span></td><td><span class="ar">امتحن خلال ٦ أشهر من التسجيل</span><span class="en">Sit within six months of registering</span></td><td><span class="ar">٣ سنوات لاجتياز الجزئين و٧ سنوات لاستكمال التعليم والخبرة</span><span class="en">Three years to pass both parts and seven years for the education and experience requirements</span></td></tr>'
      '<tr><td><span class="ar">التجديد</span><span class="en">Renewal</span></td><td><span class="ar">٤٩ دولارًا + ١٥ ساعة CPE سنويًا</span><span class="en">$49 plus 15 CPE hours a year</span></td><td><span class="ar">رسم سنوي + ٣٠ ساعة CPE سنويًا منها ساعتان أخلاقيات</span><span class="en">Annual fee plus 30 CPE hours a year, including two in ethics</span></td></tr>'
      '<tr><td><span class="ar">الاستخدام</span><span class="en">Use</span></td><td><span class="ar">إثبات الأساس، مدخل للسوق</span><span class="en">Proving the base, entry to the market</span></td><td><span class="ar">وظائف محاسبية وإدارية متقدمة ومسار مهني طويل</span><span class="en">Senior accounting and management roles, a long career track</span></td></tr>'
      '</tbody></table></div></section>')

    body.append('<section class="sec" id="areas"><h2><span class="ar">المحتوى الخمسة بالأوزان الرسمية</span><span class="en">The five areas and their official weights</span></h2>'
      '<div class="cards">%s</div>'
      '<p><span class="ar">كل صفحة فيها: شرح كامل، شجرة فهم، مثال رقمي محلول، نقاط للحفظ، ملخص، جدول معادلات، أسئلة مشروحة، وPDF للطباعة.</span>'
      '<span class="en">Each page carries a full explanation, a concept tree, a worked numeric example, key points, a summary, an equations table, explained questions and a printable PDF.</span></p></section>' % ''.join(cards))

    body.append('<section class="sec" id="how"><h2><span class="ar">كيف تسجل وتمتحن</span><span class="en">How to register and sit</span></h2>'
      '<ol><li><span class="ar">افتح حسابك على IMA واشترِ امتحان FMAA (النسخة الإنجليزية ٢٩٩ دولارًا حسب السعر المعلن).</span><span class="en">Open your IMA account and buy the FMAA exam (the English version at the published $299).</span></li>'
      '<li><span class="ar">هيوصلك بريد بتعليمات الجدولة، فاحجز موعدك على موقع Prometric — ولازم تمتحن خلال ٦ أشهر من التسجيل.</span><span class="en">You receive scheduling instructions by email, so book at Prometric, and sit within six months of registering.</span></li>'
      '<li><span class="ar">ذاكر بالأقسام الخمسة على الموقع ده (نحو ٥٠ ساعة موصى بها)، واختبر نفسك في المحاكي بالوقت قبل الموعد.</span><span class="en">Study the five areas on this site (about 50 recommended hours) and test yourself in the timed mock before the date.</span></li>'
      '<li><span class="ar">يوم الامتحان: ساعتان و٨٠ سؤالًا، آلة حاسبة وورقة فقط. النتيجة تُرسل من IMA بعد الامتحان.</span><span class="en">Exam day: two hours and 80 questions, a calculator and paper only. IMA sends the result after the exam.</span></li>'
      '<li><span class="ar">بعد الاجتياز: حافظ على الشهادة بدفع ٤٩ دولارًا و١٥ ساعة CPE سنويًا.</span><span class="en">After passing, keep the credential with the $49 renewal and 15 CPE hours a year.</span></li></ol></section>')

    body.append('<section class="sec" id="path"><h2><span class="ar">المسار من FMAA إلى CMA</span><span class="en">The path from FMAA to CMA</span></h2>'
      '<p><span class="ar">FMAA تغطي الأساس اللي CMA بتبنيه عليه: القوائم والنسب والموازنة والتكلفة والأخلاقيات. وبعدها CMA تضيف المستوى المتقدم — إدارة الأداء، التخطيط الاستراتيجي، قرارات الاستثمار، إدارة المخاطر، والأخلاقيات بعمق أكبر. والانتقال المنطقي: FMAA أثناء الدراسة أو أول سنة عمل، ثم عضوية IMA والتسجيل في CMA لما تكتمل الدرجة الجامعية والخبرة.</span>'
      '<span class="en">FMAA covers the base the CMA builds on: statements, ratios, budgeting, cost and ethics. The CMA then adds the advanced level: performance management, strategic planning, investment decisions, risk management and deeper ethics. The natural sequence is FMAA during study or the first working year, then IMA membership and CMA enrolment once the degree and experience are in place.</span></p>'
      '<p><span class="ar">وعلى الموقع ده: أقسام CMA كاملة (٤١ موضوعًا) جاهزة لما توصل للمرحلة دي.</span>'
      '<span class="en">On this site the full CMA sections (41 topics) are ready for that stage.</span></p>'
      '<p><a class="card" href="part1.html" style="display:inline-block"><b><span class="ar">الجزء الأول من CMA</span><span class="en">CMA Part 1</span></b></a> '
      '<a class="card" href="part2.html" style="display:inline-block"><b><span class="ar">الجزء الثاني من CMA</span><span class="en">CMA Part 2</span></b></a></p></section>')

    track_labels = ''.join('<label style="display:block;margin:6px 0"><input type="checkbox" data-i="%d"> <span class="ar">%s. %s (%s٪)</span><span class="en">%s. %s (%d%%)</span></label>'
                % (i, F.AREAS[sl][1], F.AREAS[sl][2], F.ar_num(F.AREAS[sl][4]), F.AREAS[sl][1], F.AREAS[sl][3], F.AREAS[sl][4])
                for i, sl in enumerate(F.ORDER))
    track_js = """<script>(function(){var K="fmaa-progress";var boxes=document.querySelectorAll("#fmaaTrack input");function p(){var d=0;boxes.forEach(function(b){if(b.checked)d++});var v=boxes.length?Math.round(d*100/boxes.length):0;var el=document.getElementById("fmaaPct");if(el)el.textContent=(document.documentElement.lang==="en"?v+"%":String(v).replace(/[0-9]/g,function(x){return "\u0660\u0661\u0662\u0663\u0664\u0665\u0666\u0667\u0668\u0669"[x]})+"\u066a");}try{var s=JSON.parse(localStorage.getItem(K)||"[]");boxes.forEach(function(b,i){b.checked=s.indexOf(i)>-1});}catch(e){}boxes.forEach(function(b,i){b.addEventListener("change",function(){var a=[];boxes.forEach(function(x,j){if(x.checked)a.push(j)});try{localStorage.setItem(K,JSON.stringify(a))}catch(e){}p();});});p();})();</script>"""
    body.append('<section class="sec" id="track"><h2><span class="ar">تتبّع تقدمك</span><span class="en">Track your progress</span></h2>'
      '<p><span class="ar">علّم على كل بند خلصته؛ الحالة تُحفظ في المتصفح على جهازك ولا تُرسل لأي مكان.</span>'
      '<span class="en">Tick each area you finish; the state is saved in your browser on this device and is not sent anywhere.</span></p>'
      '<div id="fmaaTrack">' + track_labels + '</div>'
      '<p style="margin-top:10px"><b><span class="ar">التقدم: </span><span class="en">Progress: </span><span id="fmaaPct">٠٪</span></b></p>'
      '<p><a class="card" href="fmaa-exam.html" style="display:inline-block"><b><span class="ar">الامتحان التجريبي بالوقت — ٨٠ سؤالًا في ساعتين</span><span class="en">Timed mock — 80 questions in two hours</span></b></a></p>'
      + track_js + '</section>')

    body.append('<section class="sec" id="src"><h2><span class="ar">المصادر الرسمية</span><span class="en">Official sources</span></h2>'
      '<ul><li><a href="https://www.imaglobal.org/certifications/fmaa" target="_blank" rel="noopener">IMA — FMAA certification page</a></li>'
      '<li><a href="%s" target="_blank" rel="noopener">IMA — FMAA Content Specification Outlines (effective 1 March 2024)</a></li>'
      '<li><a href="https://www.imaglobal.org/certifications/fmaa/how-to" target="_blank" rel="noopener">IMA — How to earn the FMAA (study hours, scheduling, renewal)</a></li>'
      '<li><a href="https://www.imaglobal.org/products/fmaa-exam-english" target="_blank" rel="noopener">IMA — FMAA exam, English version (fee)</a></li>'
      '<li><a href="https://www.imaglobal.org/certifications/cma/how-to" target="_blank" rel="noopener">IMA — CMA requirements (for the comparison)</a></li>'
      '<li><a href="https://imanet.my.site.com/s/article/What-is-required-to-keep-my-CMA-active-and-in-good-standing" target="_blank" rel="noopener">IMA — CMA maintenance: 30 CPE hours a year</a></li></ul>'
      '<p class="fine"><span class="ar">المحتوى على الموقع ده من تأليفنا ومبني على المنهج الرسمي، وليس منقولًا من أي جهة تحضير.</span>'
      '<span class="en">The content here is written for this site from the official outline and is not copied from any prep provider.</span></p></section>' % F.CSO_URL)

    return B.page('FMAA — إتقان CMA', 'قسم FMAA داخل إتقان CMA: شرح عربي وإنجليزي للمناهج الخمسة الرسمية، أمثلة بالأرقام، أسئلة مشروحة، امتحان تجريبي بالوقت، وPDF لكل بند.',
                  SITE + '/fmaa.html', ''.join(body))
