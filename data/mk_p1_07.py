# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'خطة الربح السنوية والموازنة الشاملة'
ar['sub'] = 'الجزء الأول · القسم ب — تسلسل الموازنة الشاملة: من موازنة المبيعات إلى الإنتاج والمشتريات والعمالة والتكاليف غير المباشرة والموازنة النقدية، بمثال رقمي متصل لأربعة أرباع يكشف عجزًا نقديًا.'

ar['tree'] = [
 {'t':'الموازنات التشغيلية','kids':[
   'موازنة المبيعات (نقطة البداية)','موازنة الإنتاج',
   'موازنة المواد المباشرة والمشتريات','موازنة العمالة المباشرة',
   'موازنة التكاليف الصناعية غير المباشرة','موازنة المصاريف التشغيلية']},
 {'t':'الموازنات المالية','kids':[
   'الموازنة النقدية','قائمة الدخل المخططة','الميزانية المخططة','موازنة الإنفاق الرأسمالي']},
 {'t':'العلاقات الحاكمة','kids':[
   'الإنتاج = المبيعات + مخزون نهائي − مخزون بداية',
   'المشتريات = الاحتياج + مخزون مواد نهائي − مخزون بداية',
   'التحصيلات والمدفوعات بفارق زمني عن الاستحقاق']},
 {'t':'نقاط الفشل الشائعة','kids':[
   'الإنتاج مساوٍ للمبيعات','إغفال مخزون آخر المدة','الخلط بين الاستحقاق والتحصيل','إهمال تمويل العجز النقدي']},
]

s1 = [
 {'type':'p','t':'الموازنة الشاملة هي مجموعة الموازنات المتصلة التي تنتج ثلاث قوائم مخططة: قائمة دخل، وميزانية، وموازنة نقدية. وليست مجموعة نماذج منفصلة، بل سلسلة: كل موازنة تُغذي التي بعدها، وخطأ في موازنة المبيعات ينتشر في كل السلسلة.'},
 {'type':'p','t':'التسلسل يبدأ دائمًا بموازنة المبيعات لأنها المتغير الحاكم: منها تُشتق كمية الإنتاج، ومن الإنتاج تُشتق المواد والعمالة والتكاليف غير المباشرة، ومن كل ذلك تُبنى الموازنة النقدية وقائمة الدخل المخططة. من يبدأ بالإنتاج أو بالمواد يبني خطته على تقدير غير مؤسس.'},
 {'type':'p','t':'الفرق بين الموازنة التشغيلية والمالية جوهري: التشغيلية تتعامل بالكميات والتكاليف لوحدة المنتج، والمالية تتعامل بالنقد والتوازن. وقد تكون الخطة مربحة على أساس الاستحقاق ومع ذلك تعجز نقديًا، لأن التحصيل متأخر عن الدفع. ولهذا تُعدّ الموازنة النقدية بفارق زمني عن الاستحقاق، لا بنفس أرقام قائمة الدخل.'},
 {'type':'note','t':'قاعدة الحل في الامتحان: اكتب معادلة كل موازنة قبل التعويض. الإنتاج = المبيعات + المخزون النهائي − المخزون الابتدائي. المشتريات = احتياج الإنتاج + مخزون المواد النهائي − مخزون المواد الابتدائي. أي رقم يخالف هذه المعادلة فهو خطأ حتى لو بدا منطقيًا.'},
]

s2 = [
 {'type':'h','t':'١) موازنة المبيعات'},
 {'type':'p','t':'تُبنى على الكمية المتوقعة × سعر البيع المتوقع، وتُفصّل بحسب المنتج والمنطقة والشهر. مصدرها توقعات المبيعات المدعومة ببيانات تاريخية واتجاهات السوق، وهي أكثر موازنة تحتاج مراجعة لأن كل السلسلة تعتمد عليها. ولهذا تُراجع بافتراضات مكتوبة: حصة سوق، عدد عملاء، سعر متوسط، معدل تكرار شراء.'},
 {'type':'h','t':'٢) موازنة الإنتاج'},
 {'type':'p','t':'الإنتاج لا يساوي المبيعات إلا إذا كان المخزون ثابتًا. المعادلة: الإنتاج المطلوب = المبيعات المخططة + مخزون تام الصنع المطلوب آخر الفترة − مخزون تام الصنع أول الفترة. وسياسة المخزون تُحدد كنسبة من مبيعات الفترة القادمة، وهي التي تُنشئ الفرق.'},
 {'type':'p','t':'أهمية المعادلة أن الإنتاج يسبق المبيعات زمنيًا: لو كانت سياسة المخزون ٢٠٪ من مبيعات الربع القادم، فإن إنتاج الربع الحالي يتضمن جزءًا من مبيعات الربع القادم. إغفال ذلك يعني نقصًا في المخزون أو طاقة عاطلة.'},
 {'type':'h','t':'٣) موازنة المواد المباشرة والمشتريات'},
 {'type':'p','t':'احتياج الإنتاج = الإنتاج × كمية المادة للوحدة. ثم المشتريات = احتياج الإنتاج + مخزون المواد المطلوب آخره − مخزون المواد أول الفترة. وتكلفة المشتريات = الكمية × سعر المادة. لاحظ أن المشتريات تختلف عن الاستهلاك في الإنتاج بسبب تغير مخزون المواد.'},
 {'type':'h','t':'٤) موازنة العمالة المباشرة'},
 {'type':'p','t':'ساعات العمالة = الإنتاج × ساعات الوحدة، والتكلفة = الساعات × معدل الأجر. وتُستخدم في الموازنة النقدية كمدفوعات في نفس الفترة عادةً، ما لم توجد مستحقات أجور.'},
 {'type':'h','t':'٥) موازنة التكاليف الصناعية غير المباشرة'},
 {'type':'p','t':'تُفصل إلى متغيرة (تتغير مع الإنتاج أو ساعات الآلة) وثابتة (إيجار، إهلاك، رواتب إشرافية). الجزء النقدي منها فقط يدخل الموازنة النقدية؛ الإهلاك يُستبعد لأنه غير نقدي ويُستخدم في قائمة الدخل المخططة.'},
 {'type':'h','t':'٦) موازنة المصاريف التشغيلية'},
 {'type':'p','t':'مصاريف البيع والإدارة، وتُقسم إلى متغيرة كنسبة من المبيعات (عمولات، شحن) وثابتة (رواتب، إيجار مكتب). وهي أيضًا تُفصل إلى نقدية وغير نقدية عند بناء الموازنة النقدية.'},
 {'type':'h','t':'٧) الموازنات المالية'},
 {'type':'p','t':'الموازنة النقدية تجمع التحصيلات والمدفوعات بفارق زمني: التحصيلات = نسبة من مبيعات الفترة + الباقي من الفترة السابقة + تحصيل مدينين سابقين. والمدفوعات = نسبة من مشتريات الفترة + الباقي من السابق + مدفوعات عمالة وتكاليف غير مباشرة ومصاريف. والنتيجة تُظهر الرصيد قبل التمويل، ثم الاقتراض أو الاستثمار، ثم الرصيد النهائي.'},
 {'type':'p','t':'قائمة الدخل المخططة تُبنى على أساس الاستحقاق (مبيعات، تكلفة مبيعات، مصاريف، إهلاك، فائدة، ضريبة)، والميزانية المخططة تُبنى من أرصدة البداية مضافًا إليها حركة الفترة: نقد، مدينون، مخزون، أصول ثابتة، دائنون، قروض، حقوق ملكية. وأي اختلاف بين النقد في الموازنة النقدية والنقد في الميزانية المخططة يعني خطأً في السلسلة.'},
]

