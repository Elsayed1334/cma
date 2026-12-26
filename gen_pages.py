# -*- coding: utf-8 -*-
import os, sys, html, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B
from topics import PARTS

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cma.itqan-ifrs.com'

def esc(t): return html.escape(str(t), quote=False)

def ard(x):
    return str(x).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))

# ---- مطابقة المنهج الرسمي (IMA Content Specification Outlines, effective 1 Sept 2024) ----
CSO_URL = 'https://www.imaglobal.org/assets/static/cma-content-specification-outlines-2024.Cr1Ox4aS.pdf'
OFFICIAL = {
 1: {
  'A': [('Financial statements', 'القوائم المالية', ['p1-01']),
        ('Recognition, measurement, and valuation', 'الاعتراف والقياس والتقييم', ['p1-02'])],
  'B': [('Strategic planning', 'التخطيط الاستراتيجي', ['p1-03']),
        ('Budgeting concepts', 'مفاهيم الموازنة', ['p1-04']),
        ('Forecasting techniques', 'أساليب التنبؤ', ['p1-05']),
        ('Budgeting methodologies', 'منهجيات الموازنة', ['p1-06']),
        ('Annual profit plan and supporting schedules', 'خطة الربح السنوية والجداول المساندة', ['p1-07']),
        ('Top-level planning and analysis', 'التخطيط والتحليل على المستوى الأعلى', ['p1-08'])],
  'C': [('Cost and variance measures', 'التكلفة وقياسات الانحراف', ['p1-09']),
        ('Responsibility centers and reporting segments', 'مراكز المسؤولية وقطاعات التقارير', ['p1-10']),
        ('Performance measures', 'مقاييس الأداء', ['p1-11'])],
  'D': [('Measurement concepts', 'مفاهيم القياس', ['p1-12']),
        ('Costing systems', 'أنظمة التكلفة', ['p1-13']),
        ('Overhead costs', 'التكاليف غير المباشرة', ['p1-14']),
        ('Supply chain management', 'إدارة سلسلة التوريد', ['p1-15']),
        ('Business process improvement', 'تحسين العمليات', ['p1-16'])],
  'E': [('Governance, risk, and compliance', 'الحوكمة والمخاطر والامتثال', ['p1-17']),
        ('System controls and security measures', 'رقابة الأنظمة وأمن المعلومات', ['p1-18'])],
  'F': [('Information systems', 'نظم المعلومات', ['p1-19']),
        ('Data governance', 'حوكمة البيانات', ['p1-20']),
        ('Technology-enabled finance transformation', 'التحول التقني لوظيفة التمويل', ['p1-21']),
        ('Data analytics', 'تحليلات البيانات', ['p1-22'])],
 },
 2: {
  'A': [('Comparative financial statement analysis', 'التحليل المقارن للقوائم المالية', ['p2-01']),
        ('Financial ratios', 'النسب المالية', ['p2-02']),
        ('Profitability analysis', 'تحليل الربحية', ['p2-03']),
        ('Special issues', 'قضايا خاصة', ['p2-04'])],
  'B': [('Financial risk and return', 'المخاطر والعائد', ['p2-05']),
        ('Long-term financial management', 'الإدارة المالية طويلة الأجل وتكلفة رأس المال (والاندماج والاستحواذ)', ['p2-06', 'p2-09']),
        ('Raising capital', 'جمع رأس المال', ['p2-07']),
        ('Working capital management', 'إدارة رأس المال العامل', ['p2-08']),
        ('International finance', 'التمويل الدولي', ['p2-10'])],
  'C': [('Cost/volume/profit analysis', 'تحليل التكلفة والحجم والربح', ['p2-11']),
        ('Marginal analysis', 'التحليل الحدّي', ['p2-12']),
        ('Pricing', 'التسعير', ['p2-13'])],
  'D': [('Enterprise risk', 'مخاطر المؤسسة', ['p2-14'])],
  'E': [('Capital budgeting process', 'عملية إعداد الموازنة الرأسمالية', ['p2-15']),
        ('Capital investment analysis methods', 'أساليب تحليل الاستثمار', ['p2-16'])],
  'F': [('Business ethics', 'أخلاقيات الأعمال', ['p2-17']),
        ('Ethical considerations for management accounting and financial management professionals', 'الأخلاقيات للممارس المحاسبي والمالي', ['p2-18']),
        ('Ethical considerations for the organization', 'الأخلاقيات على مستوى المنظمة', ['p2-19'])],
 },
}
TITLES = {}


def published(slug): return os.path.exists(os.path.join(ROOT, slug + '.html'))

def card(ar, en, href, note_ar='', note_en=''):
    return ('<a class="card" href="%s"><b><span class="ar">%s</span><span class="en">%s</span></b>'
            '<span><span class="ar">%s</span><span class="en">%s</span></span></a>') % (
            href, esc(ar), esc(en), esc(note_ar), esc(note_en))

