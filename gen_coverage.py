# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B, topics

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cma.itqan-ifrs.com'
SPEC = 'https://www.imaglobal.org/assets/static/cma-content-specification-outlines-2024.Cr1Ox4aS.pdf'

def AR(n):
    return str(n).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))

SUB = {
 (1,'A'): [('القوائم المالية: الميزانية وقائمة الدخل والتغير في حقوق الملكية والتدفقات النقدية والقوائم المجمعة والتقرير المتكامل','Financial statements'),
           ('الاعتراف والقياس والتقييم: الأصول والالتزامات ومعاملات حقوق الملكية والإيراد وقياس الدخل والفروق الجوهرية بين US GAAP وIFRS','Recognition, measurement, and valuation')],
 (1,'B'): [('التخطيط الاستراتيجي','Strategic planning'),('مفاهيم الموازنة','Budgeting concepts'),
           ('أساليب التنبؤ: الانحدار ومنحنى التعلم والقيمة المتوقعة','Forecasting techniques'),
           ('منهجيات الموازنة: الخطة السنوية والمشروعات وABC والموازنة الصفرية والمستمرة والمرنة','Budgeting methodologies'),
           ('خطة الربح السنوية والجداول المساندة','Annual profit plan and supporting schedules'),
           ('التخطيط والتحليل على المستوى الأعلى: الدخل التقديري وإسقاط القوائم والتدفقات','Top-level planning and analysis')],
 (1,'C'): [('التكلفة وقياسات الانحراف: الفعلي مقابل المخطط والموازنة المرنة والاستثناءات والتكاليف المعيارية','Cost and variance measures'),
           ('مراكز المسؤولية وقطاعات التقارير: الأنواع وأسعار التحويل وهامش المساهمة','Responsibility centers and reporting segments'),
           ('مقاييس الأداء: ربحية المنتج والوحدة والعميل وROI وRI وKPI وبطاقة الأداء','Performance measures')],
 (1,'D'): [('مفاهيم القياس: أنواع التكلفة وسلوكها والفعلي والطبيعي والمعياري والاستيعابي والمتغير والمشترك','Measurement concepts'),
           ('أنظمة التكلفة: الأوامر وABC وتكلفة دورة الحياة وغيرها','Costing systems'),
           ('التكاليف غير المباشرة: الثابتة والمتغيرة والقسمية وأساس التوزيع وتوزيع أقسام الخدمات','Overhead costs'),
           ('إدارة سلسلة التوريد: الإنتاج الرشيق وERP وإدارة الطاقة','Supply chain management'),
           ('تحسين العمليات: سلسلة القيمة والقيمة المضافة وإعادة التصميم والتحسين المستمر والمقارنة المرجعية وتكلفة الجودة','Business process improvement')],
 (1,'E'): [('الحوكمة والمخاطر والامتثال: هيكل الرقابة وسياساتها ومخاطرها وأساليب الاختبار وعلاج القصور وحوكمة الشركات والمراجعة الخارجية','Governance, risk, and compliance'),
           ('رقابة الأنظمة وأمن المعلومات: رقابة النظام والتطبيقات والتقنية والنسخ الاحتياطي واستمرارية الأعمال','System controls and security measures')],
 (1,'F'): [('نظم المعلومات: المحاسبية وERP وإدارة أداء المؤسسة','Information systems'),
           ('حوكمة البيانات: السياسات ودورة حياة البيانات وإدارتها ومواجهة الاختراقات','Data governance'),
           ('التحول التقني للتمويل: دورة حياة تطوير النظام والأتمتة والتطبيقات المبتكرة','Technology-enabled finance transformation'),
           ('تحليلات البيانات: ذكاء الأعمال والتنقيب وأنواع التحليلات والتصور','Data analytics')],
 (2,'A'): [('التحليل المقارن: القوائم ذات الحجم المشترك وسنة الأساس والاتجاه','Comparative financial statement analysis'),
           ('النسب المالية: السيولة والرفع والنشاط والربحية والسوقية','Financial ratios'),
           ('تحليل الربحية: قياس الدخل والإيراد وتكلفة المبيعات والمصروفات وتحليل الانحراف','Profitability analysis'),
           ('قضايا خاصة: أثر العملة والتضخم وتغير المعالجة المحاسبية والمفهوم الاقتصادي للدخل وجودة الربح','Special issues')],
 (2,'B'): [('المخاطر والعائد: حساب العائد وأنواع المخاطر والعلاقة بينهما','Financial risk and return'),
           ('الإدارة المالية طويلة الأجل: هيكل الفائدة والأدوات وتكلفة رأس المال والتقييم','Long-term financial management'),
           ('جمع رأس المال: الأسواق والمؤسسات والطرح العام وسياسة التوزيع والتأجير والتمويل بالدين','Raising capital'),
           ('إدارة رأس المال العامل: صافي رأس المال العامل والنقد والأوراق المالية والعملاء والمخزون والائتمان قصير الأجل','Working capital management'),
           ('إعادة هيكلة الشركات: الاندماج والاستحواذ وصوره الأخرى','Corporate restructuring'),
           ('التمويل الدولي: أنظمة الصرف وإدارة مخاطر المعاملات وتمويل التجارة','International finance')],
 (2,'C'): [('تحليل التكلفة والحجم والربح: التعادل والأحجام البديلة وتعدد المنتجات','Cost/volume/profit analysis'),
           ('التحليل الحدّي: التكاليف الغارقة والبديلة والإيراد الحدّي والطلبات الخاصة وصنع أو شراء والاستكمال والاستبعاد','Marginal analysis'),
           ('التسعير: المنهجيات والتكلفة المستهدفة والمرونة ودورة حياة المنتج وهيكل السوق','Pricing')],
 (2,'D'): [('مخاطر المؤسسة: الأنواع والتحديد والتقييم واستراتيجيات التخفيف والإدارة','Enterprise risk')],
 (2,'E'): [('عملية الموازنة الرأسمالية: المراحل والتدفقات الإضافية والضرائب وعدم اليقين ومعدلات الخصم','Capital budgeting process'),
           ('أساليب التحليل: NPV وIRR وفترة الاسترداد والمقارنة بينها وتحليل الحساسية','Capital investment analysis methods')],
 (2,'F'): [('أخلاقيات الأعمال: صنع القرار الأخلاقي وأنواع الاحتيال','Business ethics'),
           ('اعتبارات أخلاقية للمحاسب الإداري: معايير IMA ومثلث الاحتيال وحل المعضلات','Ethical considerations for professionals'),
           ('اعتبارات أخلاقية للمنظمة: الثقافة والقيادة والامتثال والمسؤولية والاستدامة وأخلاقيات البيانات','Ethical considerations for the organization')],
}

