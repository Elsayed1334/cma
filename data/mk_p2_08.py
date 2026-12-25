# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'إدارة رأس المال العامل'
ar['sub'] = 'الجزء الثاني · القسم ب — النقد والمدينون والمخزون والدائنون، وسياسة الائتمان وتكلفة التنازل عن الخصم، وتقصير دورة التحويل النقدي، واستراتيجيات التمويل الثلاث، مع أمثلة رقمية محلولة.'

ar['tree'] = [
 {'t':'ما هو رأس المال العامل','kids':[
   'الأصول المتداولة ناقص الالتزامات المتداولة','الفرق بين الربح والنقد',
   'النمو يستهلك النقد']},
 {'t':'النقد','kids':[
   'الموازنة النقدية أداة تخطيط','الفرق بين الرصيد الدفتري والمتاح',
   'الاحتياطي للنفقات غير المتوقعة']},
 {'t':'المدينون','kids':[
   'سياسة ائتمان: من يستحق وكيف وبكم','تكلفة التنازل عن الخصم',
   'أعمار المدينين والمتابعة']},
 {'t':'المخزون والدائنون','kids':[
   'مخزون أقل بنفاد أقل','شروط الموردين تكلفة أو وفرة',
   'تفاوض لا ضغط يرفع السعر']},
 {'t':'استراتيجيات التمويل','kids':[
   'مطابقة ومتوازنة وهجومية','المخاطرة مقابل العائد',
   'الحد الأدنى الدائم يحتاج تمويلًا طويلًا']},
]

s1 = [
 {'type':'p','t':'رأس المال العامل هو الفرق بين الأصول المتداولة والالتزامات المتداولة، أي النقد المحتجز في دورة التشغيل. وإدارته ليست إدارة مخزون ومدينين فقط، بل إدارة الوقت: كم يومًا يبقى نقد الشركة داخل العملية قبل أن يعود. وكل يوم يُقصّر يحرر نقدًا بلا اقتراض ولا زيادة رأس مال.'},
 {'type':'p','t':'الفكرة التي يقوم عليها الفصل: النمو يستهلك النقد. شركة تنمو ٣٠٪ تحتاج مخزونًا أكبر ومدينين أكثر، فإذا كانت دورة تحويلها ٧٥ يومًا فإن كل زيادة في المبيعات تسحب نقدًا قبل أن تعيده. وكثير من الشركات الرابحة تتعثر لأن نموها أسرع من قدرتها على تمويل رأس المال العامل، لا لأنها خسرت.'},
 {'type':'p','t':'والموازنة بين المخاطرة والكفاءة هي جوهر القرار: مخزون أقل يحرر نقدًا ويرفع مخاطرة النفاد، ومدينون أكثر يزيد المبيعات ويرفع مخاطرة التعثر، ودائنون أطول يحسن النقد ويضعف العلاقة بالمورد. ولا يوجد مستوى صحيح واحد؛ يوجد مستوى مناسب لطبيعة النشاط ولقدرة الشركة على تحمل التقلب.'},
 {'type':'note','t':'القاعدة الحاكمة: أي تحسين في رأس المال العامل يُقاس بالنقد المحرر لا بالنسبة المئوية. تقصير التحصيل ٦ أيام يحرر مبلغًا يمكن حسابه، وهو ما يُقارن بتكلفة تنفيذه.'},
]

