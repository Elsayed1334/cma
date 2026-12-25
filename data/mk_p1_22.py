# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'تحليلات البيانات لدعم القرار'
ar['sub'] = 'الجزء الأول · القسم و — أنواع التحليلات من الوصف إلى التوجيه، ومقاييس النزعة والتشتت، والارتباط مقابل السببية، وتقدير التكلفة بالانحدار والطريقة العليا والدنيا، وأخطاء العرض والقراءة، مع أمثلة رقمية محلولة.'

ar['tree'] = [
 {'t':'أنواع التحليلات','kids':[
   'وصفي: ماذا حدث','تشخيصي: لماذا حدث',
   'تنبؤي: ما المتوقع','توجيهي: ما الأفضل']},
 {'t':'المقاييس','kids':[
   'متوسط ووسيط ومنوال','التشتت يفسر ما لا يفسره المتوسط',
   'المتوسط الحسابي حساس للقيم الشاذة']},
 {'t':'العلاقات','kids':[
   'الارتباط لا يعني السببية','معامل التحديد يقيس قوة التفسير',
   'الانحدار لتقدير التكلفة والتنبؤ']},
 {'t':'العينات والثقة','kids':[
   'العينة الجيدة تمثل المجتمع','الخطأ المعياري يقل بالحجم',
   'التحيز في الاختيار يفسد كل نتيجة']},
 {'t':'العرض والقراءة','kids':[
   'الرسم يوضح ويضلل','المحور المقطوع يضخم الفرق',
   'مؤشر واحد لا يحكي قصة']},
]

s1 = [
 {'type':'p','t':'تحليلات البيانات هي تحويل الأرقام إلى قرار: ماذا حدث، ولماذا، وما المتوقع، وما الأفضل. والفرق بين المحاسب الذي يُعد التقرير والمحاسب الذي يُحلل أنه يسأل السؤال الثاني: ليس «انخفض الهامش ٣ نقاط»، بل «أي منتج وأي عميل وأي سبب خفضه». التحليل يبدأ من سؤال لا من جدول.'},
 {'type':'p','t':'الفكرة التي يقوم عليها الفصل: التحليل الجيد يُقاس بقرار تغيّر، لا برسم جميل. وكل تحليل يمر بأربع خطوات: تحديد السؤال، وتحديد البيانات التي تجيبه، واختبار العلاقة، ثم عرض النتيجة بما يكفي من السياق ليفهمها من لم يشارك في التحليل. وأكثر التحليلات تفشل في الخطوة الأولى، لأنها تجيب عن سؤال لم يُسأل.'},
 {'type':'p','t':'والخطر الأكبر في التحليل هو الخلط بين الارتباط والسببية: متغيران يتحركان معًا لا يعني أن أحدهما سبب الآخر. وقد يكون السبب ثالثًا يحركهما، أو تكون العلاقة مصادفة في فترة قصيرة. والقرار المبني على ارتباط مفسر كسببية يُنتج علاجًا خاطئًا بثقة عالية، وهو أسوأ من الجهل.'},
 {'type':'note','t':'القاعدة الحاكمة: كل رقم معروض يحتاج ثلاثة أشياء: مصدره، وفترته، ومقياسه. رقم بلا فترة لا يُقارن، ورقم بلا مقياس لا يُفسر، ورقم بلا مصدر لا يُدافع عنه في اجتماع.'},
]

