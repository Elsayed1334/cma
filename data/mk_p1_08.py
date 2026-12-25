# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'التخطيط والتحليل على المستوى الأعلى'
ar['sub'] = 'الجزء الأول · القسم ب — من الموازنة التفصيلية إلى القوائم المخططة: طريقة نسبة المبيعات، والاحتياج الإضافي للتمويل، ومعدل النمو المستدام، والتحليل بالسيناريوهات، مع مثال رقمي كامل.'

ar['tree'] = [
 {'t':'القوائم المخططة','kids':[
   'قائمة الدخل المخططة','الميزانية المخططة','التدفقات النقدية المخططة']},
 {'t':'طريقة نسبة المبيعات','kids':[
   'البنود التي تتغير مع المبيعات','البنود التي لا تتغير',
   'الاحتياج الإضافي للتمويل (AFN)']},
 {'t':'التمويل والنمو','kids':[
   'معدل النمو المستدام','أثر سياسة التوزيعات',
   'الطاقة الإنتاجية الفائضة','حدود النمو الداخلي']},
 {'t':'تحليل عدم التأكد','kids':[
   'تحليل الحساسية','السيناريوهات (أساسي/متفائل/متشائم)','نقطة التعادل في التخطيط']},
]

s1 = [
 {'type':'p','t':'بعد بناء الموازنة التفصيلية، تحتاج الإدارة إلى صورة مجمّعة: كيف ستبدو القوائم المالية نهاية السنة إذا تحققت الخطة؟ وما مقدار التمويل الإضافي المطلوب؟ وهل يمكن النمو بهذا المعدل دون رأس مال جديد؟ هذا هو مستوى التحليل الأعلى: من التفصيل إلى الصورة الكلية.'},
 {'type':'p','t':'الأداة الأكثر استخدامًا هي طريقة نسبة المبيعات: تُصنّف بنود القوائم إلى بنود تتغير مع المبيعات (مدينون، مخزون، دائنون) وبنود لا تتغير تلقائيًا (أصول ثابتة بحد طاقة، قروض طويلة الأجل، رأس المال). ثم تُسقط نسب البنود المتغيرة على المبيعات المخططة، ويُحسب الفرق الذي يمثل احتياجًا إضافيًا للتمويل.'},
 {'type':'p','t':'النتيجة العملية أن الخطة لا تكون مكتملة حتى يُحدد مصدر التمويل: احتياطي نقدي، تسهيل بنكي، إصدار أسهم، أو تعديل سياسة التوزيعات. وخطة تنمو ٢٠٪ وتنتهي باحتياج تمويل ٣٢٬٤٠٠ لا تقول كيف سيُموّل هذا الاحتياج هي خطة ناقصة.'},
 {'type':'note','t':'قاعدة: البند الذي يتغير مع المبيعات هو البند الذي يزيد تلقائيًا بمجرد زيادة النشاط. أما القرض ورأس المال فلا يتغيران تلقائيًا، بل بقرار تمويلي. الخلط بينهما هو سبب معظم الأخطاء في أسئلة AFN.'},
]

