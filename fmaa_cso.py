# -*- coding: utf-8 -*-
"""منهج FMAA الرسمي (IMA — CSO سارية من ١ مارس ٢٠٢٤)."""
CSO_URL = 'https://www.imaglobal.org/assets/static/fmaa-content-specification-outlines.DSIporgR.pdf'

AREAS = {
 'fmaa-a': (1,'A','المحاسبة العامة والإدارة المالية','General Accounting and Financial Management',25,
   [('مصطلحات وتعريفات المحاسبة','Accounting terminology and definitions',
     ['دور المحاسبة في الأعمال','المحاسبة الإدارية مقابل المالية','أنواع الأعمال','معادلة الميزانية','المصطلحات الشائعة','المبادئ المحاسبية']),
    ('تسجيل معاملات الأعمال','Recording business transactions',
     ['القيد المزدوج','تحليل المعاملة','الدورة المحاسبية','قيد اليومية','دفتر الأستاذ','ميزان المراجعة']),
    ('أنواع وعناصر القوائم المالية','Types and elements of financial statements',
     ['تعريف الأصل والالتزام والإيراد والمصروف وحقوق الملكية','قائمة المركز المالي','قائمة الدخل','قائمة التغيرات في حقوق الملكية','قائمة التدفقات النقدية']),
    ('الرقابة الداخلية','Internal controls',
     ['مخاطر الرقابة الداخلية','الهيكل التنظيمي وفلسفة الإدارة','سياسات حفظ الأصول والتأكيد']),
    ('إدارة المالية اليومية للشركة','Managing a company daily finances',
     ['رأس المال العامل','إدارة النقد','إدارة المدينين','إدارة المخزون','إدارة الدائنين'])]),
 'fmaa-b': (2,'B','إعداد القوائم المالية وتحليلها','Financial Statement Preparation and Analysis',25,
   [('الاعتراف والقياس في القوائم المالية','Recognition and valuation in financial statements',
     ['تقييم الأصول','تقييم الالتزامات','الاعتراف بالإيراد','معاملات حقوق الملكية','قياس الدخل']),
    ('التحليل الأساسي للقوائم المالية','Basic financial statement analysis',
     ['القوائم ذات الحجم المشترك','القوائم بسنة أساس مشتركة']),
    ('تحليل النسب المالية','Financial statement ratio analysis',
     ['نسب السيولة','نسب الرفع','نسب النشاط','نسب الربحية'])]),
 'fmaa-c': (3,'C','التخطيط والموازنات','Planning and Budgeting',20,
   [('مفاهيم الموازنة','Budgeting concepts',
     ['أهداف الأداء','خصائص عملية موازنة ناجحة']),
    ('منهجيات الموازنة','Budgeting methodologies',
     ['الموازنة الشاملة','الموازنة المرنة','الموازنة المستمرة','الموازنة الصفرية']),
    ('خطة التشغيل السنوية والجداول المساندة','Annual operating plan and supporting schedules',
     ['الموازنات التشغيلية','الموازنات المالية','موازنة الإنفاق الرأسمالي'])]),
 'fmaa-d': (4,'D','إدارة التكلفة ومقاييس الأداء','Cost Management and Performance Metrics',20,
   [('مفاهيم قياس التكلفة','Cost measurement concepts',
     ['سلوك التكلفة وموضوع التكلفة','الثابتة مقابل المتغيرة','التكلفة الفعلية والعادية','التكلفة المعيارية','أنظمة تكلفة المنتج والخدمة']),
    ('التكاليف غير المباشرة الثابتة والمتغيرة','Variable and fixed overhead expenses',
     ['تصنيف الثابتة والمتغيرة والمختلطة','المعدلات على مستوى الشركة والأقسام','توزيع التكاليف غير المباشرة على المنتجات']),
    ('التكلفة ومقاييس الانحراف','Cost and variance measures',
     ['مقارنة النتائج الفعلية بالمخططة','الموازنة المرنة في تحليل الأداء','انحرافات السعر والكفاءة للمواد والعمالة','انحراف التكاليف غير المباشرة']),
    ('قياس الأداء','Performance measurement',
     ['ربحية المنتج','ربحية وحدة الأعمال','ربحية العميل','العائد على الاستثمار']),
    ('معلومات التكلفة للقرار','Cost information for decision making',
     ['تحليل التعادل','التكاليف الغارقة وتكلفة الفرصة','التكلفة الحدية والإيراد الحدّي'])]),
 'fmaa-e': (5,'E','الأخلاقيات المهنية','Professional Ethics',10,
   [('أخلاقيات الأعمال','Business ethics',
     ['اتخاذ القرار الأخلاقي','أنواع الاحتيال في الأعمال']),
    ('الاعتبارات الأخلاقية للمحاسب في المنشأة','Ethical considerations for accountants in business',
     ['بيان IMA للممارسة المهنية الأخلاقية','مثلث الاحتيال','تقييم المعضلات الأخلاقية وحلها'])]),
}

ORDER = ['fmaa-a','fmaa-b','fmaa-c','fmaa-d','fmaa-e']

def ar_num(x):
    return str(x).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))

def source_html(slug):
    n,letter,ar,en,pct,areas = AREAS[slug]
    subs_ar = sum(len(a[2]) for a in areas)
    return ('<section class="sec" id="src"><h2><span class="ar">مصدر المحتوى الرسمي</span><span class="en">Official source of this content</span></h2>'
            '<p><span class="ar">المحتوى ده مبني على منهج FMAA الرسمي من IMA: <b>%s. %s</b> — %s٪ من الامتحان (مستويات A وB)، وفيه %s بندًا فرعيًا.</span>'
            '<span class="en">This content follows the official IMA FMAA outline: <b>%s. %s</b> — %d%% of the exam (levels A and B), containing %d sub-items.</span></p>'
            '<p style="font-size:13.5px;color:#4a5b6c"><span class="ar">المصدر: IMA — FMAA Content Specification Outlines، سارية من ١ مارس ٢٠٢٤. '
            '<a href="%s" target="_blank" rel="noopener">ملف المنهج الرسمي</a></span>'
            '<span class="en">Source: IMA FMAA Content Specification Outlines, effective 1 March 2024. '
            '<a href="%s" target="_blank" rel="noopener">Official outline PDF</a></span>'
            '<span dir="ltr" style="display:block;font-size:12px;color:#6b7f91;word-break:break-all">%s</span></p></section>') % (
            letter, ar, ar_num(pct), ar_num(subs_ar), letter, en, pct, subs_ar, CSO_URL, CSO_URL, CSO_URL)

def subs_html(slug):
    n,letter,ar,en,pct,areas = AREAS[slug]
    rows=[]
    for i,(a_ar,a_en,subs) in enumerate(areas,1):
        rows.append('<li style="margin:0 0 8px"><b>%s. %s</b><ul style="margin:4px 0 0;padding-inline-start:20px">%s</ul></li>'
                    % (ar_num(i), a_ar, ''.join('<li style="margin:0">✔ %s</li>' % s for s in subs)))
    return ('<section class="sec" id="subs"><h2><span class="ar">بنود المنهج الرسمي</span><span class="en">Official outline items</span></h2>'
            '<p><span class="ar">المنهج الرسمي بيقسّم البند لكذا موضوع فرعي، وكلهم مشروحين جوّه الصفحة دي:</span>'
            '<span class="en">The official outline splits this area into the sub-items below, and each one is explained on this page:</span></p>'
            '<ul style="line-height:1.9;padding-inline-start:20px">%s</ul></section>' % ''.join(rows))