s2 = [
 {'type':'h','t':'١) أنواع التحليلات الأربعة'},
 {'type':'table','title':'الأنواع والسؤال الذي تجيب عنه','head':['النوع','السؤال','مثال'],
  'rows':[['وصفي','ماذا حدث؟','هامش الربح انخفض ٣ نقاط'],
          ['تشخيصي','لماذا حدث؟','بسبب ارتفاع تكلفة الشحن لمنتجين'],
          ['تنبؤي','ما المتوقع؟','الطلب سيزيد ٨٪ الربع القادم'],
          ['توجيهي','ما الأفضل؟','تغيير مزيج المنتجات يرفع الهامش نقطتين']]},
 {'type':'p','t':'والأنواع متدرجة في الصعوبة والقيمة: الوصفي أسهل وأقل قيمة، والتوجيهي أصعب وأعلى قيمة. ومعظم المنشآت تتوقف عند الوصفي وتظن أنها تحللت، لأن التقرير يخبر بما حدث ولا يقول ما يُفعل. والانتقال من الوصفي إلى التشخيصي يحتاج تفصيل البيانات إلى مستوى المنتج والعميل والقناة، لا زيادة عدد التقارير.'},
 {'type':'h','t':'٢) المقاييس: النزعة والتشتت'},
 {'type':'p','t':'المتوسط الحسابي هو أكثر المقاييس استخدامًا وأكثرها تضليلًا عند وجود قيم شاذة، لأنه ينجذب إليها. والوسيط يقاومها، والمنوال يدل على القيمة الأكثر تكرارًا. والقاعدة العملية: إذا كان المتوسط بعيدًا عن الوسيط، فهناك شاذ أو توزيع منحرف، ويجب النظر في البيانات قبل استخدام المتوسط في أي قرار.'},
 {'type':'p','t':'والتشتت لا يقل أهمية عن المتوسط: متوسط زمن تسليم ٥ أيام بتشتت كبير يعني وعودًا لا تُصدق، ومتوسط ٧ أيام بتشتت صغير أفضل منه في نظر العميل. ولهذا تُعرض المقاييس معًا: المتوسط والوسيط والمدى والانحراف المعياري، لا رقم واحد.'},
 {'type':'h','t':'٣) العلاقات: الارتباط والانحدار'},
 {'type':'p','t':'معامل الارتباط يقيس قوة العلاقة الخطية واتجاهها بين متغيرين، ويتراوح بين سالب واحد وواحد. ومعامل التحديد هو مربع الارتباط في الانحدار البسيط، ويقيس نسبة التغير في المتغير التابع التي يفسرها المتغير المستقل. فإذا كان معامل التحديد ٠٫٨٥، فـ٨٥٪ من تغير التكلفة يفسره حجم النشاط، و١٥٪ يرجع لعوامل أخرى أو خطأ قياس.'},
 {'type':'p','t':'والانحدار يُستخدم لتقدير التكلفة والتنبؤ: الثابت هو الجزء المستقل عن النشاط، والمعامل هو التكلفة المتغيرة للوحدة. وميزته على الطريقة العليا والدنيا أنه يستخدم كل المشاهدات لا مشاهدتين، فلا يُبنى على شهرين قد يكونان شاذين.'},
 {'type':'p','t':'والارتباط لا يُثبت السببية لثلاثة أسباب: احتمال وجود متغير ثالث يحرك الاثنين، واحتمال أن يكون الاتجاه المشترك صدفة في فترة قصيرة، واحتمال أن يكون الاتجاه معكوسًا (النتيجة تسبب ما نظنه سببًا). وإثبات السببية يحتاج تجربة أو منطقًا سببيًا مستقلًا عن الأرقام.'},
 {'type':'h','t':'٤) العينات والثقة'},
 {'type':'p','t':'العينة الجيدة تمثل المجتمع، والخطأ المعياري يقل بزيادة حجمها، لكن التحيز في اختيار العينة لا يُصلحه الحجم. عينة من أول ٥٠ عميلًا ليست عينة عشوائية، ولو كانت ٥٠٠. والقاعدة أن تُختار العينة عشوائيًا وتُوثق طريقة اختيارها، لأن أي انحياز في الاختيار يفسد النتيجة كلها.'},
 {'type':'p','t':'وعند التعميم، يُعرض هامش الخطأ مع الرقم: «متوسط ٤٫٢ أيام بخطأ معياري ٠٫٣» معلومة أدق من «متوسط ٤٫٢» وحدها، لأنها تخبرك أن الفرق بين ٤٫٢ و٤٫٠ قد لا يكون فرقًا حقيقيًا.'},
 {'type':'h','t':'٥) العرض والقراءة'},
 {'type':'p','t':'الرسم البياني يوضح ويضلل بحسب تصميمه: محور مقطوع يضخم فرقًا صغيرًا، ومقياس نسبي يخفي حجمًا صغيرًا، ومخطط دائري بأجزاء كثيرة لا يُقرأ، وثلاثي الأبعاد يشوّه المقارنة. والقاعدة أن يبدأ المحور من الصفر في الأعمدة، وأن يُذكر الأساس الذي تُحسب عليه النسبة.'},
 {'type':'p','t':'والقراءة النقدية لأي تقرير تحليل تبدأ بثلاثة أسئلة: ما الفترة، وما الأساس، وما الذي استُثني. الانخفاض ٢٠٪ يعني شيئًا مختلفًا إذا كان من رقم كبير أو صغير، وإذا كان عن الفترة السابقة أو عن الخطة، وإذا كان بعد استثناء بند غير متكرر أو قبله.'},
]

s3 = [
 {'type':'p','t':'أثر التحليلات على القوائم يظهر في جودة التقديرات: مخصص الديون المشكوك فيها المبني على تحليل أعمار وسلوك سداد أدق من نسبة ثابتة، وتقدير التكلفة المبني على انحدار أدق من مشاهدتين، وتقدير المخزون المتقادم المبني على حركة الأصناف أدق من نسبة عامة. التحليل لا يغيّر المعيار، لكنه يحسّن المدخل الذي يطبقه.'},
 {'type':'p','t':'وفي الإفصاح، يهم ذكر الأساليب والافتراضات المستخدمة في التقديرات، ومصادر البيانات، وأي تغيير في الأسلوب وأثره. والقارئ لا يحتاج كل تفصيل تقني، لكنه يحتاج أن يعرف هل الرقم مبني على بيانات فعلية أم على نسبة متوارثة.'},
 {'type':'p','t':'وفي التطبيق الإداري، تُقاس فائدة التحليل بعدد القرارات التي تغيّرت وبالقيمة المحررة، لا بعدد اللوحات. ولوحة يفتحها خمسة أشخاص شهريًا لا تُغيّر قرارًا؛ ومذكرة من صفحة واحدة تُغيّر قرار تسعير تساوي أكثر من عشر لوحات.'},
 {'type':'p','t':'ويُحذر من مؤشر واحد: نسبة استخدام أدوات التحليل. الاستخدام يقيس الاهتمام لا النتيجة. والأصدق أن يُسأل: ما القرار الذي اتُخذ بناءً على هذا التحليل، وما الذي كان سيحدث بدونه؟ إن لم توجد إجابة، فالتحليل نشاط لا أثر.'},
]

