# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'التحليل المقارن للقوائم المالية'
ar['sub'] = 'الجزء الثاني · القسم أ — التحليل الأفقي والرأسي، والقوائم ذات الحجم المشترك، وتحليل الاتجاه بالأرقام القياسية، واختيار سنة الأساس، وحدود المقارنة عند تغير السياسات والتضخم، مع أمثلة رقمية محلولة.'

ar['tree'] = [
 {'t':'لماذا المقارنة','kids':[
   'الرقم وحده لا يعني شيئًا','المقارنة بفترة أو بمنافس أو بخطة',
   'الغرض يحدد أساس المقارنة']},
 {'t':'التحليل الأفقي','kids':[
   'التغير بالقيمة والنسبة','سنة أساس واختيارها',
   'الأرقام القياسية لعدة سنوات']},
 {'t':'التحليل الرأسي','kids':[
   'كل بند كنسبة من الإيراد','الميزانية كنسبة من إجمالي الأصول',
   'يكشف تغير الهيكل لا الحجم']},
 {'t':'قراءة النتائج','kids':[
   'هل التغير في الهيكل أم في الحجم','أثر السياسات المحاسبية',
   'التضخم وتغير الأسعار']},
 {'t':'الحدود','kids':[
   'جودة البيانات وقابليتها للمقارنة','تجميل القوائم قبل التاريخ',
   'المقارنة بلا سياق تضلل']},
]

s1 = [
 {'type':'p','t':'التحليل المقارن هو قراءة رقم في ضوء رقم آخر: الفترة السابقة، أو الخطة، أو منافس، أو متوسط القطاع. والرقم المفرد لا يقول شيئًا: هامش إجمالي ٢٥٪ قد يكون ممتازًا في قطاع وهزيلًا في قطاع آخر، ومقبولًا في سنة وسيئًا في سنة أخرى. والقارئ الذي لا يقارن يقرأ أرقامًا ولا يقرأ أداءً.'},
 {'type':'p','t':'الفكرة التي يقوم عليها الفصل: المقارنة تُجرى في اتجاهين. أفقيًا عبر الزمن: كيف تغير البند من فترة إلى أخرى وبأي نسبة. ورأسيًا داخل الفترة نفسها: ما نصيب البند من الإيراد أو من إجمالي الأصول. الأول يكشف الاتجاه، والثاني يكشف الهيكل، وكثير من المشكلات لا تظهر إلا بالثاني: الإيراد يزيد والتكلفة تزيد أسرع منه، فيبدو النمو جيدًا والنسبة تكشف تآكل الهامش.'},
 {'type':'p','t':'والتحليل ليس وصفًا بل تفسير: «ارتفعت المبيعات ١٢٪» ليست نتيجة تحليل، بل بداية سؤال. النتيجة أن نقول: ارتفعت ١٢٪ لكن هامشها انخفض ٣ نقاط لأن الخصم ارتفع، أو لأن مزيج المنتجات تحول إلى منتجات أقل ربحية. والفرق بين التحليل والتقرير هو هذا التفسير.'},
 {'type':'note','t':'القاعدة الحاكمة: لا نسبة بلا أساس معلن. كل نسبة في تحليل يجب أن تذكر: من أي رقم حُسبت، ولأي فترة، وبأي سياسة محاسبية. النسبة التي لا يُعرف أساسها ليست معلومة بل رأيًا بأرقام.'},
]