# ---------- index ----------
def gen_index():
    total = sum(len(s['topics']) for p in PARTS for s in p['sections'])
    pub = sum(1 for p in PARTS for s in p['sections'] for t in s['topics'] if published(t[0]))
    body = []
    body.append('<h1><span class="ar">إتقان CMA — شهادة الإدارة المحاسبية بالعربي</span><span class="en">Itqan CMA — the CMA credential, explained properly</span></h1>')
    body.append('<p class="sub"><span class="ar">شرح مفصّل لكل موضوع في الجزئين، أمثلة رقمية كاملة بالقيود، أسئلة بإجابات مشروحة، معادلات، وملخص لكل موضوع، وملف PDF للتحميل. مبني على المحتوى الرسمي لامتحان CMA، وليس منقولًا من كتب محمية الحقوق.</span>'
                '<span class="en">Detailed coverage of every topic in both parts, full worked examples with journal entries, questions with explained answers, formulas, a summary per topic and a downloadable PDF. Built on the official CMA content outline; no copyrighted textbooks reproduced.</span></p>')
    body.append('<div class="chips"><a class="chip" href="part1.html"><span class="ar">ابدأ الجزء الأول</span><span class="en">Start Part 1</span></a>'
                '<a class="chip" href="part2.html"><span class="ar">ابدأ الجزء الثاني</span><span class="en">Start Part 2</span></a>'
                '<a class="chip" href="plan.html"><span class="ar">خطة مذاكرة ١٢ أسبوعًا</span><span class="en">12-week study plan</span></a>'
                '<a class="chip" href="exams.html"><span class="ar">الامتحانات الكاملة</span><span class="en">Full exams</span></a>'
                '<a class="chip" href="registration.html"><span class="ar">التسجيل والرسوم</span><span class="en">Registration and fees</span></a>'
                '<a class="chip" href="formulas.html"><span class="ar">كل المعادلات</span><span class="en">All formulas</span></a>'
                '<a class="chip" href="simulator.html"><span class="ar">محاكي الامتحان بالوقت</span><span class="en">Timed exam simulator</span></a></div>')
    body.append('<section class="sec"><h2><span class="ar">الجزئان</span><span class="en">The two parts</span></h2><div class="grid">')
    for p in PARTS:
        nt = len([t for s in p['sections'] for t in s['topics']])
        npub = len([t for s in p['sections'] for t in s['topics'] if published(t[0])])
        body.append(card('الجزء %d' % p['n'], 'Part %d' % p['n'], 'part%d.html' % p['n'],
                         p['ar'].split(': ', 1)[1], p['en'].split(': ', 1)[1]))
    if pub == total:
        body.append('</div><p class="fine"><span class="ar">%s موضوعًا في المنهج، وكلهم منشورين الآن: صفحة كاملة وملف PDF لكل موضوع.</span><span class="en">%s topics in the outline, all published now: a full page and a PDF for every topic.</span></p></section>' % (ard(total), ard(total)))
    else:
        body.append('</div><p class="fine"><span class="ar">%s موضوعًا في المنهج · %s منشور حتى الآن، والباقي بيتنزّل على دفعات.</span><span class="en">%s topics in the outline · %s published so far, the rest arriving in batches.</span></p></section>' % (ard(total), ard(pub), ard(total), ard(pub)))
    body.append('<section class="sec"><h2><span class="ar">كل موضوع فيه إيه</span><span class="en">What every topic contains</span></h2><div class="grid">')
    for a, e, d_ar, d_en in [
        ('شجرة الفهم', 'Understanding tree', 'خريطة الموضوع كاملة قبل أي تفصيل', 'The whole topic mapped before the detail'),
        ('الفكرة ببساطة', 'The idea', 'لماذا يهم الموضوع ومن أين يبدأ الحل', 'Why it matters and where the solution starts'),
        ('التفاصيل بند بند', 'Detail by detail', 'كل بند في المنهج مشروح ومربوط بالمعيار', 'Every outline item explained'),
        ('الإفصاح والعرض', 'Disclosure', 'ما يُعرض وما يُفصح عنه وكيف يُستخدم إداريًا', 'What is presented and how managers use it'),
        ('مثال رقمي موسّع', 'Worked example', 'أرقام كاملة بقيود وجداول ومصفوفات', 'Full numbers with entries and schedules'),
        ('نقاط للحفظ وأخطاء', 'Memory and mistakes', 'أهم ما يُحفظ وأكثر ما يُخطئ فيه الدارسون', 'What to memorise and where candidates slip'),
        ('أسئلة بإجابات', 'Questions', 'اختيار من متعدد بإجابات مشروحة، وأسئلة مقالية للتدريب', 'Multiple choice with explained answers, plus essay-style practice'),
        ('ملخص ومعادلات وPDF', 'Summary, formulas, PDF', 'ملخص الفصل وقوانينه وملف تحميل', 'Chapter summary, formulas and a download')]:
        body.append(card(a, e, '#', d_ar, d_en))
    body.append('</div></section>')
    body.append('<section class="sec"><h2><span class="ar">بنية الامتحان</span><span class="en">Exam structure</span></h2>'
                '<div class="ar"><ul><li>كل جزء أربع ساعات: ١٠٠ سؤال اختيار من متعدد (٣ ساعات) ثم مجموعتا CBQ (ساعة).</li>'
                '<li>لازم تجيب ٥٠٪ على الأقل في الاختيار من متعدد لفتح قسم CBQ، وما ينفعش ترجع للقسم الأول بعد ما تخرج منه.</li>'
                '<li>الأسئلة المقالية بالإنجليزية اتوقفت في الأمريكتين وأوروبا والشرق الأوسط وآسيا والمحيط الهادئ وأفريقيا، وباقية في الصين وهونج كونج وتايوان واليابان.</li>'
                '<li>النجاح من ٣٦٠ درجة من ٥٠٠ في كل جزء، والدرجات لا تُجمع بين الجزئين.</li>'
                '<li>الدرجات على مستويات: معرفة وفهم وتطبيق وتحليل وتركيب وتقييم، وأغلب مواضيع الجزئين بمستوى C.</li></ul></div>'
                '<div class="en"><ul><li>Each part is four hours: 100 multiple-choice questions (three hours) then two CBQ sets (one hour).</li>'
                '<li>You must score at least 50% on the multiple choice to unlock the CBQ section, and you cannot return to section one once you leave it.</li>'
                '<li>English essays are no longer offered in the Americas, Europe, the Middle East, Asia Pacific or Africa, and remain in mainland China, Hong Kong, Taiwan and Japan.</li>'
                '<li>The passing score is 360 out of 500 per part; scores do not carry between parts.</li>'
                '<li>Coverage levels run from A (knowledge and comprehension) to C (all six skills); most topics in both parts are Level C.</li></ul></div>'
                '<p class="fine"><span class="ar">المصدر: المحتوى الرسمي لامتحان CMA الصادر عن IMA، ساري من ١ سبتمبر ٢٠٢٤.</span>'
                '<span class="en">Source: IMA CMA Content Specification Outlines, effective September 1, 2024.</span></p></section>')
    body.append('<section class="sec"><h2><span class="ar">منهجية المحتوى</span><span class="en">How the content is written</span></h2>'
                '<div class="ar"><p>كل موضوع مكتوب من الصفر: الشرح والأمثلة والأسئلة من تأليفنا، مبنية على بنود المنهج الرسمي وعلى المعرفة المحاسبية المتعارف عليها. لا ننسخ نصوصًا من كتب Wiley أو Gleim أو IMA، ولا نعيد نشر أسئلة امتحانات سابقة. أرقام الأمثلة مصممة لتُحسب بالآلة الحاسبة كما في الامتحان.</p></div>'
                '<div class="en"><p>Every topic is written from scratch: explanations, examples and questions are ours, built on the official outline items and standard accounting knowledge. We do not reproduce text from Wiley, Gleim or IMA materials, and we do not republish past exam questions. The numbers are built to be worked on a calculator, as in the exam.</p></div></section>')
    open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(
        B.page('إتقان CMA — شرح شهادة CMA بالعربي', 'شرح مفصّل لكل مواضيع CMA الجزء الأول والثاني: أمثلة رقمية، أسئلة مشروحة، معادلات، ملخصات وPDF. Free CMA study site.', SITE + '/', ''.join(body)))
    print('index.html')

# ---------- part pages ----------

def gen_coverage(p):
    from topics import PARTS
    n = p['n']
    tmap = {}
    for pp in PARTS:
        for sec in pp['sections']:
            for slug, ta, te in sec['topics']:
                tmap[slug] = (ta, te)
    off = OFFICIAL[n]
    rows = []
    total_areas = 0
    for sec in p['sections']:
        k = sec['k']
        areas = off.get(k, [])
        for i, (area_en, area_ar, slugs) in enumerate(areas):
            total_areas += 1
            links = ' · '.join('<a href="%s.html">%s</a>' % (sl, esc(tmap.get(sl, ('', ''))[0])) for sl in slugs if published(sl))
            first = ('<b>%s. %s</b> — %s٪' % (k, esc(sec['ar']), ard(sec['pct']))) if i == 0 else ''
            rows.append('<tr><td style="white-space:nowrap">%s</td><td><span class="ar">%s</span><span class="en">%s</span></td><td>%s</td></tr>' % (
                first, esc(area_ar), esc(area_en), links))
    out = []
    out.append('<section class="sec"><h2><span class="ar">مطابقة المنهج الرسمي</span><span class="en">Official outline mapping</span></h2>')
    out.append('<p><span class="ar">المنهج الرسمي للجزء %s فيه %s بندًا رئيسيًا بستة أقسام. الجدول يوضح كل بند رسمي وأي موضوع عندنا يغطيه، حتى تتأكد أن لا شيء ناقص ولا شيء من خارج المنهج.</span>'
               '<span class="en">The official outline for Part %s has %s subject areas across six sections. The table maps every official area to the topic that covers it, so nothing is missing and nothing sits outside the outline.</span></p>'
               % (ard(n), ard(total_areas), ard(n), ard(total_areas)))
    out.append('<div class="tw"><table style="min-width:680px"><thead><tr><th><span class="ar">القسم والوزن</span><span class="en">Section and weight</span></th><th><span class="ar">البند الرسمي</span><span class="en">Official subject area</span></th><th><span class="ar">موضوعنا</span><span class="en">Our topic</span></th></tr></thead><tbody>%s</tbody></table></div>' % ''.join(rows))
    if n == 2:
        out.append('<p class="fine"><span class="ar">المنهج الرسمي في الجزء الثاني ١٨ بندًا، وعندنا ١٩ موضوعًا لأن «الإدارة المالية طويلة الأجل» مقسمة إلى موضوعين: التمويل طويل الأجل وتكلفة رأس المال (p2-06) وإعادة الهيكلة والاندماج (p2-09). التقسيم تفصيل لا زيادة على المنهج.</span>'
                   '<span class="en">The Part 2 outline has 18 subject areas; we show 19 topics because long-term financial management is split into two: long-term financing and cost of capital (p2-06) and restructuring and mergers (p2-09). That is a finer split, not extra content.</span></p>')
    out.append('<p class="fine"><span class="ar">المصدر: IMA — Content Specification Outlines للـCMA، سارية من ١ سبتمبر ٢٠٢٤ (كل الأقسام بمستوى تغطية C). <a href="%s" target="_blank" rel="noopener">ملف المنهج الرسمي</a></span>'
               '<span class="en">Source: IMA CMA Content Specification Outlines, effective 1 September 2024 (every section at coverage level C). <a href="%s" target="_blank" rel="noopener">Official outline PDF</a></span></p></section>' % (CSO_URL, CSO_URL))
    return ''.join(out)