s2 = [
 {'type':'h','t':'١) إدارة النقد'},
 {'type':'p','t':'الموازنة النقدية هي الأداة الأساسية: تُخطّط المقبوضات والمدفوعات شهريًا أو أسبوعيًا، وتكشف العجز قبل حدوثه. والفرق بين الرصيد الدفتري والرصيد المتاح فعليًا (بعد الشيكات غير المقدمة والمبالغ المحتجزة) هو ما يوقع الشركة في شيكات مرتجعة رغم ربحها.'},
 {'type':'p','t':'ويُدار النقد بثلاث طبقات: رصيد تشغيلي يومي، واحتياطي للنفقات غير المتوقعة، واستثمار قصير الأجل للفائض بشرط السيولة قبل العائد. والقاعدة أن يُستثمر الفائض في أدوات يمكن تصفيتها في يوم أو يومين، لأن العائد الإضافي لا يعوّض تعثرًا في السداد.'},
 {'type':'h','t':'٢) إدارة المدينين وسياسة الائتمان'},
 {'type':'p','t':'سياسة الائتمان تحدد ثلاثة أشياء: من يستحق الائتمان، وبأي شروط، وبأي حد. وتُقيّم قدرة العميل بخمسة معايير: القدرة على السداد، ورأس المال، والضمانات، والظروف، والشخصية. والفحص المسبق أرخص بكثير من التحصيل اللاحق، ولهذا تُبنى السياسة على تقييم قبل البيع لا على مطاردة بعده.'},
 {'type':'p','t':'والخصم النقدي أداة لتعجيل التحصيل، لكنه ليس مجانيًا: تكلفة التنازل عن الخصم = (نسبة الخصم ÷ (١ − نسبة الخصم)) × (٣٦٥ ÷ عدد الأيام الزائدة). فشروط ٢/١٠ صافي ٤٥ تعني أن العميل الذي لا يستفيد من الخصم يتحمل تكلفة سنوية تقارب ٢١٪ على تمويل ٣٥ يومًا إضافية. والقرار للعميل، لكن الشركة تقارن تكلفة الخصم بتكلفة تمويل المدينين.'},
 {'type':'p','t':'ومتابعة الأعمار هي أداة الرقابة: جدول يقسم المدينين إلى فترات (٣٠، ٦٠، ٩٠، أكثر) يكشف المشكلة قبل أن تصبح مخصصًا. والقاعدة أن يُراقب الاتجاه لا الرقم: نسبة المتأخر أكثر من ٩٠ يومًا إن ارتفعت ثلاثة أشهر متتالية، فالمشكلة في السياسة أو في التحصيل لا في عميل واحد.'},
 {'type':'h','t':'٣) المخزون والدائنون'},
 {'type':'p','t':'المخزون يوازن تكلفة الحفظ بتكلفة النفاد، ويُدار بتصنيف ABC وكميات طلب اقتصادية ومخزون أمان للمواد الحرجة. والخطأ الشائع هو خفض المخزون بنسبة موحدة، لأن الأثر يختلف: خفض مخزون مادة حرجة يوقف خطًا، وخفض مخزون مادة بطيئة يحرر نقدًا بلا مخاطرة. والتحسين يبدأ من الأصناف بطيئة الحركة.'},
 {'type':'p','t':'والدائنون مصدر تمويل مجاني ظاهريًا: تأخير السداد يحسن النقد لكنه قد يخسر الخصم أو يرفع السعر أو يوقف التوريد. والقاعدة أن يُقارن سعر المورد بعدم الاستفادة من الخصم بتكلفة التمويل البديل، وأن يُتفاوض على الشروط بدل أن تُفرض بالتأخير، لأن التأخير غير المتفق عليه ينتقل إلى السعر في الدورة التالية.'},
 {'type':'h','t':'٤) استراتيجيات تمويل رأس المال العامل'},
 {'type':'table','title':'الاستراتيجيات الثلاث','head':['الاستراتيجية','الأصول المتداولة','المخاطرة والعائد'],
  'rows':[['مطابقة','الأصول الدائمة بحقوق وطويلة الأجل، والمؤقتة بقصيرة','مخاطرة متوسطة'],
          ['متحفظة','كل الأصول المتداولة بتمويل طويل الأجل','مخاطرة أقل وتكلفة أعلى'],
          ['هجومية','جزء من الأصول الدائمة بتمويل قصير الأجل','مخاطرة أعلى وتكلفة أقل']]},
 {'type':'p','t':'والحد الأدنى الدائم للأصول المتداولة — وهو المستوى الذي لا ينزل عنه المخزون والمدينون حتى في أهدأ شهر — أصل طويل الأجل في طبيعته، ويُموّل بتمويل طويل الأجل. تمويله بقرض قصير يُجدَّد سنويًا يعرّض الشركة لخطر التجديد، وهو ما يظهر عند أول تشديد ائتماني.'},
]

s3 = [
 {'type':'p','t':'أثر إدارة رأس المال العامل على القوائم مباشر في التدفق التشغيلي، وهو أول بند يقرأه المحلل. فشركة تربح وتستهلك نقدًا في التشغيل تكشف مشكلة في رأس المال العامل لا في الربحية، والعلاج ليس زيادة المبيعات بل تقصير الدورة. والتدفق التشغيلي السالب مع نمو سريع إشارة إلى أن النمو غير ممول.'},
 {'type':'p','t':'وفي الإفصاح، يهم ذكر سياسة الائتمان، وأعمار المدينين، والمخصص، وتكوين المخزون وتخفيضه، وأي تسهيلات مرابحة أو توريد بضمان مدينين. والتمويل بالمدينين (خصم الكمبيالات أو التوريد بضمان) يخفف النقد لكنه يخفض الحصيلة ويزيد الالتزامات المحتملة، ويُفصح عنه.'},
 {'type':'p','t':'وفي التطبيق الإداري، تُتابع ثلاثة أرقام شهريًا: دورة التحويل النقدي، ونسبة المتأخر أكثر من ٩٠ يومًا، ونسبة الأصناف بطيئة الحركة. والثلاثة تُقرأ مع التدفق التشغيلي، لأن تحسن أي منها على حساب آخر لا يُعد تحسنًا: خفض المخزون بلا بديل يرفع النفاد ويخفض المبيعات، وتأخير الموردين بلا تفاوض يرفع السعر لاحقًا.'},
]