body = ['<h1><span class="ar">تغطية المنهج الرسمي</span><span class="en">Official syllabus coverage</span></h1>',
 '<p class="sub"><span class="ar">المنهج الرسمي لـ CMA جزآن، واثنتا عشرة منطقة، وواحد وأربعون بندًا فرعيًا. الجدول يعرض كل منطقة رسمية بوزنها الرسمي كما نشرته IMA، وبنودها الفرعية بالاسم، والموضوع المنشور الذي يغطيها. والوزن هنا رسمي ومنشور، بخلاف ESAA التي لا تنشر أوزانًا.</span>'
 '<span class="en">The official CMA outline has two parts, twelve areas and forty-one sub-areas. The table shows each official area with the weight IMA publishes, its sub-areas by name, and the published topics covering them. Unlike ESAA, the weights here are published officially.</span></p>']

body.append('<section class="sec"><h2><span class="ar">الجدول</span><span class="en">The table</span></h2><div class="tw"><table class="covtable"><thead><tr>'
 '<th><span class="ar">الجزء</span><span class="en">Part</span></th>'
 '<th><span class="ar">المنطقة الرسمية</span><span class="en">Official area</span></th>'
 '<th><span class="ar">الوزن الرسمي</span><span class="en">Official weight</span></th>'
 '<th><span class="ar">البنود الفرعية</span><span class="en">Sub-areas</span></th>'
 '<th><span class="ar">بنود بدون موضوع</span><span class="en">Sub-areas with no topic</span></th>'
 '<th><span class="ar">موضوعاتنا</span><span class="en">Our topics</span></th></tr></thead><tbody>')

tot_topics = 0; tot_sub = 0; tot_missing = 0
for part in topics.PARTS:
    secs = part['sections']
    for i, s in enumerate(secs):
        k = s['k']
        lv = ('<td rowspan="%d"><b>%s</b><br><span class="en">Part %d</span></td>' % (len(secs), AR(part['n']), part['n'])) if i == 0 else ''
        subs = SUB[(part['n'], k)]
        subs_html = '<ul class="cov">%s</ul>' % ''.join('<li><span class="ar">%s</span><span class="en">%s</span></li>' % (a, e) for a, e in subs)
        lis = []
        for t in s['topics']:
            slug = t[0]
            if os.path.exists(os.path.join(ROOT, slug + '.html')):
                lis.append('<li><a href="%s.html">%s<br><span class="en">%s</span></a></li>' % (slug, t[1], t[2]))
                tot_topics += 1
        tp_html = '<ul class="cov">%s</ul>' % ''.join(lis)
        n_sub = len(subs); n_top = len(s['topics']); missing = max(0, n_sub - n_top)
        tot_sub += n_sub; tot_missing += missing
        miss = '<span class="ok">٠</span>' if missing == 0 else '<b class="gapn">%s من %s</b>' % (AR(missing), AR(n_sub))
        body.append('<tr>%s<td><b>%s</b><br><span class="en">%s</span></td><td><b>%s٪</b></td><td>%s</td><td>%s</td><td>%s</td></tr>'
                    % (lv, s['ar'], s['en'], AR(s['pct']), subs_html, miss, tp_html))