s2 = [
 {'type':'h','t':'١) قائمة الدخل المخططة'},
 {'type':'p','t':'تُبنى على المبيعات المخططة وافتراضات الهامش: تكلفة المبيعات كنسبة من المبيعات، المصاريف التشغيلية كمبلغ ثابت أو كنسبة، الإهلاك من جدول الأصول، الفائدة من رصيد الدين ومعدله، والضريبة بمعدلها. وتُخرج صافي الربح الذي ينتقل إلى الأرباح المحتجزة في الميزانية المخططة.'},
 {'type':'p','t':'نقطة مهمة: الإهلاك والفائدة لا يتغيران تلقائيًا مع المبيعات. الإهلاك يتبع سياسة الأصول، والفائدة تتبع رصيد الدين، وإذا افترضت الخطة تمويلًا جديدًا وجب إضافة فائدته إلى القائمة، وإلا كان الربح مبالغًا فيه.'},
 {'type':'h','t':'٢) الميزانية المخططة'},
 {'type':'p','t':'تبدأ من أرصدة البداية وتُضاف إليها الحركة: النقد من الموازنة النقدية، المدينون من سياسة التحصيل، المخزون من موازنة الإنتاج، الأصول الثابتة من موازنة الإنفاق الرأسمالي ناقص الإهلاك، الدائنون من سياسة الدفع، القروض بعد التمويل الجديد، وحقوق الملكية بعد صافي الربح والتوزيعات.'},
 {'type':'p','t':'اختبار الاتساق: مجموع الأصول يجب أن يساوي مجموع الالتزامات وحقوق الملكية. إن لم يتساوَ فالفرق هو التمويل المطلوب أو خطأ في بند. لا تُقبل ميزانية مخططة غير متوازنة مهما كان شكلها مرتبًا.'},
 {'type':'h','t':'٣) التدفقات النقدية المخططة'},
 {'type':'p','t':'تختلف عن الموازنة النقدية الشهرية في الأفق والغرض: الموازنة النقدية تدير السيولة قصيرة الأجل، والتدفقات المخططة تُظهر قدرة الخطة على توليد نقد بعد الاستثمار والتمويل على مدار السنة. وتُبنى بالطريقة غير المباشرة من صافي الربح مع تعديل الإهلاك وتغيرات رأس المال العامل والاستثمار والتمويل.'},
 {'type':'h','t':'٤) طريقة نسبة المبيعات والاحتياج الإضافي للتمويل'},
 {'type':'p','t':'الخطوات: تحديد نسبة الأصول التي تتغير مع المبيعات (أصول متغيرة ÷ المبيعات الحالية)، ونسبة الالتزامات التلقائية (التزامات متغيرة ÷ المبيعات)، ثم حساب الزيادة في المبيعات. الاحتياج الإضافي = (نسبة الأصول × زيادة المبيعات) − (نسبة الالتزامات × زيادة المبيعات) − (هامش الربح الصافي × المبيعات الجديدة × نسبة الأرباح المحتجزة).'},
 {'type':'p','t':'التفسير: الزيادة في الأصول تحتاج تمويلًا، والالتزامات التلقائية تُموّل جزءًا منه بلا قرار، والأرباح المحتجزة تُموّل جزءًا آخر، والباقي هو ما يجب جمعه من الخارج. وإذا كان الناتج سالبًا فالخطة تولّد نقدًا فائضًا لا احتياجًا.'},
 {'type':'p','t':'حدود الطريقة: تفترض ثبات نسب البنود، وأن كل الأصول تتغير مع المبيعات، وأن هناك طاقة إنتاجية كافية. وإذا كانت الأصول الثابتة مستغلة بالكامل فإنها تزيد بقفزة استثمارية لا بنسبة، وهذا يجعل النتيجة أقل دقة ويستوجب تعديلًا يدويًا.'},
 {'type':'h','t':'٥) معدل النمو المستدام'},
 {'type':'p','t':'معدل النمو الذي تستطيع المنشأة تحقيقه دون تمويل خارجي جديد = العائد على حقوق الملكية × نسبة الأرباح المحتجزة. فإذا كان العائد ٢٧٪ وسياسة التوزيع ٤٠٪ فإن النمو المستدام ١٦٫٥٪ سنويًا. وأي نمو أعلى منه يحتاج تمويلًا خارجيًا أو رفع العائد أو خفض التوزيعات.'},
 {'type':'p','t':'هذا الرقم أداة إدارية قوية: يفسّر لماذا تحتاج شركة سريعة النمو إلى تمويل دائم، ولماذا قد يكون النمو نفسه سببًا في ضائقة نقدية إذا لم تُخطط مصادر تمويله. النمو ليس مجانيًا.'},
 {'type':'h','t':'٦) تحليل الحساسية والسيناريوهات'},
 {'type':'p','t':'تحليل الحساسية يغيّر متغيرًا واحدًا ويقيس أثره على النتيجة (ماذا لو انخفضت المبيعات ١٠٪؟)، والسيناريو يغيّر مجموعة متغيرات متسقة معًا (تضخم أعلى مع فائدة أعلى ومبيعات أقل). الأول يكشف المتغير الأكثر تأثيرًا، والثاني يختبر متانة الخطة في بيئة مختلفة.'},
 {'type':'p','t':'المخرجات يجب أن تُترجم إلى قرار: سقف إنفاق رأسمالي، أو احتياطي سيولة إضافي، أو التزام تعاقدي بحد أقصى من التكلفة. تحليل بلا قرار هو تمرين أكاديمي.'},
]

s3 = [
 {'type':'h','t':'الإفصاح والعرض'},
 {'type':'p','t':'القوائم المخططة لا تُنشر، لكن الشركات المساهمة تُفصح عن توجيهات الأرباح والاستثمارات الرأسمالية المتوقعة، وعن الافتراضات الجوهرية في التقديرات. وعندما يتحول التخطيط إلى التزام تعاقدي (قرض، عقد إنشاء، التزام إيجار) يظهر في الإفصاح كالتزام أو التزام محتمل.'},
 {'type':'h','t':'كيف يستخدمه المحاسب الإداري'},
 {'type':'p','t':'يستخدم AFN كأداة تفاوض مع البنك: رقم محدد ومصدر محدد وزمن محدد. ويستخدم معدل النمو المستدام لتفسير الفجوة بين طموح المبيعات وقدرة التمويل. ويستخدم السيناريوهات لتحديد سقوف الإنفاق التي تصمد في الحالة المتشائمة. ويستخدم اختبار الاتساق في الميزانية المخططة كأداة اكتشاف أخطاء قبل الاعتماد.'},
 {'type':'h','t':'أخطاء في التطبيق'},
 {'type':'p','t':'معالجة القروض ورأس المال كبنود تلقائية تتغير مع المبيعات، وإغفال فائدة التمويل الجديد، وافتراض أن الأصول الثابتة تزيد بنسبة المبيعات مع أنها مستغلة بالكامل، وإغفال التوزيعات في حساب الأرباح المحتجزة، ومقارنة نمو مبيعات أعلى من النمو المستدام دون خطة تمويل، وعرض ميزانية مخططة غير متوازنة دون تفسير الفرق.'},
]