s2 = [
 {'type':'h','t':'١) التحليل الأفقي والتغير النسبي'},
 {'type':'p','t':'التحليل الأفقي يقارن بندًا في فترتين: الفرق بالقيمة، والفرق كنسبة من فترة الأساس. ويُحسب التغير = (الحالي − الأساس) ÷ الأساس. والقيمة المطلقة مهمة كما النسبة: زيادة ٥٠٪ في بند قيمته ٢٠٠٬٠٠٠ لا تساوي زيادة ٥٪ في بند قيمته ٥٬٠٠٠٬٠٠٠، والنسبة وحدها تخفي ذلك.'},
 {'type':'p','t':'والمقارنة بعدة سنوات تُعرض بأرقام قياسية: تُحدد سنة أساس = ١٠٠، ويُعبّر عن كل سنة لاحقة كنسبة منها. وتُظهر الأرقام القياسية الاتجاه بوضوح، لكنها تعتمد اعتمادًا كاملًا على اختيار سنة الأساس: سنة أساس ضعيفة تجعل كل السنوات التالية تبدو نموًا، وسنة قوية تجعل نموًا حقيقيًا يبدو تراجعًا. والقاعدة أن تُختار سنة عادية لا قمة ولا قاع، ويُذكر سبب الاختيار.'},
 {'type':'p','t':'وإذا كانت سنة الأساس صفرًا أو سالبة في بند ما، فنسبة التغير تفقد معناها (القسمة على صفر أو إشارة معكوسة)، ويُعرض التغير بالقيمة فقط مع تنبيه. وهذا خطأ شائع في تحليل بنود مثل صافي الربح عندما يتحول من خسارة إلى ربح: نسبة التحسن لا معنى لها، والقيمة هي المعلومة.'},
 {'type':'h','t':'٢) التحليل الرأسي والحجم المشترك'},
 {'type':'p','t':'التحليل الرأسي يجعل كل بند نسبة من رقم أساس داخل الفترة: في قائمة الدخل من الإيراد، وفي الميزانية من إجمالي الأصول، وفي قائمة التدفق من إجمالي التدفقات أو من الإيراد. والنتيجة قائمة ذات حجم مشترك تُقارن بسهولة بين سنوات مختلفة الحجم، وبين شركات مختلفة الحجم، لأن كل الأرقام صارت نسبًا.'},
 {'type':'p','t':'وقيمة هذه الطريقة أنها تكشف الهيكل: منشأة زادت مبيعاتها ٣٠٪ وزادت تكلفة المبيعات ٤٠٪ لم يتغير حجمها فقط بل هيكلها، والتحليل الرأسي يُظهر أن نسبة التكلفة ارتفعت من ٦٥٪ إلى ٧٠٪. والتحليل الأفقي وحده كان سيقول إن كل شيء زاد، وهو صحيح وغير مفيد.'},
 {'type':'p','t':'ويُستخدم الحجم المشترك أيضًا في الميزانية: نسبة المخزون من الأصول، ونسبة الدين من التمويل، ونسبة الأصول المتداولة من الإجمالي. وتغير هذه النسب عبر السنوات يكشف تحولًا في مخاطرة الهيكل المالي لا يظهر في الأرقام المطلقة، كزيادة الاعتماد على الالتزامات قصيرة الأجل لتمويل أصول طويلة.'},
 {'type':'h','t':'٣) الاتجاه والتحليل الهيكلي'},
 {'type':'p','t':'تحليل الاتجاه يجمع بين الأفقي والرأسي: متابعة نسبة بند من الإيراد عبر خمس سنوات، أو متابعة رقم قياسي لعدة بنود على أساس واحد. والغرض تمييز التغير العابر من الاتجاه المستمر: انخفاض هامش سنة قد يكون بندًا غير متكرر، وانخفاض ثلاث سنوات متتالية اتجاه يحتاج قرارًا.'},
 {'type':'p','t':'ويمكن مقارنة الاتجاهات بين البنود: نمو الإيراد ١٠٪ سنويًا مع نمو المخزون ٢٥٪ سنويًا يعني أن المخزون يتراكم أسرع من البيع، وهو مؤشر يستحق التحقق قبل أن يصبح تخفيضًا في القيمة. وهذا ما يُسمى تحليل العلاقات: نسبة بند إلى بند آخر لا إلى الإجمالي.'},
 {'type':'h','t':'٤) اختيار أساس المقارنة'},
 {'type':'p','t':'المقارنة تكون بالفترة السابقة، أو بالخطة، أو بالمنافس، أو بمتوسط القطاع، ولكل أساس غرضه. الفترة السابقة تجيب: هل تحسنا؟ والخطة تجيب: هل حققنا ما وعدنا؟ والمنافس والقطاع يجيبان: هل نحن جيدون في السوق؟ والخطأ أن تُستخدم مقارنة لتجيب عن سؤال غير سؤالها: مقارنة بالخطة لا تقول إن الأداء جيد في السوق، ومقارنة بالقطاع لا تقول إن الخطة كانت واقعية.'},
 {'type':'p','t':'وفي المقارنة بالقطاع، يجب التحقق من تماثل التعريفات والسياسات: منشأة تعترف بالإيراد عند الشحن وأخرى عند التحصيل ليستا متقارنتين بلا تعديل، ومنشأة تُرسمل التطوير وأخرى تصرفه ليستا متقارنتين في الهامش. والمقارنة بلا تعديل تُنتج استنتاجًا خاطئًا بثقة عالية.'},
 {'type':'h','t':'٥) الحدود وتحذيرات القراءة'},
 {'type':'p','t':'المقارنة تفقد معناها عند تغير السياسة المحاسبية أو التقديرات أو هيكل المجموعة. فإعادة تقييم الأصول ترفع الإهلاك، وتغيير تقدير العمر الإنتاجي يغيّر النتيجة بلا تغير في النشاط، وإضافة فرع تجعل الزيادة في الإيراد نموًا بالاستحواذ لا نموًا عضويًا. وكل ذلك يجب أن يُذكر مع التحليل لا أن يُترك للقارئ.'},
 {'type':'p','t':'والتضخم يفسد المقارنة عبر السنوات في الاقتصادات عالية التضخم: الإيراد يزيد لأن الأسعار زادت لا لأن الحجم زاد، والمخزون يُقيّم بتكلفة قديمة فتظهر هوامش غير حقيقية. والحل هو المقارنة بأسعار ثابتة أو التصريح بأن الأرقام اسمية.'},
 {'type':'p','t':'والتجميل قبل تاريخ القوائم حقيقة يجب أن يُبحث عنها: بيع مخزون بخصم في آخر الفترة لخفض الرصيد، أو تأخير شراء لتأجيل الالتزام، أو تحصيل سريع لعملاء ودفع بطيء للموردين لتحسين التدفق. والتحليل يكشف ذلك بمقارنة النسب قبل التاريخ وبعده، وبفحص البنود غير المتكررة.'},
]