s3 = [
 {'type':'h','t':'الإفصاح والعرض'},
 {'type':'p','t':'الموازنة الشاملة داخلية، لكن مخرجاتها تدخل الإفصاح عند تحولها إلى توجيه للأرباح: الشركات المساهمة تُفصح عن توقعاتها عند إعلانها، وتُفصح عن الالتزامات الرأسمالية التعاقدية، وعن الالتزامات المحتملة، وعن مصاريف الفائدة المتوقعة. كما أن أي فجوة نقدية متوقعة تُترجم إلى التفاوض على تسهيلات، وقد تُفصح عنها كالتزام مالي عند التعاقد.'},
 {'type':'h','t':'كيف يستخدمه المحاسب الإداري'},
 {'type':'p','t':'يستخدم السلسلة لتحديد متى تحدث الفجوة النقدية وكم تحتاج، لا فقط كم سيكون الربح. ويختبر الحساسية: ماذا لو كانت المبيعات أقل ١٠٪؟ وماذا لو تأخر التحصيل شهرًا؟ ويقارن الطاقة المطلوبة بالإنتاج المخطط لكشف الحاجة لاستثمار أو لتقليص. ويستخدم الموازنة النقدية كأداة تفاوض مع البنك بطلب محدد المبلغ والمدة.'},
 {'type':'h','t':'أخطاء في التطبيق'},
 {'type':'p','t':'مساواة الإنتاج بالمبيعات، وإغفال مخزون آخر المدة، وإدراج الإهلاك في المدفوعات النقدية، وإغفال التحصيل الآجل فيتحول الربح إلى نقد فورًا، وحساب المشتريات باحتياج الإنتاج دون تعديل المخزون، وإغفال تمويل العجز النقدي فيُظهر الرصيد النهائي سالبًا بلا معالجة.'},
]