s4 = [
 {'type':'p','t':'شركة «الرصانة»: المبيعات الحالية ١٬٠٠٠٬٠٠٠، والأصول المتغيرة ٦٠٠٬٠٠٠ (منها مخزون ٢٠٠٬٠٠٠ ومدينون ٤٠٠٬٠٠٠)، والالتزامات التلقائية ١٥٠٬٠٠٠ (دائنون)، وحقوق الملكية ٣٥٠٬٠٠٠، وهامش الربح الصافي ٨٪، وسياسة التوزيع ٤٠٪. الخطة: نمو المبيعات ٢٠٪. الأصول الثابتة مستغلة بالكامل ولا تزيد إلا باستثمار جديد.'},
 {'type':'h','t':'الخطوة ١ — المبيعات الجديدة والزيادة'},
 {'type':'calc','title':'المبيعات المخططة','lines':[
   ['المبيعات الحالية','١٬٠٠٠٬٠٠٠'],
   ['النمو ٢٠٪','٢٠٠٬٠٠٠'],
   ['المبيعات الجديدة','١٬٢٠٠٬٠٠٠']]},
 {'type':'h','t':'الخطوة ٢ — النسب'},
 {'type':'calc','title':'نسب البنود المتغيرة','lines':[
   ['الأصول المتغيرة ÷ المبيعات = ٦٠٠٬٠٠٠ ÷ ١٬٠٠٠٬٠٠٠','٠٫٦٠'],
   ['الالتزامات التلقائية ÷ المبيعات = ١٥٠٬٠٠٠ ÷ ١٬٠٠٠٬٠٠٠','٠٫١٥'],
   ['هامش الربح الصافي','٨٪'],
   ['نسبة الأرباح المحتجزة = ١ − ٠٫٤','٠٫٦٠']]},
 {'type':'h','t':'الخطوة ٣ — الاحتياج الإضافي للتمويل'},
 {'type':'calc','title':'AFN = (٠٫٦ × ٢٠٠٬٠٠٠) − (٠٫١٥ × ٢٠٠٬٠٠٠) − (٠٫٠٨ × ١٬٢٠٠٬٠٠٠ × ٠٫٦)','lines':[
   ['احتياج الأصول الإضافي','١٢٠٬٠٠٠'],
   ['(−) التمويل التلقائي من الدائنين','(٣٠٬٠٠٠)'],
   ['(−) الأرباح المحتجزة المخططة','(٥٧٬٦٠٠)'],
   ['الاحتياج الإضافي للتمويل','٣٢٬٤٠٠']]},
 {'type':'note','t':'الرقم ٣٢٬٤٠٠ ليس خطأً بل قرارًا مطلوبًا: قرض قصير الأجل، أو تأجيل استثمار، أو خفض التوزيعات. لاحظ أن رفع نسبة الاحتجاز إلى ٨٠٪ يخفض الاحتياج إلى ١٣٬٢٠٠، وأن خفض التوزيعات إلى الصفر يخفضه إلى صفر تقريبًا — أي أن سياسة التوزيعات أداة تمويل.'},
 {'type':'h','t':'الخطوة ٤ — معدل النمو المستدام'},
 {'type':'calc','title':'معدل النمو المستدام = ROE × نسبة الاحتجاز','lines':[
   ['صافي الربح الحالي = ٨٪ × ١٬٠٠٠٬٠٠٠','٨٠٬٠٠٠'],
   ['ROE = ٨٠٬٠٠٠ ÷ ٣٥٠٬٠٠٠','٢٢٫٩٪'],
   ['× نسبة الاحتجاز ٠٫٦','١٣٫٧٪']]},
 {'type':'p','t':'الاستنتاج: الخطة تنمو ٢٠٪ بينما الطاقة الذاتية ١٣٫٧٪، فالفجوة تُموّل خارجيًا. ولو أرادت الشركة نموًا ٢٠٪ بلا تمويل خارجي لاحتجت إما رفع الهامش إلى ١١٫٦٪ تقريبًا أو خفض التوزيعات إلى نحو ٢٠٪، أو زيادة دوران الأصول.'},
 {'type':'h','t':'الخطوة ٥ — السيناريو المتشائم'},
 {'type':'calc','title':'انخفاض المبيعات ١٠٪ بدل النمو ٢٠٪','lines':[
   ['المبيعات المخططة','٩٠٠٬٠٠٠'],
   ['تغير الأصول المطلوبة = ٠٫٦ × (−١٠٠٬٠٠٠)','(٦٠٬٠٠٠)'],
   ['تغير الالتزامات التلقائية = ٠٫١٥ × (−١٠٠٬٠٠٠)','(١٥٬٠٠٠)'],
   ['الأرباح المحتجزة = ٠٫٠٨ × ٩٠٠٬٠٠٠ × ٠٫٦','٥٤٬٠٠٠'],
   ['الاحتياج الإضافي (سالب = فائض نقدي)','(٩٩٬٠٠٠)']]},
 {'type':'p','t':'في السيناريو المتشائم لا تحتاج الشركة تمويلًا بل يتولد لديها فائض نقدي ٩٩٬٠٠٠ (مع افتراض عدم الاستغناء عن أصول). وهذا ما يجعل السيناريو أداة قرار: قد يكون الأفضل عدم الالتزام بقرض طويل الأجل قبل اختبار الحالتين.'},
]

s5 = [
 {'type':'h','t':'نقاط للحفظ'},
 {'type':'ul','items':[
   'طريقة نسبة المبيعات تفترض ثبات نسب البنود المتغيرة.',
   'AFN = (نسبة الأصول × زيادة المبيعات) − (نسبة الالتزامات × الزيادة) − (الهامش × المبيعات الجديدة × الاحتجاز).',
   'القروض ورأس المال لا تتغيران تلقائيًا مع المبيعات.',
   'فائدة التمويل الجديد تُضاف إلى قائمة الدخل المخططة.',
   'الأصول الثابتة المستغلة بالكامل تزيد بقفزة استثمارية لا بنسبة.',
   'معدل النمو المستدام = ROE × نسبة الاحتجاز.',
   'الميزانية المخططة يجب أن تتوازن، والفرق هو التمويل المطلوب.',
   'السيناريو يغيّر عدة متغيرات معًا، والحساسية متغيرًا واحدًا.']},
 {'type':'h','t':'أخطاء شائعة'},
 {'type':'ul','items':[
   'معالجة القرض كبند تلقائي.',
   'إغفال التوزيعات عند حساب الأرباح المحتجزة.',
   'إغفال فائدة القرض الجديد.',
   'استخدام AFN مع أصول ثابتة مستغلة بالكامل.',
   'تجاهل اختبار توازن الميزانية المخططة.',
   'افتراض أن النمو المرتفع لا يحتاج تمويلًا.',
   'الخلط بين الموازنة النقدية والتدفقات النقدية المخططة.',
   'تقديم تحليل حساسية بلا قرار مرتبط به.']},
]