def gen_part(p):
    body = []
    body.append('<div class="crumb"><span class="ar">الجزء %d</span><span class="en">Part %d</span></div>' % (p['n'], p['n']))
    body.append('<h1><span class="ar">%s</span><span class="en">%s</span></h1>' % (esc(p['ar'].split(': ',1)[1]), esc(p['en'].split(': ',1)[1])))
    body.append('<p class="sub"><span class="ar">الأقسام الستة بنسبها الرسمية، وكل موضوع بصفحة كاملة.</span><span class="en">The six sections with their official weights, each topic on its own page.</span></p>')
    for s in p['sections']:
        body.append('<section class="sec"><h2><span class="ar">%s. %s — %s٪</span><span class="en">%s. %s — %d%%</span></h2>' % (s['k'], esc(s['ar']), ard(s['pct']), s['k'], esc(s['en']), s['pct']))
        rows = []
        for slug, ta, te in s['topics']:
            if published(slug):
                rows.append('<tr><td><a href="%s.html"><span class="ar">%s</span><span class="en">%s</span></a></td><td style="white-space:nowrap"><a class="chip" href="pdfs/%s.pdf" target="_blank" rel="noopener">PDF</a></td></tr>' % (slug, esc(ta), esc(te), slug))
            else:
                rows.append('<tr><td><span class="ar">%s</span><span class="en">%s</span></td><td><span class="muted" style="font-size:13px"><span class="ar">قيد الإعداد</span><span class="en">In progress</span></span></td></tr>' % (esc(ta), esc(te)))
        body.append('<div class="tw"><table><thead><tr><th><span class="ar">الموضوع</span><span class="en">Topic</span></th><th>PDF</th></tr></thead><tbody>%s</tbody></table></div></section>' % ''.join(rows))
    body.append(gen_coverage(p))
    open(os.path.join(ROOT, 'part%d.html' % p['n']), 'w', encoding='utf-8').write(
        B.page('%s — إتقان CMA' % p['ar'], p['en'], '%s/part%d.html' % (SITE, p['n']), ''.join(body)))
    print('part%d.html' % p['n'])

# ---------- plan ----------
def gen_plan():
    weeks = [
        ('١', 'الجزء ١ · أ', 'القوائم المالية والاعتراف والقياس', 'p1-01'),
        ('٢', 'الجزء ١ · ب', 'التخطيط الاستراتيجي ومفاهيم الموازنة', 'p1-03'),
        ('٣', 'الجزء ١ · ب', 'التنبؤ ومنهجيات الموازنة', 'p1-05'),
        ('٤', 'الجزء ١ · ب', 'خطة الربح السنوية والموازنة الشاملة', 'p1-07'),
        ('٥', 'الجزء ١ · ج', 'التكلفة والانحرافات ومراكز المسؤولية', 'p1-09'),
        ('٦', 'الجزء ١ · ج', 'مقاييس الأداء وبطاقة الأداء المتوازن', 'p1-11'),
        ('٧', 'الجزء ١ · د', 'سلوك التكلفة وأنظمة التكلفة والتكاليف غير المباشرة', 'p1-12'),
        ('٨', 'الجزء ١ · هـ و', 'الرقابة الداخلية والتقنية والتحليلات', 'p1-17'),
        ('٩', 'الجزء ٢ · أ', 'تحليل القوائم والنسب المالية', 'p2-01'),
        ('١٠', 'الجزء ٢ · ب', 'التمويل المؤسسي ورأس المال العامل', 'p2-05'),
        ('١١', 'الجزء ٢ · ج ود', 'تحليل القرارات ومخاطر المؤسسة', 'p2-11'),
        ('١٢', 'الجزء ٢ · هـ و', 'قرارات الاستثمار والأخلاقيات + مراجعة نهائية', 'p2-15'),
    ]
    rows = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (w[0], w[1], esc(w[2]), ('<a href="%s.html">صفحة الموضوع</a>' % w[3]) if published(w[3]) else '—') for w in weeks)
    body = ['<h1><span class="ar">خطة مذاكرة ١٢ أسبوعًا</span><span class="en">A 12-week study plan</span></h1>',
            '<p class="sub"><span class="ar">أسبوعان لكل قسم تقريبًا، مع مراجعة أسبوعية قصيرة وامتحان تجريبي في الأسبوع ١٢. عدّل الإيقاع حسب وقتك، لكن لا تنقل أسبوعًا كاملًا بدون حل أسئلة.</span>'
            '<span class="en">Roughly two weeks per section, with a short weekly review and a mock exam in week 12. Adjust the pace, but never move a week without working questions.</span></p>',
            '<section class="sec"><h2><span class="ar">الجدول</span><span class="en">The schedule</span></h2><div class="tw"><table><thead><tr><th><span class="ar">الأسبوع</span><span class="en">Week</span></th><th><span class="ar">النطاق</span><span class="en">Scope</span></th><th><span class="ar">الموضوع</span><span class="en">Topic</span></th><th><span class="ar">الرابط</span><span class="en">Link</span></th></tr></thead><tbody>%s</tbody></table></div></section>' % rows,
            '<section class="sec"><h2><span class="ar">قواعد تسريع الخطة</span><span class="en">Rules that make the plan work</span></h2><div class="ar"><ul>'
            '<li>كل أسبوع: اقرأ الموضوع ثم حل أسئلته قبل ما تفتح الإجابة.</li>'
            '<li>سجّل كل سؤال غلط في ورقة واحدة، وراجعها قبل الأسبوع الجديد.</li>'
            '<li>لا تحفظ معادلة قبل ما تحل بها مثالًا رقميًا كاملًا.</li>'
            '<li>في الأسبوع ١٢ حل امتحانًا كاملًا بالوقت (٣ ساعات للاختيار من متعدد وساعة لمجموعات CBQ).</li></ul></div>'
            '<div class="en"><ul><li>Each week: read the topic, then answer its questions before opening the answer.</li>'
            '<li>Keep one sheet of every question you got wrong and review it before the next week.</li>'
            '<li>Never memorise a formula before working a full numeric example with it.</li>'
            '<li>In week 12 sit a full timed exam: three hours of MCQ and one hour of essays.</li></ul></div></section>']
    open(os.path.join(ROOT, 'plan.html'), 'w', encoding='utf-8').write(
        B.page('خطة مذاكرة CMA — ١٢ أسبوعًا', 'A 12-week CMA study plan covering both parts, week by week.', SITE + '/plan.html', ''.join(body)))
    print('plan.html')

# ---------- exams ----------
EXAM_CSS = ('<style>'
            '.q{margin:0 0 18px;padding:0 0 14px;border-bottom:1px solid #e6edf3}'
            '.q p{margin:0 0 6px}.q ol{margin:6px 0 0 1.2em;padding:0}.q ol li{margin:0 0 4px}'
            'details{border:1px solid #d7e3ec;border-radius:12px;padding:10px 14px;margin:14px 0;background:#f7fbfd}'
            'details summary{cursor:pointer;font-weight:700;color:#0b3b5b}'
            '.keyt{width:100%;border-collapse:collapse;margin-top:10px;font-size:.95rem}'
            '.keyt th,.keyt td{border:1px solid #dbe6ee;padding:6px 8px;text-align:right;vertical-align:top}'
            '.keyt th{background:#eef5f9}'
            'html[lang="en"] .keyt th,html[lang="en"] .keyt td{text-align:left}'
            '.mks{display:inline-block;background:#0b3b5b;color:#fff;border-radius:999px;padding:2px 10px;font-size:.8rem;margin-inline-start:8px}'
            '.cbq{border:1px solid #d7e3ec;border-radius:14px;padding:14px 16px;margin:0 0 22px;background:#fff}'
            '.cbq .case{background:#f4f8fb;border-radius:12px;padding:12px 14px;line-height:1.95;margin:8px 0 14px}'
            '.qtype{display:inline-block;background:#e8f3f1;color:#0b3b5b;border:1px solid #c9e3dd;border-radius:999px;padding:1px 9px;font-size:.78rem;margin-inline-start:6px}'
            '.qno{display:inline-block;background:#0b3b5b;color:#fff;border-radius:999px;width:1.6em;text-align:center;font-weight:700;font-size:.85rem;margin-inline-end:6px}'
            '.gate{background:#fff8e6;border:1px solid #f2d79b;border-radius:12px;padding:10px 14px;margin:12px 0}'
            '</style>')

LETTERS = ['A', 'B', 'C', 'D']