s4 = [
 {'type':'h','t':'المثال ١: تقدير التكلفة بالطريقة العليا والدنيا'},
 {'type':'p','t':'أعلى نشاط ١٨٬٠٠٠ وحدة بتكلفة ٣٣٠٬٠٠٠، وأدنى نشاط ١٠٬٠٠٠ وحدة بتكلفة ٢٥٠٬٠٠٠.'},
 {'type':'calc','title':'الحساب','lines':[
   ['التكلفة المتغيرة = (٣٣٠٬٠٠٠ − ٢٥٠٬٠٠٠) ÷ (١٨٬٠٠٠ − ١٠٬٠٠٠)','١٠ للوحدة'],
   ['التكلفة الثابتة = ٣٣٠٬٠٠٠ − (١٨٬٠٠٠ × ١٠)','١٥٠٬٠٠٠'],
   ['معادلة التكلفة','١٥٠٬٠٠٠ + ١٠ × الوحدات'],
   ['تكلفة متوقعة عند ١٥٬٠٠٠ وحدة','٣٠٠٬٠٠٠']]},
 {'type':'p','t':'الطريقة بسيطة لكنها تستخدم مشاهدتين فقط، فإن كان الشهر الأعلى أو الأدنى شاذًا (توقف أو صيانة كبيرة) انحرف التقدير. والانحدار على كل الأشهر يعطي معاملًا أكثر ثباتًا، ولهذا يُفضّل عند توفر البيانات.'},
 {'type':'h','t':'المثال ٢: قراءة معادلة انحدار'},
 {'type':'p','t':'انحدار تكلفة الكهرباء على ساعات التشغيل: التكلفة = ١٥٠٬٠٠٠ + ١٠ × الساعات، ومعامل التحديد ٠٫٨٥.'},
 {'type':'calc','title':'القراءة','lines':[
   ['التكلفة الثابتة الشهرية','١٥٠٬٠٠٠'],
   ['التكلفة المتغيرة للساعة','١٠'],
   ['نسبة التغير المفسر بحجم التشغيل','٨٥٪'],
   ['تكلفة متوقعة عند ٤٬٠٠٠ ساعة','١٥٠٬٠٠٠ + ٤٠٬٠٠٠ = ١٩٠٬٠٠٠']]},
 {'type':'p','t':'والـ١٥٪ غير المفسرة ليست تفصيلًا: هي ما يحتاج تفسيرًا إداريًا (أسعار، طقس، كفاءة). والتحليل الجيد يعرض ما فسّره النموذج وما لم يفسره، لأن إغفال الجزء غير المفسر يجعل النموذج يبدو أدق مما هو.'},
 {'type':'h','t':'المثال ٣: الارتباط مقابل السببية'},
 {'type':'p','t':'ارتفعت مبيعات الآيس كريم وارتفعت حالات الغرق في الشهر نفسه بمعامل ارتباط ٠٫٨.'},
 {'type':'calc','title':'التحليل','lines':[
   ['الارتباط','٠٫٨ قوي'],
   ['التفسير الخاطئ','الآيس كريم يسبب الغرق'],
   ['التفسير الصحيح','متغير ثالث: ارتفاع الحرارة يزيد الاثنين'],
   ['القرار لو أخطأنا','تقييد بيع الآيس كريم بلا أثر على الغرق']]},
 {'type':'p','t':'هذا مثال مدرسي، لكنه يحدث في الشركات بصيغة أخرى: ارتباط بين تدريب الموظفين وارتفاع المبيعات قد يكون سببه أن الإدارات الناجحة هي التي تُدرّب أصلًا. والقرار المبني على القراءة الأولى يصرف مالًا على سبب غير السبب.'},
 {'type':'h','t':'المثال ٤: القيمة المتوقعة لقرار'},
 {'type':'p','t':'بديلان لتخزين منتج: البديل الأول تكلفة ثابتة ١٠٠٬٠٠٠ وتكلفة متغيرة ٥ للوحدة، والثاني ثابتة ٤٠٬٠٠٠ ومتغيرة ٩. والطلب المتوقع ١٢٬٠٠٠ وحدة باحتمال ٦٠٪ و٨٬٠٠٠ وحدة باحتمال ٤٠٪.'},
 {'type':'calc','title':'الحساب','lines':[
   ['الطلب المتوقع = ١٢٬٠٠٠ × ٦٠٪ + ٨٬٠٠٠ × ٤٠٪','١٠٬٤٠٠ وحدة'],
   ['تكلفة البديل الأول = ١٠٠٬٠٠٠ + ٥ × ١٠٬٤٠٠','١٥٢٬٠٠٠'],
   ['تكلفة البديل الثاني = ٤٠٬٠٠٠ + ٩ × ١٠٬٤٠٠','١٣٣٬٦٠٠'],
   ['الفرق لصالح الثاني','١٨٬٤٠٠']]},
 {'type':'p','t':'القيمة المتوقعة تفيد في القرار المتكرر، لكنها لا تكفي لقرار واحد كبير، لأنها تخفي التوزيع: البديل الثاني أرخص في المتوسط لكنه أغلى عند الطلب المرتفع، ومن لا يتحمل مخاطرة الطلب المرتفع قد يختار الأول. ولهذا يُعرض مع المتوسط أسوأ حالة وأفضل حالة.'},
]