s6 = [
 {'type':'h','t':'أسئلة اختيار من متعدد'},
 {'type':'p','t':'اختر إجابة واحدة. الإجابة والتفسير يظهران عند فتح السؤال.'},
]

ar['mcq'] = [
 {'q':'مبيعات ١٬٠٠٠٬٠٠٠ وأصول متغيرة ٦٠٠٬٠٠٠ والتزامات تلقائية ١٥٠٬٠٠٠ وهامش صافي ٨٪ وتوزيعات ٤٠٪، والنمو المخطط ٢٠٪. ما الاحتياج الإضافي للتمويل؟',
  'opts':['٣٢٬٤٠٠','٥٧٬٦٠٠','١٢٠٬٠٠٠','٩٠٬٠٠٠'],'a':0,
  'why':'(٠٫٦ × ٢٠٠٬٠٠٠ = ١٢٠٬٠٠٠) − (٠٫١٥ × ٢٠٠٬٠٠٠ = ٣٠٬٠٠٠) − (٠٫٠٨ × ١٬٢٠٠٬٠٠٠ × ٠٫٦ = ٥٧٬٦٠٠) = ٣٢٬٤٠٠.'},
 {'q':'أي بند لا يتغير تلقائيًا مع زيادة المبيعات في طريقة نسبة المبيعات؟',
  'opts':['المدينون','المخزون','القرض طويل الأجل','الدائنون'],'a':2,
  'why':'القرض ورأس المال يتغيران بقرار تمويلي لا تلقائيًا مع النشاط، بخلاف المدينين والمخزون والدائنين.'},
 {'q':'إذا كان ROE ٢٢٫٩٪ ونسبة الاحتجاز ٦٠٪، فمعدل النمو المستدام:',
  'opts':['٢٢٫٩٪','١٣٫٧٪','٦٠٪','٣٦٫٦٪'],'a':1,
  'why':'معدل النمو المستدام = ROE × نسبة الاحتجاز = ٢٢٫٩٪ × ٠٫٦ ≈ ١٣٫٧٪، وهو النمو الممكن دون تمويل خارجي جديد.'},
 {'q':'ما أثر رفع نسبة الاحتجاز من ٦٠٪ إلى ٨٠٪ على الاحتياج الإضافي للتمويل في المثال؟',
  'opts':['يزيد','ينخفض بمقدار ١٩٬٢٠٠ ليصبح ١٣٬٢٠٠','لا يتغير','يصبح صفرًا'],'a':1,
  'why':'الأرباح المحتجزة تصبح ٠٫٠٨ × ١٬٢٠٠٬٠٠٠ × ٠٫٨ = ٧٦٬٨٠٠ بدل ٥٧٬٦٠٠، فينخفض الاحتياج إلى ١٣٬٢٠٠.'},
 {'q':'في السيناريو المتشائم بانخفاض المبيعات ١٠٪، تكون النتيجة عادةً:',
  'opts':['احتياج تمويل أكبر','فائض نقدي','لا تغيير','زيادة الأصول'],'a':1,
  'why':'انخفاض المبيعات يقلل احتياج الأصول والالتزامات التلقائية ويبقى جزء من الأرباح المحتجزة، فينتج فائض نقدي في المثال ٩٩٬٠٠٠.'},
 {'q':'الأصول الثابتة المستغلة بالكامل تُعامل في AFN بـ:',
  'opts':['نسبة ثابتة من المبيعات','قفزة استثمارية محددة لا نسبة','لا تتغير أبدًا','تُستبعد من الحساب'],'a':1,
  'why':'الأصل المستغل بالكامل لا يمكنه استيعاب نمو إلا باستثمار جديد محدد المبلغ، فتُضاف قفزة استثمارية بدل نسبة من المبيعات.'},
 {'q':'ما الفرق بين تحليل الحساسية وتحليل السيناريو؟',
  'opts':['لا فرق','الحساسية تغيّر متغيرًا واحدًا والسيناريو عدة متغيرات متسقة','السيناريو للربح فقط','الحساسية للنقد فقط'],'a':1,
  'why':'الحساسية تعزل أثر متغير واحد، والسيناريو يختبر بيئة متسقة بتغيير عدة متغيرات معًا، ويُستخدم لاختبار متانة الخطة.'},
 {'q':'ميزانية مخططة مجموع أصولها ١٬٠٠٠٬٠٠٠ ومجموع التزاماتها وحقوق ملكيتها ٩٦٧٬٦٠٠. ماذا يعني الفرق؟',
  'opts':['خطأ حسابي دائمًا','احتياج تمويل إضافي لم يُدرج بعد','فائض نقدي','إهلاك غير محسوب'],'a':1,
  'why':'الفرق ٣٢٬٤٠٠ هو التمويل المطلوب. الميزانية المخططة يجب أن تتوازن بعد إدراج مصدر التمويل، وإن لم يتوازَ بعد ذلك فهو خطأ حسابي.'},
]