def _mcq_block(items):
    out = ['<ol class="qlist" type="1">']
    for i, m in enumerate(items, 1):
        out.append('<li class="q"><p><span class="ar">%s</span><span class="en">%s</span></p><ol type="A">' % (esc(m['q_ar']), esc(m['q_en'])))
        for oa, oe in zip(m['opts_ar'], m['opts_en']):
            out.append('<li><span class="ar">%s</span><span class="en">%s</span></li>' % (esc(oa), esc(oe)))
        out.append('</ol><p class="fine"><a href="%s.html"><span class="ar">%s</span><span class="en">%s</span></a></p></li>' % (
            m['topic'], esc(m['topic_ar']), esc(m['topic_en'])))
    out.append('</ol>')
    return ''.join(out)

def _key_block(items):
    rows = []
    for i, m in enumerate(items, 1):
        rows.append('<tr><td>%d</td><td><b>%s</b></td><td><span class="ar">%s</span><span class="en">%s</span></td><td><a href="%s.html">%s</a></td></tr>' % (
            i, LETTERS[m['ans']], esc(m['why_ar']), esc(m['why_en']), m['topic'], m['topic']))
    return ('<details><summary><span class="ar">مفتاح الإجابة والشرح (%d سؤالًا)</span>'
            '<span class="en">Answer key and explanations (%d questions)</span></summary>'
            '<div class="tw"><table class="keyt"><thead><tr>'
            '<th><span class="ar">السؤال</span><span class="en">Q</span></th>'
            '<th><span class="ar">الإجابة</span><span class="en">Answer</span></th>'
            '<th><span class="ar">الشرح</span><span class="en">Explanation</span></th>'
            '<th><span class="ar">الموضوع</span><span class="en">Topic</span></th>'
            '</tr></thead><tbody>' % (len(items), len(items)) + ''.join(rows) + '</tbody></table></div></details>')

def _cbq_block(sets_):
    out = []
    for s in sets_:
        out.append('<div class="cbq">')
        out.append('<h3><span class="ar">%s</span><span class="en">%s</span><span class="mks">%d</span></h3>' % (
            esc(s['title_ar']), esc(s['title_en']), s['marks']))
        out.append('<div class="case"><div class="ar">%s</div><div class="en">%s</div></div>' % (
            esc(s['case_ar']), esc(s['case_en'])))
        for qi, q in enumerate(s['questions'], 1):
            out.append('<div class="q"><p><span class="qno">%d</span>'
                       '<span class="qtype"><span class="ar">%s</span><span class="en">%s</span></span>'
                       '<span class="mks">%d</span>'
                       '<span class="ar">%s</span><span class="en">%s</span></p>' % (
                           qi, esc(q['type_ar']), esc(q['type_en']), q['marks'],
                           esc(q['q_ar']), esc(q['q_en'])))
            out.append('<details><summary><span class="ar">نموذج الإجابة وتوزيع الدرجات</span>'
                       '<span class="en">Model answer and mark allocation</span></summary>'
                       '<div class="ar"><ul>%s</ul></div><div class="en"><ul>%s</ul></div></details></div>' % (
                           ''.join('<li>%s</li>' % esc(x) for x in q['a_ar']),
                           ''.join('<li>%s</li>' % esc(x) for x in q['a_en'])))
        out.append('</div>')
    return ''.join(out)