s5 = [
 {'type':'ul','items':[
  'التحليل يبدأ من سؤال لا من جدول.',
  'الأنواع: وصفي، تشخيصي، تنبؤي، توجيهي، والقيمة تتدرج مع الصعوبة.',
  'المتوسط ينجذب للقيم الشاذة، والوسيط يقاومها.',
  'التشتت يفسر ما لا يفسره المتوسط.',
  'معامل التحديد يقيس نسبة التغير المفسر، والباقي يحتاج تفسيرًا.',
  'الانحدار يستخدم كل المشاهدات، والعليا والدنيا مشاهدتين فقط.',
  'الارتباط لا يثبت السببية؛ قد يكون هناك متغير ثالث.',
  'حجم العينة يقلل الخطأ العشوائي، ولا يعالج تحيز الاختيار.',
  'محور مقطوع يضخم الفرق، ونسبة بلا أساس لا تُقرأ.',
  'كل رقم يحتاج فترة وأساسًا وبيانًا بما استُثني.'],
 },
 {'type':'note','t':'خطأ شائع: عرض المتوسط وحده. متوسط ٥ أيام لتسليم قد يكون نتيجة يومين بيوم واحد وثلاثة أيام بعشرة، والقرار المبني على المتوسط يخفق في إدارة التوقع. الصواب: المتوسط مع الوسيط والمدى أو الانحراف.'},
 {'type':'note','t':'خطأ شائع آخر: قراءة معامل التحديد كدليل على السببية. ٠٫٩٠ يعني أن النموذج يفسر ٩٠٪ من التغير، لا أن المتغير المستقل هو السبب، ولا أن التنبؤ خارج نطاق البيانات الموثوقة سيكون بنفس الدقة.'},
]

ar['summary'] = [
 {'type':'ul','items':[
  'التحليل يبدأ بسؤال وينتهي بقرار، لا بتقرير.',
  'أربعة أنواع: وصفي وتشخيصي وتنبؤي وتوجيهي.',
  'المقاييس تُعرض مجتمعة: متوسط ووسيط وتشتت.',
  'معامل التحديد يقيس التفسير لا السببية.',
  'الانحدار أدق من العليا والدنيا لأنه يستخدم كل المشاهدات.',
  'الارتباط قد يكون سببه متغير ثالث أو مصادفة.',
  'العينة العشوائية شرط، والحجم لا يعالج التحيز.',
  'العرض قد يضلل: محور مقطوع ونسب بلا أساس.',
  'القيمة المتوقعة لا تكفي لقرار واحد كبير؛ تُعرض معها أسوأ وأفضل حالة.'],
 },
 {'type':'p','t':'الخلاصة: ابدأ من السؤال، وافصل التفسير عن السببية، واعرض التشتت مع المتوسط، واذكر الفترة والأساس والمستثنى، واذكر ما لم يفسره النموذج.'},
]

ar['formulas'] = [
 {'n':'المتوسط','f':'مجموع القيم ÷ عددها','note':'حساس للقيم الشاذة'},
 {'n':'الوسيط','f':'القيمة الوسطى بعد الترتيب','note':'يقاوم الشواذ'},
 {'n':'التكلفة المتغيرة بالعليا والدنيا','f':'(تكلفة أعلى نشاط − أدنى نشاط) ÷ (أعلى وحدات − أدنى وحدات)','note':'مشاهدتان فقط'},
 {'n':'التكلفة الثابتة','f':'إجمالي التكلفة − (المتغيرة للوحدة × الوحدات)','note':'عند أي مستوى'},
 {'n':'معادلة التكلفة','f':'الثابت + (المتغير للوحدة × النشاط)','note':'أساس التقدير'},
 {'n':'معامل التحديد','f':'مربع معامل الارتباط في الانحدار البسيط','note':'نسبة التغير المفسر'},
 {'n':'القيمة المتوقعة','f':'مجموع (النتيجة × احتمالها)','note':'للقرار المتكرر'},
 {'n':'هامش الخطأ','f':'الخطأ المعياري × معامل الثقة','note':'يُعرض مع المتوسط'},
 {'n':'نسبة التغير','f':'(الحالي − السابق) ÷ السابق','note':'يُذكر الأساس'},
]

