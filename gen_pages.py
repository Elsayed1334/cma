# -*- coding: utf-8 -*-
import os, sys, html, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B
from topics import PARTS

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cma.itqan-ifrs.com'

def esc(t): return html.escape(str(t), quote=False)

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
                '<a class="chip" href="exams.html"><span class="ar">بنية الامتحان</span><span class="en">Exam structure</span></a></div>')
    body.append('<section class="sec"><h2><span class="ar">الجزئان</span><span class="en">The two parts</span></h2><div class="grid">')
    for p in PARTS:
        nt = len([t for s in p['sections'] for t in s['topics']])
        npub = len([t for s in p['sections'] for t in s['topics'] if published(t[0])])
        body.append(card('الجزء %d' % p['n'], 'Part %d' % p['n'], 'part%d.html' % p['n'],
                         p['ar'].split(': ', 1)[1], p['en'].split(': ', 1)[1]))
    body.append('</div><p class="fine"><span class="ar">%d موضوعًا في المنهج · %d منشور حتى الآن، والباقي بيتنزّل على دفعات.</span><span class="en">%d topics in the outline · %d published so far, the rest arriving in batches.</span></p></section>' % (total, pub, total, pub))
    body.append('<section class="sec"><h2><span class="ar">كل موضوع فيه إيه</span><span class="en">What every topic contains</span></h2><div class="grid">')
    for a, e, d_ar, d_en in [
        ('شجرة الفهم', 'Understanding tree', 'خريطة الموضوع كاملة قبل أي تفصيل', 'The whole topic mapped before the detail'),
        ('الفكرة ببساطة', 'The idea', 'لماذا يهم الموضوع ومن أين يبدأ الحل', 'Why it matters and where the solution starts'),
        ('التفاصيل بند بند', 'Detail by detail', 'كل بند في المنهج مشروح ومربوط بالمعيار', 'Every outline item explained'),
        ('الإفصاح والعرض', 'Disclosure', 'ما يُعرض وما يُفصح عنه وكيف يُستخدم إداريًا', 'What is presented and how managers use it'),
        ('مثال رقمي موسّع', 'Worked example', 'أرقام كاملة بقيود وجداول ومصفوفات', 'Full numbers with entries and schedules'),
        ('نقاط للحفظ وأخطاء', 'Memory and mistakes', 'أهم ما يُحفظ وأكثر ما يُخطئ فيه الدارسون', 'What to memorise and where candidates slip'),
        ('أسئلة بإجابات', 'Questions', 'اختيار من متعدد ومقالي بإجابات مشروحة', 'MCQs and essays with explained answers'),
        ('ملخص ومعادلات وPDF', 'Summary, formulas, PDF', 'ملخص الفصل وقوانينه وملف تحميل', 'Chapter summary, formulas and a download')]:
        body.append(card(a, e, '#', d_ar, d_en))
    body.append('</div></section>')
    body.append('<section class="sec"><h2><span class="ar">بنية الامتحان</span><span class="en">Exam structure</span></h2>'
                '<div class="ar"><ul><li>كل جزء أربع ساعات: ١٠٠ سؤال اختيار من متعدد (٣ ساعات) ومقالتان (ساعة).</li>'
                '<li>الأسئلة المقالية تحتاج إجابة مكتوبة وأخرى كمية معًا، بإجابة مرتبة ومترابطة.</li>'
                '<li>النجاح من ٣٦٠ درجة من ٥٠٠ في كل جزء، والدرجات لا تُجمع بين الجزئين.</li>'
                '<li>الدرجات على مستويات: معرفة وفهم وتطبيق وتحليل وتركيب وتقييم، وأغلب مواضيع الجزئين بمستوى C.</li></ul></div>'
                '<div class="en"><ul><li>Each part is four hours: 100 multiple-choice questions (three hours) and two essays (one hour).</li>'
                '<li>Essays require both written and quantitative answers, presented logically.</li>'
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
def gen_part(p):
    body = []
    body.append('<div class="crumb"><span class="ar">الجزء %d</span><span class="en">Part %d</span></div>' % (p['n'], p['n']))
    body.append('<h1><span class="ar">%s</span><span class="en">%s</span></h1>' % (esc(p['ar'].split(': ',1)[1]), esc(p['en'].split(': ',1)[1])))
    body.append('<p class="sub"><span class="ar">الأقسام الستة بنسبها الرسمية، وكل موضوع بصفحة كاملة.</span><span class="en">The six sections with their official weights, each topic on its own page.</span></p>')
    for s in p['sections']:
        body.append('<section class="sec"><h2><span class="ar">%s. %s — %d%%</span><span class="en">%s. %s — %d%%</span></h2>' % (s['k'], esc(s['ar']), s['pct'], s['k'], esc(s['en']), s['pct']))
        rows = []
        for slug, ta, te in s['topics']:
            if published(slug):
                rows.append('<tr><td><a href="%s.html"><span class="ar">%s</span><span class="en">%s</span></a></td><td style="white-space:nowrap"><a class="chip" href="pdfs/%s.pdf" target="_blank" rel="noopener">PDF</a></td></tr>' % (slug, esc(ta), esc(te), slug))
            else:
                rows.append('<tr><td><span class="ar">%s</span><span class="en">%s</span></td><td><span class="muted" style="font-size:13px"><span class="ar">قيد الإعداد</span><span class="en">In progress</span></span></td></tr>' % (esc(ta), esc(te)))
        body.append('<div class="tw"><table><thead><tr><th><span class="ar">الموضوع</span><span class="en">Topic</span></th><th>PDF</th></tr></thead><tbody>%s</tbody></table></div></section>' % ''.join(rows))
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
            '<li>في الأسبوع ١٢ حل امتحانًا كاملًا بالوقت (٣ ساعات للاختيار من متعدد وساعة للمقالي).</li></ul></div>'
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
            '</style>')