ar['essay'] = [
 {'q':'اشرح طريقة نسبة المبيعات وكيف يُحسب الاحتياج الإضافي للتمويل، وبيّن حدودها.',
  'a':['تُصنّف بنود القوائم إلى بنود تتغير مع المبيعات وأخرى لا تتغير، وتُحسب نسب البنود المتغيرة إلى المبيعات الحالية.',
      'الاحتياج = (نسبة الأصول × زيادة المبيعات) − (نسبة الالتزامات التلقائية × الزيادة) − (هامش الربح × المبيعات الجديدة × نسبة الاحتجاز).',
      'حدودها: افتراض ثبات النسب، وأن كل الأصول تتغير مع المبيعات، وأن الطاقة الإنتاجية كافية. مع أصول مستغلة بالكامل تُضاف قفزة استثمارية محددة، ومع تمويل جديد تُضاف فائدته إلى قائمة الدخل المخططة.']},
 {'q':'باستخدام أرقام الرصانة، احسب AFN ومعدل النمو المستدام، ثم اقترح طريقتين لتمويل الفجوة.',
  'a':['AFN = ١٢٠٬٠٠٠ − ٣٠٬٠٠٠ − ٥٧٬٦٠٠ = ٣٢٬٤٠٠.',
      'ROE = ٨٠٬٠٠٠ ÷ ٣٥٠٬٠٠٠ = ٢٢٫٩٪، ومعدل النمو المستدام = ٢٢٫٩٪ × ٠٫٦ = ١٣٫٧٪، أي أقل من النمو المخطط ٢٠٪.',
      'التمويل: تسهيل بنكي قصير الأجل بقيمة ٤٠٬٠٠٠ مع هامش أمان، أو خفض التوزيعات إلى نحو ٢٠٪ فيرتفع الاحتجاز ويغطي الفجوة، أو تحسين دوران المدينين لتقليل الأصول المتغيرة نسبةً للمبيعات.']},
 {'q':'اشرح كيف تُستخدم السيناريوهات في التخطيط على المستوى الأعلى، ولماذا لا يكفي السيناريو الأساسي.',
  'a':['السيناريو الأساسي يفترض تحقق الافتراضات، لكنه لا يختبر متانة الخطة. والسيناريوهات تغيّر عدة متغيرات متسقة معًا: نمو أقل، هامش أقل، فائدة أعلى، تحصيل أبطأ.',
      'في المثال، تحوّل النمو من ٢٠٪ إلى انخفاض ١٠٪ يقلب احتياج التمويل من ٣٢٬٤٠٠ إلى فائض ٩٩٬٠٠٠، وهو ما يمنع الالتزام بقرض طويل الأجل غير ضروري.',
      'المخرَج يجب أن يكون قرارًا: سقف إنفاق رأسمالي، احتياطي سيولة، أو مرونة في التسهيل البنكي. تحليل بلا قرار لا يحمي المنشأة.']},
]

ar['summary'] = [
 {'type':'ul','items':[
   'القوائم المخططة تجمع الموازنة التفصيلية في صورة كلية.',
   'طريقة نسبة المبيعات تفصل البنود التلقائية عن قرارات التمويل.',
   'AFN = احتياج الأصول − التمويل التلقائي − الأرباح المحتجزة.',
   'القروض ورأس المال لا تتغيران تلقائيًا، وفائدة التمويل الجديد تدخل القائمة المخططة.',
   'الأصول الثابتة المستغلة بالكامل تحتاج قفزة استثمارية لا نسبة.',
   'معدل النمو المستدام = ROE × نسبة الاحتجاز، وما فوقه يحتاج تمويلًا.',
   'الميزانية المخططة تتوازن، والفرق قبل التمويل هو الاحتياج.',
   'السيناريوهات تحمي الخطة من الافتراض الواحد.']},
]

ar['formulas'] = [
 {'n':'الاحتياج الإضافي للتمويل','f':'(A/S × ΔS) − (L/S × ΔS) − (PM × S₁ × (١ − d))','note':'A أصول متغيرة، L التزامات تلقائية'},
 {'n':'معدل النمو المستدام','f':'ROE × نسبة الأرباح المحتجزة','note':'نمو بلا تمويل خارجي'},
 {'n':'نسبة الاحتجاز','f':'١ − نسبة التوزيعات','note':'أداة تمويل داخلية'},
 {'n':'نسبة الأصل المتغير للمبيعات','f':'الأصول المتغيرة ÷ المبيعات الحالية','note':'تفترض الثبات'},
 {'n':'المبيعات المخططة','f':'المبيعات الحالية × (١ + معدل النمو)','note':'أساس كل الإسقاطات'},
 {'n':'أثر التمويل الجديد','f':'رصيد القرض × سعر الفائدة','note':'يُضاف إلى قائمة الدخل المخططة'},
 {'n':'اختبار توازن الميزانية','f':'مجموع الأصول − (الالتزامات + حقوق الملكية)','note':'الفرق = تمويل مطلوب أو خطأ'},
]