ar['mcq'] = [
 {'q':'أعلى نشاط ١٨٬٠٠٠ وحدة بتكلفة ٣٣٠٬٠٠٠، وأدنى ١٠٬٠٠٠ وحدة بتكلفة ٢٥٠٬٠٠٠. ما التكلفة المتغيرة للوحدة؟','opts':['١٠','٨','١٢','٢٠'],'a':0,'why':'(٣٣٠٬٠٠٠ − ٢٥٠٬٠٠٠) ÷ ٨٬٠٠٠ = ١٠ للوحدة.'},
 {'q':'بنفس البيانات، ما التكلفة الثابتة؟','opts':['١٥٠٬٠٠٠','١٠٠٬٠٠٠','٢٥٠٬٠٠٠','٨٠٬٠٠٠'],'a':0,'why':'٣٣٠٬٠٠٠ − (١٨٬٠٠٠ × ١٠) = ١٥٠٬٠٠٠.'},
 {'q':'معامل التحديد ٠٫٨٥ يعني أن','opts':['٨٥٪ من تغير التكلفة يفسره حجم النشاط','٨٥٪ من التكلفة ثابتة','العلاقة سببية','النموذج خاطئ في ١٥٪ من الحالات'],'a':0,'why':'معامل التحديد يقيس نسبة التغير المفسر، ولا يثبت السببية.'},
 {'q':'ما الذي لا يعالجه زيادة حجم العينة؟','opts':['تحيز الاختيار','الخطأ العشوائي','التشتت الطبيعي','الخطأ المعياري'],'a':0,'why':'العينة الكبيرة المنحازة تبقى منحازة؛ التحيز عيب اختيار لا حجم.'},
 {'q':'ارتفاع مبيعات الآيس كريم مع ارتفاع حالات الغرق مثال على','opts':['ارتباط سببه متغير ثالث','علاقة سببية مباشرة','خطأ في الحساب','عينة غير عشوائية'],'a':0,'why':'ارتفاع الحرارة يحرك الاثنين، فالعلاقة ارتباط لا سببية.'},
 {'q':'لماذا يُفضّل الانحدار على الطريقة العليا والدنيا؟','opts':['لأنه يستخدم كل المشاهدات لا مشاهدتين','لأنه أسرع','لأنه لا يحتاج بيانات','لأنه يثبت السببية'],'a':0,'why':'الاعتماد على مشاهدتين يجعل التقدير حساسًا لأي شهر شاذ.'},
 {'q':'متوسط زمن تسليم ٥ أيام والوسيط ٨ أيام. ما الاستنتاج؟','opts':['وجود قيم شاذة منخفضة تسحب المتوسط','التوزيع متماثل','البيانات خاطئة','المتوسط هو المقياس الصحيح'],'a':0,'why':'بُعد المتوسط عن الوسيط يدل على انحراف أو شواذ يجب فحصها.'},
 {'q':'الطلب ١٢٬٠٠٠ باحتمال ٦٠٪ و٨٬٠٠٠ باحتمال ٤٠٪. ما الطلب المتوقع؟','opts':['١٠٬٤٠٠','١٠٬٠٠٠','١١٬٠٠٠','٩٬٦٠٠'],'a':0,'why':'١٢٬٠٠٠ × ٠٫٦ + ٨٬٠٠٠ × ٠٫٤ = ١٠٬٤٠٠.'},
]

ar['essay'] = [
 {'q':'اشرح أنواع التحليلات الأربعة، ولماذا تتوقف معظم المنشآت عند النوع الأول.','a':[
   'وصفي: ماذا حدث، كتغير هامش أو حجم. تشخيصي: لماذا حدث، بتفصيل المنتج والعميل والقناة.',
   'تنبؤي: ما المتوقع، بنماذج تعتمد على تاريخ. توجيهي: ما الأفضل، بمقارنة بدائل وأثرها.',
   'التوقف عند الوصفي سببه أن التقارير أسهل إنتاجًا من التحليل، ولأن التشخيص يحتاج تفصيل بيانات لا تجميعه.',
   'الانتقال يحتاج سؤالًا محددًا وبيانات على المستوى الصحيح، لا زيادة عدد التقارير.']},
 {'q':'ما الفرق بين الارتباط والسببية، وكيف يُتجنب الخطأ في القرار؟','a':[
   'الارتباط يقيس تحرك متغيرين معًا، والسببية تعني أن أحدهما يُحدث الآخر.',
   'الخطر: متغير ثالث يحركهما، أو مصادفة في فترة قصيرة، أو اتجاه معكوس.',
   'يُتجنب بمنطق سببي مستقل، أو تجربة مضبوطة، أو اختبار العلاقة في فترات وسياقات مختلفة.',
   'وعمليًا: يُعرض الارتباط بوصفه ارتباطًا، ويُختبر الأثر قبل تعميم القرار عليه.']},
 {'q':'كيف تُقاس جودة التقدير بالانحدار، وما حدود النموذج؟','a':[
   'بمعامل التحديد الذي يقيس نسبة التغير المفسر، وبمعنوية المعاملات، وبفحص البواقي للتأكد من عدم وجود نمط.',
   'الحدود: لا يثبت السببية، ودقته تنخفض خارج نطاق البيانات المستخدمة، ويتأثر بالقيم الشاذة وبالارتباط الذاتي في السلاسل الزمنية.',
   'يُعرض الجزء غير المفسر صريحًا ويُطلب تفسيره إداريًا.',
   'ولا يُستخدم النموذج قرارًا آليًا في القرارات الجوهرية؛ يُستخدم مدخلًا مع حكم إداري.']},
]

en = {}
en['title'] = 'Data Analytics for Decision Support'
en['sub'] = 'Part 1 · Section F — analytics types from descriptive to prescriptive, measures of centre and spread, correlation against causation, cost estimation by regression and the high-low method, and presentation pitfalls, with worked numeric examples.'

en['tree'] = [
 {'t':'Analytics types','kids':['Descriptive: what happened','Diagnostic: why it happened','Predictive: what is expected','Prescriptive: what is best']},
 {'t':'Measures','kids':['Mean, median, mode','Spread explains what the mean cannot','The mean is sensitive to outliers']},
 {'t':'Relationships','kids':['Correlation is not causation','R-squared measures explanatory power','Regression for cost estimation and forecasting']},
 {'t':'Samples and confidence','kids':['A good sample represents the population','Standard error falls with size','Selection bias ruins every result']},
 {'t':'Presentation and reading','kids':['A chart clarifies and misleads','A truncated axis exaggerates a gap','One indicator tells no story']},
]