def gen_exams():
    data = json.load(open(os.path.join(ROOT, 'data', 'exams.json'), encoding='utf-8'))
    cbq = json.load(open(os.path.join(ROOT, 'data', 'cbq.json'), encoding='utf-8'))
    body = ['<h1><span class="ar">امتحانات CMA الكاملة والاستعداد لها</span><span class="en">Full CMA mock exams and how to prepare</span></h1>',
            '<p class="sub"><span class="ar">صيغة الامتحان الحالية بعد تغيير IMA، وتوزيع الوقت، وامتحانا محاكاة للجزئين: ٤٠ سؤال اختيار من متعدد و٦ حالات CBQ بإجابات مشروحة (٣ لكل جزء).</span>'
            '<span class="en">The current exam format after IMA\'s change, time strategy, and two mocks: 40 multiple-choice questions and six case-based sets with explained answers (three per part).</span></p>',
            EXAM_CSS,
            '<section class="sec"><h2><span class="ar">صيغة الامتحان الحالية (من نافذة سبتمبر/أكتوبر ٢٠٢٦)</span><span class="en">The current format (from the September/October 2026 window)</span></h2>'
            '<p><span class="ar">أصبحت الأسئلة القائمة على الحالة (CBQ) هي الصيغة القياسية للامتحان، وتوقفت الأسئلة المقالية بالإنجليزية في الأمريكتين وأوروبا والشرق الأوسط وآسيا والمحيط الهادئ وأفريقيا. كل جزء يتكوّن من ١٠٠ سؤال اختيار من متعدد في ٣ ساعات، ثم مجموعتَي CBQ في ساعة واحدة (حوالي ٣٠ دقيقة لكل مجموعة).</span>'
            '<span class="en">Case-based questions (CBQs) are now the standard format, and English essays are no longer offered in the Americas, Europe, the Middle East, Asia Pacific or Africa. Each part has 100 multiple-choice questions in three hours, then two CBQ sets in one hour, about 30 minutes per set.</span></p>'
            '<div class="tw"><table><thead><tr><th><span class="ar">البند</span><span class="en">Item</span></th><th><span class="ar">التفصيل</span><span class="en">Detail</span></th></tr></thead><tbody>'
            '<tr><td><span class="ar">الاختيار من متعدد</span><span class="en">Multiple choice</span></td><td><span class="ar">١٠٠ سؤال في ٣ ساعات</span><span class="en">100 questions in 3 hours</span></td></tr>'
            '<tr><td><span class="ar">قسم CBQ</span><span class="en">CBQ section</span></td><td><span class="ar">مجموعتان في ساعة، كل مجموعة حالة ~٢٥٠ كلمة تليها أسئلة سحب وإفلات وملء فراغ واختيار من قائمة وحساب</span><span class="en">Two sets in one hour; each is a ~250-word case followed by drag-and-drop, fill-in-the-blank, select-from-list and calculation questions</span></td></tr>'
            '<tr><td><span class="ar">شرط فتح CBQ</span><span class="en">Gate to the CBQ section</span></td><td><span class="ar">لازم تجيب ٥٠٪ على الأقل في الاختيار من متعدد، وما ينفعش ترجع له بعد ما تخرج منه</span><span class="en">You must earn at least 50% on the multiple-choice section, and you cannot return to it once you leave</span></td></tr>'
            '<tr><td><span class="ar">المقالي</span><span class="en">Essays</span></td><td><span class="ar">متوقفة بالإنجليزية في مناطقنا؛ الصين وهونج كونج وتايوان واليابان لسه فيهم مقالي</span><span class="en">No longer offered in English in our regions; mainland China, Hong Kong, Taiwan and Japan still have essays</span></td></tr>'
            '<tr><td><span class="ar">النجاح</span><span class="en">Passing score</span></td><td><span class="ar">٣٦٠ من ٥٠٠ لكل جزء، والدرجات لا تُجمع بين الجزئين</span><span class="en">360 out of 500 per part; scores do not carry between parts</span></td></tr>'
            '<tr><td><span class="ar">المواعيد</span><span class="en">Windows</span></td><td><span class="ar">ثلاث نوافذ سنويًا: يناير/فبراير، مايو/يونيو، سبتمبر/أكتوبر، في مراكز Prometric</span><span class="en">Three windows a year: January/February, May/June, September/October, at Prometric centres</span></td></tr>'
            '</tbody></table></div>'
            '<p class="fine"><span class="ar">المصدر: دليل IMA الرسمي — <a href="https://www.imaglobal.org/learn/course/the-cma-handbook/the-cma-examinations/cma-examinations">CMA Handbook: CMA Examinations</a> و<a href="https://www.imaglobal.org/pages/cma-enroll">صفحة التسجيل</a>.</span>'
            '<span class="en">Source: IMA official handbook — <a href="https://www.imaglobal.org/learn/course/the-cma-handbook/the-cma-examinations/cma-examinations">CMA Handbook: CMA Examinations</a> and the <a href="https://www.imaglobal.org/pages/cma-enroll">enrolment page</a>.</span></p>'
            '<div class="gate"><span class="ar"><b>انتبه:</b> قسم CBQ ما يفتحش غير بعد تحقيق ٥٠٪ في الاختيار من متعدد، ولذلك السرعة في القسم الأول ليست ترفًا: سؤال متروك قد يحرمك من قسم CBQ كامل.</span>'
            '<span class="en"><b>Note:</b> the CBQ section only unlocks after 50% on the multiple-choice section, so speed in section one is not optional: a skipped question can cost you the whole CBQ section.</span></div>'
            '</section>',
            '<section class="sec"><h2><span class="ar">توزيع الوقت داخل الامتحان</span><span class="en">Budgeting time in the exam</span></h2><div class="ar"><ul>'
            '<li>١٠٠ سؤال في ١٨٠ دقيقة = ١٫٨ دقيقة للسؤال. أي سؤال ياخد أكثر من ٣ دقائق يُعلَّم ويُرجع له في الآخر.</li>'
            '<li>لا تترك سؤالًا فارغًا: لا توجد خصومات على التخمين، وسؤال فارغ قد يمنعك من فتح قسم CBQ.</li>'
            '<li>CBQ: اقرأ الحالة مرة سريعة، ثم اقرأ الأسئلة، ثم ارجع للحالة وأنت تعرف ما تبحث عنه. الحالة تُقرأ مرتين لا مرة.</li>'
            '<li>في أسئلة الحساب اكتب المعادلة قبل التعويض، وفي أسئلة السحب والإفلات لا تترك خانة فارغة.</li>'
            '<li>٣٠ دقيقة لكل مجموعة CBQ تعني ٦ دقائق لكل سؤال في حالة من ٥ أسئلة — توزيعها قبل البدء أهم من سرعة الكتابة.</li></ul></div>'
            '<div class="en"><ul><li>100 questions in 180 minutes is 1.8 minutes each. Flag anything over three minutes and return to it.</li>'
            '<li>Never leave a blank: there is no penalty for guessing, and a blank can lock you out of the CBQ section.</li>'
            '<li>CBQ: skim the case, read the questions, then return to the case knowing what to look for. The case is read twice, not once.</li>'
            '<li>In calculation questions write the formula before substituting; in drag-and-drop questions leave no box empty.</li>'
            '<li>Thirty minutes per CBQ set means six minutes per question in a five-question set; planning that split matters more than typing speed.</li></ul></div></section>']

    body.append('<section class="sec"><h2><span class="ar">كيف تستخدم الامتحانين</span><span class="en">How to use the two mocks</span></h2>'
                '<div class="ar"><ul><li>حلّ القسم الأول كاملًا بلا توقف ولا مراجعة للكتاب، بزمن ٧٢ دقيقة (١٫٨ دقيقة للسؤال).</li>'
                '<li>لا تفتح قسم CBQ قبل ما تجيب ٤٠٪ على الأقل في الاختيار من متعدد، فالامتحان الحقيقي يمنعك عند ٥٠٪.</li>'
                '<li>حلّ المجموعتين الأولى والثانية في ٦٠ دقيقة كالامتحان الحقيقي، واكتب إجابتك قبل ما تفتح نموذج الإجابة، ثم قارن الخطوات لا النتيجة.</li>'
                '<li>الدرجة من ١٣٠: ٤٠ للاختيار و٩٠ للحالات الثلاث. المستهدف ٧٢٪ أي ٩٤ درجة.</li>'
                '<li>أي سؤال أخطأت فيه، افتح صفحة الموضوع من الرابط تحته وأعد قراءة القسم المتصل به.</li></ul></div>'
                '<div class="en"><ul><li>Sit section one straight through with no notes, in 72 minutes (1.8 minutes a question).</li>'
                '<li>Do not open the CBQ section until you have at least 40% on the multiple choice; the real exam locks you out below 50%.</li>'
                '<li>Sit the first two sets in 60 minutes as in the real exam and write your answer before opening the model answer, then compare the steps, not just the result.</li>'
                '<li>The mock is out of 130: 40 for multiple choice and 90 for the three cases. The target is 72%.</li>'
                '<li>For every question you missed, open the topic page linked under it and reread the related section.</li></ul></div></section>')

    for key in ('exam1', 'exam2'):
        ex = data[key]
        body.append('<section class="sec"><h2><span class="ar">%s</span><span class="en">%s</span></h2>'
                    '<p class="sub"><span class="ar">%s</span><span class="en">%s</span></p>' % (
                        esc(ex['title_ar']), esc(ex['title_en']), esc(ex['sub_ar']), esc(ex['sub_en'])))
        body.append('<h3><span class="ar">القسم الأول: اختيار من متعدد — ٤٠ درجة (٧٢ دقيقة)</span><span class="en">Section one: multiple choice — 40 marks (72 minutes)</span></h3>')
        body.append(_mcq_block(ex['mcq']))
        body.append(_key_block(ex['mcq']))
        body.append('<h3><span class="ar">القسم الثاني: ٣ مجموعات CBQ — ٩٠ درجة (٦٠ دقيقة للامتحان الحقيقي)</span><span class="en">Section two: three CBQ sets — 90 marks (60 minutes for the real two-set format)</span></h3>'
                    '<p class="fine"><span class="ar">الامتحان الحقيقي مجموعتان في ٦٠ دقيقة. هنا ٣ مجموعات: حلّ الأولى والثانية في ٦٠ دقيقة، وخلّي الثالثة تدريبًا إضافيًا أو امتحانًا قصيرًا.</span>'
                    '<span class="en">The real exam has two sets in 60 minutes. Here there are three: sit the first two in 60 minutes and keep the third as extra practice or a short test.</span></p>')
        body.append(_cbq_block(cbq[key]))
        body.append('</section>')

    open(os.path.join(ROOT, 'exams.html'), 'w', encoding='utf-8').write(
        B.page('امتحانات CMA الكاملة — إتقان CMA', 'Two full CMA mocks with case-based question sets and explained answer keys, in the current IMA format.', SITE + '/exams.html', ''.join(body)))
    print('exams.html')