LETTERS = ['A', 'B', 'C', 'D']

def _mcq_block(items):
    out = ['<ol class="qlist" type="1">']
    for i, m in enumerate(items, 1):
        out.append('<li class="q"><p><span class="ar">%s</span><span class="en">%s</span></p><ol type="A">' % (esc(m['q_ar']), esc(m['q_en'])))
        for j, (oa, oe) in enumerate(zip(m['opts_ar'], m['opts_en'])):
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
    return ('<details><summary><span class="ar">مفتاح الإجابة والشرح (٤٠ سؤالًا)</span>'
            '<span class="en">Answer key and explanations (40 questions)</span></summary>'
            '<div class="tw"><table class="keyt"><thead><tr>'
            '<th><span class="ar">السؤال</span><span class="en">Q</span></th>'
            '<th><span class="ar">الإجابة</span><span class="en">Answer</span></th>'
            '<th><span class="ar">الشرح</span><span class="en">Explanation</span></th>'
            '<th><span class="ar">الموضوع</span><span class="en">Topic</span></th>'
            '</tr></thead><tbody>' + ''.join(rows) + '</tbody></table></div></details>')

def _essay_block(items):
    out = []
    for i, e in enumerate(items, 1):
        out.append('<div class="q"><p><b>%d.</b> <span class="ar">%s</span><span class="en">%s</span>'
                   '<span class="mks">20</span></p>' % (i, esc(e['q_ar']), esc(e['q_en'])))
        out.append('<p class="fine"><a href="%s.html"><span class="ar">%s</span><span class="en">%s</span></a></p>' % (
            e['topic'], esc(e['topic_ar']), esc(e['topic_en'])))
        out.append('<details><summary><span class="ar">نموذج الإجابة</span><span class="en">Model answer</span></summary><div class="ar"><ul>')
        for p in e['a_ar']:
            out.append('<li>%s</li>' % esc(p))
        out.append('</ul></div><div class="en"><ul>')
        for p in e['a_en']:
            out.append('<li>%s</li>' % esc(p))
        out.append('</ul></div></details></div>')
    return ''.join(out)