# ---------- English ----------
en = {}
en['title'] = 'Top-Level Planning and Analysis'
en['sub'] = 'Part 1 · Section B — from the detailed budget to projected statements: the percentage-of-sales method, additional funds needed, the sustainable growth rate and scenario analysis, with a full numeric example.'
en['tree'] = [
 {'t':'Projected statements','kids':['Budgeted income statement','Budgeted balance sheet','Projected cash flows']},
 {'t':'Percentage-of-sales method','kids':['Items that vary with sales','Items that do not','Additional funds needed (AFN)']},
 {'t':'Funding and growth','kids':['Sustainable growth rate','Effect of dividend policy','Spare capacity','Limits of internal growth']},
 {'t':'Uncertainty analysis','kids':['Sensitivity analysis','Scenarios (base, optimistic, pessimistic)','Break-even in planning']},
]
e1 = [
 {'type':'p','t':'After the detailed budget is built, management needs the aggregate picture: what will the statements look like at year end if the plan holds, how much extra funding is needed, and can the business grow at this rate without new capital? That is the top level of analysis: from detail to the whole.'},
 {'type':'p','t':'The most used tool is the percentage-of-sales method: items are split into those that vary with sales (receivables, inventory, payables) and those that do not (fixed assets at capacity, long-term debt, share capital). The variable ratios are applied to planned sales and the gap is the additional funding need.'},
 {'type':'p','t':'The practical consequence is that the plan is incomplete until the source of funding is named: cash reserves, a bank facility, a share issue or a change in dividend policy. A plan that grows 20% and ends with a 32,400 funding gap but does not say how it is funded is not a plan.'},
 {'type':'note','t':'A rule: an item varies with sales only when it rises automatically as activity rises. Debt and share capital do not; they change by financing decision. Confusing the two causes most AFN errors.'},
]
e2 = [
 {'type':'h','t':'1) The budgeted income statement'},
 {'type':'p','t':'Built from planned sales and margin assumptions: cost of sales as a percentage, operating expenses as a fixed amount or a percentage, depreciation from the asset schedule, interest from the debt balance and rate, and tax at its rate. The resulting net income feeds retained earnings in the budgeted balance sheet.'},
 {'type':'p','t':'Depreciation and interest do not move automatically with sales. Depreciation follows asset policy and interest follows the debt balance, so if the plan assumes new funding its interest must be added, or profit is overstated.'},
 {'type':'h','t':'2) The budgeted balance sheet'},
 {'type':'p','t':'It rolls opening balances forward: cash from the cash budget, receivables from the collection policy, inventory from the production budget, fixed assets from capital spending less depreciation, payables from the payment policy, debt after new funding, and equity after profit and dividends.'},
 {'type':'p','t':'The consistency test: total assets must equal liabilities plus equity. If they do not, the difference is the funding required or an error in a line. A budgeted balance sheet that does not balance is not acceptable however tidy it looks.'},
 {'type':'h','t':'3) Projected cash flows'},
 {'type':'p','t':'These differ from the monthly cash budget in horizon and purpose: the cash budget manages short-term liquidity, while projected cash flows show whether the plan generates cash after investment and financing across the year. They are built indirectly from net income, adjusting for depreciation, working capital, investment and financing.'},
 {'type':'h','t':'4) Percentage of sales and additional funds needed'},
 {'type':'p','t':'The steps: find the ratio of variable assets to current sales, the ratio of spontaneous liabilities to current sales, and the increase in sales. AFN = (asset ratio × increase in sales) − (liability ratio × increase in sales) − (net margin × new sales × retention ratio).'},
 {'type':'p','t':'The reading: the asset increase needs funding, spontaneous liabilities fund part of it without a decision, retained earnings fund another part, and the remainder must be raised externally. A negative result means the plan generates surplus cash rather than a need.'},
 {'type':'p','t':'Limits: the method assumes constant ratios, that all assets vary with sales, and that spare capacity exists. Where fixed assets are fully used, they increase by a discrete investment step rather than a percentage, which reduces accuracy and requires manual adjustment.'},
 {'type':'h','t':'5) The sustainable growth rate'},
 {'type':'p','t':'The growth a company can achieve without new external funding = return on equity × retention ratio. With ROE of 27% and a 40% payout, sustainable growth is 16.5% a year. Faster growth needs external funding, a higher return or a lower payout.'},
 {'type':'p','t':'This is a strong management tool: it explains why a fast-growing company needs permanent funding and why growth itself can cause a cash squeeze when its funding is unplanned. Growth is not free.'},
 {'type':'h','t':'6) Sensitivity and scenarios'},
 {'type':'p','t':'Sensitivity changes one variable and measures the effect on the result (what if sales are 10% lower?), while a scenario changes a consistent set of variables together (higher inflation with higher interest and lower sales). The first identifies the variable that matters most; the second tests whether the plan survives a different environment.'},
 {'type':'p','t':'The output must become a decision: a capital spending cap, an extra liquidity buffer or a contractual ceiling on cost. Analysis without a decision is an academic exercise.'},
]
e3 = [
 {'type':'h','t':'Disclosure and presentation'},
 {'type':'p','t':'Projected statements are not published, but listed companies disclose profit guidance and expected capital spending, and the key assumptions behind estimates. When planning becomes a contractual commitment — a loan, a construction contract, a lease — it appears in disclosure as a liability or a contingent liability.'},
 {'type':'h','t':'How a management accountant uses it'},
 {'type':'p','t':'AFN becomes a negotiation tool with the bank: a specific amount, source and timing. The sustainable growth rate explains the gap between sales ambition and funding capacity. Scenarios set spending ceilings that hold in the pessimistic case. And the balance sheet consistency test catches errors before approval.'},
 {'type':'h','t':'Application errors'},
 {'type':'p','t':'Treating debt and equity as items that vary with sales, omitting interest on new funding, assuming fixed assets rise proportionally when they are fully used, ignoring dividends when computing retained earnings, planning growth above the sustainable rate with no funding plan, and presenting an unbalanced budgeted balance sheet without explaining the gap.'},
]
e4 = [
 {'type':'p','t':'Al-Rasana: current sales 1,000,000; variable assets 600,000 (inventory 200,000 and receivables 400,000); spontaneous liabilities 150,000 (payables); equity 350,000; net margin 8%; payout 40%. The plan is 20% sales growth. Fixed assets are fully used and rise only through new investment.'},
 {'type':'h','t':'Step 1 — New sales and the increase'},
 {'type':'calc','title':'Planned sales','lines':[['Current sales','1,000,000'],['Growth 20%','200,000'],['New sales','1,200,000']]},
 {'type':'h','t':'Step 2 — The ratios'},
 {'type':'calc','title':'Variable item ratios','lines':[
   ['Variable assets ÷ sales = 600,000 ÷ 1,000,000','0.60'],
   ['Spontaneous liabilities ÷ sales = 150,000 ÷ 1,000,000','0.15'],
   ['Net margin','8%'],['Retention ratio = 1 − 0.4','0.60']]},
 {'type':'h','t':'Step 3 — Additional funds needed'},
 {'type':'calc','title':'AFN = (0.6 × 200,000) − (0.15 × 200,000) − (0.08 × 1,200,000 × 0.6)','lines':[
   ['Additional asset need','120,000'],['Less spontaneous financing from payables','(30,000)'],
   ['Less planned retained earnings','(57,600)'],['Additional funds needed','32,400']]},
 {'type':'note','t':'The 32,400 is not an error but a decision to make: short-term debt, postponed investment or a lower payout. Raising retention to 80% cuts the need to 13,200, and cutting the payout to zero removes almost all of it — dividend policy is a funding tool.'},
 {'type':'h','t':'Step 4 — The sustainable growth rate'},
 {'type':'calc','title':'Sustainable growth = ROE × retention','lines':[
   ['Current net income = 8% × 1,000,000','80,000'],['ROE = 80,000 ÷ 350,000','22.9%'],
   ['× retention 0.6','13.7%']]},
 {'type':'p','t':'The plan grows 20% while internal capacity is 13.7%, so the gap is externally funded. To grow 20% with no external funding the company would need a margin near 11.6%, a payout near 20%, or faster asset turnover.'},
 {'type':'h','t':'Step 5 — The pessimistic scenario'},
 {'type':'calc','title':'Sales down 10% instead of up 20%','lines':[
   ['Planned sales','900,000'],['Change in assets required = 0.6 × (−100,000)','(60,000)'],
   ['Change in payables = 0.15 × (−100,000)','(15,000)'],
   ['Retained earnings = 0.08 × 900,000 × 0.6','54,000'],
   ['Additional funds needed (negative = surplus)','(99,000)']]},
 {'type':'p','t':'In the pessimistic case the company needs no funding and generates a 99,000 surplus, assuming assets are not disposed of. That is what makes scenarios a decision tool: committing to a long-term loan before testing both cases may be unnecessary.'},
]
e5 = [
 {'type':'h','t':'Memory points'},
 {'type':'ul','items':['The percentage-of-sales method assumes constant variable ratios.','AFN = asset need − spontaneous financing − retained earnings.','Debt and equity do not vary automatically with sales.','Interest on new funding belongs in the budgeted income statement.','Fully used fixed assets need a discrete investment step.','Sustainable growth = ROE × retention ratio.','The budgeted balance sheet must balance; the gap is the funding need.','A scenario changes several variables; sensitivity changes one.']},
 {'type':'h','t':'Common mistakes'},
 {'type':'ul','items':['Treating debt as a spontaneous item.','Ignoring dividends in retained earnings.','Omitting interest on new debt.','Using AFN with fully used fixed assets.','Skipping the balance sheet consistency test.','Assuming high growth needs no funding.','Confusing the cash budget with projected cash flows.','Producing sensitivity analysis with no decision attached.']},
]
en['summary'] = [
 {'type':'ul','items':[
   'Projected statements aggregate the detailed budget into a whole picture.',
   'The percentage-of-sales method separates spontaneous items from financing decisions.',
   'AFN = asset need − spontaneous financing − retained earnings.',
   'Debt and equity do not move automatically, and new interest enters the projected statement.',
   'Fully used fixed assets need a discrete investment step.',
   'Sustainable growth = ROE × retention, and growth above it needs funding.',
   'The budgeted balance sheet must balance, and the gap before funding is the need.',
   'Scenarios protect the plan from a single assumption.']},
]
en['mcq'] = [
 {'q':'Sales 1,000,000, variable assets 600,000, spontaneous liabilities 150,000, net margin 8%, payout 40%, planned growth 20%. AFN is:',
  'opts':['32,400','57,600','120,000','90,000'],'a':0,
  'why':'(0.6 × 200,000 = 120,000) − (0.15 × 200,000 = 30,000) − (0.08 × 1,200,000 × 0.6 = 57,600) = 32,400.'},
 {'q':'Which item does not vary automatically with sales under the percentage-of-sales method?',
  'opts':['Receivables','Inventory','Long-term debt','Payables'],'a':2,
  'why':'Debt and share capital change by financing decision, unlike receivables, inventory and payables.'},
 {'q':'With ROE of 22.9% and a retention ratio of 60%, sustainable growth is:',
  'opts':['22.9%','13.7%','60%','36.6%'],'a':1,
  'why':'Sustainable growth = 22.9% × 0.6 ≈ 13.7%, the growth possible with no new external funding.'},
 {'q':'What happens to AFN if retention rises from 60% to 80% in the example?',
  'opts':['It rises','It falls by 19,200 to 13,200','It does not change','It becomes zero'],'a':1,
  'why':'Retained earnings become 0.08 × 1,200,000 × 0.8 = 76,800 instead of 57,600, so AFN falls to 13,200.'},
 {'q':'In a pessimistic scenario with sales 10% lower, the usual result is:',
  'opts':['A larger funding need','A cash surplus','No change','Higher assets'],'a':1,
  'why':'Lower sales reduce the asset and payable increase while retained earnings remain positive, producing a surplus of 99,000 in the example.'},
 {'q':'Fully used fixed assets are treated in AFN as:',
  'opts':['A constant percentage of sales','A discrete investment step','Never changing','Excluded from the calculation'],'a':1,
 'why':'A fully used asset cannot absorb growth without a specific new investment, so a discrete step is added rather than a percentage of sales.'},
 {'q':'The difference between sensitivity analysis and scenario analysis is:',
  'opts':['None','Sensitivity changes one variable while a scenario changes several consistently','Scenarios apply only to profit','Sensitivity applies only to cash'],'a':1,
  'why':'Sensitivity isolates one variable; a scenario tests a consistent environment by moving several variables together.'},
 {'q':'A budgeted balance sheet shows assets of 1,000,000 and liabilities plus equity of 967,600. The difference means:',
  'opts':['Always an arithmetic error','Additional funding not yet included','A cash surplus','Unrecorded depreciation'],'a':1,
  'why':'The 32,400 gap is the funding required; the sheet balances only after the funding source is included. A gap remaining after that is an arithmetic error.'},
]
en['essay'] = [
 {'q':'Explain the percentage-of-sales method and how additional funds needed are computed, and state its limits.',
  'a':['Items are split into those that vary with sales and those that do not, and the variable ratios are computed against current sales.',
      'AFN = (asset ratio × sales increase) − (spontaneous liability ratio × increase) − (net margin × new sales × retention).',
      'Its limits: constant ratios, all assets varying with sales, and available capacity. With fully used assets a discrete investment step is added, and interest on new funding must be added to the projected income statement.']},
 {'q':'Using the Al-Rasana data, compute AFN and the sustainable growth rate, then propose two ways to fund the gap.',
  'a':['AFN = 120,000 − 30,000 − 57,600 = 32,400.',
      'ROE = 80,000 ÷ 350,000 = 22.9% and sustainable growth = 22.9% × 0.6 = 13.7%, below the planned 20%.',
      'Funding options: a 40,000 short-term facility with a safety margin, a payout cut to about 20% to raise retention, or faster receivables collection to reduce variable assets relative to sales.']},
 {'q':'Explain how scenarios are used in top-level planning and why the base case alone is not enough.',
  'a':['The base case assumes the assumptions hold but does not test resilience. Scenarios move several variables together: lower growth, lower margin, higher interest, slower collection.',
      'In the example, moving from 20% growth to a 10% decline turns a 32,400 funding need into a 99,000 surplus, which prevents an unnecessary long-term loan.',
      'The output must be a decision: a capital spending cap, a liquidity buffer, or flexibility in the bank facility. Analysis without a decision does not protect the business.']},
]
en['formulas'] = [
 {'n':'Additional funds needed','f':'(A/S × ΔS) − (L/S × ΔS) − (PM × S1 × (1 − d))','note':'A variable assets, L spontaneous liabilities'},
 {'n':'Sustainable growth rate','f':'ROE × retention ratio','note':'Growth with no external funding'},
 {'n':'Retention ratio','f':'1 − payout ratio','note':'An internal funding tool'},
 {'n':'Variable asset ratio','f':'Variable assets ÷ current sales','note':'Assumed constant'},
 {'n':'Planned sales','f':'Current sales × (1 + growth rate)','note':'Basis of all projections'},
 {'n':'Effect of new debt','f':'Debt balance × interest rate','note':'Added to the projected income statement'},
 {'n':'Balance sheet test','f':'Total assets − (liabilities + equity)','note':'Gap = funding need or an error'},
]