# ---------- misc ----------
def gen_misc():
    logo = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0b3b5b"/>'
            '<path d="M14 44V26h6v18zM28 44V20h6v24zM42 44V32h6v12z" fill="#14b8a6"/>'
            '<circle cx="45" cy="20" r="6" fill="#f6b73c"/></svg>')
    open(os.path.join(ROOT, 'assets', 'logo.svg'), 'w', encoding='utf-8').write(logo)
    open(os.path.join(ROOT, 'CNAME'), 'w').write('cma.itqan-ifrs.com\n')
    open(os.path.join(ROOT, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n' % SITE)
    urls = ['/', '/part1.html', '/part2.html', '/plan.html', '/exams.html', '/registration.html', '/formulas.html', '/simulator.html']
    for p in PARTS:
        for s in p['sections']:
            for t in s['topics']:
                if published(t[0]): urls.append('/%s.html' % t[0])
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append('  <url><loc>%s%s</loc><changefreq>weekly</changefreq><priority>%s</priority></url>' % (SITE, u, '1.0' if u == '/' else '0.8'))
    sm.append('</urlset>')
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write('\n'.join(sm))
    b404 = ['<h1><span class="ar">الصفحة غير موجودة</span><span class="en">Page not found</span></h1>',
            '<p><a href="index.html"><span class="ar">ارجع للصفحة الرئيسية</span><span class="en">Back to the home page</span></a></p>']
    open(os.path.join(ROOT, '404.html'), 'w', encoding='utf-8').write(
        B.page('404 — إتقان CMA', 'Page not found', SITE + '/', ''.join(b404)))
    print('misc ok')


# ---------- registration ----------
def gen_registration():
    S = '<span class="ar">%s</span><span class="en">%s</span>'
    def tr(a, e):
        return '<tr><td>%s</td><td>%s</td></tr>' % (S % (a, e) if False else '<span class="ar">%s</span><span class="en">%s</span>' % (a, e),
                                                     '<span class="ar">%s</span><span class="en">%s</span>' % (e, e))
    def cell(ar, en):
        return '<td><span class="ar">%s</span><span class="en">%s</span></td>' % (ar, en)
    body = []
    body.append('<h1><span class="ar">التسجيل والرسوم والمواعيد</span><span class="en">Registration, fees and exam windows</span></h1>')
    body.append('<p class="sub"><span class="ar">كل خطوة من التسجيل حتى الاعتماد، بالرسوم والمواعيد الرسمية، ومصدر كل رقم من صفحات IMA.</span>'
                '<span class="en">Every step from registration to certification, with the official fees and windows, and the IMA source for each figure.</span></p>')

    body.append('<section class="sec"><h2><span class="ar">المسار الكامل في ست خطوات</span><span class="en">The full path in six steps</span></h2>')
    steps_ar = [
        ('١) عضوية IMA', 'لازم تكون عضوًا نشطًا في IMA قبل أي خطوة؛ العضوية المهنية ٢٩٥ دولار سنويًا، والطالب ٤٩، والأكاديمي ١٦٠، وفيه عضوية مجتمع مجانية بلا حق دخول الامتحان.'),
        ('٢) رسم دخول CMA', 'رسم غير مسترد ٣٠٠ دولار للمهنيين و٢٢٥ للطلاب والأكاديميين. بدونه ما ينفعش تشتري امتحان ولا تحجز.'),
        ('٣) شراء الجزء', '٥٤٥ دولار لكل جزء للمهنيين و٤٠٧ للطلاب والأكاديميين. تقدر تشتري الجزئين معًا أو واحدًا واحدًا، وتقدر تدخل بأي ترتيب.'),
        ('٤) الحجز في Prometric', 'بعد الشراء تحجز موعدًا داخل نافذة الاختبار في مركز Prometric، والمواعيد تُحجز مباشرة من حسابك في IMA.'),
        ('٥) الجلوس للامتحان', '١٠٠ سؤال اختيار من متعدد في ٣ ساعات، ثم مجموعتا CBQ في ساعة، بشرط تحقيق ٥٠٪ في الاختيار من متعدد لفتح قسم CBQ.'),
        ('٦) استكمال الشروط', 'شهادة جامعية معتمدة أو شهادة مهنية مرتبطة، وسنتان متصلتان من الخبرة في المحاسبة الإدارية أو الإدارة المالية، والالتزام ببيان IMA الأخلاقي.'),
    ]
    steps_en = [
        ('1) IMA membership', 'You must be an active IMA member first: professional membership is 295 dollars a year, student 49, academic 160, and there is a free community membership without exam access.'),
        ('2) CMA entrance fee', 'A non-refundable fee of 300 dollars for professionals and 225 for students and academics. Without it you cannot buy an exam or book a seat.'),
        ('3) Buy the exam part', '545 dollars per part for professionals and 407 for students and academics. You may buy both parts together or one at a time, and sit them in either order.'),
        ('4) Book at Prometric', 'After purchase you book a date inside a testing window at a Prometric centre, directly from your IMA account.'),
        ('5) Sit the exam', '100 multiple-choice questions in three hours, then two CBQ sets in one hour, with at least 50% on the multiple choice to unlock the CBQ section.'),
        ('6) Complete the requirements', 'An accredited bachelor degree or a related professional certification, two continuous years of experience in management accounting or financial management, and adherence to the IMA Statement of Ethical Professional Practice.'),
    ]
    body.append('<div class="grid">')
    for (ta, da), (te, de) in zip(steps_ar, steps_en):
        body.append('<div class="card"><b>%s</b><span>%s</span></div>' % (cell(ta, te), cell(da, de)))
    body.append('</div></section>')

    body.append('<section class="sec"><h2><span class="ar">الرسوم الرسمية</span><span class="en">The official fees</span></h2><div class="tw"><table><thead><tr>'
                '<th>%s</th><th>%s</th><th>%s</th></tr></thead><tbody>' % (
                    cell('الفئة', 'Category'), cell('البند', 'Item'), cell('المبلغ', 'Amount')))
    rows = [
        ('مهني', 'Professional', 'رسم دخول CMA (غير مسترد)', 'CMA entrance fee (non-refundable)', '٣٠٠ دولار', '300 USD'),
        ('مهني', 'Professional', 'رسم الامتحان لكل جزء', 'Exam fee per part', '٥٤٥ دولار', '545 USD'),
        ('مهني', 'Professional', 'العضوية السنوية', 'Annual membership', '٢٩٥ دولار', '295 USD'),
        ('طالب', 'Student', 'رسم دخول CMA', 'CMA entrance fee', '٢٢٥ دولار', '225 USD'),
        ('طالب', 'Student', 'رسم الامتحان لكل جزء', 'Exam fee per part', '٤٠٧ دولار', '407 USD'),
        ('طالب', 'Student', 'عضوية الطالب السنوية', 'Student membership', '٤٩ دولار', '49 USD'),
        ('أكاديمي', 'Academic', 'رسم دخول CMA', 'CMA entrance fee', '٢٢٥ دولار', '225 USD'),
        ('أكاديمي', 'Academic', 'رسم الامتحان لكل جزء', 'Exam fee per part', '٤٠٧ دولار', '407 USD'),
        ('أكاديمي', 'Academic', 'العضوية الأكاديمية السنوية', 'Academic membership', '١٦٠ دولار', '160 USD'),
    ]
    for r in rows:
        body.append('<tr>%s%s%s</tr>' % (cell(r[0], r[1]), cell(r[2], r[3]), cell(r[4], r[5])))
    body.append('</tbody></table></div>'
                '<p class="fine"><span class="ar">المصدر: صفحة متطلبات IMA الشرق الأوسط (رسوم ٢٠٢٦): <a href="https://imamiddleeast.org/en/cma-certification/requirements-getting-started/">IMA Middle East — requirements and fees</a>. الرسوم تُدفع بالدولار وقد تختلف في مناطق أخرى، فراجع صفحة التسجيل قبل الدفع.</span>'
                '<span class="en">Source: IMA Middle East requirements page (2026 fees). Fees are in US dollars and may differ in other regions; check the enrolment page before paying.</span></p>'
                '<div class="note"><span class="ar">حساب تقريبي للجزئين معًا للمهني: ٢٩٥ + ٣٠٠ + (٥٤٥ × ٢) = ١٬٦٨٥ دولارًا، غير شاملة إعادة الجدولة أو إعادة الامتحان. وللطالب: ٤٩ + ٢٢٥ + (٤٠٧ × ٢) = ١٬٠٨٨ دولارًا.</span>'
                '<span class="en">Rough total for both parts as a professional: 295 + 300 + (545 × 2) = 1,685 dollars, excluding rescheduling or a retake. As a student: 49 + 225 + (407 × 2) = 1,088 dollars.</span></div></section>')

    body.append('<section class="sec"><h2><span class="ar">نوافذ الاختبار</span><span class="en">Testing windows</span></h2>'
                '<p><span class="ar">ثلاث نوافذ في السنة: يناير/فبراير، مايو/يونيو، سبتمبر/أكتوبر، وكل نافذة قد تمتد إلى الشهر التالي. النوافذ المعلنة حاليًا على صفحة IMA الشرق الأوسط هي التالية، وما بعدها يُعلن لاحقًا على نفس الصفحة.</span>'
                '<span class="en">Three windows a year: January/February, May/June and September/October. A window can extend into the following month, and the last registration day is normally the 15th of the second month.</span></p>'
                '<div class="tw"><table><thead><tr><th>%s</th><th>%s</th><th>%s</th><th>%s</th></tr></thead><tbody>' % (
                    cell('النافذة', 'Window'), cell('أول يوم', 'First exam date'), cell('آخر يوم', 'Last exam date'), cell('آخر يوم للتسجيل', 'Last day to register')))
    for w in [('سبتمبر/أكتوبر ٢٠٢٦', 'September/October 2026', '١ سبتمبر ٢٠٢٦', '1 September 2026', '١٥ نوفمبر ٢٠٢٦', '15 November 2026', '١٥ أكتوبر ٢٠٢٦', '15 October 2026'),
              ('يناير/فبراير ٢٠٢٧', 'January/February 2027', '١ يناير ٢٠٢٧', '1 January 2027', '٢٨ فبراير ٢٠٢٧', '28 February 2027', '١٥ فبراير ٢٠٢٧', '15 February 2027')]:
        body.append('<tr>%s%s%s%s</tr>' % (cell(w[0], w[1]), cell(w[2], w[3]), cell(w[4], w[5]), cell(w[6], w[7])))
    body.append('</tbody></table></div>'
                '<p class="fine"><span class="ar">المصدر: <a href="https://imamiddleeast.org/en/cma-certification/requirements-getting-started/">IMA Middle East</a> و<a href="https://prodcm.imanet.org/en/IMA-Certifications/CMA-Certification/Enroll-in-the-CMA">صفحة التسجيل في IMA</a>. المواعيد تتغير كل سنة، فراجع الصفحة الرسمية قبل الحجز.</span>'
                '<span class="en">Source: IMA Middle East and the IMA enrolment page. Dates change each year; check the official page before booking.</span></p></section>')

    body.append('<section class="sec"><h2><span class="ar">الدرجات والنتائج</span><span class="en">Scores and results</span></h2><div class="ar"><ul>'
                '<li>الدرجة على مقياس من ٠ إلى ٥٠٠، والنجاح ٣٦٠ أو أكثر في كل جزء.</li>'
                '<li>لازم تجيب ٥٠٪ على الأقل في الاختيار من متعدد لفتح قسم CBQ، وما ترجعش للقسم الأول بعد الخروج منه.</li>'
                '<li>الدرجة النهائية هي مجموع القسمين موزونًا؛ ما يُشترطش النجاح في كل قسم منفردًا، بل المجموع هو الذي يحدد النجاح.</li>'
                '<li>النتائج تُصحَّح خارجيًا: امتحان CBQ تظهر نتائجه بعد حوالي أسبوعين من نهاية الشهر الذي اختبرت فيه، والمقالي بعد حوالي ستة أسابيع.</li>'
                '<li>الدرجات لا تُجمع بين الجزئين؛ كل جزء له ٥٠٠ درجة مستقلة.</li></ul></div>'
                '<div class="en"><ul><li>Scores run on a 0–500 scale and 360 or more passes each part.</li>'
                '<li>You need at least 50% on the multiple choice to unlock the CBQ section, and you cannot return to section one after leaving it.</li>'
                '<li>The final score combines both sections on a weighted basis; you do not have to pass each section separately, the total decides.</li>'
                '<li>Grading is done off-line: CBQ results appear about two weeks after the end of the month you tested in, essays about six weeks after.</li>'
                '<li>Scores do not carry between parts; each part has its own 500 points.</li></ul></div>'
                '<p class="fine"><span class="ar">المصادر: <a href="https://www.imaglobal.org/learn/course/the-cma-handbook/the-cma-examinations/cma-examinations">CMA Handbook — CMA Examinations</a>، و<a href="https://help.imanet.org/s/article/CMA-exam-results-and-scoring-FAQ">IMA exam results and scoring FAQ</a>.</span>'
                '<span class="en">Sources: the CMA Handbook (CMA Examinations) and the IMA exam results and scoring FAQ.</span></p></section>')

    body.append('<section class="sec"><h2><span class="ar">إعادة الجدولة والإلغاء ويوم الامتحان</span><span class="en">Rescheduling, cancellation and exam day</span></h2><div class="ar"><ul>'
                '<li>الحجز والتأجيل والإلغاء تُدار من حسابك في IMA ومن Prometric، ولكل منها رسوم وسياسة موعد أدنى؛ راجع سياسة IMA الرسمية قبل أي تغيير لأن الرسوم تتغير.</li>'
                '<li>تأجيل موعد قريب قد يكلفك أكثر من إعادة الشراء، فاحسبها قبل التأكيد.</li>'
                '<li>احضر قبل الموعد بوقت كافٍ، والهوية يجب أن تطابق الاسم المسجل في الطلب حرفًا بحرف.</li>'
                '<li>الآلة الحاسبة المسموحة محددة من IMA (طرازات مالية معتمدة أو آلة بسيطة)؛ راجع قائمة IMA قبل الامتحان ولا تعتمد على آلة غير مسموحة.</li>'
                '<li>احجز موعدك مبكرًا في النافذة: المواعيد في المراكز الكبيرة تمتلئ قبل نهاية النافذة.</li></ul></div>'
                '<div class="en"><ul><li>Booking, rescheduling and cancellation are managed from your IMA account and Prometric, each with fees and a minimum notice period; check the official IMA policy before any change because the fees change.</li>'
                '<li>Moving a date close to the exam can cost more than rebuying, so compute it before confirming.</li>'
                '<li>Arrive with time to spare, and your ID must match the name on the registration exactly.</li>'
                '<li>The permitted calculator is set by IMA (approved financial models or a basic calculator); check the IMA list before exam day and do not rely on an unapproved model.</li>'
                '<li>Book early in the window: seats at large centres fill before the window ends.</li></ul></div></section>')

    body.append('<section class="sec"><h2><span class="ar">روابط رسمية</span><span class="en">Official links</span></h2><div class="ar"><ul>'
                '<li><a href="https://www.imaglobal.org/pages/cma-enroll">التسجيل في برنامج CMA — IMA</a></li>'
                '<li><a href="https://www.imaglobal.org/learn/course/the-cma-handbook/the-cma-examinations/cma-examinations">دليل CMA — صيغة الامتحان والدرجات</a></li>'
                '<li><a href="https://imamiddleeast.org/en/cma-certification/requirements-getting-started/">IMA الشرق الأوسط — المتطلبات والرسوم والمواعيد</a></li>'
                '<li><a href="https://help.imanet.org/s/article/CMA-exam-results-and-scoring-FAQ">أسئلة الدرجات والنتائج</a></li>'
                '<li><a href="https://www.imaglobal.org/assets/static/cma-content-specification-outlines-2024.Cr1Ox4aS.pdf">المنهج الرسمي (Content Specification Outlines)</a></li></ul></div>'
                '<div class="en"><ul><li><a href="https://www.imaglobal.org/pages/cma-enroll">Enrol in the CMA program — IMA</a></li>'
                '<li><a href="https://www.imaglobal.org/learn/course/the-cma-handbook/the-cma-examinations/cma-examinations">CMA Handbook — exam format and scoring</a></li>'
                '<li><a href="https://imamiddleeast.org/en/cma-certification/requirements-getting-started/">IMA Middle East — requirements, fees and windows</a></li>'
                '<li><a href="https://www.imaglobal.org/assets/static/cma-content-specification-outlines-2024.Cr1Ox4aS.pdf">IMA — CMA Content Specification Outlines (المنهج الرسمي)</a></li>'
                '<li><a href="https://help.imanet.org/s/article/CMA-exam-results-and-scoring-FAQ">Results and scoring FAQ</a></li></ul></div>'
                '<p class="fine"><span class="ar">آخر تحقق من كل رقم على صفحات IMA الرسمية: ٢٦ ديسمبر ٢٠٢٦. الأسعار بالدولار وقد تختلف حسب المنطقة، راجع صفحة التسجيل قبل الدفع.</span><span class="en">Every figure last checked against IMA official pages on 26 December 2026. Fees are in US dollars and may differ by region; check the enrolment page before paying.</span></p></section>')

    open(os.path.join(ROOT, 'registration.html'), 'w', encoding='utf-8').write(
        B.page('التسجيل والرسوم والمواعيد — إتقان CMA', 'CMA registration steps, official 2026 fees, testing windows, scoring and exam-day rules, with IMA sources.', SITE + '/registration.html', ''.join(body)))
    print('registration.html')


# ---------- formulas ----------
def gen_formulas():
    parts = []
    for p in PARTS:
        for sec in p['sections']:
            for t in sec['topics']:
                slug = t[0]
                f = os.path.join(ROOT, 'data', slug + '.json')
                if not os.path.exists(f):
                    continue
                d = json.load(open(f, encoding='utf-8'))
                far = fen = []
                for ssec in d['sections']:
                    if 'المعادلات' in ssec['h_ar'] or 'Formulas' in ssec['h_en']:
                        for blk in ssec['ar']:
                            if blk.get('type') == 'table':
                                far = [{'n': r[0], 'f': r[1], 'note': r[2] if len(r) > 2 else ''} for r in blk['rows']]
                        for blk in ssec['en']:
                            if blk.get('type') == 'table':
                                fen = [{'n': r[0], 'f': r[1], 'note': r[2] if len(r) > 2 else ''} for r in blk['rows']]
                parts.append((p['n'], sec['k'], sec['ar'], sec['en'], slug, t[1], t[2], far, fen))
    body = ['<h1><span class="ar">كل معادلات CMA في صفحة واحدة</span><span class="en">Every CMA formula on one page</span></h1>',
            '<p class="sub"><span class="ar">كل القوانين من ٤١ موضوعًا في الجزئين، مجمّعة بالأقسام الرسمية، مع ملف PDF للطباعة.</span>'
            '<span class="en">Every formula from the 41 topics in both parts, grouped by official section, with a printable PDF.</span></p>',
            '<div class="chips"><a class="chip" href="pdfs/formulas.pdf" target="_blank" rel="noopener"><span class="ar">تحميل PDF</span><span class="en">Download PDF</span></a>'
            '<a class="chip" href="part1.html"><span class="ar">الجزء الأول</span><span class="en">Part 1</span></a>'
            '<a class="chip" href="part2.html"><span class="ar">الجزء الثاني</span><span class="en">Part 2</span></a></div>']
    cur = None
    for n, k, sec_ar, sec_en, slug, t_ar, t_en, far, fen in parts:
        if (n, k) != cur:
            cur = (n, k)
            ar_n = str(n).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))
            body.append('<section class="sec"><h2><span class="ar">الجزء %s — القسم %s: %s</span><span class="en">Part %d — Section %s: %s</span></h2>' % (
                ar_n, k, esc(sec_ar.split(': ', 1)[-1]), n, k, esc(sec_en.split(': ', 1)[-1])))
        body.append('<h3><a href="%s.html"><span class="ar">%s</span><span class="en">%s</span></a></h3>' % (slug, esc(t_ar), esc(t_en)))
        body.append('<div class="tw"><table><thead><tr><th><span class="ar">القانون</span><span class="en">Formula</span></th>'
                    '<th><span class="ar">الصيغة</span><span class="en">Expression</span></th>'
                    '<th><span class="ar">ملاحظة</span><span class="en">Note</span></th></tr></thead><tbody>')
        for a, e in zip(far, fen):
            body.append('<tr><td><span class="ar">%s</span><span class="en">%s</span></td><td><span class="ar">%s</span><span class="en">%s</span></td><td><span class="ar">%s</span><span class="en">%s</span></td></tr>' % (
                esc(a['n']), esc(e['n']), esc(a['f']), esc(e['f']), esc(a['note']), esc(e['note'])))
        body.append('</tbody></table></div>')
    body.append('<p class="fine"><span class="ar">القوانين مكتوبة بصيغة موحّدة، وبعض المواضيع فيها صيغ بديلة مذكورة في صفحة الموضوع نفسها.</span>'
                '<span class="en">Formulas are given in a standard form; some topics include alternative versions on their own page.</span></p></section>')
    html_out = B.page('كل معادلات CMA — إتقان CMA', 'Every CMA formula from all 41 topics in both parts, grouped by official section, with a PDF.', SITE + '/formulas.html', ''.join(body))
    open(os.path.join(ROOT, 'formulas.html'), 'w', encoding='utf-8').write(html_out)
    pdf = os.path.join(ROOT, 'pdfs', 'formulas.pdf')
    os.makedirs(os.path.dirname(pdf), exist_ok=True)
    subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--no-sandbox', '--no-pdf-header-footer',
                    '--virtual-time-budget=8000', '--print-to-pdf=' + pdf, 'file://' + os.path.join(ROOT, 'formulas.html')],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print('formulas.html + pdf', os.path.getsize(pdf) if os.path.exists(pdf) else 0)