e1 = [
 {'type':'p','t':'Data analytics turns numbers into a decision: what happened, why, what is expected, and what is best. The difference between an accountant who prepares the report and one who analyses is the second question: not "margin fell three points" but "which product, which customer, and which cause". Analysis starts from a question, not a table.'},
 {'type':'p','t':'The idea this chapter rests on: good analysis is measured by a decision that changed, not by a chart that looks good. Every analysis passes four steps: define the question, identify the data that answers it, test the relationship, then present the result with enough context for someone who did not do the analysis. Most analyses fail at the first step, because they answer a question nobody asked.'},
 {'type':'p','t':'The greatest risk in analysis is confusing correlation with causation: two variables moving together does not mean one causes the other. A third factor may drive both, or the relationship may be a short-period coincidence. A decision built on a correlation read as causation produces the wrong remedy with high confidence, which is worse than ignorance.'},
 {'type':'note','t':'The governing rule: every number shown needs three things: its source, its period and its measure. A number without a period cannot be compared, without a measure it cannot be interpreted, and without a source it cannot be defended in a meeting.'},
]

e2 = [
 {'type':'h','t':'1) The four analytics types'},
 {'type':'table','title':'Types and the question they answer','head':['Type','Question','Example'],
  'rows':[['Descriptive','What happened?','Gross margin fell three points'],
          ['Diagnostic','Why did it happen?','Because freight cost rose for two products'],
          ['Predictive','What is expected?','Demand will rise 8% next quarter'],
          ['Prescriptive','What is best?','Changing the product mix lifts margin two points']]},
 {'type':'p','t':'The types rise in difficulty and in value: descriptive is easiest and least valuable, prescriptive hardest and most valuable. Most entities stop at descriptive and believe they have analysed, because the report says what happened and not what to do. Moving from descriptive to diagnostic needs data disaggregated to product, customer and channel, not more reports.'},
 {'type':'h','t':'2) Measures: centre and spread'},
 {'type':'p','t':'The arithmetic mean is the most used and most misleading measure when outliers exist, because it is pulled toward them. The median resists them, and the mode shows the most frequent value. The practical rule: if the mean is far from the median there is an outlier or a skewed distribution, and the data are examined before the mean is used in any decision.'},
 {'type':'p','t':'Spread matters as much as the mean: an average delivery of five days with wide spread means promises that cannot be kept, while seven days with narrow spread is better in the customer\'s eyes. The measures are therefore shown together: mean, median, range and standard deviation, not one number.'},
 {'type':'h','t':'3) Relationships: correlation and regression'},
 {'type':'p','t':'The correlation coefficient measures the strength and direction of a linear relationship between two variables and ranges from minus one to one. The coefficient of determination is its square in simple regression, and measures the share of variation in the dependent variable explained by the independent variable. Where the coefficient of determination is 0.85, 85% of cost variation is explained by activity volume and 15% comes from other factors or measurement error.'},
 {'type':'p','t':'Regression is used for cost estimation and forecasting: the constant is the part independent of activity and the coefficient is the variable cost per unit. Its advantage over the high-low method is that it uses every observation rather than two, so it does not rest on two months that may both be unusual.'},
 {'type':'p','t':'Correlation does not establish causation for three reasons: a third variable may drive both, the common trend may be coincidence over a short period, or the direction may be reversed, with the result causing what we take for the cause. Establishing causation needs an experiment or causal reasoning independent of the numbers.'},
 {'type':'h','t':'4) Samples and confidence'},
 {'type':'p','t':'A good sample represents the population and the standard error falls as the sample grows, but selection bias is not cured by size. A sample of the first fifty customers is not random, even at five hundred. The rule is to select at random and document the selection method, because any bias in selection spoils the result entirely.'},
 {'type':'p','t':'When generalising, the margin of error is shown with the number: "mean 4.2 days with a standard error of 0.3" is more informative than "mean 4.2", because it tells you that the difference between 4.2 and 4.0 may not be a real difference.'},
 {'type':'h','t':'5) Presentation and reading'},
 {'type':'p','t':'A chart clarifies or misleads by design: a truncated axis exaggerates a small gap, a relative scale hides a small base, a pie with many slices cannot be read, and three dimensions distort comparison. The rule is that a bar axis starts at zero and a percentage states the base it is computed on.'},
 {'type':'p','t':'Critical reading of any analysis starts with three questions: what period, what base, and what was excluded. A 20% fall means something different from a large or small number, against the prior period or against plan, and before or after excluding a non-recurring item.'},
]

e3 = [
 {'type':'p','t':'The effect of analytics on the statements shows in the quality of estimates: an allowance for doubtful debts built on ageing and payment behaviour is more accurate than a flat percentage, cost estimation by regression is more accurate than two observations, and an inventory obsolescence estimate built on item movement is better than a general percentage. Analysis does not change the standard, it improves the input the standard is applied to.'},
 {'type':'p','t':'On disclosure, the methods and assumptions used in estimates matter, as do the data sources and any change in method with its effect. The reader does not need every technical detail, but does need to know whether a number rests on actual data or on an inherited percentage.'},
 {'type':'p','t':'In management use, the value of analysis is measured by decisions changed and value released, not by the number of dashboards. A dashboard opened by five people a month changes no decision, while a one-page memo that changes a pricing decision is worth more than ten dashboards.'},
 {'type':'p','t':'One measure misleads: the usage rate of analytics tools. Usage measures interest, not result. The honest question is: what decision was taken on this analysis, and what would have happened without it? If there is no answer, the analysis is activity without effect.'},
]