s3 = [
 {'type':'p','t':'أثر هذا التحليل على القوائم أنه لا يغيّرها بل يفسرها: هو أداة عرض وإفصاح في التقارير الإدارية، وأداة فحص في المراجعة والتحليل المالي. ويظهر أثره في القوائم حين يؤدي إلى تعديل تقدير أو إفصاح إضافي: تحليل أعمار العملاء قد يكشف حاجة إلى مخصص أعلى، وتحليل حركة المخزون قد يكشف تقادمًا يحتاج تخفيضًا.'},
 {'type':'p','t':'وفي الإفصاح، يهم ذكر التغيرات الجوهرية في البنود وأسبابها، وأي تغيير في السياسة أو التقدير وأثره، وأي تغير في نطاق التجميع. والقارئ يستطيع الحساب لكنه لا يستطيع معرفة السبب إن لم يُكتب، والسبب هو ما يجعل الأرقام قابلة للاستخدام في قرار.'},
 {'type':'p','t':'وفي التطبيق الإداري، يُبنى التحليل المقارن على ثلاث قواعد: عرض ثلاث سنوات على الأقل لتمييز الاتجاه، وإظهار القيمة والنسبة معًا، وربط كل تغير جوهري بسبب محدد قابل للتحقق. والتحليل الذي يعرض نسبًا بلا أسباب يترك الإدارة تشرحه في الاجتماع، وهو وقت يُهدر في استعادة معلومة كان يمكن كتابتها.'},
]

s4 = [
 {'type':'h','t':'المثال ١: التحليل الأفقي والرأسي لقائمة الدخل'},
 {'type':'table','title':'قائمة الدخل (بآلاف)','head':['البند','السنة ١','السنة ٢','التغير٪','النسبة سنة ١','النسبة سنة ٢'],
  'rows':[['الإيراد','١٬٠٠٠','١٬٣٠٠','٣٠٪','١٠٠٪','١٠٠٪'],
          ['تكلفة المبيعات','٦٥٠','٩١٠','٤٠٪','٦٥٪','٧٠٪'],
          ['الهامش الإجمالي','٣٥٠','٣٩٠','١١٫٤٪','٣٥٪','٣٠٪'],
          ['مصروفات بيعية وإدارية','٢٠٠','٢٢٠','١٠٪','٢٠٪','١٦٫٩٪'],
          ['صافي الربح','١٥٠','١٧٠','١٣٫٣٪','١٥٪','١٣٫١٪']]},
 {'type':'p','t':'التحليل الأفقي يقول إن كل بند زاد، وهو صحيح وغير مفيد. التحليل الرأسي يقول ما هو المهم: نسبة تكلفة المبيعات ارتفعت من ٦٥٪ إلى ٧٠٪، والهامش الإجمالي انخفض ٥ نقاط، ولو بقيت النسبة عند ٦٥٪ لكان الهامش ٤٥٥ لا ٣٩٠، أي ٦٥ إضافية. والنمو ٣٠٪ في الإيراد لا يعني تحسنًا في الأداء، بل نموًا بهامش أضعف.'},
 {'type':'h','t':'المثال ٢: الأرقام القياسية واختيار سنة الأساس'},
 {'type':'p','t':'الإيراد عبر أربع سنوات: ٨٠٠، و١٬٠٠٠، و١٬١٠٠، و١٬٢٥٠.'},
 {'type':'calc','title':'الأرقام القياسية بأساسين مختلفين','lines':[
   ['الأساس سنة ١ = ١٠٠: ١٠٠، ١٢٥، ١٣٧٫٥، ١٥٦٫٣',''],
   ['الأساس سنة ٢ = ١٠٠: ٨٠، ١٠٠، ١١٠، ١٢٥',''],
   ['قراءة الأساس الأول','نمو ٥٦٪ على أربع سنوات'],
   ['قراءة الأساس الثاني','نمو ٢٥٪ على ثلاث سنوات']]},
 {'type':'p','t':'الرقمان صحيحان ويقودان إلى انطباعين مختلفين، لأن سنة الأساس اختيرت مختلفة. وهذا هو الخطر: اختيار سنة أساس ضعيفة يجعل الاتجاه يبدو أقوى مما هو. والقاعدة أن تُذكر سنة الأساس وسبب اختيارها، وأن تُعرض السنوات كلها لا نقطة البداية والنهاية.'},
 {'type':'h','t':'المثال ٣: تحليل العلاقات بين البنود'},
 {'type':'p','t':'الإيراد ١٬٠٠٠ ثم ١٬٢٠٠، والمخزون ٢٠٠ ثم ٣٠٠، والمصروفات البيعية ٨٠ ثم ٩٠.'},
 {'type':'calc','title':'الحساب','lines':[
   ['نمو الإيراد','٢٠٪'],
   ['نمو المخزون','٥٠٪'],
   ['المخزون إلى الإيراد','٢٠٪ ثم ٢٥٪'],
   ['نمو المصروفات البيعية','١٢٫٥٪ مقابل نمو إيراد ٢٠٪']]},
 {'type':'p','t':'النتيجتان مختلفتان في الأهمية: المصروفات البيعية تنمو أبطأ من الإيراد وهو تحسن في الكفاءة، والمخزون ينمو أسرع من الإيراد وهو مؤشر تراكم يستحق التحقق. لو كان النمو في المخزون مبررًا بتوسع أو ارتفاع أسعار مواد، لظهر في الإفصاح؛ وإن لم يظهر، فالمخزون يحمل مخاطرة تقادم وتكلفة تخزين.'},
 {'type':'h','t':'المثال ٤: أثر تغير السياسة على المقارنة'},
 {'type':'p','t':'تغير تقدير العمر الإنتاجي لآلة من ٥ سنوات إلى ٨ سنوات. الإهلاك السنوي كان ٢٠٠٬٠٠٠ وصار ١٢٥٬٠٠٠.'},
 {'type':'calc','title':'الحساب','lines':[
   ['انخفاض الإهلاك','٧٥٬٠٠٠'],
   ['زيادة الربح قبل الضريبة','٧٥٬٠٠٠'],
   ['أثر على الهامش إذا كان الإيراد ٢٬٠٠٠٬٠٠٠','٣٫٧٥ نقطة'],
   ['هل هذا تحسن أداء؟','لا، تغير تقدير']]},
 {'type':'p','t':'هذا هو الخطأ الكلاسيكي في المقارنة: الربح زاد والهامش تحسن، والسبب تغير تقدير لا تحسن تشغيل. والقاعدة أن يُفصل أثر التغيرات المحاسبية عن أثر الأداء في أي تحليل، وأن يُذكر في الإفصاح مع الأثر بالأرقام.'},
]