s4 = [
 {'type':'h','t':'المثال ١: تكلفة التنازل عن الخصم'},
 {'type':'p','t':'شروط المورد: ٢/١٠ صافي ٤٥.'},
 {'type':'calc','title':'الحساب','lines':[
   ['نسبة الخصم ÷ (١ − النسبة) = ٢٪ ÷ ٩٨٪','٢٫٠٤٪'],
   ['عدد الفترات = ٣٦٥ ÷ (٤٥ − ١٠)','١٠٫٤٣ فترة'],
   ['التكلفة السنوية = ٢٫٠٤٪ × ١٠٫٤٣','٢١٫٣٪'],
   ['القرار','الاستفادة من الخصم أرخص من أي تمويل بديل']]},
 {'type':'p','t':'هذا الرقم هو ما يدفعه العميل سنويًا مقابل تأجيل السداد ٣٥ يومًا، وهو أعلى من تكلفة معظم مصادر التمويل. ولذلك فإن عدم الاستفادة من الخصم قرار تمويلي مكلف، والشركة التي تختاره يجب أن تعرف أنها تقترض بـ٢١٪ سنويًا.'},
 {'type':'h','t':'المثال ٢: تخفيف سياسة الائتمان'},
 {'type':'p','t':'المبيعات الحالية ١٢ مليون، وأيام التحصيل ٤٠ يومًا، والخسائر المعدومة ١٪. وتخفيف السياسة يرفع المبيعات ١٠٪، وأيام التحصيل إلى ٥٥، والخسائر إلى ٢٪. هامش المساهمة ٢٥٪، وتكلفة التمويل ١٠٪.'},
 {'type':'calc','title':'المنفعة والتكلفة','lines':[
   ['المنفعة = ١٬٢٠٠٬٠٠٠ × ٢٥٪','٣٠٠٬٠٠٠'],
   ['الاستثمار في المدينين قبل = ١٢٬٠٠٠٬٠٠٠ × (٤٠ ÷ ٣٦٥)','١٬٣١٥٬٠٦٨'],
   ['بعد = ١٣٬٢٠٠٬٠٠٠ × (٥٥ ÷ ٣٦٥)','١٬٩٨٩٬٠٤١'],
   ['تكلفة الاستثمار الإضافي = ٦٧٣٬٩٧٣ × ١٠٪','٦٧٬٣٩٧'],
   ['الخسائر الإضافية = (٢٪ × ١٣٫٢) − (١٪ × ١٢)','١٤٤٬٠٠٠'],
   ['الصافي','٣٠٠٬٠٠٠ − ٦٧٬٣٩٧ − ١٤٤٬٠٠٠ = ٨٨٬٦٠٣']]},
 {'type':'p','t':'التخفيف مجدٍ هنا بصافي ٨٨٬٦٠٣، لكن الفارق ليس كبيرًا، ولو ارتفعت الخسائر إلى ٢٫٥٪ لانقلب القرار. وهذا هو شكل التحليل الصحيح: لا يُقال إن التخفيف يزيد المبيعات فيُقبل، بل يُقارن صافي المنفعة بعد تكلفة التمويل والخسائر.'},
 {'type':'h','t':'المثال ٣: النقد المحرر من تقصير الدورة'},
 {'type':'p','t':'الإيراد السنوي ١٨ مليون، وأيام التحصيل ٥٠، وأيام المخزون ٦٠، وأيام السداد ٤٥.'},
 {'type':'calc','title':'الحساب','lines':[
   ['دورة التحويل الحالية = ٥٠ + ٦٠ − ٤٥','٦٥ يومًا'],
   ['تقصير التحصيل ١٠ أيام وتخفيض المخزون ٥ أيام','الدورة ٥٠ يومًا'],
   ['النقد المحرر من التحصيل = ١٨٬٠٠٠٬٠٠٠ × (١٠ ÷ ٣٦٥)','٤٩٣٬١٥١'],
   ['النقد المحرر من المخزون = ١٨٬٠٠٠٬٠٠٠ × (٥ ÷ ٣٦٥)','٢٤٦٬٥٧٥'],
   ['الإجمالي','٧٣٩٬٧٢٦']]},
 {'type':'p','t':'هذا المبلغ يُقارن بتكلفة الإجراءات: نظام تحصيل، وخصم نقدي، وتحسين تخطيط المخزون. ولو كان أقل من تكلفة التمويل البديل لم يكن التحسين مجديًا. والرسالة أن رأس المال العامل مصدر تمويل داخلي يُهمل عادة لأنه لا يظهر كقرض.'},
 {'type':'h','t':'المثال ٤: اختيار استراتيجية التمويل'},
 {'type':'p','t':'أصول متداولة دائمة ٢ مليون، وأصول متداولة مؤقتة تتراوح بين صفر و١٫٥ مليون، وتمويل طويل الأجل متاح ٣ ملايين بتكلفة ٩٪، وقرض قصير بتكلفة ٦٪.'},
 {'type':'calc','title':'الاستراتيجية الهجومية','lines':[
   ['تمويل الدائم بـ١٫٥ مليون طويل و٠٫٥ قصير',''],
   ['تكلفة الطويل = ١٫٥ × ٩٪','١٣٥٬٠٠٠'],
   ['تكلفة القصير في المتوسط = (٠٫٥ + ٠٫٧٥) × ٦٪','٧٥٬٠٠٠'],
   ['الإجمالي','٢١٠٬٠٠٠']]},
 {'type':'calc','title':'الاستراتيجية المتحفظة','lines':[
   ['تمويل الدائم والمؤقت بالطويل',''],
   ['تكلفة = ٣ × ٩٪','٢٧٠٬٠٠٠'],
   ['الفرق','٦٠٬٠٠٠ سنويًا مقابل مخاطرة أقل']]},
 {'type':'p','t':'الهجومية توفر ٦٠٬٠٠٠ سنويًا لكنها تعتمد على تجديد القرض قصير الأجل، فإن رفض البنك التجديد في سنة ضعف وجدت الشركة نفسها مضطرة إلى بيع مخزون بخصم أو تأخير موردين. والقرار يعتمد على ثبات التدفق وعلى علاقة الشركة ببنكها، لا على فرق التكلفة وحده.'},
]