e4 = [
 {'type':'h','t':'Example 1: cost estimation by the high-low method'},
 {'type':'p','t':'Highest activity is 18,000 units at a cost of 330,000, and lowest is 10,000 units at 250,000.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Variable cost = (330,000 − 250,000) ÷ (18,000 − 10,000)','10 per unit'],
   ['Fixed cost = 330,000 − (18,000 × 10)','150,000'],
   ['Cost equation','150,000 + 10 × units'],
   ['Predicted cost at 15,000 units','300,000']]},
 {'type':'p','t':'The method is simple but uses only two observations, so if the highest or lowest month is unusual, through a shutdown or major maintenance, the estimate is distorted. Regression on all months gives a more stable coefficient, which is why it is preferred when data are available.'},
 {'type':'h','t':'Example 2: reading a regression equation'},
 {'type':'p','t':'Electricity cost regressed on machine hours: cost = 150,000 + 10 × hours, with a coefficient of determination of 0.85.'},
 {'type':'calc','title':'The reading','lines':[
   ['Monthly fixed cost','150,000'],
   ['Variable cost per hour','10'],
   ['Share of variation explained by activity','85%'],
   ['Predicted cost at 4,000 hours','150,000 + 40,000 = 190,000']]},
 {'type':'p','t':'The unexplained 15% is not a detail: it is what needs a management explanation, such as prices, weather or efficiency. Good analysis shows what the model explained and what it did not, because ignoring the unexplained part makes the model look more precise than it is.'},
 {'type':'h','t':'Example 3: correlation against causation'},
 {'type':'p','t':'Ice cream sales and drowning incidents both rose in the same month, with a correlation of 0.8.'},
 {'type':'calc','title':'The analysis','lines':[
   ['Correlation','0.8, strong'],
   ['The wrong reading','Ice cream causes drowning'],
   ['The right reading','A third variable: higher temperature drives both'],
   ['Cost of the wrong decision','Restricting ice cream sales with no effect on drowning']]},
 {'type':'p','t':'This is a textbook example, but it happens in companies in another form: a correlation between training and higher sales may exist because successful departments are the ones that train. A decision built on the first reading spends money on something that is not the cause.'},
 {'type':'h','t':'Example 4: expected value of a decision'},
 {'type':'p','t':'Two options for storing a product: the first has fixed cost 100,000 and variable cost 5 a unit, the second fixed 40,000 and variable 9. Expected demand is 12,000 units at 60% probability and 8,000 at 40%.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Expected demand = 12,000 × 60% + 8,000 × 40%','10,400 units'],
   ['Option 1 cost = 100,000 + 5 × 10,400','152,000'],
   ['Option 2 cost = 40,000 + 9 × 10,400','133,600'],
   ['Difference in favour of option 2','18,400']]},
 {'type':'p','t':'Expected value serves repeated decisions but is not enough for one large decision, because it hides the distribution: option 2 is cheaper on average yet dearer at high demand, and someone who cannot bear high-demand risk may choose option 1. It is therefore shown alongside the worst and best case.'},
]

e5 = [
 {'type':'ul','items':[
  'Analysis starts from a question, not a table.',
  'Types: descriptive, diagnostic, predictive, prescriptive, rising in value with difficulty.',
  'The mean is pulled by outliers, the median resists them.',
  'Spread explains what the mean cannot.',
  'The coefficient of determination measures explained variation, not cause.',
  'Regression uses every observation; high-low uses two.',
  'Correlation does not establish causation; a third variable may drive both.',
  'Sample size reduces random error and never cures selection bias.',
  'A truncated axis exaggerates a gap, and a percentage without a base cannot be read.',
  'Every number needs a period, a base and a statement of what was excluded.'],
 },
 {'type':'note','t':'Common mistake: showing the mean alone. An average delivery of five days may come from two days at one and ten at another, and a decision on the mean fails to manage the expectation. Correct: the mean with the median and the range or standard deviation.'},
 {'type':'note','t':'Another common mistake: reading the coefficient of determination as proof of cause. 0.90 means the model explains 90% of variation, not that the independent variable is the cause, and not that forecasts outside the data range will be equally accurate.'},
]

en['summary'] = [
 {'type':'ul','items':[
  'Analysis starts with a question and ends in a decision, not a report.',
  'Four types: descriptive, diagnostic, predictive, prescriptive.',
  'Measures are shown together: mean, median and spread.',
  'The coefficient of determination measures explanation, not causation.',
  'Regression is more accurate than high-low because it uses all observations.',
  'Correlation may come from a third variable or coincidence.',
  'A random sample is the condition, and size does not cure bias.',
  'Presentation can mislead: a truncated axis and baseless percentages.',
  'Expected value alone is not enough for one large decision; show the extremes too.'],
 },
 {'type':'p','t':'The conclusion: start from the question, separate explanation from causation, show spread with the mean, state the period, base and exclusions, and say what the model did not explain.'},
]

en['formulas'] = [
 {'n':'Mean','f':'Sum of values ÷ count','note':'Sensitive to outliers'},
 {'n':'Median','f':'Middle value after ordering','note':'Resists outliers'},
 {'n':'High-low variable cost','f':'(Cost at highest − cost at lowest) ÷ (highest units − lowest units)','note':'Only two observations'},
 {'n':'Fixed cost','f':'Total cost − (variable per unit × units)','note':'At any activity level'},
 {'n':'Cost equation','f':'Fixed + (variable per unit × activity)','note':'The basis of estimation'},
 {'n':'Coefficient of determination','f':'Square of the correlation coefficient in simple regression','note':'Share of variation explained'},
 {'n':'Expected value','f':'Sum of (outcome × its probability)','note':'For repeated decisions'},
 {'n':'Margin of error','f':'Standard error × confidence factor','note':'Shown with the mean'},
 {'n':'Percentage change','f':'(Current − prior) ÷ prior','note':'State the base'},
]

