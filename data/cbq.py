# -*- coding: utf-8 -*-
"""حالات CBQ أصلية لامتحانَي المحاكاة — من تأليفنا، على نمط صيغة IMA الجديدة."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))

CBQ = {}

CBQ['exam1'] = [
{
 'title_ar': 'المجموعة ١: شركة النور للتصنيع — الموازنة المرنة والانحرافات',
 'title_en': 'Set 1: Al-Noor Manufacturing — flexible budget and variances',
 'case_ar': ('شركة النور تصنع وحدة واحدة، وقد أعدّت موازنتها السنوية على إنتاج ١٠٬٠٠٠ وحدة. '
   'المعايير لكل وحدة: ٢ كجم من المادة الخام بسعر ٢٠ للكيلو (٤٠ للوحدة)، و٠٫٥ ساعة عمل مباشر بأجر ٦٠ للساعة (٣٠ للوحدة)، '
   'والتكلفة الصناعية المتغيرة ١٢ لكل ساعة عمل مباشر. الموازنة الثابتة للتكاليف الصناعية غير المباشرة ٣٠٠٬٠٠٠ سنويًا، '
   'وتُحمَّل على الإنتاج بمعدل ٣٠ للساعة على أساس الطاقة العادية ١٠٬٠٠٠ ساعة عمل مباشر. '
   'في نهاية السنة بلغ الإنتاج الفعلي ٩٬٦٠٠ وحدة فقط بسبب توقف خط لمدة أسبوعين. '
   'استهلكت الشركة ١٩٬٨٠٠ كجم من المادة الخام بتكلفة فعلية ٤١٥٬٨٠٠، وسجّلت ٤٬٧٠٠ ساعة عمل مباشر بتكلفة ٢٩١٬٤٠٠. '
   'بلغت التكاليف الصناعية المتغيرة الفعلية ٥٨٬٠٠٠، والتكاليف الصناعية الثابتة الفعلية ٣٠٥٬٠٠٠. '
   'طلب المدير المالي من المحاسب الإداري تحليل الانحرافات قبل اجتماع مجلس الإدارة، مع تحديد أي الانحرافات مسؤولية الإنتاج وأيها مسؤولية الشراء، '
   'وحساب ما كانت الموازنة المرنة ستبلغه عند الحجم الفعلي، لأن مقارنة الفعلي بالموازنة الأصلية على ١٠٬٠٠٠ وحدة ستُظهر انحرافات مضللة. '
   'الشركة تبيع الوحدة بـ١٢٠، ولا يوجد مخزون تحت التشغيل في بداية أو نهاية السنة. '
   'الطاقة العادية ١٠٬٠٠٠ ساعة عمل مباشر، وتعتبر الإدارة المدى من ٨٬٠٠٠ إلى ١١٬٠٠٠ ساعة مدى ملائمًا. '
   'وطلب مجلس الإدارة أيضًا تفسيرًا لانحراف التكاليف الثابتة، لأن الطاقة لم تُستخدم كاملة، وبيان ما إذا كان الانحراف ناتجًا عن الإنفاق أم عن الطاقة العاطلة.'),
 'case_en': ('Al-Noor produces a single product and prepared its annual budget at 10,000 units. '
   'Standards per unit: 2 kg of raw material at 20 per kg (40 per unit), 0.5 direct labour hour at 60 per hour (30 per unit), '
   'and variable overhead of 12 per direct labour hour. Budgeted fixed overhead is 300,000 a year, applied at 30 per direct labour hour '
   'based on normal capacity of 10,000 direct labour hours. '
   'Actual output was only 9,600 units because a line stopped for two weeks. '
   'The company used 19,800 kg of material costing 415,800 and recorded 4,700 direct labour hours costing 291,400. '
   'Actual variable overhead was 58,000 and actual fixed overhead 305,000. '
   'The finance director asked the management accountant for a variance analysis before the board meeting, identifying which variances are '
   'the responsibility of production and which of purchasing, and for the flexible budget at actual volume, because comparing actual with the '
   'original 10,000-unit budget would show misleading variances. The selling price is 120 per unit, and there is no opening or closing work in process. '
   'Normal capacity is 10,000 direct labour hours and management treats 8,000 to 11,000 hours as the relevant range. '
   'The board also asked for an explanation of the fixed overhead variance, since capacity was not fully used, and for a statement of whether it came from spending or from idle capacity.'),
 'marks': 30,
 'questions': [
  {'type_ar': 'حساب', 'type_en': 'Calculation', 'marks': 7,
   'q_ar': 'احسب انحراف سعر المادة الخام وانحراف كمية المادة الخام، وبيّن لكل منهما هل هو ملائم أم غير ملائم.',
   'q_en': 'Compute the direct material price variance and the material quantity variance, and state whether each is favourable or unfavourable.',
   'a_ar': ['السعر الفعلي للكيلو = ٤١٥٬٨٠٠ ÷ ١٩٬٨٠٠ = ٢١.',
            'انحراف السعر = (٢٠ − ٢١) × ١٩٬٨٠٠ = ١٩٬٨٠٠ غير ملائم (مسؤولية الشراء).',
            'الكمية المعيارية للحجم الفعلي = ٩٬٦٠٠ × ٢ = ١٩٬٢٠٠ كجم.',
            'انحراف الكمية = (١٩٬٢٠٠ − ١٩٬٨٠٠) × ٢٠ = ١٢٬٠٠٠ غير ملائم (مسؤولية الإنتاج).'],
   'a_en': ['Actual price per kg = 415,800 ÷ 19,800 = 21.',
            'Price variance = (20 − 21) × 19,800 = 19,800 unfavourable (purchasing responsibility).',
            'Standard quantity for actual output = 9,600 × 2 = 19,200 kg.',
            'Quantity variance = (19,200 − 19,800) × 20 = 12,000 unfavourable (production responsibility).']},
  {'type_ar': 'ملء فراغ', 'type_en': 'Fill in the blank', 'marks': 6,
   'q_ar': 'احسب انحراف معدل الأجر وانحراف كفاءة العمل المباشر، ثم اكتب صافي انحراف العمل المباشر.',
   'q_en': 'Compute the labour rate variance and the labour efficiency variance, then state the net direct labour variance.',
   'a_ar': ['المعدل الفعلي = ٢٩١٬٤٠٠ ÷ ٤٬٧٠٠ = ٦٢.',
            'انحراف المعدل = (٦٠ − ٦٢) × ٤٬٧٠٠ = ٩٬٤٠٠ غير ملائم.',
            'الساعات المعيارية = ٩٬٦٠٠ × ٠٫٥ = ٤٬٨٠٠ ساعة.',
            'انحراف الكفاءة = (٤٬٨٠٠ − ٤٬٧٠٠) × ٦٠ = ٦٬٠٠٠ ملائم.',
            'صافي انحراف العمل = ٩٬٤٠٠ − ٦٬٠٠٠ = ٣٬٤٠٠ غير ملائم.'],
   'a_en': ['Actual rate = 291,400 ÷ 4,700 = 62.',
            'Rate variance = (60 − 62) × 4,700 = 9,400 unfavourable.',
            'Standard hours = 9,600 × 0.5 = 4,800 hours.',
            'Efficiency variance = (4,800 − 4,700) × 60 = 6,000 favourable.',
            'Net labour variance = 9,400 − 6,000 = 3,400 unfavourable.']},
  {'type_ar': 'حساب', 'type_en': 'Calculation', 'marks': 6,
   'q_ar': 'أعدّ الموازنة المرنة عند الحجم الفعلي ٩٬٦٠٠ وحدة للمواد والعمل والتكاليف المتغيرة والثابتة، واذكر الإجمالي.',
   'q_en': 'Prepare the flexible budget at the actual volume of 9,600 units for material, labour, variable and fixed overhead, and state the total.',
   'a_ar': ['المواد = ٩٬٦٠٠ × ٤٠ = ٣٨٤٬٠٠٠.',
            'العمل المباشر = ٩٬٦٠٠ × ٣٠ = ٢٨٨٬٠٠٠.',
            'التكاليف المتغيرة = ٤٬٨٠٠ ساعة × ١٢ = ٥٧٬٦٠٠.',
            'التكاليف الثابتة = ٣٠٠٬٠٠٠ (لا تتغير بالحجم داخل المدى الملائم).',
            'الإجمالي = ١٬٠٢٩٬٦٠٠.'],
   'a_en': ['Material = 9,600 × 40 = 384,000.',
            'Direct labour = 9,600 × 30 = 288,000.',
            'Variable overhead = 4,800 hours × 12 = 57,600.',
            'Fixed overhead = 300,000, unchanged within the relevant range.',
            'Total = 1,029,600.']},
  {'type_ar': 'اختيار من قائمة', 'type_en': 'Select from list', 'marks': 5,
   'q_ar': 'أي الانحرافات التالية يُصنَّف عادةً كمسؤولية إدارة الشراء وليس الإنتاج؟',
   'q_en': 'Which of these variances is normally the responsibility of purchasing rather than production?',
   'a_ar': ['انحراف سعر المادة الخام، لأنه ينشأ من سعر الشراء وليس من الاستخدام، بشرط أن تكون مواصفات الجودة مطابقة.',
            'أما انحراف الكمية وانحراف كفاءة العمل فيُنسبان للإنتاج، وانحراف المعدل قد يكون مشتركًا مع إدارة الموارد البشرية.'],
   'a_en': ['The material price variance, because it arises from the purchase price rather than usage, provided quality specifications were met.',
            'The quantity variance and labour efficiency variance belong to production, while the rate variance may be shared with human resources.']},
  {'type_ar': 'سحب وإفلات', 'type_en': 'Drag and drop', 'marks': 6,
   'q_ar': 'صنّف كل انحراف إلى «ملائم» أو «غير ملائم»: سعر المواد، كمية المواد، معدل الأجر، كفاءة العمل.',
   'q_en': 'Classify each variance as favourable or unfavourable: material price, material quantity, labour rate, labour efficiency.',
   'a_ar': ['سعر المواد: غير ملائم ١٩٬٨٠٠.', 'كمية المواد: غير ملائم ١٢٬٠٠٠.',
            'معدل الأجر: غير ملائم ٩٬٤٠٠.', 'كفاءة العمل: ملائم ٦٬٠٠٠.',
            'الإجمالي ٣٥٬٢٠٠ غير ملائم — وهو ما يستدعي تفسيرًا قبل الحكم على الأداء.'],
   'a_en': ['Material price: unfavourable 19,800.', 'Material quantity: unfavourable 12,000.',
            'Labour rate: unfavourable 9,400.', 'Labour efficiency: favourable 6,000.',
            'Net 35,200 unfavourable, which needs explanation before judging performance.']},
 ],
},
{
 'title_ar': 'المجموعة ٢: التكاليف المشتركة وقرار المعالجة الإضافية',
 'title_en': 'Set 2: Joint costs and the sell-or-process-further decision',
 'case_ar': ('تشغّل شركة الواحة عملية إنتاج مشتركة تنتج نوعين من السوائل، أ و ب، من نفس المادة الخام. '
   'بلغت التكاليف المشتركة حتى نقطة الانفصال ٩٠٠٬٠٠٠ في الشهر الماضي، وأنتجت ٤٠٬٠٠٠ لتر من أ و٦٠٬٠٠٠ لتر من ب. '
   'سعر بيع أ عند نقطة الانفصال ١٢ للتر، وسعر بيع ب ٨ للتر. '
   'أمام الإدارة خيار معالجة إضافية: معالجة أ تكلّف ١٢٠٬٠٠٠ إضافية وترفع سعره إلى ١٦ للتر، ومعالجة ب تكلّف ٢٠٠٬٠٠٠ إضافية وترفع سعره إلى ١١ للتر. '
   'الطاقة الإنتاجية تسمح بمعالجة أحد النوعين أو كليهما. '
   'طلب المدير العام من المحاسب الإداري بيانًا يوضح تخصيص التكاليف المشتركة على النوعين بطريقة القيمة السوقية عند نقطة الانفصال، '
   'وتحليل قرار المعالجة الإضافية لكل نوع على حدة، مع تنبيه صريح إلى أن التكاليف المشتركة لا تتغير بقرار المعالجة. '
   'هناك أيضًا تكلفة تخزين مشتركة قدرها ٤٥٬٠٠٠ تُوزَّع على النوعين بالتساوي، وقد طلب المدير إدخالها في التحليل لأنها تظهر في تقرير القسم. '
   'تعتزم الشركة بيع الإنتاج كله هذا الشهر، وأي معالجة إضافية تحتاج أسبوعين ولا تغيّر الكميات المنتجة. '
   'ويجب أن يوضح البيان أن قرار المعالجة يُتخذ لكل نوع على حدة، وأن التخصيص لا يغيّر القرار بل يغيّر ربحية النوع المعلنة فقط.'),
 'case_en': ('Al-Waha runs a joint process producing two liquids, A and B, from the same raw material. '
   'Joint costs up to the split-off point were 900,000 last month, producing 40,000 litres of A and 60,000 litres of B. '
   'A sells for 12 per litre at split-off and B for 8. '
   'Management is considering further processing: processing A costs an extra 120,000 and raises its price to 16 per litre, '
   'while processing B costs an extra 200,000 and raises its price to 11. Capacity allows processing one product or both. '
   'The general manager asked the management accountant for a statement allocating joint cost to the two products on the relative sales value at split-off, '
   'and an analysis of the process-further decision for each product separately, noting explicitly that joint cost does not change with the processing decision. '
   'There is also a shared storage cost of 45,000 allocated equally between the products, which the manager asked to include because it appears in the departmental report. '
   'The company expects to sell the whole output this month, and any further processing takes two weeks without changing the quantities produced. '
   'The statement must show that the processing decision is taken for each product separately, and that allocation changes the reported profitability of each product rather than the decision.'),
 'marks': 30,
 'questions': [
  {'type_ar': 'حساب', 'type_en': 'Calculation', 'marks': 7,
   'q_ar': 'خصّص التكاليف المشتركة ٩٠٠٬٠٠٠ على النوعين بطريقة القيمة السوقية عند نقطة الانفصال.',
   'q_en': 'Allocate the 900,000 joint cost to the two products using relative sales value at split-off.',
   'a_ar': ['قيمة أ عند الانفصال = ٤٠٬٠٠٠ × ١٢ = ٤٨٠٬٠٠٠.',
            'قيمة ب عند الانفصال = ٦٠٬٠٠٠ × ٨ = ٤٨٠٬٠٠٠.',
            'الإجمالي = ٩٦٠٬٠٠٠، والنسبة ٥٠٪ لكل نوع.',
            'نصيب أ = ٤٥٠٬٠٠٠، ونصيب ب = ٤٥٠٬٠٠٠.'],
   'a_en': ['Sales value of A at split-off = 40,000 × 12 = 480,000.',
            'Sales value of B = 60,000 × 8 = 480,000.',
            'Total 960,000, so 50% each.',
            'Allocated to A = 450,000 and to B = 450,000.']},
  {'type_ar': 'حساب', 'type_en': 'Calculation', 'marks': 8,
   'q_ar': 'حلّل قرار المعالجة الإضافية لكل نوع بالقيمة التزايدية، وبيّن القرار لكل نوع.',
   'q_en': 'Analyse the process-further decision for each product on an incremental basis and state the decision for each.',
   'a_ar': ['أ: الإيراد التزايدي = (١٦ − ١٢) × ٤٠٬٠٠٠ = ١٦٠٬٠٠٠، مقابل تكلفة إضافية ١٢٠٬٠٠٠، صافي +٤٠٬٠٠٠ ← تُعالَج إضافيًا.',
            'ب: الإيراد التزايدي = (١١ − ٨) × ٦٠٬٠٠٠ = ١٨٠٬٠٠٠، مقابل تكلفة إضافية ٢٠٠٬٠٠٠، صافي −٢٠٬٠٠٠ ← تُباع عند الانفصال.',
            'التكاليف المشتركة والتخزين الموزّع لا تدخلان في القرار لأنهما لا يتغيران بأي خيار.'],
   'a_en': ['A: incremental revenue = (16 − 12) × 40,000 = 160,000 against extra cost of 120,000, net +40,000, so process further.',
            'B: incremental revenue = (11 − 8) × 60,000 = 180,000 against extra cost of 200,000, net −20,000, so sell at split-off.',
            'Joint cost and allocated storage are excluded because they do not change with either option.']},
  {'type_ar': 'ملء فراغ', 'type_en': 'Fill in the blank', 'marks': 5,
   'q_ar': 'ما صافي المنفعة من معالجة أ إضافيًا؟ وما التكلفة التي يجب ألا تدخل في التحليل ويظهر أنها ٤٥٬٠٠٠؟',
   'q_en': 'What is the net benefit of processing A further, and which 45,000 cost must stay out of the analysis?',
   'a_ar': ['صافي المنفعة من أ = ١٦٠٬٠٠٠ − ١٢٠٬٠٠٠ = ٤٠٬٠٠٠.',
            'الـ٤٥٬٠٠٠ هي تكلفة تخزين مشتركة موزّعة بالتساوي، فهي غير ذات صلة بالقرار لأن توزيعها لا يتغير بقرار المعالجة.'],
   'a_en': ['Net benefit on A = 160,000 − 120,000 = 40,000.',
            'The 45,000 is a shared storage cost allocated equally and is irrelevant because the allocation does not change with the decision.']},
  {'type_ar': 'اختيار من قائمة', 'type_en': 'Select from list', 'marks': 5,
   'q_ar': 'أي العبارات التالية صحيحة عن دور التكاليف المشتركة في قرار المعالجة الإضافية؟',
   'q_en': 'Which statement about the role of joint cost in the process-further decision is correct?',
   'a_ar': ['التكلفة المشتركة غارقة بالنسبة لقرار المعالجة، لأنها تُتحمّل في كل الأحوال؛ وتُستخدم فقط لتقييم المخزون وتحديد ربحية النوع بعد التخصيص.'],
   'a_en': ['Joint cost is sunk with respect to the processing decision because it is incurred either way; it is used only for inventory valuation and for reporting product profitability after allocation.']},
  {'type_ar': 'سحب وإفلات', 'type_en': 'Drag and drop', 'marks': 5,
   'q_ar': 'صنّف البنود إلى «ذات صلة» و«غير ذات صلة» بقرار معالجة ب: تكلفة المعالجة الإضافية ٢٠٠٬٠٠٠، التكلفة المشتركة المخصصة، فرق سعر البيع، التخزين الموزّع.',
   'q_en': 'Classify as relevant or irrelevant to the decision to process B: the 200,000 extra processing cost, the allocated joint cost, the selling price difference, the allocated storage.',
   'a_ar': ['ذات صلة: تكلفة المعالجة الإضافية ٢٠٠٬٠٠٠، وفرق سعر البيع ٣ للتر.',
            'غير ذات صلة: التكلفة المشتركة المخصصة، والتخزين الموزّع ٤٥٬٠٠٠.',
            'القاعدة: الصلة تقاس بالتغير بين البديلين فقط.'],
   'a_en': ['Relevant: the 200,000 extra processing cost and the 3 per litre price difference.',
            'Irrelevant: the allocated joint cost and the allocated 45,000 storage.',
            'The rule: relevance is measured only by the change between alternatives.']},
 ],
},
{
 'title_ar': 'المجموعة ٣: شركة وفرة — قيد ساعات الآلة وقرار الطلب الخاص',
 'title_en': 'Set 3: Wafra — machine hour constraint and a special order',
 'case_ar': ('شركة وفرة تصنع منتجين A وB على خط آلي مشترك طاقته ٦٠٬٠٠٠ ساعة آلة سنويًا. '
   'المنتج A: طلب ٢٠٬٠٠٠ وحدة، سعر ٥٠، تكلفة متغيرة ٣٠، ويستهلك ساعتين آلة للوحدة. '
   'المنتج B: طلب ١٠٬٠٠٠ وحدة، سعر ٩٠، تكلفة متغيرة ٥٠، ويستهلك ٣ ساعات آلة للوحدة. '
   'التكاليف الثابتة المشتركة ٤٨٠٬٠٠٠ سنويًا وتُوزع حاليًا على أساس ساعات الآلة، فتظهر A خاسرة لأنها تتحمل نصيبًا كبيرًا من التوزيع. '
   'تلقّت الشركة طلبًا من عميل جديد لـ٢٬٠٠٠ وحدة من A بسعر ٣٨ للوحدة، والطاقة مستغلة بالكامل. '
   'مدير المبيعات يرى أن السعر ٣٨ أعلى من التكلفة المتغيرة ٣٠ فيجب القبول، والمحاسب الإداري يرى أن كل ساعة تُخصص للطلب تُسحب من إنتاج B. '
   'المنتجات تُباع كما تُنتج ولا يوجد مخزون أول أو آخر، وأي طاقة غير مستخدمة لا قيمة لها. '
   'المطلوب: ترتيب المنتجين بالمساهمة لكل ساعة آلة، وتحديد الخطة المثلى للطاقة المتاحة، وتقييم الطلب الخاص بعد احتساب أثر الإزاحة، وتصنيف بنود القرار إلى ذات صلة وغير ذات صلة.'),
 'case_en': ('Wafra makes two products, A and B, on a shared machine line with capacity of 60,000 machine hours a year. '
   'Product A: demand 20,000 units, price 50, variable cost 30, and it uses two machine hours per unit. '
   'Product B: demand 10,000 units, price 90, variable cost 50, and it uses three machine hours per unit. '
   'Common fixed costs are 480,000 a year and are currently allocated on machine hours, which makes A look loss-making because it carries a large share of the allocation. '
   'A new customer orders 2,000 units of A at 38 each, and capacity is fully used. '
   'The sales director argues that 38 is above the 30 variable cost so the order should be accepted, while the management accountant notes that every hour given to the order is taken from B production. '
   'Products are sold as produced with no opening or closing inventory, and any unused capacity has no value. '
   'Required: rank the products by contribution per machine hour, set the optimal plan for the available capacity, evaluate the special order after the displacement effect, and classify the decision items as relevant or irrelevant.'),
 'marks': 30,
 'questions': [
  {'type_ar': 'حساب', 'type_en': 'Calculation', 'marks': 7,
   'q_ar': 'احسب المساهمة لكل ساعة آلة للمنتجين A وB، ورتّب المنتجين على أساسها.',
   'q_en': 'Compute the contribution per machine hour for products A and B, and rank the products on that basis.',
   'a_ar': ['مساهمة A للوحدة = ٥٠ − ٣٠ = ٢٠، ولكل ساعة = ٢٠ ÷ ٢ = ١٠.',
            'مساهمة B للوحدة = ٩٠ − ٥٠ = ٤٠، ولكل ساعة = ٤٠ ÷ ٣ = ١٣٫٣٣.',
            'الترتيب: B أولًا ثم A، لأن B يعطي ١٣٫٣٣ لكل ساعة مقابل ١٠.',
            'الترتيب بالمساهمة للوحدة (B = ٤٠ مقابل A = ٢٠) يعطي النتيجة نفسها هنا، لكن المعيار الصحيح عند وجود قيد هو المساهمة لكل ساعة.'],
   'a_en': ['Unit contribution A = 50 − 30 = 20, so 20 ÷ 2 = 10 per machine hour.',
            'Unit contribution B = 90 − 50 = 40, so 40 ÷ 3 = 13.33 per machine hour.',
            'Ranking: B first, then A, because B yields 13.33 per hour against 10.',
            'Ranking by unit contribution gives the same order here, but with a constraint the correct criterion is contribution per machine hour.']},
  {'type_ar': 'ملء فراغ', 'type_en': 'Fill in the blank', 'marks': 6,
   'q_ar': 'اكتب الخطة المثلى: كم وحدة من B وكم وحدة من A تُنتج في حدود ٦٠٬٠٠٠ ساعة، وما إجمالي المساهمة والربح التشغيلي؟',
   'q_en': 'State the optimal plan: how many units of B and of A are produced within 60,000 hours, and what are total contribution and operating profit?',
   'a_ar': ['B كاملًا: ١٠٬٠٠٠ وحدة × ٣ ساعات = ٣٠٬٠٠٠ ساعة، بمساهمة ٤٠٠٬٠٠٠.',
            'المتبقي ٣٠٬٠٠٠ ساعة ÷ ٢ = ١٥٬٠٠٠ وحدة من A، بمساهمة ٣٠٠٬٠٠٠.',
            'إجمالي المساهمة ٧٠٠٬٠٠٠، والربح التشغيلي ٧٠٠٬٠٠٠ − ٤٨٠٬٠٠٠ = ٢٢٠٬٠٠٠.',
            'لو أُنتج A أولًا لبلغت المساهمة ٦٠٠٬٠٠٠ فقط، أي أن الترتيب الخاطئ يكلف ١٠٠٬٠٠٠.'],
   'a_en': ['All of B: 10,000 units × 3 hours = 30,000 hours, contributing 400,000.',
            'Remaining 30,000 hours ÷ 2 = 15,000 units of A, contributing 300,000.',
            'Total contribution 700,000, and operating profit 700,000 − 480,000 = 220,000.',
            'Producing A first would give only 600,000 contribution, so the wrong ranking costs 100,000.']},
  {'type_ar': 'اختيار من قائمة', 'type_en': 'Select from list', 'marks': 5,
   'q_ar': 'اختر القرار الصحيح للطلب الخاص مع التعليل.',
   'q_en': 'Select the correct decision on the special order, with the reason.',
   'a_ar': ['القرار: الرفض.',
            'السبب: الطاقة مستغلة بالكامل، وكل وحدة من الطلب تستهلك ساعتين تُسحبان من إنتاج A الذي يعطي مساهمة ٢٠ للوحدة.',
            'الطلب يعطي مساهمة ٣٨ − ٣٠ = ٨ للوحدة، أي خسارة مساهمة ١٢ لكل وحدة مُزاحة.',
            'لو وُجدت طاقة فائضة حقيقية لكان القبول سليمًا لأن ٣٨ أعلى من ٣٠، وهذا هو الفرق بين النظر إلى التكلفة المتغيرة وحدها والنظر إلى تكلفة الفرصة.'],
   'a_en': ['Decision: reject.',
            'Reason: capacity is fully used, and each order unit uses two hours taken from A production that contributes 20 per unit.',
            'The order contributes 38 − 30 = 8 per unit, so it loses 12 of contribution on every displaced unit.',
            'With genuinely idle capacity acceptance would be right because 38 exceeds 30, which is the difference between looking at variable cost alone and recognising the opportunity cost.']},
  {'type_ar': 'حساب', 'type_en': 'Calculation', 'marks': 6,
   'q_ar': 'احسب الأثر الصافي لقبول الطلب على الربح، وبيّن الأثر لو كان السعر ٥٢.',
   'q_en': 'Compute the net effect of accepting the order on profit, and the effect if the price were 52.',
   'a_ar': ['بسعر ٣٨: ٢٬٠٠٠ × (٨ − ٢٠) = ٢٤٬٠٠٠−، فالرفض هو القرار السليم.',
            'بسعر ٥٢: المساهمة للوحدة ٢٢، والأثر ٢٬٠٠٠ × (٢٢ − ٢٠) = ٤٬٠٠٠+، فيصبح القبول مجديًا.',
            'نقطة التعادل السعرية للطلب = ٣٠ + ٢٠ = ٥٠، أي أن أي سعر أعلى من ٥٠ يضيف قيمة.',
            'القاعدة: يُقبل الطلب إذا تجاوزت مساهمته مساهمة الإنتاج المُزاح.'],
   'a_en': ['At 38: 2,000 × (8 − 20) = −24,000, so rejection is correct.',
            'At 52: unit contribution 22, so the effect is 2,000 × (22 − 20) = +4,000 and acceptance pays.',
            'The break-even order price is 30 + 20 = 50, so any price above 50 adds value.',
            'The rule: accept if the order contribution exceeds the contribution of the production it displaces.']},
  {'type_ar': 'سحب وإفلات', 'type_en': 'Drag and drop', 'marks': 6,
   'q_ar': 'صنّف البنود إلى «ذات صلة» و«غير ذات صلة» بقرار الطلب الخاص: التكلفة المتغيرة ٣٠ للوحدة، سعر الطلب ٣٨، التكاليف الثابتة الموزعة على أساس ساعات الآلة، مساهمة إنتاج A المُزاح.',
   'q_en': 'Classify as relevant or irrelevant to the special order decision: the 30 unit variable cost, the 38 order price, the fixed costs allocated on machine hours, the displaced A contribution.',
   'a_ar': ['ذات صلة: التكلفة المتغيرة ٣٠، سعر الطلب ٣٨، ومساهمة A المُزاح (تكلفة فرصة ٢٠ للوحدة).',
            'غير ذات صلة: التكاليف الثابتة الموزعة، لأنها لا تتغير بقبول الطلب أو رفضه.',
            'النتيجة أن أساس التوزيع (ساعات الآلة) لا يجعل التكلفة الموزعة ذات صلة، وأن ظهور A خاسرة بعد التوزيع لا يعني أن إنتاجه خطأ.'],
   'a_en': ['Relevant: the 30 variable cost, the 38 order price and the displaced A contribution of 20 per unit.',
            'Irrelevant: the allocated fixed costs, because they do not change with acceptance or rejection.',
            'The allocation basis does not make the allocated cost relevant, and A looking loss-making after allocation does not mean producing it is wrong.']},
 ],
},
]

CBQ['exam2'] = [
{
 'title_ar': 'المجموعة ١: شركة رؤية — قرار شراء آلة جديدة',
 'title_en': 'Set 1: Ruya Company — a machine replacement decision',
 'case_ar': ('تدرس شركة رؤية شراء آلة جديدة بتكلفة ١٬٢٠٠٬٠٠٠ تُستهلك بالقسط الثابت على ٥ سنوات بلا قيمة إنقاذ. '
   'الآلة تزيد الإيراد السنوي ٩٠٠٬٠٠٠ وتزيد التكاليف النقدية التشغيلية ٤٢٠٬٠٠٠. '
   'تحتاج الشركة رأس مال عامل إضافي ١٥٠٬٠٠٠ يُستثمر في بداية المشروع ويُسترد بالكامل في نهاية السنة الخامسة. '
   'معدل الضريبة ٢٥٪، وتكلفة رأس المال ١٢٪. معامل القيمة الحالية لخمس سنوات: ٣٫٦٠٥، ومعامل خصم السنة الخامسة ٠٫٥٦٧. '
   'أنفقت الشركة العام الماضي ٦٠٬٠٠٠ على دراسة جدوى للمشروع، وتُخصَّص على المشروع ٨٠٬٠٠٠ سنويًا من التكاليف الإدارية العامة الثابتة التي لن تزيد. '
   'ذكر مدير الإنتاج أن الآلة القديمة يمكن بيعها الآن بـ١٢٠٬٠٠٠، لكن قرار الاستبدال لم يُعتمد بعد، والآلة القديمة ستُستَخدم في المشروع إن لم تُشترَ الجديدة. '
   'المطلوب: بناء التدفقات النقدية ذات الصلة، وحساب صافي القيمة الحالية وفترة الاسترداد، وتحديد أي البنود المذكورة لا يدخل في التحليل ولماذا. '
   'تكاليف الصيانة السنوية ٤٠٬٠٠٠ مدرجة أصلًا داخل التكاليف النقدية التشغيلية ٤٢٠٬٠٠٠. '
   'الآلة تُستخدم خمس سنوات ثم تُستبدل ولا يُتوقع لها قيمة إنقاذ، ولا تتوقع الشركة أي تغيّر في أسعار البيع أو التكاليف خلال العمر. '
   'ويجب أن يوضح التحليل أثر رأس المال العامل على التدفق الابتدائي وعلى السنة الخامسة، وأن يُعرض صافي القيمة الحالية بخطوات واضحة مع قرار مكتوب.'),
 'case_en': ('Ruya is considering a machine costing 1,200,000, depreciated straight line over five years with no residual value. '
   'It adds 900,000 of annual revenue and 420,000 of cash operating costs. '
   'The company needs 150,000 of additional working capital, invested at the start and fully recovered at the end of year five. '
   'The tax rate is 25% and the cost of capital 12%. Five-year annuity factor 3.605 and year-five discount factor 0.567. '
   'The company spent 60,000 last year on a feasibility study, and 80,000 a year of fixed administrative overhead is allocated to the project although it will not increase. '
   'The production manager notes the old machine could be sold now for 120,000, but the replacement decision is not yet approved and the old machine will be used in the project if the new one is not bought. '
   'Required: build the relevant cash flows, compute NPV and payback, and identify which of the stated items do not enter the analysis and why. '
   'Annual maintenance of 40,000 is already included in the 420,000 cash operating costs. '
   'The machine is used for five years and then replaced, with no expected residual value, and no change in selling prices or costs is expected over its life. '
   'The analysis must show the effect of working capital on the initial outflow and on year five, and present NPV in clear steps with a written recommendation.'),
 'marks': 30,
 'questions': [
  {'type_ar': 'حساب', 'type_en': 'Calculation', 'marks': 7,
   'q_ar': 'احسب التدفق النقدي التشغيلي السنوي بعد الضريبة.',
   'q_en': 'Compute the annual after-tax operating cash flow.',
   'a_ar': ['الاستهلاك = ١٬٢٠٠٬٠٠٠ ÷ ٥ = ٢٤٠٬٠٠٠.',
            'الربح قبل الضريبة = ٩٠٠٬٠٠٠ − ٤٢٠٬٠٠٠ − ٢٤٠٬٠٠٠ = ٢٤٠٬٠٠٠.',
            'الضريبة ٢٥٪ = ٦٠٬٠٠٠، والربح بعد الضريبة ١٨٠٬٠٠٠.',
            'التدفق = ١٨٠٬٠٠٠ + ٢٤٠٬٠٠٠ = ٤٢٠٬٠٠٠ سنويًا.'],
   'a_en': ['Depreciation = 1,200,000 ÷ 5 = 240,000.',
            'Pre-tax profit = 900,000 − 420,000 − 240,000 = 240,000.',
            'Tax at 25% = 60,000, profit after tax 180,000.',
            'Cash flow = 180,000 + 240,000 = 420,000 a year.']},
  {'type_ar': 'حساب', 'type_en': 'Calculation', 'marks': 8,
   'q_ar': 'احسب صافي القيمة الحالية للمشروع.',
   'q_en': 'Compute the net present value of the project.',
   'a_ar': ['القيمة الحالية للتدفقات التشغيلية = ٤٢٠٬٠٠٠ × ٣٫٦٠٥ = ١٬٥١٤٬١٠٠.',
            'القيمة الحالية لاسترداد رأس المال العامل = ١٥٠٬٠٠٠ × ٠٫٥٦٧ = ٨٥٬٠٥٠.',
            'إجمالي القيمة الحالية = ١٬٥٩٩٬١٥٠.',
            'التدفق الابتدائي = ١٬٢٠٠٬٠٠٠ + ١٥٠٬٠٠٠ = ١٬٣٥٠٬٠٠٠.',
            'صافي القيمة الحالية = ١٬٥٩٩٬١٥٠ − ١٬٣٥٠٬٠٠٠ = ٢٤٩٬١٥٠ موجب ← يُقبل المشروع.'],
   'a_en': ['Present value of operating flows = 420,000 × 3.605 = 1,514,100.',
            'Present value of working capital recovery = 150,000 × 0.567 = 85,050.',
            'Total present value = 1,599,150.',
            'Initial outflow = 1,200,000 + 150,000 = 1,350,000.',
            'NPV = 1,599,150 − 1,350,000 = 249,150 positive, so accept.']},
  {'type_ar': 'ملء فراغ', 'type_en': 'Fill in the blank', 'marks': 5,
   'q_ar': 'احسب فترة الاسترداد، ثم اكتب أي بندين من البنود المذكورة لا يدخل في التحليل.',
   'q_en': 'Compute the payback period, then state two of the listed items that do not enter the analysis.',
   'a_ar': ['فترة الاسترداد = ١٬٣٥٠٬٠٠٠ ÷ ٤٢٠٬٠٠٠ = ٣٫٢١ سنة تقريبًا.',
            'لا يدخل: دراسة الجدوى ٦٠٬٠٠٠ لأنها غارقة، والتكاليف الإدارية الموزّعة ٨٠٬٠٠٠ لأنها لا تتغير بقرار المشروع.'],
   'a_en': ['Payback = 1,350,000 ÷ 420,000 = about 3.21 years.',
            'Excluded: the 60,000 feasibility study as sunk, and the allocated 80,000 administrative cost because it does not change with the decision.']},
  {'type_ar': 'اختيار من قائمة', 'type_en': 'Select from list', 'marks': 5,
   'q_ar': 'كيف يُعالَج بيع الآلة القديمة بـ١٢٠٬٠٠٠ في التحليل؟',
   'q_en': 'How is the 120,000 sale of the old machine treated in the analysis?',
   'a_ar': ['تكلفة فرصة تُضاف إلى التدفق الابتدائي، لأن عدم شراء الجديدة يعني الاستمرار في استخدام القديمة، فيُفقد ١٢٠٬٠٠٠ من النقد كان يمكن تحقيقه الآن.',
            'ولا تُعامَل كتدفق داخل، لأن البيع لا يحدث في مسار شراء الآلة الجديدة.'],
   'a_en': ['As an opportunity cost added to the initial outflow, because not buying the new machine means keeping the old one and forgoing 120,000 of cash available now.',
            'It is not treated as an inflow, because the sale does not happen on the path where the new machine is bought.']},
  {'type_ar': 'سحب وإفلات', 'type_en': 'Drag and drop', 'marks': 5,
   'q_ar': 'صنّف: رأس المال العامل ١٥٠٬٠٠٠، دراسة الجدوى ٦٠٬٠٠٠، تكلفة الفرصة ١٢٠٬٠٠٠، التكاليف الإدارية الموزّعة ٨٠٬٠٠٠ — إلى «يدخل في التدفقات» و«لا يدخل».',
   'q_en': 'Classify the 150,000 working capital, the 60,000 feasibility study, the 120,000 opportunity cost and the 80,000 allocated overhead as entering or not entering the cash flows.',
   'a_ar': ['يدخل: رأس المال العامل (يُستثمر ويُسترد) وتكلفة الفرصة ١٢٠٬٠٠٠.',
            'لا يدخل: دراسة الجدوى الغارقة والتكاليف الإدارية الموزّعة التي لا تتغير.',
            'القاعدة: التدفق ذو الصلة تزايدي وبعد الضريبة.'],
   'a_en': ['Enter: working capital, invested and recovered, and the 120,000 opportunity cost.',
            'Do not enter: the sunk feasibility study and the allocated overhead that does not change.',
            'The rule: a relevant flow is incremental and after tax.']},
 ],
},
{
 'title_ar': 'المجموعة ٢: شركة ميزان — تحليل النسب ودورة التحويل النقدي',
 'title_en': 'Set 2: Mizan Company — ratio analysis and the cash conversion cycle',
 'case_ar': ('تعرض شركة ميزان نتائجها للسنة المنتهية: المبيعات ١٢٬٠٠٠٬٠٠٠، وتكلفة المبيعات ٨٬٤٠٠٬٠٠٠، وصافي الربح ٧٢٠٬٠٠٠. '
   'المدينون ٢٬٠٠٠٬٠٠٠، والمخزون ١٬٥٠٠٬٠٠٠، والدائنون ١٬٢٠٠٬٠٠٠، والأصول المتداولة ٤٬٢٠٠٬٠٠٠، والالتزامات المتداولة ٢٬٨٠٠٬٠٠٠. '
   'إجمالي الأصول ٩٬٠٠٠٬٠٠٠، وحقوق الملكية ٤٬٠٠٠٬٠٠٠. '
   'متوسط القطاع: هامش الربح الإجمالي ٣٢٪، ومدة تحصيل المدينين ٤٥ يومًا، ومدة الاحتفاظ بالمخزون ٦٠ يومًا، ونسبة التداول ١٫٨. '
   'لاحظ المحاسب الإداري أن المبيعات نمت ٢٥٪ هذا العام بينما نقد التحصيلات نما ٨٪ فقط، وأن الشركة تبيع لمنتج واحد أساسي وتشتري من ثلاثة مورّدين. '
   'اقترح مدير المبيعات منح مدينين جدد أجلًا ٩٠ يومًا لزيادة المبيعات، وطلب من المحاسب قياس أثر ذلك على دورة التحويل النقدي وعلى الاحتياج لرأس المال العامل. '
   'الشركة تعمل ٣٦٥ يومًا في السنة، وسياسة التمويل الحالية قصيرة الأجل بفائدة ٩٪ سنويًا. '
   'الشركة لا تمنح خصمًا نقديًا للمدينين حاليًا، وأعمار المدينين تُظهر أن ١٨٪ من الرصيد متأخر أكثر من ٩٠ يومًا. '
   'ويطلب المدير أيضًا مقارنة العائد على حقوق الملكية بمتوسط القطاع، وبيان أثر تمديد الأجل على صافي الربح لا على المبيعات وحدها.'),
 'case_en': ('Mizan reports sales of 12,000,000, cost of sales 8,400,000 and net profit 720,000 for the year. '
   'Receivables are 2,000,000, inventory 1,500,000, payables 1,200,000, current assets 4,200,000 and current liabilities 2,800,000. '
   'Total assets are 9,000,000 and equity 4,000,000. '
   'The industry averages are: gross margin 32%, days sales outstanding 45 days, inventory days 60 and a current ratio of 1.8. '
   'The management accountant notes that sales grew 25% this year while cash collected grew only 8%, that the company sells one core product and buys from three suppliers. '
   'The sales director proposes granting new customers 90 days to raise sales, and asked the accountant to measure the effect on the cash conversion cycle and on the working capital requirement. '
   'The company works 365 days a year and its short-term financing costs 9% a year. '
   'It offers no cash discount today, and the receivables ageing shows 18% of the balance more than 90 days overdue. '
   'The manager also asked for the return on equity compared with the industry average, and for the effect of longer terms on net profit rather than on sales alone.'),
 'marks': 30,
 'questions': [
  {'type_ar': 'حساب', 'type_en': 'Calculation', 'marks': 7,
   'q_ar': 'احسب هامش الربح الإجمالي ونسبة التداول، وقارنهما بمتوسط القطاع.',
   'q_en': 'Compute the gross profit margin and the current ratio and compare them with the industry averages.',
   'a_ar': ['هامش الربح الإجمالي = (١٢٬٠٠٠٬٠٠٠ − ٨٬٤٠٠٬٠٠٠) ÷ ١٢٬٠٠٠٬٠٠٠ = ٣٠٪ مقابل ٣٢٪ للقطاع، أي أضعف بنقطتين.',
            'نسبة التداول = ٤٬٢٠٠٬٠٠٠ ÷ ٢٬٨٠٠٬٠٠٠ = ١٫٥ مقابل ١٫٨ للقطاع، أي سيولة أضعف.',
            'القراءة: ضعف الهامش مع ضعف السيولة يعني أن نمو المبيعات لا يُترجم إلى نقد.'],
   'a_en': ['Gross margin = (12,000,000 − 8,400,000) ÷ 12,000,000 = 30% against 32% for the industry, two points weaker.',
            'Current ratio = 4,200,000 ÷ 2,800,000 = 1.5 against 1.8, weaker liquidity.',
            'Reading: a weaker margin with weaker liquidity means sales growth is not converting into cash.']},
  {'type_ar': 'حساب', 'type_en': 'Calculation', 'marks': 8,
   'q_ar': 'احسب مدة تحصيل المدينين ومدة الاحتفاظ بالمخزون ومدة سداد الدائنين، ثم دورة التحويل النقدي.',
   'q_en': 'Compute days sales outstanding, inventory days and days payable outstanding, then the cash conversion cycle.',
   'a_ar': ['مدة التحصيل = ٢٬٠٠٠٬٠٠٠ ÷ ١٢٬٠٠٠٬٠٠٠ × ٣٦٥ = ٦٠٫٨ يوم (القطاع ٤٥).',
            'مدة المخزون = ١٬٥٠٠٬٠٠٠ ÷ ٨٬٤٠٠٬٠٠٠ × ٣٦٥ = ٦٥٫٢ يوم (القطاع ٦٠).',
            'مدة سداد الدائنين = ١٬٢٠٠٬٠٠٠ ÷ ٨٬٤٠٠٬٠٠٠ × ٣٦٥ = ٥٢٫١ يوم.',
            'دورة التحويل النقدي = ٦٠٫٨ + ٦٥٫٢ − ٥٢٫١ = ٧٣٫٩ يوم.'],
   'a_en': ['DSO = 2,000,000 ÷ 12,000,000 × 365 = 60.8 days (industry 45).',
            'Inventory days = 1,500,000 ÷ 8,400,000 × 365 = 65.2 days (industry 60).',
            'DPO = 1,200,000 ÷ 8,400,000 × 365 = 52.1 days.',
            'Cash conversion cycle = 60.8 + 65.2 − 52.1 = 73.9 days.']},
  {'type_ar': 'ملء فراغ', 'type_en': 'Fill in the blank', 'marks': 5,
   'q_ar': 'إذا مُنح المدينون الجدد ٩٠ يومًا وارتفعت مدة التحصيل إلى ٨٥ يومًا، فما الزيادة في الاحتياج لرأس المال العامل على مبيعات ١٢٬٠٠٠٬٠٠٠؟ وما تكلفتها السنوية بفائدة ٩٪؟',
   'q_en': 'If new customers get 90 days and DSO rises to 85 days, what is the extra working capital needed on sales of 12,000,000, and its annual cost at 9%?',
   'a_ar': ['الزيادة في المدة = ٨٥ − ٦٠٫٨ = ٢٤٫٢ يوم.',
            'الاحتياج الإضافي = ١٢٬٠٠٠٬٠٠٠ ÷ ٣٦٥ × ٢٤٫٢ = ٧٩٥٬٦٠٠ تقريبًا.',
            'التكلفة السنوية = ٧٩٥٬٦٠٠ × ٩٪ = ٧١٬٦٠٠ تقريبًا، ويُقارن بالربح الإضافي المتوقع من المبيعات.'],
   'a_en': ['Increase in days = 85 − 60.8 = 24.2 days.',
            'Extra requirement = 12,000,000 ÷ 365 × 24.2 = about 795,600.',
            'Annual cost = 795,600 × 9% = about 71,600, to be compared with the expected extra profit from sales.']},
  {'type_ar': 'اختيار من قائمة', 'type_en': 'Select from list', 'marks': 5,
   'q_ar': 'أي العبارات يفسر تعارض نمو المبيعات ٢٥٪ مع نمو التحصيلات ٨٪؟',
   'q_en': 'Which statement explains sales growing 25% while cash collected grew only 8%?',
   'a_ar': ['تمديد الأجل للمدينين أو تخفيف سياسة التحصيل، وهو ما يرفع المبيعات والمدينين ويخفض جودة الإيراد، ويجب فحص أعمار المدينين لا نسبتها الإجمالية فقط.'],
   'a_en': ['Extending credit terms or loosening collection, which raises sales and receivables and lowers earnings quality; the receivables ageing must be examined, not just the total.']},
  {'type_ar': 'سحب وإفلات', 'type_en': 'Drag and drop', 'marks': 5,
   'q_ar': 'صنّف الإجراءات إلى «يخفض دورة التحويل النقدي» و«لا يخفضها»: تقصير أجل المدينين، تخفيض المخزون، تمديد أجل الموردين بلا خصم، منح العملاء ٩٠ يومًا.',
   'q_en': 'Classify as reducing or not reducing the cash conversion cycle: shortening customer terms, cutting inventory, extending supplier terms with no discount lost, granting customers 90 days.',
   'a_ar': ['يخفضها: تقصير أجل المدينين، تخفيض المخزون، تمديد أجل الموردين (بشرط ألا يُفقد خصم أكبر من تكلفة التمويل).',
            'لا يخفضها: منح العملاء ٩٠ يومًا، لأنه يطيل مدة التحصيل ويزيد الاحتياج للتمويل.'],
   'a_en': ['Reducing: shorter customer terms, lower inventory, longer supplier terms provided no discount larger than the financing cost is lost.',
            'Not reducing: granting customers 90 days, which lengthens collection and raises the financing need.']},
 ],
},
{
 'title_ar': 'المجموعة ٣: شركة أفق — المتوسط المرجح وصافي القيمة الحالية',
 'title_en': 'Set 3: Ufuq — WACC and net present value',
 'case_ar': ('شركة أفق تدرس شراء معدات بـ٢٬٠٠٠٬٠٠٠ عمرها ٤ سنوات بلا قيمة إنقاذ، تُستهلك بالقسط الثابت. '
   'تتوقع الشركة إيرادًا إضافيًا ١٬٦٠٠٬٠٠٠ سنويًا وتكاليف تشغيل نقدية إضافية ٩٠٠٬٠٠٠. '
   'تحتاج المشروع رأس مال عامل ٢٠٠٬٠٠٠ يُجمَّد في البداية ويُسترد بالكامل في نهاية السنة الرابعة. '
   'هيكل رأس المال المستهدف ٥٠٪ دين و٥٠٪ حقوق ملكية. تكلفة الدين قبل الضريبة ٨٪ ومعدل الضريبة ٢٥٪، وتكلفة حقوق الملكية ١٤٪. '
   'معامل القسط لأربع سنوات بمعدل الخصم المناسب ٣٫١٧٠، ومعامل الخصم للسنة الرابعة ٠٫٦٨٣. '
   'أنفقت الشركة ١٥٠٬٠٠٠ على دراسة جدوى قبل سنة، وتُحمَّل على المشروع حصة إدارية ٨٠٬٠٠٠ لن تتغير بقرار التنفيذ. '
   'المدير المالي يطلب حساب المتوسط المرجح لتكلفة رأس المال من المكونات، والتدفق النقدي التشغيلي بعد الضريبة، وصافي القيمة الحالية، والتوصية النهائية مع توضيح البنود التي تدخل والبنود التي تُستبعد.'),
 'case_en': ('Ufuq is considering equipment costing 2,000,000 with a four-year life and no salvage value, depreciated straight line. '
   'The company expects additional revenue of 1,600,000 a year and additional cash operating costs of 900,000. '
   'The project needs working capital of 200,000 tied up at the start and fully recovered at the end of year four. '
   'The target capital structure is 50% debt and 50% equity. The pre-tax cost of debt is 8% and the tax rate 25%, and the cost of equity is 14%. '
   'The four-year annuity factor at the appropriate discount rate is 3.170 and the year-four discount factor is 0.683. '
   'The company spent 150,000 on a feasibility study a year ago, and a head office charge of 80,000 is allocated to the project and will not change with the decision. '
   'The finance director asks for the weighted average cost of capital from its components, the after-tax operating cash flow, the net present value, and a final recommendation identifying which items are included and which are excluded.'),
 'marks': 30,
 'questions': [
  {'type_ar': 'حساب', 'type_en': 'Calculation', 'marks': 7,
   'q_ar': 'احسب المتوسط المرجح لتكلفة رأس المال من مكوناته.',
   'q_en': 'Compute the weighted average cost of capital from its components.',
   'a_ar': ['تكلفة الدين بعد الضريبة = ٨٪ × (١ − ٠٫٢٥) = ٦٪.',
            'الوزن: دين ٥٠٪ وحقوق ٥٠٪.',
            'المتوسط = ٠٫٥ × ٦٪ + ٠٫٥ × ١٤٪ = ٣٪ + ٧٪ = ١٠٪.',
            'هذا هو معدل الخصم المستخدم لأن مخاطرة المشروع مماثلة لمخاطرة الشركة الحالية.'],
   'a_en': ['After-tax cost of debt = 8% × (1 − 0.25) = 6%.',
            'Weights: 50% debt and 50% equity.',
            'WACC = 0.5 × 6% + 0.5 × 14% = 3% + 7% = 10%.',
            'This is the discount rate used because project risk matches the current risk of the company.']},
  {'type_ar': 'حساب', 'type_en': 'Calculation', 'marks': 6,
   'q_ar': 'احسب التدفق النقدي التشغيلي السنوي بعد الضريبة.',
   'q_en': 'Compute the annual after-tax operating cash flow.',
   'a_ar': ['الاستهلاك السنوي = ٢٬٠٠٠٬٠٠٠ ÷ ٤ = ٥٠٠٬٠٠٠.',
            'الربح قبل الضريبة = ١٬٦٠٠٬٠٠٠ − ٩٠٠٬٠٠٠ − ٥٠٠٬٠٠٠ = ٢٠٠٬٠٠٠.',
            'الضريبة = ٥٠٬٠٠٠، وصافي الربح ١٥٠٬٠٠٠.',
            'التدفق = ١٥٠٬٠٠٠ + ٥٠٠٬٠٠٠ = ٦٥٠٬٠٠٠ سنويًا، ويمكن حسابه مباشرة (٧٠٠٬٠٠٠ − ٥٠٠٬٠٠٠) × ٠٫٧٥ + ٥٠٠٬٠٠٠.'],
   'a_en': ['Annual depreciation = 2,000,000 ÷ 4 = 500,000.',
            'Pre-tax profit = 1,600,000 − 900,000 − 500,000 = 200,000.',
            'Tax = 50,000 and net profit 150,000.',
            'Cash flow = 150,000 + 500,000 = 650,000 a year, or directly (700,000 − 500,000) × 0.75 + 500,000.']},
  {'type_ar': 'ملء فراغ', 'type_en': 'Fill in the blank', 'marks': 6,
   'q_ar': 'احسب صافي القيمة الحالية باستخدام معامل القسط ٣٫١٧٠ ومعامل خصم السنة الرابعة ٠٫٦٨٣، ثم اذكر مؤشر الربحية.',
   'q_en': 'Compute the NPV using the annuity factor 3.170 and the year-four discount factor 0.683, then state the profitability index.',
   'a_ar': ['القيمة الحالية للتدفق التشغيلي = ٦٥٠٬٠٠٠ × ٣٫١٧٠ = ٢٬٠٦٠٬٥٠٠.',
            'القيمة الحالية لاسترداد رأس المال العامل = ٢٠٠٬٠٠٠ × ٠٫٦٨٣ = ١٣٦٬٦٠٠.',
            'إجمالي القيمة الحالية ٢٬١٩٧٬١٠٠، والتكلفة الأولية ٢٬٠٠٠٬٠٠٠ + ٢٠٠٬٠٠٠ = ٢٬٢٠٠٬٠٠٠.',
            'صافي القيمة الحالية ٢٬١٩٧٬١٠٠ − ٢٬٢٠٠٬٠٠٠ = ٢٬٩٠٠−، ومؤشر الربحية ٢٬١٩٧٬١٠٠ ÷ ٢٬٢٠٠٬٠٠٠ = ٠٫٩٩٩.'],
   'a_en': ['Present value of the operating flow = 650,000 × 3.170 = 2,060,500.',
            'Present value of working capital recovery = 200,000 × 0.683 = 136,600.',
            'Total present value 2,197,100 against an initial cost of 2,000,000 + 200,000 = 2,200,000.',
            'NPV = 2,197,100 − 2,200,000 = −2,900, and the profitability index is 2,197,100 ÷ 2,200,000 = 0.999.']},
  {'type_ar': 'اختيار من قائمة', 'type_en': 'Select from list', 'marks': 5,
   'q_ar': 'اختر التوصية الصحيحة مع التعليل.',
   'q_en': 'Select the correct recommendation with the reason.',
   'a_ar': ['التوصية: الرفض لأن صافي القيمة الحالية سالب، ولو كان الفرق ضئيلًا فإنه لا يضيف قيمة.',
            'السبب: المشروع يعيد أقل من تكلفة رأس المال بقليل، فأي ارتفاع طفيف في المعدل أو انخفاض في التدفق يجعله خاسرًا.',
            'الأفضل إعادة النظر في الافتراضات: هل يمكن خفض التكلفة أو تحسين السعر أو تمديد العمر؟ لأن المشروع على حد التعادل تقريبًا.',
            'الاستهلاك ليس تدفقًا لكنه يخفض الضريبة، وقد أُخذ في الحساب عبر الدرع الضريبي.'],
   'a_en': ['Recommendation: reject, because NPV is negative and a marginal shortfall adds no value.',
            'Reason: the project returns slightly less than the cost of capital, so a small rise in the rate or fall in the flow makes it loss-making.',
            'Better to revisit the assumptions on cost, price or life, since the project sits almost exactly at break-even.',
            'Depreciation is not a cash flow but it reduces tax, and it has been captured through the tax shield.']},
  {'type_ar': 'سحب وإفلات', 'type_en': 'Drag and drop', 'marks': 6,
   'q_ar': 'صنّف البنود إلى «تدخل في التقييم» و«تُستبعد»: ثمن المعدات ٢٬٠٠٠٬٠٠٠، رأس المال العامل ٢٠٠٬٠٠٠، دراسة الجدوى ١٥٠٬٠٠٠، التوزيع الإداري ٨٠٬٠٠٠، الفوائد على القرض.',
   'q_en': 'Classify as included or excluded from the appraisal: the 2,000,000 equipment cost, the 200,000 working capital, the 150,000 feasibility study, the 80,000 head office charge, the loan interest.',
   'a_ar': ['تدخل: ثمن المعدات، ورأس المال العامل (تجديد واسترداد).',
            'تُستبعد: دراسة الجدوى لأنها تكلفة غارقة، والتوزيع الإداري لأنه لا يتغير بالقرار.',
            'تُستبعد أيضًا: الفوائد على القرض، لأن أثر التمويل مدمج في معدل الخصم واحتسابها يضاعف التكلفة.',
            'القاعدة: التدفق ذو الصلة مستقبلي ومختلف بين البدائل وقابل للتجنب.'],
   'a_en': ['Included: the equipment cost and working capital (tied up and recovered).',
            'Excluded: the feasibility study as a sunk cost, and the head office charge because it does not change with the decision.',
            'Also excluded: loan interest, because the financing effect is in the discount rate and counting it double-charges the cost.',
            'The rule: a relevant flow is future, differs between alternatives and is avoidable.']},
 ],
},
]

out = os.path.join(HERE, 'cbq.json')
json.dump(CBQ, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