s5 = [
 {'type':'ul','items':[
  'الرقم المفرد لا يقول شيئًا؛ المقارنة هي التي تعطي معنى.',
  'التحليل الأفقي يكشف الاتجاه، والرأسي يكشف الهيكل.',
  'التغير يُعرض بالقيمة والنسبة معًا.',
  'سنة الأساس تُختار عادية ويُذكر سبب اختيارها.',
  'إذا كانت سنة الأساس سالبة أو صفرًا تُعرض القيمة لا النسبة.',
  'الحجم المشترك يجعل المقارنة ممكنة بين سنوات وشركات مختلفة الحجم.',
  'تحليل العلاقات بين البنود يكشف التراكم قبل أن يظهر في القوائم.',
  'المقارنة بالقطاع تحتاج تعديل فروق السياسات والتعريفات.',
  'التضخم وتغير النطاق وتغير التقديرات تُفسد المقارنة إن لم تُفصل.',
  'التجميل قبل تاريخ القوائم يُكشف بمقارنة النسب قبله وبعده.'],
 },
 {'type':'note','t':'خطأ شائع: تفسير نمو الإيراد بأنه تحسن أداء. النمو قد يكون بخصم، أو بمنتج أقل ربحية، أو باستحواذ. الصواب: قراءة النمو مع الهامش والمزيج، وفصل النمو العضوي عن النمو بالاستحواذ.'},
 {'type':'note','t':'خطأ شائع آخر: مقارنة نسبتين محسوبتين على أساسين مختلفين. نسبة من الإيراد في سنة ونسبة من إجمالي الأصول في سنة أخرى لا تُقارنان، ولو كان اسم البند واحدًا.'},
]

ar['summary'] = [
 {'type':'ul','items':[
  'التحليل المقارن يقرأ رقمًا في ضوء رقم آخر: فترة أو خطة أو قطاع.',
  'التحليل الأفقي يقارن الفترات، والرأسي يقارن البنود داخل الفترة.',
  'القوائم ذات الحجم المشترك تجعل المقارنة ممكنة عبر الأحجام.',
  'الأرقام القياسية تُظهر الاتجاه وتتأثر باختيار سنة الأساس.',
  'تحليل العلاقات يكشف التراكم والاختلال قبل ظهوره في النتائج.',
  'المقارنة بالقطاع تحتاج تعديل السياسات والتعريفات.',
  'تغير السياسة أو التقدير يُفصل عن أثر الأداء.',
  'التضخم يجعل الأرقام الاسمية مضللة في المقارنة الطويلة.',
  'كل تغير جوهري يُربط بسبب قابل للتحقق.'],
 },
 {'type':'p','t':'الخلاصة: قارن في الاتجاهين، واذكر الأساس، وافصل أثر السياسة عن أثر الأداء، واربط كل تغير بسبب، واقرأ النمو مع الهامش لا بدلًا منه.'},
]

ar['formulas'] = [
 {'n':'التغير النسبي','f':'(الحالي − الأساس) ÷ الأساس','note':'تُذكر القيمة أيضًا'},
 {'n':'الرقم القياسي','f':'(قيمة السنة ÷ قيمة سنة الأساس) × ١٠٠','note':'سنة الأساس = ١٠٠'},
 {'n':'الحجم المشترك لقائمة الدخل','f':'البند ÷ الإيراد × ١٠٠','note':'لكل بند'},
 {'n':'الحجم المشترك للميزانية','f':'البند ÷ إجمالي الأصول × ١٠٠','note':'لكل بند'},
 {'n':'نسبة بند إلى بند','f':'المخزون ÷ الإيراد','note':'تكشف التراكم'},
 {'n':'معدل النمو السنوي المركب','f':'(قيمة النهاية ÷ قيمة البداية)^(١ ÷ عدد السنوات) − ١','note':'للاتجاه طويل الأجل'},
 {'n':'أثر تغير التقدير','f':'الفرق في المصروف × (١ − معدل الضريبة)','note':'يُفصل عن الأداء'},
 {'n':'نسبة التغير الحقيقي','f':'التغير الاسمي − معدل التضخم','note':'تقريبية'},
]

