# -*- coding: utf-8 -*-
"""مصدر كل موضوع في منهج CMA الرسمي (IMA Content Specification Outlines، سارية من ١ سبتمبر ٢٠٢٤)."""
CSO_URL = 'https://www.imaglobal.org/assets/static/cma-content-specification-outlines-2024.Cr1Ox4aS.pdf'

SEC = {
 ('1','A'): ('قرارات التقارير المالية الخارجية', 'External Financial Reporting Decisions', 15),
 ('1','B'): ('التخطيط والموازنات والتنبؤ', 'Planning, Budgeting, and Forecasting', 20),
 ('1','C'): ('إدارة الأداء', 'Performance Management', 20),
 ('1','D'): ('إدارة التكلفة', 'Cost Management', 15),
 ('1','E'): ('الرقابة الداخلية', 'Internal Controls', 15),
 ('1','F'): ('التقنية والتحليلات', 'Technology and Analytics', 15),
 ('2','A'): ('تحليل القوائم المالية', 'Financial Statement Analysis', 20),
 ('2','B'): ('التمويل المؤسسي', 'Corporate Finance', 20),
 ('2','C'): ('تحليل قرارات الأعمال', 'Business Decision Analysis', 25),
 ('2','D'): ('إدارة مخاطر المؤسسة', 'Enterprise Risk Management', 10),
 ('2','E'): ('قرارات الاستثمار الرأسمالي', 'Capital Investment Decisions', 10),
 ('2','F'): ('الأخلاقيات المهنية', 'Professional Ethics', 15),
}

# slug: (part, section letter, area_ar, area_en, note_ar, note_en)
SRC = {
 'p1-01': (1,'A','القوائم المالية','Financial statements','',''),
 'p1-02': (1,'A','الاعتراف والقياس والتقييم','Recognition, measurement, and valuation','',''),
 'p1-03': (1,'B','التخطيط الاستراتيجي','Strategic planning','',''),
 'p1-04': (1,'B','مفاهيم الموازنة','Budgeting concepts','',''),
 'p1-05': (1,'B','أساليب التنبؤ','Forecasting techniques','',''),
 'p1-06': (1,'B','منهجيات الموازنة','Budgeting methodologies','',''),
 'p1-07': (1,'B','خطة الربح السنوية والجداول المساندة','Annual profit plan and supporting schedules','',''),
 'p1-08': (1,'B','التخطيط والتحليل على المستوى الأعلى','Top-level planning and analysis','',''),
 'p1-09': (1,'C','التكلفة وقياسات الانحراف','Cost and variance measures','',''),
 'p1-10': (1,'C','مراكز المسؤولية وقطاعات التقارير','Responsibility centers and reporting segments','',''),
 'p1-11': (1,'C','مقاييس الأداء','Performance measures','',''),
 'p1-12': (1,'D','مفاهيم القياس','Measurement concepts','',''),
 'p1-13': (1,'D','أنظمة التكلفة','Costing systems','',''),
 'p1-14': (1,'D','التكاليف غير المباشرة','Overhead costs','',''),
 'p1-15': (1,'D','إدارة سلسلة التوريد','Supply chain management','',''),
 'p1-16': (1,'D','تحسين العمليات','Business process improvement','',''),
 'p1-17': (1,'E','الحوكمة والمخاطر والامتثال','Governance, risk, and compliance','',''),
 'p1-18': (1,'E','رقابة الأنظمة وأمن المعلومات','System controls and security measures','',''),
 'p1-19': (1,'F','نظم المعلومات','Information systems','',''),
 'p1-20': (1,'F','حوكمة البيانات','Data governance','',''),
 'p1-21': (1,'F','التحول التقني لوظيفة التمويل','Technology-enabled finance transformation','',''),
 'p1-22': (1,'F','تحليلات البيانات','Data analytics','',''),
 'p2-01': (2,'A','التحليل المقارن للقوائم المالية','Comparative financial statement analysis','',''),
 'p2-02': (2,'A','النسب المالية','Financial ratios','',''),
 'p2-03': (2,'A','تحليل الربحية','Profitability analysis','',''),
 'p2-04': (2,'A','قضايا خاصة','Special issues','',''),
 'p2-05': (2,'B','المخاطر والعائد','Financial risk and return','',''),
 'p2-06': (2,'B','الإدارة المالية طويلة الأجل','Long-term financial management','',''),
 'p2-07': (2,'B','جمع رأس المال','Raising capital','',''),
 'p2-08': (2,'B','إدارة رأس المال العامل','Working capital management','',''),
 'p2-09': (2,'B','إدارة رأس المال العامل','Working capital management',
           'الاندماج والاستحواذ وإعادة الهيكلة بندان فرعيان رسميًا داخل هذا البند، مفصولان عندنا في موضوع مستقل.',
           'Mergers and acquisitions and restructuring are official sub-items of this area, shown here as a separate topic.'),
 'p2-10': (2,'B','التمويل الدولي','International finance','',''),
 'p2-11': (2,'C','تحليل التكلفة والحجم والربح','Cost/volume/profit analysis','',''),
 'p2-12': (2,'C','التحليل الحدّي','Marginal analysis','',''),
 'p2-13': (2,'C','التسعير','Pricing','',''),
 'p2-14': (2,'D','مخاطر المؤسسة','Enterprise risk','',''),
 'p2-15': (2,'E','عملية إعداد الموازنة الرأسمالية','Capital budgeting process','',''),
 'p2-16': (2,'E','أساليب تحليل الاستثمار','Capital investment analysis methods','',''),
 'p2-17': (2,'F','أخلاقيات الأعمال','Business ethics','',''),
 'p2-18': (2,'F','الأخلاقيات للممارس المحاسبي والمالي','Ethical considerations for management accounting and financial management professionals','',''),
 'p2-19': (2,'F','الأخلاقيات على مستوى المنظمة','Ethical considerations for the organization','',''),
}