# ---------- simulator ----------
SIM_CSS = """<style>
.simwrap{max-width:900px}
.simbig{font-size:26px;font-weight:800;margin:6px 0}
.simok{color:#0b6b4f;font-weight:700}
.simno{color:#a3221b;font-weight:700}
.simnote{color:#8a6d00;font-weight:700}
.simb{font:inherit;font-weight:800;padding:10px 18px;border-radius:10px;border:1px solid #0b6b4f;background:#0b6b4f;color:#fff;cursor:pointer;margin:6px 8px 6px 0}
.simb:hover{opacity:.92}
.simq{padding:14px 0;border-bottom:1px solid #e6edf3}
.simqn{font-weight:700;margin:0 0 6px}
.simo{display:block;padding:4px 0;cursor:pointer}
.simmk{color:#6b7a8d;font-weight:700;font-size:13px}
.simtype{font-size:13px;color:#6b7a8d;font-weight:700;margin:8px 0 2px}
.simta,.simin{width:100%;font:inherit;padding:8px;border:1px solid #cfd8e3;border-radius:8px;box-sizing:border-box}
.simin{width:110px}
.simcase{background:#f6f9fc;border:1px solid #e0e8f0;border-radius:12px;padding:14px;margin:10px 0 18px;line-height:1.85}
.simans{white-space:pre-wrap;background:#f6f9fc;border:1px solid #e0e8f0;border-radius:8px;padding:10px;margin:4px 0 10px;font:inherit}
.simlist{margin:6px 0 0 1.1em;padding:0}
.simlist li{margin:0 0 4px}
#clock{font-weight:800;font-size:20px;font-variant-numeric:tabular-nums}
.simbar{position:sticky;top:0;background:#fff;border-bottom:1px solid #e6edf3;padding:10px 0;display:flex;gap:14px;align-items:center;flex-wrap:wrap;z-index:5}
</style>"""