s5 = [
 {'type':'ul','items':[
  'رأس المال العامل هو النقد المحتجز في دورة التشغيل.',
  'النمو يستهلك النقد قبل أن يعيده، والربح لا يعني سيولة.',
  'الموازنة النقدية تكشف العجز قبل حدوثه.',
  'الفرق بين الرصيد الدفتري والمتاح يسبب شيكات مرتجعة.',
  'سياسة الائتمان تُبنى على تقييم قبل البيع لا على مطاردة بعده.',
  'تكلفة التنازل عن الخصم تُحسب سنويًا وتُقارن بالتمويل البديل.',
  'أعمار المدينين تُراقب باتجاهها لا برقمها.',
  'خفض المخزون يبدأ بالأصناف بطيئة الحركة.',
  'الحد الأدنى الدائم للأصول المتداولة يُموّل طويلًا.',
  'الهجومية أرخص وأخطر، والمتحفظة أغلى وأأمن.'].copy(),
 },
 {'type':'note','t':'خطأ شائع: خفض المخزون والمدينين بنسب موحدة لتحسين النقد. الأثر يختلف بحسب حركة الصنف وجودة العميل، والتخفيض الموحد يوقف خطًا ويفقد عميلًا جيدًا. الصواب: تحسين مُرتّب يبدأ بالأصناف بطيئة الحركة والعملاء المتأخرين.'},
 {'type':'note','t':'خطأ شائع آخر: تمويل الأصول المتداولة الدائمة بقرض قصير يُجدَّد سنويًا. هذا يخفض التكلفة ظاهريًا ويضع الشركة تحت رحمة التجديد في أسوأ وقت.'},
]

ar['summary'] = [
 {'type':'ul','items':[
  'إدارة رأس المال العامل إدارة للوقت لا للأرصدة.',
  'النمو يستهلك النقد، والتعثر قد يأتي من النجاح لا من الخسارة.',
  'الموازنة النقدية أداة التخطيط الأساسية.',
  'سياسة الائتمان تحدد من يستحق وبأي شروط وحد.',
  'تكلفة التنازل عن الخصم قد تتجاوز ٢٠٪ سنويًا.',
  'أعمار المدينين تكشف المشكلة قبل أن تصبح مخصصًا.',
  'تحسين المخزون يبدأ بالأصناف بطيئة الحركة.',
  'الدائنون مصدر تمويل له تكلفة إن أُسيء استخدامه.',
  'الحد الأدنى الدائم يُموّل طويلًا.',
  'الاستراتيجية تُختار بحسب ثبات التدفق لا فرق التكلفة وحده.'],
 },
 {'type':'p','t':'الخلاصة: خطّط النقد، وقيّم العميل قبل البيع، واحسب تكلفة الخصم سنويًا، وابدأ تحسين المخزون بالبطيء، ومُوّل الدائم بطويل الأجل.'},
]

ar['formulas'] = [
 {'n':'رأس المال العامل','f':'الأصول المتداولة − الالتزامات المتداولة','note':'صافي المحتجز في الدورة'},
 {'n':'تكلفة التنازل عن الخصم','f':'(الخصم ÷ (١ − الخصم)) × (٣٦٥ ÷ الأيام الزائدة)','note':'تكلفة سنوية'},
 {'n':'الاستثمار في المدينين','f':'المبيعات × (أيام التحصيل ÷ ٣٦٥)','note':'أساس تكلفة التمويل'},
 {'n':'النقد المحرر','f':'الإيراد × (عدد الأيام الموفرة ÷ ٣٦٥)','note':'لكل يوم'},
 {'n':'دورة التحويل النقدي','f':'أيام المخزون + أيام التحصيل − أيام السداد','note':'مقياس الكفاءة'},
 {'n':'صافي منفعة تخفيف الائتمان','f':'هامش مساهمة المبيعات الإضافية − تكلفة الاستثمار الإضافي − الخسائر الإضافية','note':'قرار السياسة'},
 {'n':'تكلفة التمويل الهجومي','f':'(الدائم الطويل × تكلفته) + (الباقي × تكلفة القصير)','note':'تُقارن بالمتحفظة'},
 {'n':'نسبة المتأخر','f':'المتأخر أكثر من ٩٠ يومًا ÷ إجمالي المدينين','note':'تُراقب اتجاهًا'},
]