from cso_subs import SUBS
from cso_subs_en import SUBS_EN

def ar_num(x):
    return str(x).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))

def source_html(slug):
    rec = SRC.get(slug)
    if not rec:
        return ''
    part, letter, area_ar, area_en, note_ar, note_en = rec
    sec_ar, sec_en, pct = SEC[(str(part), letter)]
    note = ''
    if note_ar:
        note = ('<div style="margin-top:6px"><span class="ar">%s</span><span class="en">%s</span></div>' % (note_ar, note_en))
    return ('<section class="sec" id="src"><h2><span class="ar">مصدر البند الرسمي</span><span class="en">Official source of this item</span></h2>'
            '<p><span class="ar">البند الرسمي: <b>%s. %s</b> — %s٪ (مستوى تغطية C) · البند الفرعي: <b>%s</b> · الجزء %s.</span>'
            '<span class="en">Official area: <b>%s. %s</b> — %d%% (coverage level C) · Subject area: <b>%s</b> · Part %d.</span></p>'
            '<p style="font-size:13.5px;color:#4a5b6c"><span class="ar">المصدر: IMA — CMA Content Specification Outlines، سارية من ١ سبتمبر ٢٠٢٤. '
            '<a href="%s" target="_blank" rel="noopener">ملف المنهج الرسمي</a></span>'
            '<span class="en">Source: IMA CMA Content Specification Outlines, effective 1 September 2024. '
            '<a href="%s" target="_blank" rel="noopener">Official outline PDF</a></span>'
            '<span dir="ltr" style="display:block;font-size:12px;color:#6b7f91;word-break:break-all">%s</span></p>%s</section>') % (
            letter, sec_ar, ar_num(pct), area_ar, ar_num(part),
            letter, sec_en, pct, area_en, part, CSO_URL, CSO_URL, CSO_URL, note)


def subs_html(slug):
    """قائمة البنود الفرعية الرسمية للموضوع (صياغة عربية مختصرة)."""
    items = SUBS.get(slug)
    if not items:
        return ''
    en = SUBS_EN.get(slug) or [''] * len(items)
    li = ''.join('<li style="margin:0 0 6px"><span class="ar">✔ %s</span><span class="en">&#10003; %s</span></li>'
                 % (a, b) for a, b in zip(items, en))
    return ('<section class="sec" id="subs"><h2><span class="ar">البنود الفرعية الرسمية</span>'
            '<span class="en">Official sub-topics</span></h2>'
            '<p><span class="ar">دي البنود الفرعية اللي المنهج الرسمي بيقسّم بيها البند، وكلها مشروحة جوّه الموضوع ده:</span>'
            '<span class="en">These are the official sub-items the outline splits this area into; each one is explained in this topic:</span></p>'
            '<ul style="line-height:1.9;padding-inline-start:22px">%s</ul></section>' % li)