def gen_simulator():
    body = [SIM_CSS,
            '<div class="simwrap">',
            '<h1><span class="ar">محاكي الامتحان بالوقت</span><span class="en">Timed exam simulator</span></h1>',
            '<p class="sub"><span class="ar">نفس ترتيب الامتحان الحقيقي: ١٠٠ سؤال اختيار من متعدد في ٣ ساعات، ثم مجموعة CBQ في ساعة، وقسم CBQ لا يفتح إلا إذا جبت ٥٠٪ في القسم الأول. الأسئلة تُسحب عشوائيًا من بنك الموقع كاملًا، والتصحيح آلي في القسم الأول.</span>'
            '<span class="en">The same order as the real exam: 100 multiple-choice questions in three hours, then one CBQ set in one hour, with the CBQ section locked below 50% on section one. Questions are drawn at random from the whole site bank, and section one is marked automatically.</span></p>',
            '<section class="sec" id="start">',
            '<h2><span class="ar">ابدأ المحاكاة</span><span class="en">Start the simulation</span></h2>',
            '<p><span class="ar">اختر الجزء. الوقت يبدأ أول ما تضغط، ومفيش إيقاف مؤقت.</span><span class="en">Choose the part. The clock starts as soon as you press, and there is no pause.</span></p>',
            '<p><button class="simb" id="p1"><span class="ar">الجزء الأول — ١٠٠ سؤال / ٣ ساعات</span><span class="en">Part 1 — 100 questions / 3 hours</span></button>'
            '<button class="simb" id="p2"><span class="ar">الجزء الثاني — ١٠٠ سؤال / ٣ ساعات</span><span class="en">Part 2 — 100 questions / 3 hours</span></button></p>',
            '<p class="fine"><span class="ar">قبل ما تبدأ: آلة حاسبة وورقة فقط. أي سؤال ياخد أكثر من ٣ دقائق علّمه وارجع له، ولا تترك سؤالًا فارغًا.</span>'
            '<span class="en">Before you start: a calculator and paper only. Flag any question over three minutes and return to it, and never leave a blank.</span></p>',
            '</section>',
            '<div class="simbar" id="bar"><span id="partLabel"></span><span id="clock">03:00:00</span><span id="progress"></span></div>',
            '<section class="sec" id="mcqWrap" style="display:none"><div id="mcqList"></div>'
            '<p><button class="simb" id="endMcq"><span class="ar">أنهي القسم الأول واعرض النتيجة</span><span class="en">Finish section one and see the result</span></button></p></section>',
            '<section class="sec" id="cbqWrap" style="display:none"><div id="cbqBody"></div></section>',
            '<section class="sec" id="result" style="display:none"></section>',
            '<p class="fine"><span class="ar">بنك الأسئلة: <a href="assets/bank-p1.js">الجزء الأول</a> و<a href="assets/bank-p2.js">الجزء الثاني</a>، والحالات: <a href="assets/cbq.js">CBQ</a>. كلها من تأليف الموقع على المنهج الرسمي.</span>'
            '<span class="en">Question bank: <a href="assets/bank-p1.js">Part 1</a> and <a href="assets/bank-p2.js">Part 2</a>; cases: <a href="assets/cbq.js">CBQ</a>. All written for this site from the official outline.</span></p>',
            '</div>',
            '<script src="assets/bank-p1.js"></script>',
            '<script src="assets/bank-p2.js"></script>',
            '<script src="assets/cbq.js"></script>',
            '<script src="assets/simulator.js?v=1"></script>']
    open(os.path.join(ROOT, 'simulator.html'), 'w', encoding='utf-8').write(
        B.page('محاكي امتحان CMA بالوقت — إتقان CMA',
               'Timed CMA exam simulator: 100 multiple-choice questions in three hours, a CBQ set in one hour, and the 50% gate, drawn from the full question bank.',
               SITE + '/simulator.html', ''.join(body)))
    print('simulator.html')


if __name__ == '__main__':
    gen_index()
    for p in PARTS: gen_part(p)
    gen_plan(); gen_exams(); gen_registration(); gen_formulas(); gen_misc(); gen_simulator()