def gen_exams():
    data = json.load(open(os.path.join(ROOT, 'data', 'exams.json'), encoding='utf-8'))
    body = ['<h1><span class="ar">امتحانات CMA الكاملة والاستعداد لها</span><span class="en">Full CMA mock exams and how to prepare</span></h1>',
            '<p class="sub"><span class="ar">بنية الامتحان، وتوزيع الوقت، وامتحانا محاكاة كاملان للجزئين — ٤٠ سؤال اختيار من متعدد و٣ أسئلة مقالية لكل جزء، بإجابات مشروحة مخفية تحت كل امتحان.</span>'
            '<span class="en">The exam format, time strategy, and two complete mocks — 40 multiple-choice questions and 3 essays per part, with explained answers hidden under each exam.</span></p>',
            EXAM_CSS,
            '<section class="sec"><h2><span class="ar">الشكل الرسمي</span><span class="en">The official format</span></h2><div class="tw"><table><thead><tr><th><span class="ar">البند</span><span class="en">Item</span></th><th><span class="ar">التفصيل</span><span class="en">Detail</span></th></tr></thead><tbody>'
            '<tr><td><span class="ar">المدة</span><span class="en">Duration</span></td><td><span class="ar">٤ ساعات لكل جزء</span><span class="en">4 hours per part</span></td></tr>'
            '<tr><td><span class="ar">الاختيار من متعدد</span><span class="en">Multiple choice</span></td><td><span class="ar">١٠٠ سؤال في ٣ ساعات</span><span class="en">100 questions in 3 hours</span></td></tr>'
            '<tr><td><span class="ar">المقالي</span><span class="en">Essays</span></td><td><span class="ar">مقالتان في ساعة، إجابة مكتوبة وكمية</span><span class="en">2 essays in 1 hour, written and quantitative</span></td></tr>'
            '<tr><td><span class="ar">النجاح</span><span class="en">Passing score</span></td><td><span class="ar">٣٦٠ من ٥٠٠ لكل جزء</span><span class="en">360 out of 500 per part</span></td></tr>'
            '<tr><td><span class="ar">الوزن</span><span class="en">Weighting</span></td><td><span class="ar">حسب نسب الأقسام الرسمية</span><span class="en">By the official section weights</span></td></tr>'
            '</tbody></table></div><p class="fine"><span class="ar">المصدر: المحتوى الرسمي لامتحان CMA — IMA، ساري من ١ سبتمبر ٢٠٢٤.</span><span class="en">Source: IMA CMA Content Specification Outlines, effective September 1, 2024.</span></p></section>',
            '<section class="sec"><h2><span class="ar">توزيع الوقت داخل الامتحان</span><span class="en">Budgeting time in the exam</span></h2><div class="ar"><ul>'
            '<li>١٠٠ سؤال في ١٨٠ دقيقة = ١٫٨ دقيقة للسؤال. أي سؤال ياخد أكثر من ٣ دقائق يُعلَّم ويُرجع له في الآخر.</li>'
            '<li>لا تترك سؤالًا فارغًا: لا توجد خصومات على التخمين.</li>'
            '<li>المقالي: اقرأ المطلوب أولًا، وابدأ بالحساب ثم اكتب الشرح. الإجابة المرتبة بجدول تكسب درجات أكثر من فقرة طويلة غير منظمة.</li>'
            '<li>اذكر المعادلة قبل التعويض؛ التصحيح يعطي درجات للخطوات.</li></ul></div>'
            '<div class="en"><ul><li>100 questions in 180 minutes is 1.8 minutes each. Flag anything over three minutes and return to it.</li>'
            '<li>Never leave a blank: there is no penalty for guessing.</li>'
            '<li>Essays: read the requirement first, compute, then explain. A clear table scores better than a long unstructured paragraph.</li>'
            '<li>Write the formula before substituting; marks are given for steps.</li></ul></div></section>']

    body.append('<section class="sec"><h2><span class="ar">كيف تستخدم الامتحانين</span><span class="en">How to use the two mocks</span></h2>'
                '<div class="ar"><ul><li>حلّ الامتحان كاملًا بلا توقف ولا مراجعة للكتاب، وسجّل الزمن الفعلي لكل قسم.</li>'
                '<li>صحّح من مفتاح الإجابة، ثم ارجع لصفحة الموضوع لأي سؤال أخطأت فيه — الرابط تحت كل سؤال.</li>'
                '<li>الدرجة المستهدفة ٧٢٪ (تعادل ٣٦٠ من ٥٠٠). أقل من ذلك يعني إعادة الموضوعات التي جاءت منها الأسئلة الخاطئة.</li>'
                '<li>المقالي: اكتب الإجابة كاملة بجدول وحساب قبل النظر لنموذج الإجابة، ثم قارن الخطوات لا النتيجة فقط.</li></ul></div>'
                '<div class="en"><ul><li>Sit the whole exam without stopping or referring to the notes, and record your actual time per section.</li>'
                '<li>Mark it from the answer key, then open the topic page for every question you missed — the link is under each question.</li>'
                '<li>Aim for 72% (equivalent to 360 out of 500). Below that, redo the topics behind the missed questions.</li>'
                '<li>Essays: write the full answer with a table and computations before opening the model answer, then compare the steps, not just the result.</li></ul></div></section>')

    for key in ('exam1', 'exam2'):
        ex = data[key]
        body.append('<section class="sec"><h2><span class="ar">%s</span><span class="en">%s</span></h2>'
                    '<p class="sub"><span class="ar">%s</span><span class="en">%s</span></p>' % (
                        esc(ex['title_ar']), esc(ex['title_en']), esc(ex['sub_ar']), esc(ex['sub_en'])))
        body.append('<h3><span class="ar">القسم الأول: اختيار من متعدد — ٤٠ درجة</span><span class="en">Section one: multiple choice — 40 marks</span></h3>')
        body.append(_mcq_block(ex['mcq']))
        body.append(_key_block(ex['mcq']))
        body.append('<h3><span class="ar">القسم الثاني: أسئلة مقالية — ٦٠ درجة</span><span class="en">Section two: essays — 60 marks</span></h3>')
        body.append(_essay_block(ex['essay']))
        body.append('</section>')

    open(os.path.join(ROOT, 'exams.html'), 'w', encoding='utf-8').write(
        B.page('امتحانات CMA الكاملة — إتقان CMA', 'Two full CMA mock exams with explained answer keys, both parts.', SITE + '/exams.html', ''.join(body)))
    print('exams.html')

# ---------- misc ----------
def gen_misc():
    logo = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0b3b5b"/>'
            '<path d="M14 44V26h6v18zM28 44V20h6v24zM42 44V32h6v12z" fill="#14b8a6"/>'
            '<circle cx="45" cy="20" r="6" fill="#f6b73c"/></svg>')
    open(os.path.join(ROOT, 'assets', 'logo.svg'), 'w', encoding='utf-8').write(logo)
    open(os.path.join(ROOT, 'CNAME'), 'w').write('cma.itqan-ifrs.com\n')
    open(os.path.join(ROOT, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n' % SITE)
    urls = ['/', '/part1.html', '/part2.html', '/plan.html', '/exams.html']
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

if __name__ == '__main__':
    gen_index()
    for p in PARTS: gen_part(p)
    gen_plan(); gen_exams(); gen_misc()