ar['mcq'] = [
 {'q':'ما الذي يكشفه التحليل الرأسي ولا يكشفه الأفقي؟','opts':['تغير هيكل البنود كنسبة من الإيراد','مقدار الزيادة بالقيمة','عدد السنوات المالية','السياسة المحاسبية'],'a':0,'why':'الرأسي يحول البنود إلى نسب فيكشف تغير الهيكل حتى مع تغير الحجم.'},
 {'q':'إيراد ١٬٠٠٠ ثم ١٬٣٠٠ وتكلفة ٦٥٠ ثم ٩١٠. ما نسبة التكلفة في السنة الثانية؟','opts':['٧٠٪','٦٥٪','٤٠٪','٣٥٪'],'a':0,'why':'٩١٠ ÷ ١٬٣٠٠ = ٧٠٪، مقابل ٦٥٪ في السنة الأولى.'},
 {'q':'لماذا يُحذر من اختيار سنة أساس ضعيفة؟','opts':['لأن كل السنوات التالية تبدو نموًا أقوى مما هو','لأن الحساب يصبح مستحيلًا','لأن النسب تصبح سالبة','لأن الضريبة تتغير'],'a':0,'why':'الأرقام القياسية تُقاس من سنة الأساس، فضعفها يضخم الاتجاه.'},
 {'q':'إذا كانت سنة الأساس صفرًا في بند ما، فما العرض الصحيح؟','opts':['عرض التغير بالقيمة فقط مع تنبيه','عرض النسبة ١٠٠٪','عرض النسبة صفرًا','حذف البند'],'a':0,'why':'القسمة على صفر تفقد النسبة معناها، فالقيمة هي المعلومة.'},
 {'q':'نمو الإيراد ٢٠٪ ونمو المخزون ٥٠٪. ما القراءة الصحيحة؟','opts':['تراكم مخزون يستحق التحقق','تحسن في الكفاءة','انخفاض في المبيعات','خطأ حسابي بالضرورة'],'a':0,'why':'المخزون ينمو أسرع من البيع، وهو مؤشر تراكم ومخاطرة تقادم.'},
 {'q':'تغير تقدير العمر الإنتاجي رفع الربح. كيف يُعالج في التحليل؟','opts':['يُفصل أثره عن أثر الأداء ويُذكر بالأرقام','يُعرض كتحسن في الهامش','يُهمل لأنه تقدير','يُجمع مع تحسن المبيعات'],'a':0,'why':'أثر التقدير ليس أداءً، وخلطه يُضلل القارئ.'},
 {'q':'ما شرط المقارنة بمتوسط القطاع؟','opts':['تماثل التعريفات والسياسات أو تعديل الفروق','تساوي حجم الشركات','تساوي العملة فقط','أن تكون نفس السنة المالية'],'a':0,'why':'فروق السياسات والتعريفات تجعل المقارنة غير صحيحة بلا تعديل.'},
 {'q':'قائمة الدخل ذات الحجم المشترك تُحسب بنسبة كل بند إلى','opts':['الإيراد','إجمالي الأصول','صافي الربح','رأس المال'],'a':0,'why':'أساس قائمة الدخل هو الإيراد، وأساس الميزانية إجمالي الأصول.'},
]

ar['essay'] = [
 {'q':'اشرح الفرق بين التحليل الأفقي والرأسي، ولماذا يلزم الاثنان معًا.','a':[
   'الأفقي يقارن البند عبر الفترات ويعطي التغير بالقيمة والنسبة، فيكشف الاتجاه.',
   'الرأسي يحول البنود إلى نسب من أساس داخل الفترة، فيكشف الهيكل.',
   'الاثنان يلزمان لأن نموًا في كل البنود قد يخفي تدهور النسب، كما في مثال ارتفاع الإيراد ٣٠٪ مع ارتفاع التكلفة ٤٠٪.',
   'القراءة الصحيحة تجمع: ماذا تغير، وبأي مقدار، وكيف تغير هيكله، وما سببه.']},
 {'q':'ما أثر اختيار سنة الأساس على تحليل الاتجاه، وكيف يُختار الأساس الصحيح؟','a':[
   'الأرقام القياسية تُقاس من سنة الأساس، فسنة ضعيفة تضخم النمو وسنة قوية تخفيه.',
   'تُختار سنة عادية لا قمة ولا قاع، ويُذكر سبب اختيارها، وتُعرض السنوات كلها لا الطرفان فقط.',
   'إذا كانت سنة الأساس صفرًا أو سالبة في بند، تُعرض القيمة بدل النسبة مع تنبيه.',
   'ويُفضّل عرض الاتجاه بالأرقام القياسية وبالقيمة معًا، وبمعدل نمو سنوي مركب للفترة كلها.']},
 {'q':'ما العوامل التي تجعل المقارنة غير صحيحة، وكيف تُعالج؟','a':[
   'تغير السياسة المحاسبية أو التقديرات: يُفصل أثره ويُذكر بالأرقام.',
   'تغير نطاق التجميع أو الاستحواذ: يُفصل النمو العضوي عن النمو بالاستحواذ.',
   'التضخم: تُقارن الأرقام بأسعار ثابتة أو يُصرح بأنها اسمية.',
   'التجميل قبل تاريخ القوائم: تُقارن النسب قبله وبعده، وتُفحص البنود غير المتكررة.']},
]

en = {}
en['title'] = 'Comparative Financial Statement Analysis'
en['sub'] = 'Part 2 · Section A — horizontal and vertical analysis, common-size statements, trend analysis with index numbers, choosing a base year, and the limits of comparison under policy changes and inflation, with worked numeric examples.'