s4 = [
 {'type':'p','t':'شركة «الوثبة» تعدّ موازنتها لأربعة أرباع. المبيعات المخططة بالوحدات: ٥٬٠٠٠ ثم ٦٬٠٠٠ ثم ٧٬٠٠٠ ثم ٨٬٠٠٠، وسعر البيع ٤٠. سياسة المخزون التام: ٢٠٪ من مبيعات الربع القادم، ومخزون بداية السنة ١٬٠٠٠ وحدة. كل وحدة تحتاج ٣ كجم بسعر ٥، وسياسة مخزون المواد ١٠٪ من احتياج الربع القادم، ومخزون المواد الابتدائي ١٬٥٠٠ كجم. العمالة ساعتان للوحدة بمعدل ١٢. التكاليف الصناعية المتغيرة ٤ للوحدة والثابتة ٦٠٬٠٠٠ للربع منها إهلاك ١٠٬٠٠٠. مصاريف بيع نقدية ٥٪ من المبيعات. التحصيل ٧٠٪ في الربع و٣٠٪ في التالي، وبداية مدينون ٤٠٬٠٠٠. مدفوعات المواد ٦٠٪ في الربع و٤٠٪ في التالي، وبداية دائنون ٣٠٬٠٠٠.'},
 {'type':'h','t':'الخطوة ١ — موازنة المبيعات'},
 {'type':'table','head':['الربع','الكمية','السعر','الإيراد'],'rows':[
   ['الأول','٥٬٠٠٠','٤٠','٢٠٠٬٠٠٠'],
   ['الثاني','٦٬٠٠٠','٤٠','٢٤٠٬٠٠٠'],
   ['الثالث','٧٬٠٠٠','٤٠','٢٨٠٬٠٠٠'],
   ['الرابع','٨٬٠٠٠','٤٠','٣٢٠٬٠٠٠'],
   ['الإجمالي','٢٦٬٠٠٠','—','١٬٠٤٠٬٠٠٠']]},
 {'type':'h','t':'الخطوة ٢ — موازنة الإنتاج'},
 {'type':'calc','title':'الإنتاج = المبيعات + ٢٠٪ من مبيعات الربع التالي − مخزون البداية','lines':[
   ['الربع الأول: ٥٬٠٠٠ + ١٬٢٠٠ − ١٬٠٠٠','٥٬٢٠٠'],
   ['الربع الثاني: ٦٬٠٠٠ + ١٬٤٠٠ − ١٬٢٠٠','٦٬٢٠٠'],
   ['الربع الثالث: ٧٬٠٠٠ + ١٬٦٠٠ − ١٬٤٠٠','٧٬٢٠٠'],
   ['الربع الرابع: ٨٬٠٠٠ + ١٬٦٠٠ − ١٬٦٠٠','٨٬٠٠٠'],
   ['إجمالي الإنتاج','٢٦٬٦٠٠']]},
 {'type':'h','t':'الخطوة ٣ — مشتريات المواد للربع الأول'},
 {'type':'calc','title':'احتياج الإنتاج = ٥٬٢٠٠ × ٣ كجم','lines':[
   ['احتياج الإنتاج','١٥٬٦٠٠ كجم'],
   ['(+) مخزون المواد النهائي ١٠٪ من احتياج الربع الثاني (١٨٬٦٠٠)','١٬٨٦٠ كجم'],
   ['(−) مخزون المواد الابتدائي','(١٬٥٠٠) كجم'],
   ['المشتريات','١٥٬٩٦٠ كجم'],
   ['تكلفة المشتريات × ٥','٧٩٬٨٠٠']]},
 {'type':'h','t':'الخطوة ٤ — العمالة والتكاليف غير المباشرة للربع الأول'},
 {'type':'calc','title':'الربع الأول','lines':[
   ['العمالة: ٥٬٢٠٠ × ٢ ساعة × ١٢','١٢٤٬٨٠٠'],
   ['المتغيرة: ٥٬٢٠٠ × ٤','٢٠٬٨٠٠'],
   ['الثابتة','٦٠٬٠٠٠'],
   ['إجمالي التكاليف الصناعية','٨٠٬٨٠٠'],
   ['منها إهلاك غير نقدي','(١٠٬٠٠٠)']]},
 {'type':'h','t':'الخطوة ٥ — الموازنة النقدية للربع الأول'},
 {'type':'table','head':['البند','المبلغ'],'rows':[
   ['تحصيلات: ٧٠٪ × ٢٠٠٬٠٠٠ + مدينون سابق','١٨٠٬٠٠٠'],
   ['(−) مدفوعات مواد: ٦٠٪ × ٧٩٬٨٠٠ + دائنون سابق','(٧٧٬٨٨٠)'],
   ['(−) عمالة مباشرة','(١٢٤٬٨٠٠)'],
   ['(−) تكاليف صناعية نقدية (٨٠٬٨٠٠ − ١٠٬٠٠٠)','(٧٠٬٨٠٠)'],
   ['(−) مصاريف بيع ٥٪ × ٢٠٠٬٠٠٠','(١٠٬٠٠٠)'],
   ['صافي التدفق النقدي للربع','(١٠٣٬٤٨٠)']]},
 {'type':'note','t':'الخطة مربحة في الربع الأول (إيراد ٢٠٠٬٠٠٠ وتكلفة متغيرة معقولة) لكنها تستهلك ١٠٣٬٤٨٠ نقدًا. السبب: ٣٠٪ من المبيعات لم تُحصّل، والعمالة والتكاليف تُدفع كاملة، والمخزون زاد. هذا هو الفرق بين الربح والنقد في أنقى صوره، وهو ما تكشفه الموازنة الشاملة قبل حدوثه.'},
 {'type':'p','t':'القرار الإداري: ترتيب تسهيل بنكي بقيمة ١٢٠٬٠٠٠ يغطي العجز مع هامش أمان، أو تأجيل شراء مخزون إضافي، أو تشجيع تحصيل أسرع بخصم نقدي. وكل بديل يُقاس بأثره على الموازنة النقدية لا على الربح وحده.'},
 {'type':'h','t':'الخطوة ٦ — قائمة الدخل المخططة للربع الأول'},
 {'type':'calc','title':'على أساس الاستحقاق','lines':[
   ['الإيراد','٢٠٠٬٠٠٠'],
   ['(−) تكلفة المبيعات: مواد ٥٬٠٠٠ × ٣ × ٥ = ٧٥٬٠٠٠، عمالة ٥٬٠٠٠ × ٢٤ = ١٢٠٬٠٠٠، متغيرة ٢٠٬٠٠٠، ثابتة ٦٠٬٠٠٠','(٢٧٥٬٠٠٠)'],
   ['هامش المساهمة بعد المتغيرات فقط (٢٠٠٬٠٠٠ − ٢١٥٬٠٠٠)','(١٥٬٠٠٠)'],
   ['بعد توزيع الثابتة ٦٠٬٠٠٠','(٧٥٬٠٠٠)']]},
 {'type':'p','t':'المثال يكشف مشكلة تسعير حقيقية: السعر ٤٠ أقل من التكلفة المتغيرة ٤٣ (مواد ١٥ + عمالة ٢٤ + متغير ٤). أي أن كل وحدة تُبيعها الشركة تخسر ٣ على مستوى المساهمة، والثابتة تزيد الخسارة. الموازنة الشاملة لا تتوقع النتيجة فقط، بل تكشف خطأ التسعير قبل أن يحدث.'},
]