data = {
 'slug':'p1-08',
 'crumb_ar':'الجزء الأول · القسم ب · الموضوع ٨',
 'crumb_en':'Part 1 · Section B · Topic 8',
 'chips':[('الفكرة ببساطة','The idea'),('التفاصيل','Detail'),('الإفصاح والتطبيق','Disclosure'),('مثال رقمي','Worked example'),('حفظ وأخطاء','Memory'),('ملخص','Summary'),('المعادلات','Formulas'),('أسئلة','Questions')],
 'sections':[
  {'h_ar':'١) الفكرة ببساطة','h_en':'1) The idea in plain words','ar':s1,'en':e1},
  {'h_ar':'٢) التفاصيل بند بند','h_en':'2) Detail by detail','ar':s2,'en':e2},
  {'h_ar':'٣) الإفصاح والعرض والتطبيق الإداري','h_en':'3) Disclosure, presentation and management use','ar':s3,'en':e3},
  {'h_ar':'٤) مثال رقمي موسّع','h_en':'4) Full worked example','ar':s4,'en':e4},
  {'h_ar':'٥) نقاط للحفظ وأخطاء شائعة','h_en':'5) Memory points and common mistakes','ar':s5,'en':e5},
  {'h_ar':'٦) ملخص الفصل','h_en':'6) Chapter summary','ar':ar['summary'],'en':en['summary']},
  {'h_ar':'٧) المعادلات والقوانين','h_en':'7) Formulas and rules','ar':[{'type':'table','head':['القانون','الصيغة','ملاحظة'],'rows':[[f['n'],f['f'],f['note']] for f in ar['formulas']]}],
   'en':[{'type':'table','head':['Formula','Expression','Note'],'rows':[[f['n'],f['f'],f['note']] for f in en['formulas']]}]},
 ],
 'ar':{'title':ar['title'],'sub':ar['sub'],'tree':ar['tree'],'mcq':ar['mcq'],'essay':ar['essay']},
 'en':{'title':en['title'],'sub':en['sub'],'tree':en['tree'],'mcq':en['mcq'],'essay':en['essay']},
}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p1-08.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