en['tree'] = [
 {'t':'Why compare','kids':['A single number says nothing','Compare with a period, a competitor or a plan','The purpose sets the basis']},
 {'t':'Horizontal analysis','kids':['Change in value and in percentage','A base year and how to choose it','Index numbers over several years']},
 {'t':'Vertical analysis','kids':['Every line as a share of revenue','The balance sheet as a share of total assets','Reveals structure, not size']},
 {'t':'Reading the result','kids':['Structure change or size change','The effect of accounting policy','Inflation and changing prices']},
 {'t':'Limits','kids':['Data quality and comparability','Window dressing before the date','Comparison without context misleads']},
]

e1 = [
 {'type':'p','t':'Comparative analysis reads a number in the light of another: the prior period, the plan, a competitor or the sector average. A single number says nothing: a 25% gross margin may be excellent in one sector and thin in another, acceptable in one year and poor in the next. A reader who does not compare reads numbers, not performance.'},
 {'type':'p','t':'The idea this chapter rests on: comparison runs in two directions. Horizontally across time: how a line changed between periods and by what percentage. Vertically within the same period: what share of revenue or of total assets the line represents. The first reveals trend, the second reveals structure, and many problems appear only in the second: revenue rises and cost rises faster, so growth looks good while the percentage reveals a margin eroding.'},
 {'type':'p','t':'Analysis is interpretation, not description: "sales rose 12%" is not a result, it is the start of a question. The result is that sales rose 12% but the margin fell three points because discounting increased, or because the product mix shifted to less profitable items. The difference between analysis and reporting is that interpretation.'},
 {'type':'note','t':'The governing rule: no ratio without a declared basis. Every ratio in an analysis states what number it was computed from, for which period, and under which accounting policy. A ratio whose basis is unknown is not information but an opinion in numbers.'},
]

e2 = [
 {'type':'h','t':'1) Horizontal analysis and percentage change'},
 {'type':'p','t':'Horizontal analysis compares a line across two periods: the difference in value and the difference as a percentage of the base period, computed as (current − base) ÷ base. The absolute value matters as much as the percentage: a 50% rise on a line of 200,000 is not the same as a 5% rise on a line of 5,000,000, and the percentage alone hides that.'},
 {'type':'p','t':'Over several years, comparison is presented as index numbers: a base year is set at 100 and each later year is expressed against it. Index numbers show the trend clearly, but they depend entirely on the base year chosen: a weak base makes every later year look like growth, and a strong base makes real growth look like decline. The rule is to choose an ordinary year, neither peak nor trough, and state why.'},
 {'type':'p','t':'Where the base year is zero or negative for a line, the percentage change loses its meaning (division by zero, or a reversed sign), and the change is shown in value only with a note. This is a common error in lines such as net profit when it turns from a loss to a profit: the percentage improvement is meaningless and the value is the information.'},
 {'type':'h','t':'2) Vertical analysis and common size'},
 {'type':'p','t':'Vertical analysis makes every line a percentage of a base within the period: revenue in the income statement, total assets in the balance sheet, and total cash flow or revenue in the cash flow statement. The result is a common-size statement that compares easily across years of different size and across companies of different size, because every number is now a ratio.'},
 {'type':'p','t':'Its value is that it reveals structure: an entity whose sales rose 30% and whose cost of sales rose 40% did not only change size but structure, and vertical analysis shows the cost ratio rising from 65% to 70%. Horizontal analysis alone would have said everything rose, which is true and useless.'},
 {'type':'p','t':'Common size is also used on the balance sheet: inventory as a share of assets, debt as a share of funding, current assets as a share of the total. Changes in those ratios over years reveal a shift in the risk of the financial structure that absolute numbers hide, such as funding long-term assets with short-term liabilities.'},
 {'type':'h','t':'3) Trend and structural analysis'},
 {'type':'p','t':'Trend analysis combines the two: tracking a line as a share of revenue over five years, or tracking index numbers for several lines on one base. Its purpose is to separate a one-off change from a persistent trend: a margin fall in one year may be a non-recurring item, while three consecutive years of decline is a trend that needs a decision.'},
 {'type':'p','t':'Trends can be compared between lines: revenue growing 10% a year with inventory growing 25% a year means inventory is accumulating faster than sales, an indicator worth checking before it becomes a write-down. This is relationship analysis: one line against another rather than against a total.'},
 {'type':'h','t':'4) Choosing the comparison basis'},
 {'type':'p','t':'Comparison is against the prior period, the plan, a competitor or the sector average, and each basis serves a purpose. The prior period answers: did we improve? The plan answers: did we deliver what we promised? Competitor and sector answer: are we good in the market? The error is using one comparison to answer another question: comparison with plan does not say performance is good in the market, and comparison with the sector does not say the plan was realistic.'},
 {'type':'p','t':'In sector comparison, the definitions and policies must be checked for comparability: an entity recognising revenue on shipment and another on collection are not comparable without adjustment, and one capitalising development while another expenses it are not comparable on margin. Comparison without adjustment produces a wrong conclusion with high confidence.'},
 {'type':'h','t':'5) Limits and reading warnings'},
 {'type':'p','t':'Comparison loses meaning when accounting policy, estimates or group structure change. Revaluing assets raises depreciation, changing a useful life changes profit with no change in activity, and adding a subsidiary turns a revenue increase into growth by acquisition rather than organic growth. All of that is stated with the analysis, not left to the reader.'},
 {'type':'p','t':'Inflation spoils comparison across years in high-inflation economies: revenue rises because prices rose, not because volume did, and inventory carried at old cost shows margins that are not real. The answer is comparison at constant prices, or a clear statement that the numbers are nominal.'},
 {'type':'p','t':'Window dressing before the statement date is a fact to look for: selling inventory at a discount at period end to lower the balance, delaying a purchase to defer a liability, or collecting quickly from customers and paying suppliers slowly to improve cash flow. Analysis detects it by comparing ratios before and after the date, and by examining non-recurring items.'},
]