ar['mcq'] = [
 {'q':'شروط ٢/١٠ صافي ٤٥. ما تكلفة التنازل عن الخصم سنويًا تقريبًا؟','opts':['٢١٫٣٪','٢٪','١٠٪','٤٥٪'],'a':0,'why':'(٢ ÷ ٩٨) × (٣٦٥ ÷ ٣٥) ≈ ٢١٫٣٪.'},
 {'q':'إيراد ١٨ مليون وتقصير التحصيل ١٠ أيام. كم نقدًا يُحرر تقريبًا؟','opts':['٤٩٣٬٠٠٠','١٨٠٬٠٠٠','١٠٠٬٠٠٠','١٫٨ مليون'],'a':0,'why':'١٨٬٠٠٠٬٠٠٠ × (١٠ ÷ ٣٦٥) ≈ ٤٩٣٬١٥١.'},
 {'q':'ما المقصود بالحد الأدنى الدائم للأصول المتداولة؟','opts':['المستوى الذي لا ينزل عنه المخزون والمدينون في أهدأ شهر','مخزون الأمان للمواد الحرجة','الرصيد النقدي التشغيلي','أقصى مستوى للمدينين'],'a':0,'why':'أصل طويل الأجل في طبيعته، ويُموّل بتمويل طويل الأجل.'},
 {'q':'لماذا يكون النمو السريع خطرًا على السيولة؟','opts':['لأنه يستهلك مخزونًا ومدينين قبل تحصيل النقد','لأنه يخفض المبيعات','لأنه يزيد الضريبة','لأنه يلغي التوزيعات'],'a':0,'why':'كل زيادة في المبيعات تسحب نقدًا قبل أن تعيده، فقد تتعثر شركة رابحة.'},
 {'q':'ما الأثر الصحيح لتخفيف سياسة الائتمان على القرار؟','opts':['يُقارن هامش المساهمة الإضافي بتكلفة الاستثمار الإضافي والخسائر الإضافية','يُقبل لأن المبيعات تزيد','يُرفض دائمًا','يُقاس بعدد العملاء الجدد'],'a':0,'why':'المبيعات الإضافية ليست ربحًا؛ تُطرح تكلفة التمويل والخسائر.'},
 {'q':'أي استراتيجية تمويل تحمل أعلى مخاطرة تجديد؟','opts':['الهجومية التي تموّل جزءًا من الدائم بقصير الأجل','المتحفظة','المطابقة','التمويل بحقوق الملكية'],'a':0,'why':'تعتمد على تجديد القرض قصير الأجل، وقد يُرفض في وقت الضعف.'},
 {'q':'أين يبدأ تحسين المخزون لتحرير النقد بأقل مخاطرة؟','opts':['الأصناف بطيئة الحركة','الأصناف الحرجة','الأصناف عالية القيمة فقط','كل الأصناف بالتساوي'],'a':0,'why':'خفض البطيء يحرر نقدًا بلا مخاطرة نفاد، بخلاف المواد الحرجة.'},
 {'q':'ما الفرق الذي يُسبب شيكات مرتجعة رغم وجود ربح؟','opts':['الفرق بين الرصيد الدفتري والرصيد المتاح فعليًا','الفرق بين الإيراد والتحصيل','الفرق بين المخزون والمبيعات','الفرق بين الضريبة والمخصص'],'a':0,'why':'الشيكات غير المقدمة والمبالغ المحتجزة تجعل المتاح أقل من الدفتري.'},
]

ar['essay'] = [
 {'q':'اشرح مكونات إدارة رأس المال العامل وكيف تُقاس كفاءتها.','a':[
   'النقد: موازنة نقدية وتخطيط للمقبوضات والمدفوعات ورصيد احتياطي.',
   'المدينون: سياسة ائتمان وتقييم قبل البيع وخصم نقدي ومتابعة أعمار.',
   'المخزون: تصنيف ABC وكميات طلب ومخزون أمان للمواد الحرجة.',
   'الدائنون: مقارنة تكلفة التنازل عن الخصم بالتمويل البديل، والكفاءة تُقاس بدورة التحويل النقدي.']},
 {'q':'كيف تُقيّم سياسة ائتمان جديدة، وما الخطأ في الحكم بالمبيعات الإضافية؟','a':[
   'تُحسب المنفعة بهامش المساهمة على المبيعات الإضافية.',
   'تُحسب تكلفة الاستثمار الإضافي في المدينين بمعدل التمويل.',
   'تُحسب الخسائر الإضافية من المعدومين على المبيعات الجديدة.',
   'الخطأ أن تُقبل السياسة لأن المبيعات زادت، فالمبيعات ليست ربحًا وتكلفة التمويل والخسائر قد تتجاوز الهامش.']},
 {'q':'قارن استراتيجيات تمويل رأس المال العامل الثلاث وأثرها على المخاطرة والتكلفة.','a':[
   'المطابقة: الأصول الدائمة بتمويل طويل والمؤقتة بقصير، مخاطرة وتكلفة متوسطتان.',
   'المتحفظة: كل الأصول المتداولة بتمويل طويل، مخاطرة أقل وتكلفة أعلى.',
   'الهجومية: جزء من الدائم بقصير الأجل، تكلفة أقل ومخاطرة تجديد أعلى.',
   'الاختيار يعتمد على ثبات التدفق وعلاقة الشركة بالممول، لا على فرق التكلفة وحده.']},
]

en = {}
en['title'] = 'Working Capital Management'
en['sub'] = 'Part 2 · Section B — cash, receivables, inventory and payables, credit policy and the cost of forgoing a discount, shortening the cash conversion cycle, and the three financing strategies, with worked numeric examples.'