s5 = [
 {'type':'h','t':'نقاط للحفظ'},
 {'type':'ul','items':[
   'موازنة المبيعات هي نقطة البداية وكل السلسلة تعتمد عليها.',
   'الإنتاج = المبيعات + مخزون نهائي − مخزون بداية.',
   'المشتريات = احتياج الإنتاج + مخزون مواد نهائي − مخزون بداية.',
   'الإهلاك يُستبعد من المدفوعات النقدية ويظهر في قائمة الدخل.',
   'التحصيل والدفع بفارق زمني عن الاستحقاق.',
   'الموازنة النقدية تكشف العجز الذي لا تُظهره قائمة الدخل.',
   'قائمة الدخل المخططة على أساس الاستحقاق، والميزانية المخططة من أرصدة البداية والحركة.',
   'تسلسل الموازنات: مبيعات ← إنتاج ← مواد ← عمالة ← تكاليف غير مباشرة ← نقدية ← قوائم.']},
 {'type':'h','t':'أخطاء شائعة'},
 {'type':'ul','items':[
   'مساواة الإنتاج بالمبيعات.',
   'إغفال مخزون آخر المدة في الإنتاج أو المشتريات.',
   'إدراج الإهلاك في المدفوعات النقدية.',
   'افتراض تحصيل كل المبيعات نقدًا.',
   'حساب المشتريات باحتياج الإنتاج دون تعديل مخزون المواد.',
   'إغفال مدينين أو دائنين بداية الفترة.',
   'إظهار رصيد نقدي سالب دون خطة تمويل.',
   'مقارنة الربح بالنقد دون فهم فارق التوقيت.']},
]

s6 = [
 {'type':'h','t':'أسئلة اختيار من متعدد'},
 {'type':'p','t':'اختر إجابة واحدة. الإجابة والتفسير يظهران عند فتح السؤال.'},
]

ar['mcq'] = [
 {'q':'مبيعات الربع الأول ٥٬٠٠٠ ومبيعات الربع الثاني ٦٬٠٠٠، ومخزون آخر المدة ٢٠٪ من مبيعات الربع التالي، ومخزون البداية ١٬٠٠٠. ما إنتاج الربع الأول؟',
  'opts':['٥٬٠٠٠','٥٬٢٠٠','٦٬٢٠٠','٤٬٨٠٠'],'a':1,
  'why':'الإنتاج = ٥٬٠٠٠ + (٢٠٪ × ٦٬٠٠٠ = ١٬٢٠٠) − ١٬٠٠٠ = ٥٬٢٠٠. مساواة الإنتاج بالمبيعات أهم خطأ في هذا الموضوع.'},
 {'q':'احتياج الإنتاج ١٥٬٦٠٠ كجم، ومخزون المواد النهائي ١٬٨٦٠، والابتدائي ١٬٥٠٠. ما المشتريات؟',
  'opts':['١٥٬٦٠٠ كجم','١٥٬٩٦٠ كجم','١٦٬٩٠٠ كجم','١٤٬٢٤٠ كجم'],'a':1,
  'why':'١٥٬٦٠٠ + ١٬٨٦٠ − ١٬٥٠٠ = ١٥٬٩٦٠ كجم، وتكلفتها ٧٩٬٨٠٠ بسعر ٥.'},
 {'q':'أي بند يُستبعد من المدفوعات في الموازنة النقدية؟',
  'opts':['العمالة المباشرة','الإهلاك','مدفوعات المواد','مصاريف البيع النقدية'],'a':1,
  'why':'الإهلاك مصروف غير نقدي، فيظهر في قائمة الدخل المخططة ولا يدخل المدفوعات النقدية.'},
 {'q':'مبيعات ٢٠٠٬٠٠٠ تُحصّل ٧٠٪ في الربع، ولدى الشركة مدينون سابقون ٤٠٬٠٠٠. ما التحصيلات؟',
  'opts':['١٤٠٬٠٠٠','١٨٠٬٠٠٠','٢٠٠٬٠٠٠','٢٢٠٬٠٠٠'],'a':1,
  'why':'٧٠٪ × ٢٠٠٬٠٠٠ = ١٤٠٬٠٠٠، مضافًا إليها تحصيل المدينين السابقين ٤٠٬٠٠٠، فالإجمالي ١٨٠٬٠٠٠.'},
 {'q':'التكلفة المتغيرة للوحدة ٤٣ والسعر ٤٠. ما دلالة ذلك؟',
  'opts':['هامش مساهمة موجب ٣','هامش مساهمة سالب ٣ لكل وحدة','تعادل','ربح مؤكد'],'a':1,
  'why':'هامش المساهمة = ٤٠ − ٤٣ = −٣، أي أن كل وحدة تبيعها تخسر ٣ قبل تحميل التكاليف الثابتة، وهي مشكلة تسعير تكشفها الموازنة.'},
 {'q':'ما أول موازنة تُعدّ في الموازنة الشاملة؟',
  'opts':['موازنة الإنتاج','موازنة المبيعات','الموازنة النقدية','موازنة المشتريات'],'a':1,
  'why':'المبيعات هي المتغير الحاكم الذي تُشتق منه بقية الموازنات، لذلك تُعدّ أولًا ثم يُبنى عليها الإنتاج فالمواد.'},
 {'q':'تكاليف صناعية ٨٠٬٨٠٠ منها إهلاك ١٠٬٠٠٠. ما المبلغ النقدي في الموازنة النقدية؟',
  'opts':['٨٠٬٨٠٠','٧٠٬٨٠٠','٩٠٬٨٠٠','٦٠٬٠٠٠'],'a':1,
  'why':'يُستبعد الإهلاك غير النقدي فيكون المدفوع نقدًا ٧٠٬٨٠٠. إدراج الإهلاك يضخم المدفوعات ويُظهر عجزًا غير حقيقي.'},
 {'q':'الميزانية المخططة تُبنى من:',
  'opts':['قائمة الدخل المخططة فقط','أرصدة البداية مضافًا إليها حركة الفترة','الموازنة النقدية فقط','مبيعات السنة السابقة'],'a':1,
  'why':'الميزانية المخططة تجمع أرصدة البداية مع حركة الفترة (نقد، مدينون، مخزون، أصول، دائنون، قروض، حقوق ملكية)، ويجب أن يتطابق النقد فيها مع رصيد الموازنة النقدية.'},
]