en['mcq'] = [
 {'q':'Highest activity 18,000 units at 330,000 and lowest 10,000 at 250,000. What is the variable cost per unit?','opts':['10','8','12','20'],'a':0,'why':'(330,000 − 250,000) ÷ 8,000 = 10 per unit.'},
 {'q':'With the same data, what is the fixed cost?','opts':['150,000','100,000','250,000','80,000'],'a':0,'why':'330,000 − (18,000 × 10) = 150,000.'},
 {'q':'A coefficient of determination of 0.85 means that','opts':['85% of cost variation is explained by activity volume','85% of cost is fixed','the relationship is causal','the model is wrong 15% of the time'],'a':0,'why':'It measures explained variation and does not establish causation.'},
 {'q':'What does a larger sample not fix?','opts':['Selection bias','Random error','Natural spread','Standard error'],'a':0,'why':'A large biased sample stays biased; bias is a selection defect, not a size one.'},
 {'q':'Ice cream sales rising with drowning incidents is an example of','opts':['correlation driven by a third variable','direct causation','a calculation error','a non-random sample'],'a':0,'why':'Higher temperature drives both, so the link is correlation, not causation.'},
 {'q':'Why is regression preferred to the high-low method?','opts':['Because it uses every observation rather than two','Because it is faster','Because it needs no data','Because it proves causation'],'a':0,'why':'Relying on two observations makes the estimate sensitive to any unusual month.'},
 {'q':'Mean delivery is 5 days and the median 8 days. What follows?','opts':['Low outliers are pulling the mean down','The distribution is symmetric','The data are wrong','The mean is the right measure'],'a':0,'why':'A mean far from the median signals skew or outliers that must be examined.'},
 {'q':'Demand 12,000 at 60% probability and 8,000 at 40%. What is expected demand?','opts':['10,400','10,000','11,000','9,600'],'a':0,'why':'12,000 × 0.6 + 8,000 × 0.4 = 10,400.'},
]

en['essay'] = [
 {'q':'Explain the four analytics types and why most entities stop at the first.','a':[
   'Descriptive: what happened, such as a margin change. Diagnostic: why, broken down by product, customer and channel.',
   'Predictive: what is expected, using models based on history. Prescriptive: what is best, comparing alternatives and their effects.',
   'Stopping at descriptive happens because reports are easier to produce than analysis, and diagnosis needs data detail nobody assembled.',
   'Moving on needs a specific question and data at the right level, not more reports.']},
 {'q':'What is the difference between correlation and causation, and how is the error avoided in a decision?','a':[
   'Correlation measures two variables moving together; causation means one produces the other.',
   'The risks: a third variable driving both, a short-period coincidence, or a reversed direction.',
   'It is avoided with independent causal logic, a controlled experiment, or testing the relationship across periods and settings.',
   'In practice the correlation is presented as a correlation, and the effect is tested before a decision is built on it.']},
 {'q':'How is the quality of a regression estimate assessed, and what are the model limits?','a':[
   'By the coefficient of determination measuring explained variation, the significance of coefficients, and residual checks for patterns.',
   'Limits: it does not prove causation, accuracy falls outside the data range used, and it is affected by outliers and autocorrelation in time series.',
   'The unexplained share is stated explicitly and given a management explanation.',
   'The model is an input to judgement in material decisions, not an automatic decision.']},
]

data = {
 'slug':'p1-22',
 'crumb_ar':'الجزء الأول · القسم و · الموضوع ٢٢',
 'crumb_en':'Part 1 · Section F · Topic 22',
 'chips':[('الفكرة ببساطة','The idea'),('التفاصيل','Detail'),('الإفصاح والتطبيق','Disclosure'),('مثال رقمي','Worked example'),('حفظ وأخطاء','Memory'),('ملخص','Summary'),('المعادلات','Formulas'),('أسئلة','Questions')],
 'sections':[
  {'h_ar':'١) الفكرة ببساطة','h_en':'1) The idea in plain words','ar':s1,'en':e1},
  {'h_ar':'٢) التفاصيل بند بند','h_en':'2) Detail by detail','ar':s2,'en':e2},
  {'h_ar':'٣) الإفصاح والعرض والتطبيق الإداري','h_en':'3) Disclosure, presentation and management use','ar':s3,'en':e3},
  {'h_ar':'٤) أمثلة رقمية محلولة','h_en':'4) Worked numeric examples','ar':s4,'en':e4},
  {'h_ar':'٥) نقاط للحفظ وأخطاء شائعة','h_en':'5) Memory points and common mistakes','ar':s5,'en':e5},
  {'h_ar':'٦) ملخص الفصل','h_en':'6) Chapter summary','ar':ar['summary'],'en':en['summary']},
  {'h_ar':'٧) المعادلات والقوانين','h_en':'7) Formulas and rules','ar':[{'type':'table','head':['القانون','الصيغة','ملاحظة'],'rows':[[f['n'],f['f'],f['note']] for f in ar['formulas']]}],
   'en':[{'type':'table','head':['Formula','Expression','Note'],'rows':[[f['n'],f['f'],f['note']] for f in en['formulas']]}]},
 ],
 'ar':{'title':ar['title'],'sub':ar['sub'],'tree':ar['tree'],'mcq':ar['mcq'],'essay':ar['essay']},
 'en':{'title':en['title'],'sub':en['sub'],'tree':en['tree'],'mcq':en['mcq'],'essay':en['essay']},
}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p1-22.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