en['tree'] = [
 {'t':'What working capital is','kids':['Current assets less current liabilities','The gap between profit and cash','Growth consumes cash']},
 {'t':'Cash','kids':['The cash budget is the planning tool','Book balance against available balance','A reserve for the unexpected']},
 {'t':'Receivables','kids':['Credit policy: who, how and how much','The cost of forgoing the discount','Ageing and follow-up']},
 {'t':'Inventory and payables','kids':['Less inventory with fewer stockouts','Supplier terms are a cost or a benefit','Negotiate, do not squeeze']},
 {'t':'Financing strategies','kids':['Matching, conservative, aggressive','Risk against return','Permanent minimum needs long-term funding']},
]

e1 = [
 {'type':'p','t':'Working capital is current assets less current liabilities, the cash held inside the operating cycle. Managing it is not only managing inventory and receivables but managing time: how many days the company\'s cash stays inside the operation before returning. Every day cut releases cash without borrowing or raising capital.'},
 {'type':'p','t':'The idea this chapter rests on: growth consumes cash. A company growing 30% needs more inventory and more receivables, so with a 75-day cycle every increase in sales pulls cash out before returning it. Many profitable companies fail because their growth outran their ability to fund working capital, not because they lost money.'},
 {'type':'p','t':'The balance between risk and efficiency is the heart of the decision: less inventory releases cash and raises stockout risk, more receivables raise sales and raise default risk, and longer payables improve cash and weaken the supplier relationship. There is no single correct level, only a level suited to the activity and the company\'s tolerance for variation.'},
 {'type':'note','t':'The governing rule: any working capital improvement is measured by the cash released, not by a percentage. Cutting collection by six days releases an amount that can be computed, and that is what is compared with the cost of achieving it.'},
]

e2 = [
 {'type':'h','t':'1) Cash management'},
 {'type':'p','t':'The cash budget is the basic tool: it plans receipts and payments monthly or weekly and reveals a shortfall before it happens. The gap between the book balance and the actually available balance, after un-presented cheques and held amounts, is what produces bounced cheques in a profitable company.'},
 {'type':'p','t':'Cash is managed in three layers: a daily operating balance, a reserve for the unexpected, and short-term investment of the surplus with liquidity ahead of return. The rule is to invest the surplus in instruments that can be liquidated in a day or two, because the extra return does not compensate for a failure to pay.'},
 {'type':'h','t':'2) Receivables and credit policy'},
 {'type':'p','t':'A credit policy sets three things: who deserves credit, on what terms, and up to what limit. A customer\'s capacity to pay is assessed on five criteria: capacity, capital, collateral, conditions and character. Screening before the sale is far cheaper than collection afterwards, which is why policy rests on assessment before selling rather than pursuit after.'},
 {'type':'p','t':'A cash discount is a tool to speed collection but it is not free: the cost of forgoing the discount is (discount ÷ (1 − discount)) × (365 ÷ extra days). Terms of 2/10 net 45 mean a customer who does not take the discount bears an annual cost near 21% on 35 extra days of finance. The choice is the customer\'s, but the company compares the discount cost with the cost of financing receivables.'},
 {'type':'p','t':'Ageing is the control tool: a schedule splitting receivables into bands (30, 60, 90, over) reveals the problem before it becomes an allowance. The rule is to watch the trend rather than the number: if the share over 90 days rises three months running, the problem is in policy or collection, not in one customer.'},
 {'type':'h','t':'3) Inventory and payables'},
 {'type':'p','t':'Inventory balances holding cost against stockout cost, and is managed with ABC classification, economic order quantities and safety stock for critical items. The common error is to cut inventory by a uniform percentage, because the effect differs: cutting critical material inventory stops a line, while cutting slow-moving stock releases cash with no risk. Improvement starts with the slow movers.'},
 {'type':'p','t':'Payables are an apparently free source of finance: delaying payment improves cash but may lose the discount, raise the price or stop supply. The rule is to compare the supplier\'s price without the discount with the cost of alternative finance, and to negotiate terms rather than impose them by delay, because an unagreed delay returns as a higher price in the next round.'},
 {'type':'h','t':'4) Working capital financing strategies'},
 {'type':'table','title':'The three strategies','head':['Strategy','Current assets','Risk and return'],
  'rows':[['Matching','Permanent assets with equity and long-term, temporary with short-term','Moderate risk'],
          ['Conservative','All current assets with long-term finance','Lower risk, higher cost'],
          ['Aggressive','Part of the permanent assets with short-term finance','Higher risk, lower cost']]},
 {'type':'p','t':'The permanent minimum of current assets, the level inventory and receivables never fall below even in the quietest month, is long-term in nature and is funded long term. Funding it with a loan renewed annually exposes the company to refinancing risk, which appears at the first credit tightening.'},
]

e3 = [
 {'type':'p','t':'The effect of working capital management on the statements is direct in operating cash flow, the first line an analyst reads. A company that earns profit and consumes cash in operations reveals a working capital problem rather than a profitability one, and the remedy is a shorter cycle, not more sales. Negative operating cash flow with fast growth is the signal of growth that is not funded.'},
 {'type':'p','t':'On disclosure, the credit policy matters, as do receivable ageing, the allowance, inventory composition and any write-down, and any facilities secured on receivables. Financing against receivables eases cash but reduces proceeds and adds contingent obligations, and is disclosed.'},
 {'type':'p','t':'In management use, three numbers are followed monthly: the cash conversion cycle, the share overdue beyond 90 days, and the share of slow-moving items. They are read with operating cash flow, because improving one at another\'s expense is not improvement: cutting inventory with no substitute raises stockouts and lowers sales, and delaying suppliers without negotiation raises the price later.'},
]