ar['essay'] = [
 {'q':'اشرح تسلسل إعداد الموازنة الشاملة، ولماذا تُعدّ موازنة المبيعات أولًا.',
  'a':['التسلسل: موازنة المبيعات، ثم موازنة الإنتاج، ثم المواد والمشتريات، ثم العمالة المباشرة، ثم التكاليف الصناعية غير المباشرة، ثم المصاريف التشغيلية، ثم الموازنة النقدية، وأخيرًا قائمة الدخل المخططة والميزانية المخططة.',
      'تُعدّ المبيعات أولًا لأنها المتغير الحاكم: منها تُشتق كمية الإنتاج، ومن الإنتاج تُشتق المواد والعمالة والتكاليف، ومن الجميع تُبنى الموازنة النقدية.',
      'أي خطأ في تقدير المبيعات ينتشر في السلسلة كلها، ولهذا تُراجع بافتراضات مكتوبة واختبارات حساسية قبل اعتمادها.']},
 {'q':'باستخدام أرقام الوثبة، احسب موازنة الإنتاج للأرباع الأربعة ومشتريات الربع الأول.',
  'a':['الإنتاج: ٥٬٢٠٠ و٦٬٢٠٠ و٧٬٢٠٠ و٨٬٠٠٠، والإجمالي ٢٦٬٦٠٠ وحدة.',
      'مشتريات الربع الأول: احتياج ١٥٬٦٠٠ كجم + مخزون نهائي ١٬٨٦٠ − مخزون بداية ١٬٥٠٠ = ١٥٬٩٦٠ كجم بتكلفة ٧٩٬٨٠٠.',
      'لاحظ أن الإنتاج يتجاوز المبيعات في الربع الأول بمقدار ٢٠٠ وحدة فقط، لأن المخزون النهائي ١٬٢٠٠ يقابل مخزون بداية ١٬٠٠٠، وهذا هو أثر سياسة المخزون.']},
 {'q':'احسب الموازنة النقدية للربع الأول وفسّر لماذا تختلف عن نتيجة قائمة الدخل.',
  'a':['التحصيلات ١٨٠٬٠٠٠، والمدفوعات: مواد ٧٧٬٨٨٠ + عمالة ١٢٤٬٨٠٠ + تكاليف صناعية نقدية ٧٠٬٨٠٠ + مصاريف بيع ١٠٬٠٠٠، فصافي التدفق −١٠٣٬٤٨٠.',
      'قائمة الدخل تُظهر النتيجة على أساس الاستحقاق: إيراد ٢٠٠٬٠٠٠ مقابل تكاليف متغيرة ٢١٥٬٠٠٠ وثابتة ٦٠٬٠٠٠، أي خسارة ٧٥٬٠٠٠، لكنها لا تُظهر توقيت النقد.',
      'الفرق يعود إلى أن ٣٠٪ من المبيعات لم تُحصّل، والعمالة والتكاليف دُفعت كاملة، والمخزون زاد. ولهذا تُعدّ الموازنة النقدية بفارق زمني وتُستخدم لترتيب تمويل مقداره ١٢٠٬٠٠٠ يغطي العجز بهامش أمان.']},
]

ar['summary'] = [
 {'type':'ul','items':[
   'الموازنة الشاملة سلسلة موازنات متصلة تنتج قوائم مخططة.',
   'موازنة المبيعات أولًا لأنها المتغير الحاكم.',
   'الإنتاج = المبيعات + مخزون نهائي − مخزون بداية.',
   'المشتريات = احتياج الإنتاج + مخزون مواد نهائي − مخزون بداية.',
   'الإهلاك يُستبعد من النقد ويظهر في قائمة الدخل.',
   'التحصيل والدفع بفارق زمني، والموازنة النقدية تكشف العجز قبل حدوثه.',
   'قائمة الدخل المخططة على أساس الاستحقاق والميزانية المخططة من أرصدة البداية.',
   'الموازنة قد تكون خاسرة على مستوى المساهمة فتكشف خطأ تسعير.']},
]

ar['formulas'] = [
 {'n':'موازنة المبيعات','f':'الكمية المخططة × سعر البيع','note':'نقطة البداية'},
 {'n':'موازنة الإنتاج','f':'المبيعات + مخزون تام نهائي − مخزون تام بداية','note':'تُستخدم لكل ربع'},
 {'n':'احتياج المواد','f':'الإنتاج × كمية المادة للوحدة','note':'أساس المشتريات'},
 {'n':'المشتريات','f':'احتياج الإنتاج + مخزون مواد نهائي − مخزون مواد بداية','note':'× السعر = تكلفة المشتريات'},
 {'n':'العمالة المباشرة','f':'الإنتاج × ساعات الوحدة × معدل الأجر','note':'مدفوعة عادة في نفس الفترة'},
 {'n':'التحصيلات النقدية','f':'(نسبة التحصيل × مبيعات الفترة) + تحصيل مدينين سابقين','note':'بفارق زمني'},
 {'n':'المدفوعات النقدية','f':'(نسبة الدفع × مشتريات الفترة) + دائنون سابقون + بنود نقدية','note':'تُستبعد البنود غير النقدية'},
 {'n':'هامش المساهمة للوحدة','f':'السعر − التكلفة المتغيرة للوحدة','note':'سالب يعني خسارة في كل وحدة'},
]