body.append('</tbody></table></div>'
 '<p class="fine"><span class="ar">إجمالي الموضوعات المنشورة: %s. وإجمالي البنود الفرعية الرسمية: %s بندًا في ١٢ منطقة، منها %s بلا موضوع.</span>'
 '<span class="en">Published topics listed: %s. Official sub-areas: %s across 12 areas, of which %s have no topic.</span></p></section>'
 % (AR(tot_topics), AR(tot_sub), AR(tot_missing), AR(tot_topics), AR(tot_sub), AR(tot_missing)))

body.append('<section class="sec"><h2><span class="ar">بنية الامتحان</span><span class="en">Exam structure</span></h2>'
 '<div class="ar"><p>الجزءان مدة كل منهما أربع ساعات: ١٠٠ سؤال اختيار من متعدد ثم مجموعتا CBQ. وكل المناطق في الجزئين بمستوى تغطية C، أي المستويات الستة كلها: معرفة وفهم وتطبيق وتحليل وتركيب وتقييم، وفق ما تنص عليه الوثيقة الرسمية. والأوزان في الجدول أعلاه هي أوزان IMA المنشورة، وتُقرأ من الوثيقة الرسمية.</p></div>'
 '<div class="en"><p>Each part is four hours: 100 multiple-choice questions then two CBQ sets. Every area in both parts is coverage level C, meaning all six skill levels apply, as the official document states. The weights above are the weights IMA publishes and are read from the official document.</p></div>'
 '<p class="fine"><span class="ar">المصدر: IMA — <a href="%s" target="_blank" rel="noopener">CMA Content Specification Outlines</a>، ساري من ١ سبتمبر ٢٠٢٤. وصفحة الشهادة الرسمية: <a href="https://www.imanet.org/cma-certification" target="_blank" rel="noopener">imanet.org/cma-certification</a>.</span>'
 '<span class="en">Source: IMA CMA Content Specification Outlines, effective September 1, 2024.</span></p></section>' % SPEC)

body.append('<section class="sec"><h2><span class="ar">قاعدة المحتوى</span><span class="en">The content rule</span></h2>'
 '<div class="ar"><p>كل موضوع مكتوب من الصفر على بنود المنهج الرسمي: الشرح والأمثلة والأرقام والأسئلة من تأليفنا، ولا ننسخ نصوصًا من مواد IMA أو Wiley أو Gleim أو غيرها، ولا نعيد نشر أسئلة امتحانات سابقة. وأي رقم رسمي (رسوم، مواعيد، نسب) لا يُذكر إلا مع رابط مصدره الرسمي.</p></div>'
 '<div class="en"><p>Every topic is written from scratch against the official outline items: explanations, examples, numbers and questions are ours, with no text copied from IMA, Wiley, Gleim or any other protected material, and no past exam questions republished. Any official figure appears only with a link to its official source.</p></div></section>')

html = B.page('تغطية المنهج الرسمي — إتقان CMA',
  'Official CMA content outline mapped area by area and sub-area by sub-area to the published topics that cover them.',
  SITE + '/coverage.html', ''.join(body))
CSS = ('<style>.cov{margin:0;padding-inline-start:1.1em}.cov li{margin:.25em 0;font-size:.95em}'
       '.covtable{width:100%;border-collapse:collapse}.covtable th,.covtable td{border:1px solid #e3ddcf;padding:.5em;vertical-align:top;text-align:start}'
       '.covtable thead th{background:#f6f2e8}.covtable td a{color:#0d3b66}.gapn{color:#8a2b1f}.ok{color:#2e6b3e;font-weight:700}'
       '@media (max-width:640px){.tw{overflow:visible}.covtable thead{display:none}.covtable,.covtable tbody,.covtable tr,.covtable td{display:block;width:auto}'
       '.covtable tr{border:1px solid #e3ddcf;border-radius:12px;margin:.7em 0;padding:.7em .8em;background:#fff}.covtable td{border:0;padding:.25em 0}.covtable td:empty{display:none}}</style>')
html = html.replace('</head>', CSS + '</head>', 1)
open(os.path.join(ROOT, 'coverage.html'), 'w', encoding='utf-8').write(html)
print('written; topics', tot_topics, 'sub-areas', tot_sub, 'missing', tot_missing)