e3 = [
 {'type':'p','t':'The effect of this analysis on the statements is that it does not change them but explains them: it is a presentation and disclosure tool in management reports and a testing tool in audit and financial analysis. It reaches the statements when it leads to a changed estimate or an added disclosure: customer ageing analysis may show a need for a higher allowance, and inventory movement analysis may show obsolescence needing a write-down.'},
 {'type':'p','t':'On disclosure, material changes in lines and their causes matter, as does any change in policy or estimate with its effect, and any change in the scope of consolidation. The reader can compute but cannot know the cause unless it is written, and the cause is what makes numbers usable in a decision.'},
 {'type':'p','t':'In management use, comparative analysis rests on three rules: show at least three years to distinguish trend, show value and percentage together, and tie every material change to a specific verifiable cause. An analysis that shows ratios without causes leaves management to explain them in the meeting, which is time spent recovering information that could have been written.'},
]

e4 = [
 {'type':'h','t':'Example 1: horizontal and vertical analysis of an income statement'},
 {'type':'table','title':'Income statement (thousands)','head':['Line','Year 1','Year 2','Change %','Share year 1','Share year 2'],
  'rows':[['Revenue','1,000','1,300','30%','100%','100%'],
          ['Cost of sales','650','910','40%','65%','70%'],
          ['Gross margin','350','390','11.4%','35%','30%'],
          ['Selling and admin','200','220','10%','20%','16.9%'],
          ['Net profit','150','170','13.3%','15%','13.1%']]},
 {'type':'p','t':'Horizontal analysis says every line rose, which is true and unhelpful. Vertical analysis says what matters: the cost ratio rose from 65% to 70% and the gross margin fell five points, and had the ratio stayed at 65% the margin would have been 455 rather than 390, a difference of 65. Revenue growth of 30% is not an improvement in performance but growth at a weaker margin.'},
 {'type':'h','t':'Example 2: index numbers and the choice of base year'},
 {'type':'p','t':'Revenue over four years: 800, 1,000, 1,100, 1,250.'},
 {'type':'calc','title':'Index numbers on two different bases','lines':[
   ['Base year 1 = 100: 100, 125, 137.5, 156.3',''],
   ['Base year 2 = 100: 80, 100, 110, 125',''],
   ['Reading the first base','56% growth over four years'],
   ['Reading the second base','25% growth over three years']]},
 {'type':'p','t':'Both are correct and lead to different impressions, because a different base year was chosen. That is the risk: a weak base makes the trend look stronger than it is. The rule is to state the base year and why it was chosen, and to show every year rather than the first and last.'},
 {'type':'h','t':'Example 3: relationship analysis between lines'},
 {'type':'p','t':'Revenue 1,000 then 1,200, inventory 200 then 300, and selling expense 80 then 90.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Revenue growth','20%'],
   ['Inventory growth','50%'],
   ['Inventory to revenue','20% then 25%'],
   ['Selling expense growth','12.5% against revenue growth of 20%']]},
 {'type':'p','t':'The two results differ in importance: selling expense growing slower than revenue is an efficiency gain, while inventory growing faster than revenue is an accumulation worth checking. Had the inventory growth been justified by expansion or rising material prices, disclosure would show it; if not, the inventory carries obsolescence risk and storage cost.'},
 {'type':'h','t':'Example 4: the effect of a policy change on comparison'},
 {'type':'p','t':'The estimated useful life of a machine changed from 5 years to 8. Annual depreciation was 200,000 and became 125,000.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Fall in depreciation','75,000'],
   ['Rise in profit before tax','75,000'],
   ['Effect on margin with revenue of 2,000,000','3.75 points'],
   ['Is this an improvement in performance?','No, it is a change in estimate']]},
 {'type':'p','t':'This is the classic comparison error: profit rose and the margin improved, and the cause is a change in estimate rather than operating improvement. The rule is to separate the effect of accounting changes from the effect of performance in any analysis, and to state it with the numbers.'},
]

e5 = [
 {'type':'ul','items':[
  'A single number says nothing; comparison gives it meaning.',
  'Horizontal analysis reveals trend, vertical reveals structure.',
  'Change is shown in value and percentage together.',
  'The base year is chosen as an ordinary year and the reason is stated.',
  'Where the base is negative or zero, show the value not the percentage.',
  'Common size makes comparison possible across different sizes.',
  'Relationship analysis reveals accumulation before it reaches the statements.',
  'Sector comparison needs adjustment for policy and definition differences.',
  'Inflation, scope change and estimate changes spoil comparison unless separated.',
  'Window dressing is detected by comparing ratios before and after the date.'],
 },
 {'type':'note','t':'Common mistake: reading revenue growth as improved performance. Growth may come from discounting, from a less profitable product, or from acquisition. Correct: read growth with the margin and the mix, and separate organic growth from growth by acquisition.'},
 {'type':'note','t':'Another common mistake: comparing two ratios computed on different bases. A share of revenue in one year and a share of total assets in another cannot be compared, even where the line has the same name.'},
]