# ---------- English ----------
en = {}
en['title'] = 'The Annual Profit Plan and Master Budget'
en['sub'] = 'Part 1 · Section B — the master budget sequence from sales to production, purchases, labour and overhead to the cash budget, with one connected four-quarter example that exposes a cash deficit.'
en['tree'] = [
 {'t':'Operating budgets','kids':['Sales budget (the starting point)','Production budget','Direct materials and purchases','Direct labour budget','Manufacturing overhead','Operating expense budget']},
 {'t':'Financial budgets','kids':['Cash budget','Budgeted income statement','Budgeted balance sheet','Capital expenditure budget']},
 {'t':'Governing relationships','kids':['Production = sales + closing inventory − opening inventory','Purchases = usage + closing materials − opening materials','Collections and payments lag accrual']},
 {'t':'Common failures','kids':['Setting production equal to sales','Ignoring closing inventory','Mixing accrual with cash','Ignoring how the deficit is funded']},
]
e1 = [
 {'type':'p','t':'The master budget is a connected set of budgets producing three planned statements: an income statement, a balance sheet and a cash budget. It is not a folder of forms but a chain: each budget feeds the next, and an error in the sales budget runs through all of them.'},
 {'type':'p','t':'The sequence always starts with sales because sales drive everything: production follows, then materials, labour and overhead, then the cash budget and the planned statements. Starting with production or materials builds a plan on an unsupported estimate.'},
 {'type':'p','t':'The difference between operating and financial budgets matters: operating budgets work in quantities and unit costs, financial budgets work in cash and balance. A plan can be profitable on an accrual basis and still run out of cash because collection lags payment. That is why the cash budget is built on timing rather than on the income statement figures.'},
 {'type':'note','t':'An exam rule: write each budget equation before substituting. Production = sales + closing finished goods − opening finished goods. Purchases = production usage + closing materials − opening materials. A figure that breaks the equation is wrong even when it looks plausible.'},
]
e2 = [
 {'type':'h','t':'1) The sales budget'},
 {'type':'p','t':'Quantity expected multiplied by expected selling price, split by product, region and month. It rests on forecasts supported by history and market trends and deserves the most review because the whole chain depends on it, so its assumptions are written down: share, customer count, average price, repeat rate.'},
 {'type':'h','t':'2) The production budget'},
 {'type':'p','t':'Production equals sales only when inventory is constant. Production required = planned sales + required closing finished goods − opening finished goods. The inventory policy, usually a percentage of next period’s sales, creates the difference.'},
 {'type':'p','t':'The equation matters because production runs ahead of sales: with a 20% policy, this quarter’s production includes part of next quarter’s sales. Ignoring it produces either a stock-out or idle capacity.'},
 {'type':'h','t':'3) Direct materials and purchases'},
 {'type':'p','t':'Production usage = production × material per unit. Purchases = usage + required closing materials − opening materials, and purchase cost = quantity × price. Purchases differ from usage because materials inventory changes.'},
 {'type':'h','t':'4) Direct labour'},
 {'type':'p','t':'Labour hours = production × hours per unit, and cost = hours × wage rate. It is usually paid in the same period and enters the cash budget directly unless wages accrue.'},
 {'type':'h','t':'5) Manufacturing overhead'},
 {'type':'p','t':'Split into variable (driven by production or machine hours) and fixed (rent, depreciation, supervision). Only the cash part enters the cash budget; depreciation is excluded there and used in the budgeted income statement.'},
 {'type':'h','t':'6) Operating expenses'},
 {'type':'p','t':'Selling and administrative costs, split into variable as a percentage of sales (commissions, freight) and fixed (salaries, office rent), and again separated into cash and non-cash for the cash budget.'},
 {'type':'h','t':'7) The financial budgets'},
 {'type':'p','t':'The cash budget combines collections and payments with timing: collections are a percentage of this period’s sales plus the balance of last period’s plus old receivables; payments are a percentage of this period’s purchases plus the previous balance plus labour, overhead and expenses. The result shows the balance before financing, then borrowing or investment, then the closing balance.'},
 {'type':'p','t':'The budgeted income statement is accrual based (sales, cost of sales, expenses, depreciation, interest, tax), and the budgeted balance sheet starts from opening balances and adds the period’s movements. Cash in the budgeted balance sheet must equal the closing cash in the cash budget; if it does not, the chain contains an error.'},
]
e3 = [
 {'type':'h','t':'Disclosure and presentation'},
 {'type':'p','t':'The master budget is internal, but its outputs reach disclosure when it becomes profit guidance, and through contractual capital commitments, contingent liabilities and expected finance costs. An expected cash shortfall becomes a negotiation for facilities and may be disclosed as a financial liability once contracted.'},
 {'type':'h','t':'How a management accountant uses it'},
 {'type':'p','t':'The chain shows when the cash gap occurs and how large it is, not just how much profit there will be. It supports sensitivity testing: what if sales are 10% lower, or collection slips a month? It compares required capacity with planned production to expose the need to invest or contract, and it turns the cash budget into a specific funding request to the bank with an amount and a duration.'},
 {'type':'h','t':'Application errors'},
 {'type':'p','t':'Setting production equal to sales, ignoring closing inventory, putting depreciation into cash payments, assuming all sales are collected in cash, computing purchases from usage without the inventory adjustment, omitting opening receivables or payables, and showing a negative cash balance without a funding plan.'},
]
e4 = [
 {'type':'p','t':'Al-Wathba is budgeting four quarters. Planned unit sales are 5,000, 6,000, 7,000 and 8,000 at a price of 40. Finished goods policy is 20% of next quarter’s sales, with 1,000 opening. Each unit needs 3 kg at 5, materials policy is 10% of next quarter’s usage, with 1,500 kg opening. Labour is 2 hours at 12. Variable overhead is 4 per unit and fixed overhead 60,000 a quarter, including 10,000 depreciation. Cash selling costs are 5% of sales. Collections are 70% in the quarter and 30% the next, with 40,000 of opening receivables. Materials are paid 60% in the quarter and 40% the next, with 30,000 of opening payables.'},
 {'type':'h','t':'Step 1 — Sales budget'},
 {'type':'table','head':['Quarter','Units','Price','Revenue'],'rows':[
   ['Q1','5,000','40','200,000'],['Q2','6,000','40','240,000'],['Q3','7,000','40','280,000'],
   ['Q4','8,000','40','320,000'],['Total','26,000','—','1,040,000']]},
 {'type':'h','t':'Step 2 — Production budget'},
 {'type':'calc','title':'Production = sales + 20% of next quarter − opening','lines':[
   ['Q1: 5,000 + 1,200 − 1,000','5,200'],['Q2: 6,000 + 1,400 − 1,200','6,200'],
   ['Q3: 7,000 + 1,600 − 1,400','7,200'],['Q4: 8,000 + 1,600 − 1,600','8,000'],
   ['Total production','26,600']]},
 {'type':'h','t':'Step 3 — Q1 materials purchases'},
 {'type':'calc','title':'Usage = 5,200 × 3 kg','lines':[
   ['Production usage','15,600 kg'],
   ['Add closing materials at 10% of Q2 usage (18,600)','1,860 kg'],
   ['Less opening materials','(1,500) kg'],['Purchases','15,960 kg'],
   ['Cost at 5','79,800']]},
 {'type':'h','t':'Step 4 — Q1 labour and overhead'},
 {'type':'calc','title':'Q1','lines':[
   ['Labour: 5,200 × 2 hours × 12','124,800'],['Variable: 5,200 × 4','20,800'],
   ['Fixed','60,000'],['Total overhead','80,800'],['Of which depreciation (non-cash)','(10,000)']]},
 {'type':'h','t':'Step 5 — Q1 cash budget'},
 {'type':'table','head':['Line','Amount'],'rows':[
   ['Collections: 70% × 200,000 + opening receivables','180,000'],
   ['Materials paid: 60% × 79,800 + opening payables','(77,880)'],
   ['Direct labour','(124,800)'],
   ['Cash overhead (80,800 − 10,000)','(70,800)'],
   ['Selling costs 5% × 200,000','(10,000)'],
   ['Net cash flow for the quarter','(103,480)']]},
 {'type':'note','t':'The plan is profitable in Q1 but consumes 103,480 of cash: 30% of sales are uncollected, labour and overhead are paid in full, and inventory rose. That is the profit-versus-cash difference in its purest form, and the master budget reveals it before it happens.'},
 {'type':'p','t':'The management decision is a 120,000 facility to cover the deficit with a safety margin, or delaying inventory purchases, or encouraging faster collection with a cash discount. Each option is measured by its effect on the cash budget, not on profit alone.'},
 {'type':'h','t':'Step 6 — The Q1 budgeted income statement'},
 {'type':'calc','title':'Accrual basis','lines':[
   ['Revenue','200,000'],
   ['Variable costs: materials 5,000 × 3 × 5 = 75,000, labour 5,000 × 24 = 120,000, variable overhead 20,000','(215,000)'],
   ['Contribution margin','(15,000)'],
   ['Fixed overhead','(60,000)'],
   ['Result','(75,000)']]},
 {'type':'p','t':'The example exposes a real pricing problem: the price of 40 is below the variable cost of 43 (materials 15, labour 24, variable overhead 4), so every unit sold loses 3 at contribution level and fixed costs deepen the loss. The master budget does not only predict the result, it uncovers a pricing error before it is made.'},
]
e5 = [
 {'type':'h','t':'Memory points'},
 {'type':'ul','items':['Sales is the starting point of the whole chain.','Production = sales + closing inventory − opening inventory.','Purchases = usage + closing materials − opening materials.','Depreciation is excluded from cash payments and appears in the income statement.','Collections and payments lag accrual.','The cash budget reveals the deficit the income statement hides.','The budgeted income statement is accrual based; the balance sheet starts from opening balances.','Sequence: sales, production, materials, labour, overhead, cash, statements.']},
 {'type':'h','t':'Common mistakes'},
 {'type':'ul','items':['Setting production equal to sales.','Ignoring closing inventory in production or purchases.','Including depreciation in cash payments.','Assuming all sales are collected in cash.','Computing purchases from usage without the inventory adjustment.','Omitting opening receivables or payables.','Showing a negative cash balance without a funding plan.','Comparing profit with cash without understanding timing.']},
]
en['summary'] = [
 {'type':'ul','items':[
   'The master budget is a chain of budgets producing planned statements.',
   'Sales comes first because it drives everything else.',
   'Production = sales + closing inventory − opening inventory.',
   'Purchases = usage + closing materials − opening materials.',
   'Depreciation is excluded from cash and included in the income statement.',
   'Collections and payments lag accrual, and the cash budget exposes the gap.',
   'The income statement is accrual based and the balance sheet rolls opening balances forward.',
   'A budget can be loss-making at contribution level and expose a pricing error.']},
]
en['mcq'] = [
 {'q':'Q1 sales are 5,000, Q2 sales 6,000, closing inventory is 20% of next quarter’s sales and opening is 1,000. Q1 production is:',
  'opts':['5,000','5,200','6,200','4,800'],'a':1,
  'why':'5,000 + 1,200 − 1,000 = 5,200. Setting production equal to sales is the most common error in this topic.'},
 {'q':'Production usage is 15,600 kg, closing materials 1,860 and opening 1,500. Purchases are:',
  'opts':['15,600 kg','15,960 kg','16,900 kg','14,240 kg'],'a':1,
  'why':'15,600 + 1,860 − 1,500 = 15,960 kg, costing 79,800 at 5 per kg.'},
 {'q':'Which item is excluded from cash payments in the cash budget?',
  'opts':['Direct labour','Depreciation','Materials payments','Cash selling costs'],'a':1,
  'why':'Depreciation is non-cash, so it appears in the budgeted income statement and not in cash payments.'},
 {'q':'Sales of 200,000 are collected 70% in the quarter and opening receivables are 40,000. Collections are:',
  'opts':['140,000','180,000','200,000','220,000'],'a':1,
  'why':'70% of 200,000 is 140,000 plus the 40,000 of old receivables, giving 180,000.'},
 {'q':'Variable cost per unit is 43 and the price is 40. This means:',
  'opts':['A positive contribution of 3','A negative contribution of 3 per unit','Break-even','A certain profit'],'a':1,
  'why':'Contribution is 40 − 43 = −3, so each unit loses 3 before fixed costs, which points to a pricing problem.'},
 {'q':'Which budget is prepared first in the master budget?',
  'opts':['Production','Sales','Cash','Purchases'],'a':1,
  'why':'Sales drives everything else, so it is prepared first and production, materials and cash follow from it.'},
 {'q':'Overhead is 80,800 including 10,000 depreciation. The cash amount in the cash budget is:',
  'opts':['80,800','70,800','90,800','60,000'],'a':1,
  'why':'Removing the 10,000 non-cash depreciation leaves 70,800 of cash overhead.'},
 {'q':'The budgeted balance sheet is built from:',
  'opts':['The budgeted income statement only','Opening balances plus the period’s movements','The cash budget only','Last year’s sales'],'a':1,
  'why':'It rolls opening balances forward with the period’s movements, and its cash must equal the closing cash in the cash budget.'},
]
en['essay'] = [
 {'q':'Explain the master budget sequence and why the sales budget comes first.',
  'a':['The sequence is sales, production, materials and purchases, direct labour, overhead, operating expenses, cash budget, then the budgeted income statement and balance sheet.',
      'Sales comes first because it is the driver: production follows from it, and materials, labour and overhead follow from production, with the cash budget built on all of them.',
      'Any error in the sales estimate runs through the chain, which is why it is reviewed against written assumptions and sensitivity tests before approval.']},
 {'q':'Using the Al-Wathba data, compute the production budget for the four quarters and the Q1 materials purchases.',
  'a':['Production is 5,200, 6,200, 7,200 and 8,000, a total of 26,600 units.',
      'Q1 purchases: usage 15,600 kg plus closing 1,860 less opening 1,500 = 15,960 kg, costing 79,800.',
      'Production exceeds sales by only 200 units in Q1 because closing inventory of 1,200 offsets the 1,000 opening, which is the effect of the inventory policy.']},
 {'q':'Compute the Q1 cash budget and explain why it differs from the income statement result.',
  'a':['Collections 180,000 against payments of 77,880 materials, 124,800 labour, 70,800 cash overhead and 10,000 selling costs, giving a net outflow of 103,480.',
      'The income statement shows revenue of 200,000 against variable costs of 215,000 and fixed costs of 60,000, a loss of 75,000, but it says nothing about timing.',
      'The gap comes from 30% of sales being uncollected, costs paid in full and inventory rising, which is why the cash budget drives a 120,000 facility with a safety margin.']},
]
en['formulas'] = [
 {'n':'Sales budget','f':'Planned units × selling price','note':'The starting point'},
 {'n':'Production budget','f':'Sales + closing finished goods − opening finished goods','note':'For each period'},
 {'n':'Materials usage','f':'Production × material per unit','note':'Basis of purchases'},
 {'n':'Purchases','f':'Usage + closing materials − opening materials','note':'× price = purchase cost'},
 {'n':'Direct labour','f':'Production × hours per unit × wage rate','note':'Usually paid in the period'},
 {'n':'Cash collections','f':'(Collection % × period sales) + old receivables','note':'Timing based'},
 {'n':'Cash payments','f':'(Payment % × period purchases) + old payables + cash items','note':'Non-cash items excluded'},
 {'n':'Unit contribution','f':'Price − unit variable cost','note':'Negative means a loss on every unit'},
]