e4 = [
 {'type':'h','t':'Example 1: the cost of forgoing the discount'},
 {'type':'p','t':'Supplier terms: 2/10 net 45.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Discount ÷ (1 − discount) = 2% ÷ 98%','2.04%'],
   ['Number of periods = 365 ÷ (45 − 10)','10.43'],
   ['Annual cost = 2.04% × 10.43','21.3%'],
   ['The decision','Taking the discount is cheaper than any alternative finance']]},
 {'type':'p','t':'That figure is what the customer pays annually to defer payment by 35 days, higher than the cost of most financing sources. Not taking the discount is therefore an expensive financing decision, and a company that makes it should know it is borrowing at 21% a year.'},
 {'type':'h','t':'Example 2: relaxing credit policy'},
 {'type':'p','t':'Current sales are 12 million, collection days 40, and bad debts 1%. Relaxing policy raises sales 10%, collection days to 55 and bad debts to 2%. Contribution margin is 25% and the financing cost 10%.'},
 {'type':'calc','title':'Benefit and cost','lines':[
   ['Benefit = 1,200,000 × 25%','300,000'],
   ['Receivable investment before = 12,000,000 × (40 ÷ 365)','1,315,068'],
   ['After = 13,200,000 × (55 ÷ 365)','1,989,041'],
   ['Cost of the extra investment = 673,973 × 10%','67,397'],
   ['Extra bad debts = (2% × 13.2) − (1% × 12)','144,000'],
   ['Net','300,000 − 67,397 − 144,000 = 88,603']]},
 {'type':'p','t':'Relaxing is worthwhile here with a net 88,603, but the margin is not large, and had bad debts risen to 2.5% the decision would reverse. That is the shape of sound analysis: not that relaxing raises sales and is therefore accepted, but that the net benefit is compared after financing cost and bad debts.'},
 {'type':'h','t':'Example 3: cash released by shortening the cycle'},
 {'type':'p','t':'Annual revenue 18 million, collection days 50, inventory days 60, payment days 45.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Current cycle = 50 + 60 − 45','65 days'],
   ['Cutting collection by 10 days and inventory by 5','Cycle of 50 days'],
   ['Cash released from collection = 18,000,000 × (10 ÷ 365)','493,151'],
   ['Cash released from inventory = 18,000,000 × (5 ÷ 365)','246,575'],
   ['Total','739,726']]},
 {'type':'p','t':'That amount is compared with the cost of the measures: a collection system, a cash discount, better inventory planning. Had it been below the cost of alternative finance, the improvement would not be worth it. The message is that working capital is an internal source of finance, usually ignored because it does not look like a loan.'},
 {'type':'h','t':'Example 4: choosing a financing strategy'},
 {'type':'p','t':'Permanent current assets are 2 million, temporary current assets range from zero to 1.5 million, long-term finance of 3 million is available at 9%, and short-term debt costs 6%.'},
 {'type':'calc','title':'The aggressive strategy','lines':[
   ['Permanent funded with 1.5 million long-term and 0.5 short-term',''],
   ['Long-term cost = 1.5 × 9%','135,000'],
   ['Average short-term cost = (0.5 + 0.75) × 6%','75,000'],
   ['Total','210,000']]},
 {'type':'calc','title':'The conservative strategy','lines':[
   ['Permanent and temporary funded long term',''],
   ['Cost = 3 × 9%','270,000'],
   ['The difference','60,000 a year for lower risk']]},
 {'type':'p','t':'The aggressive strategy saves 60,000 a year but depends on renewing short-term debt, so if the bank declines renewal in a weak year the company must sell inventory at a discount or delay suppliers. The decision rests on cash flow stability and the banking relationship, not on the cost difference alone.'},
]

e5 = [
 {'type':'ul','items':[
  'Working capital is the cash held inside the operating cycle.',
  'Growth consumes cash before returning it, and profit is not liquidity.',
  'The cash budget reveals a shortfall before it happens.',
  'The gap between book and available balance causes bounced cheques.',
  'Credit policy rests on assessment before the sale, not pursuit after.',
  'The cost of forgoing a discount is computed annually and compared with finance.',
  'Ageing is watched as a trend, not as a single number.',
  'Cutting inventory starts with slow-moving items.',
  'The permanent minimum of current assets is funded long term.',
  'Aggressive is cheaper and riskier; conservative is dearer and safer.'],
 },
 {'type':'note','t':'Common mistake: cutting inventory and receivables by uniform percentages to improve cash. The effect differs with item movement and customer quality, and a uniform cut stops a line and loses a good customer. Correct: a ranked improvement starting with slow movers and overdue customers.'},
 {'type':'note','t':'Another common mistake: funding the permanent part of current assets with a loan renewed annually. It lowers the visible cost and puts the company at the mercy of renewal at the worst time.'},
]