en['summary'] = [
 {'type':'ul','items':[
  'Comparative analysis reads one number against another: period, plan or sector.',
  'Horizontal compares periods; vertical compares lines within a period.',
  'Common-size statements make comparison possible across sizes.',
  'Index numbers show trend and depend on the base year chosen.',
  'Relationship analysis reveals accumulation and distortion early.',
  'Sector comparison needs adjustment for policy and definition.',
  'A change in policy or estimate is separated from the effect of performance.',
  'Inflation makes nominal figures misleading over long comparisons.',
  'Every material change is tied to a verifiable cause.'],
 },
 {'type':'p','t':'The conclusion: compare in both directions, state the basis, separate policy effect from performance effect, tie each change to a cause, and read growth with the margin rather than instead of it.'},
]

en['formulas'] = [
 {'n':'Percentage change','f':'(Current − base) ÷ base','note':'State the value too'},
 {'n':'Index number','f':'(Year value ÷ base year value) × 100','note':'Base year = 100'},
 {'n':'Common size, income statement','f':'Line ÷ revenue × 100','note':'For each line'},
 {'n':'Common size, balance sheet','f':'Line ÷ total assets × 100','note':'For each line'},
 {'n':'Line-to-line ratio','f':'Inventory ÷ revenue','note':'Reveals accumulation'},
 {'n':'Compound annual growth','f':'(End value ÷ start value)^(1 ÷ years) − 1','note':'Long-run trend'},
 {'n':'Effect of an estimate change','f':'Difference in expense × (1 − tax rate)','note':'Separated from performance'},
 {'n':'Real change','f':'Nominal change − inflation rate','note':'Approximate'},
]

en['mcq'] = [
 {'q':'What does vertical analysis reveal that horizontal does not?','opts':['Change in structure as a share of revenue','The value of the increase','The number of financial years','The accounting policy'],'a':0,'why':'Vertical analysis converts lines to ratios and shows structure even when size changes.'},
 {'q':'Revenue 1,000 then 1,300 and cost 650 then 910. What is the cost ratio in year 2?','opts':['70%','65%','40%','35%'],'a':0,'why':'910 ÷ 1,300 = 70%, against 65% in year 1.'},
 {'q':'Why is a weak base year a problem?','opts':['Because every later year looks like stronger growth than it is','Because the calculation becomes impossible','Because the ratios turn negative','Because the tax changes'],'a':0,'why':'Index numbers are measured from the base, so a weak base exaggerates the trend.'},
 {'q':'If the base year is zero for a line, what is the right presentation?','opts':['Show the change in value only with a note','Show the percentage as 100%','Show the percentage as zero','Delete the line'],'a':0,'why':'Division by zero makes the percentage meaningless, so the value is the information.'},
 {'q':'Revenue growth 20% and inventory growth 50%. What is the right reading?','opts':['Inventory accumulation worth checking','An efficiency gain','A fall in sales','A calculation error by definition'],'a':0,'why':'Inventory growing faster than sales is an accumulation and an obsolescence risk.'},
 {'q':'A change in useful life raised profit. How is it treated in analysis?','opts':['Its effect is separated from performance and stated in numbers','It is shown as a margin improvement','It is ignored as an estimate','It is combined with sales improvement'],'a':0,'why':'An estimate effect is not performance, and blending it misleads the reader.'},
 {'q':'What is the condition for comparing with the sector average?','opts':['Comparable definitions and policies, or adjustment for differences','Equal company size','The same currency only','The same financial year'],'a':0,'why':'Differences in policy and definition make comparison invalid without adjustment.'},
 {'q':'A common-size income statement expresses each line as a share of','opts':['Revenue','Total assets','Net profit','Capital'],'a':0,'why':'Revenue is the base for the income statement and total assets for the balance sheet.'},
]

en['essay'] = [
 {'q':'Explain the difference between horizontal and vertical analysis and why both are needed.','a':[
   'Horizontal compares a line across periods and gives the change in value and percentage, revealing trend.',
   'Vertical converts lines to shares of a base within the period, revealing structure.',
   'Both are needed because growth in every line can hide a deterioration in ratios, as when revenue rises 30% and cost rises 40%.',
   'The full reading combines what changed, by how much, how the structure changed, and why.']},
 {'q':'What is the effect of the base year on trend analysis, and how is the right base chosen?','a':[
   'Index numbers are measured from the base year, so a weak base exaggerates growth and a strong base hides it.',
   'An ordinary year is chosen, neither peak nor trough, the reason is stated, and every year is shown rather than the endpoints.',
   'Where the base is zero or negative for a line, the value is shown instead of the percentage with a note.',
   'Trend is presented with index numbers and values, plus a compound annual growth rate for the whole period.']},
 {'q':'What makes a comparison invalid, and how are those factors handled?','a':[
   'A change in accounting policy or estimate: its effect is separated and stated in numbers.',
   'A change in consolidation scope or an acquisition: organic growth is separated from growth by acquisition.',
   'Inflation: compare at constant prices or state clearly that the figures are nominal.',
   'Window dressing before the date: compare ratios before and after, and examine non-recurring items.']},
]

data = {
 'slug':'p2-01',
 'crumb_ar':'الجزء الثاني · القسم أ · الموضوع ١',
 'crumb_en':'Part 2 · Section A · Topic 1',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p2-01.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