data = {
 'slug':'p1-07',
 'crumb_ar':'الجزء الأول · القسم ب · الموضوع ٧',
 'crumb_en':'Part 1 · Section B · Topic 7',
 'chips':[('الفكرة ببساطة','The idea'),('التفاصيل','Detail'),('الإفصاح والتطبيق','Disclosure'),('مثال رقمي','Worked example'),('حفظ وأخطاء','Memory'),('ملخص','Summary'),('المعادلات','Formulas'),('أسئلة','Questions')],
 'sections':[
  {'h_ar':'١) الفكرة ببساطة','h_en':'1) The idea in plain words','ar':s1,'en':e1},
  {'h_ar':'٢) التفاصيل بند بند','h_en':'2) Detail by detail','ar':s2,'en':e2},
  {'h_ar':'٣) الإفصاح والعرض والتطبيق الإداري','h_en':'3) Disclosure, presentation and management use','ar':s3,'en':e3},
  {'h_ar':'٤) مثال رقمي موسّع متصل','h_en':'4) One connected worked example','ar':s4,'en':e4},
  {'h_ar':'٥) نقاط للحفظ وأخطاء شائعة','h_en':'5) Memory points and common mistakes','ar':s5,'en':e5},
  {'h_ar':'٦) ملخص الفصل','h_en':'6) Chapter summary','ar':ar['summary'],'en':en['summary']},
  {'h_ar':'٧) المعادلات والقوانين','h_en':'7) Formulas and rules','ar':[{'type':'table','head':['القانون','الصيغة','ملاحظة'],'rows':[[f['n'],f['f'],f['note']] for f in ar['formulas']]}],
   'en':[{'type':'table','head':['Formula','Expression','Note'],'rows':[[f['n'],f['f'],f['note']] for f in en['formulas']]}]},
 ],
 'ar':{'title':ar['title'],'sub':ar['sub'],'tree':ar['tree'],'mcq':ar['mcq'],'essay':ar['essay']},
 'en':{'title':en['title'],'sub':en['sub'],'tree':en['tree'],'mcq':en['mcq'],'essay':en['essay']},
}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p1-07.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