en['summary'] = [
 {'type':'ul','items':[
  'Working capital management is management of time, not of balances.',
  'Growth consumes cash, and failure can come from success rather than loss.',
  'The cash budget is the basic planning tool.',
  'Credit policy sets who deserves credit, on what terms and up to what limit.',
  'The cost of forgoing a discount can exceed 20% a year.',
  'Ageing reveals the problem before it becomes an allowance.',
  'Inventory improvement starts with slow-moving items.',
  'Payables are a source of finance with a cost if misused.',
  'The permanent minimum is funded long term.',
  'The strategy is chosen by cash flow stability, not by cost difference alone.'],
 },
 {'type':'p','t':'The conclusion: plan cash, assess the customer before selling, compute the discount cost annually, start inventory improvement with the slow movers, and fund the permanent part long term.'},
]

en['formulas'] = [
 {'n':'Working capital','f':'Current assets − current liabilities','note':'Net cash held in the cycle'},
 {'n':'Cost of forgoing the discount','f':'(Discount ÷ (1 − discount)) × (365 ÷ extra days)','note':'Annual cost'},
 {'n':'Investment in receivables','f':'Sales × (collection days ÷ 365)','note':'Basis of the financing cost'},
 {'n':'Cash released','f':'Revenue × (days saved ÷ 365)','note':'Per day saved'},
 {'n':'Cash conversion cycle','f':'Inventory days + collection days − payment days','note':'Efficiency measure'},
 {'n':'Net benefit of relaxing credit','f':'Contribution on extra sales − extra financing cost − extra bad debts','note':'Policy decision'},
 {'n':'Cost of the aggressive strategy','f':'(Permanent long-term × its cost) + (remainder × short-term cost)','note':'Compared with conservative'},
 {'n':'Overdue ratio','f':'Over 90 days ÷ total receivables','note':'Watch the trend'},
]

en['mcq'] = [
 {'q':'Terms 2/10 net 45. What is the annual cost of forgoing the discount approximately?','opts':['21.3%','2%','10%','45%'],'a':0,'why':'(2 ÷ 98) × (365 ÷ 35) ≈ 21.3%.'},
 {'q':'Revenue 18 million and collection cut by 10 days. How much cash is released approximately?','opts':['493,000','180,000','100,000','1.8 million'],'a':0,'why':'18,000,000 × (10 ÷ 365) ≈ 493,151.'},
 {'q':'What is the permanent minimum of current assets?','opts':['The level inventory and receivables never fall below in the quietest month','Safety stock for critical materials','The operating cash balance','The maximum level of receivables'],'a':0,'why':'It is long-term in nature and funded with long-term finance.'},
 {'q':'Why is fast growth a liquidity risk?','opts':['Because it consumes inventory and receivables before cash is collected','Because it lowers sales','Because it raises tax','Because it cancels distributions'],'a':0,'why':'Each sales increase pulls cash out before returning it, so a profitable company can fail.'},
 {'q':'What is the right treatment of relaxing credit policy?','opts':['Compare extra contribution with extra financing cost and extra bad debts','Accept it because sales rise','Always reject it','Measure it by new customers'],'a':0,'why':'Extra sales are not profit; financing cost and bad debts are deducted.'},
 {'q':'Which financing strategy carries the highest refinancing risk?','opts':['Aggressive, funding part of permanent assets short term','Conservative','Matching','Equity funding'],'a':0,'why':'It depends on renewing short-term debt, which may be refused in a weak period.'},
 {'q':'Where does inventory improvement start for the safest cash release?','opts':['Slow-moving items','Critical items','High-value items only','All items equally'],'a':0,'why':'Cutting slow movers releases cash without stockout risk, unlike critical materials.'},
 {'q':'What causes bounced cheques despite a profit?','opts':['The gap between the book balance and the available balance','The gap between revenue and collection','The gap between inventory and sales','The gap between tax and allowance'],'a':0,'why':'Un-presented cheques and held amounts make available cash lower than book cash.'},
]

en['essay'] = [
 {'q':'Explain the components of working capital management and how efficiency is measured.','a':[
   'Cash: a cash budget, planning receipts and payments, and a reserve balance.',
   'Receivables: credit policy, assessment before sale, cash discount, ageing.',
   'Inventory: ABC classification, order quantities, safety stock for critical items.',
   'Payables: compare the cost of forgoing the discount with alternative finance, and efficiency is measured by the cash conversion cycle.']},
 {'q':'How is a new credit policy assessed, and what is wrong with judging it by extra sales?','a':[
   'The benefit is the contribution margin on the extra sales.',
   'The cost includes the extra investment in receivables at the financing rate.',
   'The cost includes extra bad debts on the new sales.',
   'Judging by extra sales is wrong because sales are not profit, and financing cost and bad debts may exceed the margin.']},
 {'q':'Compare the three working capital financing strategies and their effect on risk and cost.','a':[
   'Matching: permanent assets long-term and temporary short-term, moderate risk and cost.',
   'Conservative: all current assets long-term, lower risk and higher cost.',
   'Aggressive: part of permanent assets short-term, lower cost and higher refinancing risk.',
   'The choice depends on cash flow stability and the relationship with the lender, not on the cost difference alone.']},
]

data = {
 'slug':'p2-08',
 'crumb_ar':'الجزء الثاني · القسم ب · الموضوع ٨',
 'crumb_en':'Part 2 · Section B · Topic 8',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p2-08.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
