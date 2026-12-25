# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'مقاييس الأداء: ROI وRI وKPI وبطاقة الأداء'
ar['sub'] = 'الجزء الأول · القسم ج — العائد على الاستثمار وتحليله إلى هامش ودوران، والدخل المتبقي، ولماذا يختلف قرار المدير بينهما، ومؤشرات الأداء وبطاقة الأداء المتوازن، مع مثال رقمي لقرار استثماري.'

ar['tree'] = [
 {'t':'العائد على الاستثمار (ROI)','kids':[
   'ROI = الربح التشغيلي ÷ الأصول المستثمرة',
   'ROI = هامش الربح × دوران الأصول',
   'مشكلة تشجيع رفض المشروعات الجيدة']},
 {'t':'الدخل المتبقي (RI)','kids':[
   'RI = الربح − (تكلفة رأس المال × الأصول)',
   'يتوافق مع هدف الشركة','عيبه صعوبة المقارنة بين الأقسام']},
 {'t':'القيمة الاقتصادية المضافة','kids':[
   'NOPAT − (WACC × رأس المال المستثمر)','تعديلات رأس المال']},
 {'t':'مؤشرات الأداء (KPI)','kids':[
   'مالية وغير مالية','متقدمة ومتأخرة','قابلة للقياس والتأثير']},
 {'t':'بطاقة الأداء المتوازن','kids':[
   'المنظور المالي','منظور العميل','منظور العمليات الداخلية','منظور التعلم والنمو']},
]

s1 = [
 {'type':'p','t':'قياس الأداء ليس رقمًا واحدًا. الربح وحده يقول كم كسبت الشركة، لكنه لا يقول كم رأس مال استُخدم لتحقيقه. والمبيعات وحدها تقول كم بعت، ولا تقول بأي هامش. ولهذا تحتاج الإدارة مقاييس تجمع بين النتيجة والموارد، ومقاييس غير مالية تتنبأ بالنتيجة قبل ظهورها.'},
 {'type':'p','t':'ثلاثة مقاييس مالية تحكم الموضوع: العائد على الاستثمار (ROI)، والدخل المتبقي (RI)، والقيمة الاقتصادية المضافة (EVA). الثلاثة يحاولون الإجابة عن سؤال واحد: هل العائد الذي نحققه يبرر رأس المال المستخدم؟ والفرق بينهم في طريقة الإجابة، وأثر كل طريقة على سلوك المدير.'},
 {'type':'p','t':'ثم تأتي المقاييس غير المالية: رضا العميل، معدل الاحتفاظ، زمن الدورة، نسبة العيوب، دوران العاملين. هذه مقاييس متقدمة تُنبئ بالنتيجة المالية قبل حدوثها، ولهذا تُجمع مع المالية في بطاقة الأداء المتوازن بدل أن تُستبدل بها.'},
 {'type':'note','t':'القاعدة التي تحكم الفصل: كل مقياس له عيب سلوكي. ROI يشجع رفض المشروعات التي تخفض النسبة، وRI يعالج ذلك لكنه يصعّب المقارنة بين أقسام مختلفة الحجم، وEVA يقرّب للمنطق الاقتصادي لكنه يحتاج تعديلات. المقياس الجيد هو الذي تعرف عيبه وتضع له حدًا.'},
]

s2 = [
 {'type':'h','t':'١) العائد على الاستثمار'},
 {'type':'p','t':'ROI = الربح التشغيلي ÷ الأصول المستثمرة. ويُفكك إلى مكوّنين: هامش الربح (الربح ÷ المبيعات) × دوران الأصول (المبيعات ÷ الأصول). التفكيك مفيد لأنه يوضح أن تحسين ROI يأتي من زيادة الهامش أو زيادة الدوران أو الاثنين، وكل مسار يعني قرارًا إداريًا مختلفًا: رفع السعر وتخفيض التكلفة للهامش، وتقليل المخزون والمدينين أو زيادة استخدام الأصول للدوران.'},
 {'type':'p','t':'عيب ROI السلوكي معروف: مدير قسم يحقق ٢٠٪ يرفض مشروعًا يعطي ١٨٪ لأن قبوله يخفض نسبته، رغم أن المشروع أعلى من تكلفة رأس المال ويصب في مصلحة الشركة. هذا هو تعارض المواءمة الكلاسيكي، وسببه أن ROI نسبة لا مبلغ.'},
 {'type':'p','t':'قاعدة الأصول المستثمرة: هل تُستخدم القيمة الدفترية أم القيمة الحالية للتدفقات أم القيمة السوقية؟ كل اختيار يغيّر النتيجة. والقيمة الدفترية تتناقص مع الإهلاك فترتفع ROI تلقائيًا مع تقادم الأصول، وهو أثر يجب الانتباه إليه عند المقارنة بين أقسام مختلفة العمر.'},
 {'type':'h','t':'٢) الدخل المتبقي'},
 {'type':'p','t':'RI = الربح التشغيلي − (تكلفة رأس المال × الأصول المستثمرة). الفكرة أن يُخصم من ربح القسم تكلفة الأموال التي استخدمها، فيبقى رقم يمثل القيمة المضافة بعد تغطية تكلفة رأس المال. وأي مشروع يعطي عائدًا أعلى من تكلفة رأس المال يزيد RI، فيقبله المدير حتى لو خفض ROI.'},
 {'type':'p','t':'عيب RI أنه مبلغ مطلق لا نسبة: قسم كبير بربح ١٠٠٬٠٠٠ قد يكون أقل كفاءة من قسم صغير بربح ٤٠٬٠٠٠، لكن RI الأعلى يوحي بغير ذلك. ولهذا تُستخدم ROI للمقارنة بين الأقسام وRI لاتخاذ القرار الاستثماري، أو يُستخدم RI مع مقارنة رأس المال المستخدم.'},
 {'type':'h','t':'٣) القيمة الاقتصادية المضافة'},
 {'type':'p','t':'EVA = صافي الربح التشغيلي بعد الضريبة − (المتوسط المرجح لتكلفة رأس المال × رأس المال المستثمر). وهي أقرب إلى المنطق الاقتصادي لأنها تعمل على الربح بعد الضريبة وعلى رأس المال الاقتصادي بعد بعض التعديلات، مثل رسملة البحث والتطوير وإضافة الالتزامات خارج الميزانية. وتُستخدم في تقييم الأقسام وفي ربط مكافآت الإدارة.'},
 {'type':'h','t':'٤) مؤشرات الأداء'},
 {'type':'p','t':'المؤشر الجيد يجب أن يكون قابلًا للقياس، وقابلًا لتأثير المدير، ومرتبطًا بالاستراتيجية، وغير قابل للتلاعب. والمؤشرات المتأخرة (ربح، هامش، تدفق نقدي) تخبرك بما حدث، والمتقدمة (رضا عميل، دوران عاملين، نسبة عيوب، زمن دورة) تتنبأ بما سيحدث. والاعتماد على المتأخرة وحدها يعني إدارة بالأثر لا بالسبب.'},
 {'type':'h','t':'٥) بطاقة الأداء المتوازن'},
 {'type':'p','t':'أربعة منظورات متصلة بعلاقة سبب ونتيجة: التعلم والنمو (تدريب، دوران، رضا العاملين) يقود إلى تحسين العمليات الداخلية (جودة، زمن دورة)، الذي يقود إلى رضا العميل (احتفاظ، حصة)، الذي يقود إلى النتيجة المالية (هامش، نمو، عائد). والبطاقة ليست قائمة مؤشرات بل فرضية: إن حسّنا التدريب فستتحسن الجودة، وإن تحسنت الجودة ارتفع رضا العميل، وإن ارتفع الرضا نما الربح.'},
 {'type':'p','t':'قيمتها أنها تمنع الإدارة بالأرقام المالية وحدها، وتكشف التعارض بين المنظورات: خفض التدريب يحسّن المالية هذا العام ويضر بالعمليات والعملاء في الأعوام التالية. وهذا التعارض هو ما يجب أن تراه الإدارة قبل أن تختاره.'},
 {'type':'h','t':'٦) اختيار المقياس في الواقع'},
 {'type':'p','t':'لا يوجد مقياس واحد صالح لكل قسم: مركز التكلفة يُقاس بالموازنة المرنة، ومركز الربح بالهامش، ومركز الاستثمار بـROI أو RI، والوحدة الاستراتيجية بالبطاقة المتوازنة. والخطأ الشائع استخدام ROI لتقييم مدير إنتاج لا يتحكم في الأصول، أو استخدام مؤشر غير مالي وحده لبناء مكافأة مالية.'},
]

s3 = [
 {'type':'h','t':'الإفصاح والعرض'},
 {'type':'p','t':'مقاييس الأداء داخلية، لكن بعضها يظهر في الإفصاح: مقاييس الأداء غير المالية التي تعتمدها الشركة في تقرير الإدارة (بعد تعديل المعايير ذات الصلة)، وربحية القطاعات، والعائد على الأصول في التحليل المالي. وعند ربط المكافأة بمقياس يجب أن يكون المقياس معرّفًا بدقة ومطبقًا بثبات، وإلا أصبح هدفًا قابلًا للتلاعب.'},
 {'type':'h','t':'كيف يستخدمه المحاسب الإداري'},
 {'type':'p','t':'يفكك ROI إلى هامش ودوران لتوجيه القرار الصحيح، ويستخدم RI أو EVA للحكم على المشروعات الاستثمارية لأن النسبة وحدها تشوه القرار. ويبني بطاقة أداء بأربعة منظورات مرتبطة سببيًا لا قائمة مؤشرات. ويختبر كل مؤشر بسؤالين: هل يقيس ما يهم فعلًا؟ وهل يستطيع المدير التأثير فيه؟'},
 {'type':'h','t':'أخطاء في التطبيق'},
 {'type':'p','t':'رفض مشروع مربح لأن ROI ينخفض، واستخدام RI للمقارنة بين أقسام مختلفة الحجم، وإغفال أثر الإهلاك على القيمة الدفترية عند مقارنة الأقسام، وبناء البطاقة كمؤشرات متفرقة بلا علاقة سببية، واستخدام مؤشرات متأخرة فقط، وربط المكافأة بمؤشر لا يتحكم فيه المدير.'},
]

s4 = [
 {'type':'p','t':'قسم «التوزيع»: الربح التشغيلي ٢٠٠٬٠٠٠، المبيعات ٢٬٠٠٠٬٠٠٠، الأصول المستثمرة ١٬٠٠٠٬٠٠٠، وتكلفة رأس المال ١٢٪. مشروع جديد يحتاج استثمارًا ٤٠٠٬٠٠٠ ويحقق ربحًا تشغيليًا سنويًا ٧٢٬٠٠٠.'},
 {'type':'h','t':'الخطوة ١ — ROI الحالي وتحليله'},
 {'type':'calc','title':'ROI = الربح ÷ الأصول','lines':[
   ['ROI الحالي = ٢٠٠٬٠٠٠ ÷ ١٬٠٠٠٬٠٠٠','٢٠٪'],
   ['هامش الربح = ٢٠٠٬٠٠٠ ÷ ٢٬٠٠٠٬٠٠٠','١٠٪'],
   ['دوران الأصول = ٢٬٠٠٠٬٠٠٠ ÷ ١٬٠٠٠٬٠٠٠','٢٫٠ مرة'],
   ['التحقق: ١٠٪ × ٢٫٠','٢٠٪']]},
 {'type':'h','t':'الخطوة ٢ — قرار المدير بمقياس ROI'},
 {'type':'calc','title':'بعد المشروع','lines':[
   ['الربح الجديد = ٢٠٠٬٠٠٠ + ٧٢٬٠٠٠','٢٧٢٬٠٠٠'],
   ['الأصول الجديدة = ١٬٠٠٠٬٠٠٠ + ٤٠٠٬٠٠٠','١٬٤٠٠٬٠٠٠'],
   ['ROI بعد المشروع','١٩٫٤٪'],
   ['عائد المشروع وحده = ٧٢٬٠٠٠ ÷ ٤٠٠٬٠٠٠','١٨٪']]},
 {'type':'p','t':'المدير يرفض المشروع لأن ROI ينخفض من ٢٠٪ إلى ١٩٫٤٪، مع أن عائد المشروع ١٨٪ أعلى من تكلفة رأس المال ١٢٪. القرار يضر بالشركة ويحمي نسبة المدير — وهذا هو عيب ROI السلوكي في صورته النقية.'},
 {'type':'h','t':'الخطوة ٣ — نفس القرار بمقياس الدخل المتبقي'},
 {'type':'calc','title':'RI = الربح − (١٢٪ × الأصول)','lines':[
   ['RI الحالي = ٢٠٠٬٠٠٠ − ١٢٠٬٠٠٠','٨٠٬٠٠٠'],
   ['RI بعد المشروع = ٢٧٢٬٠٠٠ − (١٢٪ × ١٬٤٠٠٬٠٠٠ = ١٦٨٬٠٠٠)','١٠٤٬٠٠٠'],
   ['الزيادة في RI','٢٤٬٠٠٠']]},
 {'type':'p','t':'بمقياس RI يقبل المدير المشروع لأن الدخل المتبقي يزيد ٢٤٬٠٠٠، وهو القرار الصحيح للشركة. الفرق بين المقياسين ليس حسابيًا فقط، بل سلوكي: ROI يحمي النسبة، وRI يحمي القيمة.'},
 {'type':'h','t':'الخطوة ٤ — القيمة الاقتصادية المضافة'},
 {'type':'calc','title':'EVA = NOPAT − (WACC × رأس المال)','lines':[
   ['NOPAT بعد ضريبة ٢٠٪ = ٢٠٠٬٠٠٠ × ٠٫٨','١٦٠٬٠٠٠'],
   ['تكلفة رأس المال = ١٢٪ × ١٬٠٠٠٬٠٠٠','١٢٠٬٠٠٠'],
   ['EVA','٤٠٬٠٠٠']]},
 {'type':'p','t':'الـEVA موجبة، أي أن القسم يخلق قيمة بعد تغطية تكلفة رأس المال. ولو كانت سالبة لكان الربح المحاسبي موجبًا لكن القسم يهدم قيمة — وهي الحالة التي لا يكشفها الربح وحده.'},
 {'type':'h','t':'الخطوة ٥ — بطاقة أداء للقسم'},
 {'type':'table','title':'مؤشرات مرتبطة سببيًا','head':['المنظور','المؤشر','المستهدف','العلاقة'],'rows':[
   ['التعلم والنمو','ساعات تدريب لكل موظف','٤٠ ساعة','يرفع جودة التنفيذ'],
   ['العمليات','نسبة العيوب','أقل من ١٪','تقلل التكلفة والإرجاع'],
   ['العميل','معدل الاحتفاظ بالعملاء','٩٠٪','يرفع الإيراد المتكرر'],
   ['المالي','هامش الربح التشغيلي','١٢٪','نتيجة للمنظورات الثلاثة']]},
 {'type':'note','t':'لاحظ أن المستهدف المالي ١٢٪ لا يُطلب مباشرة، بل يُشتق من تحسين التدريب والجودة والاحتفاظ. البطاقة تحوّل الهدف المالي إلى مسار قابل للتنفيذ بدل رقم يُطالب به في نهاية السنة.'},
]

s5 = [
 {'type':'h','t':'نقاط للحفظ'},
 {'type':'ul','items':[
   'ROI = الربح ÷ الأصول = الهامش × الدوران.',
   'ROI يشجع رفض مشروعات عائدها أعلى من تكلفة رأس المال وأقل من ROI الحالي.',
   'RI = الربح − (تكلفة رأس المال × الأصول)، ويحل مشكلة القرار.',
   'RI مبلغ لا نسبة، فيصعّب المقارنة بين أقسام مختلفة الحجم.',
   'EVA = NOPAT − (WACC × رأس المال المستثمر).',
   'القيمة الدفترية تتناقص بالإهلاك فترفع ROI مع تقادم الأصول.',
   'المؤشرات المتقدمة تتنبأ، والمتأخرة تصف ما حدث.',
   'بطاقة الأداء علاقة سببية بين أربعة منظورات لا قائمة مؤشرات.']},
 {'type':'h','t':'أخطاء شائعة'},
 {'type':'ul','items':[
   'الحكم على مشروع بالـROI وحده.',
   'مقارنة أقسام بالـRI دون النظر إلى حجم رأس المال.',
   'إغفال أثر الإهلاك على القيمة الدفترية.',
   'استخدام ROI لتقييم مدير لا يتحكم في الأصول.',
   'بناء بطاقة أداء من مؤشرات متفرقة.',
   'الاعتماد على مؤشرات مالية فقط.',
   'ربط المكافأة بمؤشر لا يمكن التأثير فيه.',
   'الخلط بين NOPAT والربح المحاسبي في EVA.']},
]

s6 = [
 {'type':'h','t':'أسئلة اختيار من متعدد'},
 {'type':'p','t':'اختر إجابة واحدة. الإجابة والتفسير يظهران عند فتح السؤال.'},
]

ar['mcq'] = [
 {'q':'ربح تشغيلي ٢٠٠٬٠٠٠ وأصول ١٬٠٠٠٬٠٠٠ ومبيعات ٢٬٠٠٠٬٠٠٠. ما ROI؟',
  'opts':['١٠٪','٢٠٪','٢٫٠','٥٪'],'a':1,
  'why':'٢٠٠٬٠٠٠ ÷ ١٬٠٠٠٬٠٠٠ = ٢٠٪، وهو أيضًا هامش ١٠٪ × دوران ٢٫٠.'},
 {'q':'مشروع يعطي ١٨٪ وتكلفة رأس المال ١٢٪ وROI الحالي للقسم ٢٠٪. ماذا يفعل المدير المقاس بالـROI؟',
  'opts':['يقبل لأن العائد أعلى من تكلفة رأس المال','يرفض لأن نسبته تنخفض','يقبل لأن RI يزيد','لا يستطيع التحديد'],'a':1,
  'why':'المدير المقاس بالـROI يرفض المشروع لأن النسبة تنخفض من ٢٠٪ إلى ١٩٫٤٪، مع أن القرار يضر بالشركة لأن العائد أعلى من تكلفة رأس المال.'},
 {'q':'ما RI الحالي إذا كان الربح ٢٠٠٬٠٠٠ والأصول ١٬٠٠٠٬٠٠٠ وتكلفة رأس المال ١٢٪؟',
  'opts':['٨٠٬٠٠٠','١٢٠٬٠٠٠','٢٠٠٬٠٠٠','٤٠٬٠٠٠'],'a':0,
  'why':'٢٠٠٬٠٠٠ − (١٢٪ × ١٬٠٠٠٬٠٠٠ = ١٢٠٬٠٠٠) = ٨٠٬٠٠٠، وبعد المشروع يصبح ١٠٤٬٠٠٠ فيقبله المدير.'},
 {'q':'ما أكبر عيب في الدخل المتبقي كمقياس أداء؟',
  'opts':['لا يأخذ تكلفة رأس المال','مبلغ مطلق يصعّب المقارنة بين أقسام مختلفة الحجم','يشجع رفض المشروعات الجيدة','لا يمكن حسابه'],'a':1,
  'why':'RI مبلغ لا نسبة، فقسم كبير قد يظهر RI أعلى مع كفاءة أقل. لذلك تُستخدم ROI للمقارنة وRI للقرار الاستثماري.'},
 {'q':'EVA = NOPAT − (WACC × رأس المال). إذا كان NOPAT ١٦٠٬٠٠٠ وWACC ١٢٪ ورأس المال ١٬٠٠٠٬٠٠٠، فما EVA؟',
  'opts':['٤٠٬٠٠٠','١٦٠٬٠٠٠','١٢٠٬٠٠٠','٢٨٠٬٠٠٠'],'a':0,
  'why':'١٦٠٬٠٠٠ − ١٢٠٬٠٠٠ = ٤٠٬٠٠٠، أي أن القسم يخلق قيمة بعد تغطية تكلفة رأس المال.'},
 {'q':'أي مؤشر يُعد متقدمًا (leading)؟',
  'opts':['الربح التشغيلي','نسبة العيوب وزمن الدورة','العائد على الأصول','التدفق النقدي'],'a':1,
  'why':'نسبة العيوب وزمن الدورة مؤشرات تشغيلية تتنبأ بالنتيجة المالية، بينما الربح والعائد والتدفق النقدي نتائج متأخرة.'},
 {'q':'في بطاقة الأداء المتوازن، ما العلاقة بين المنظورات؟',
  'opts':['مؤشرات مستقلة تُجمع معًا','علاقة سببية من التعلم والنمو إلى العمليات فالعميل فالمالي','ترتيب أبجدي','كل منظور يُقاس شهريًا فقط'],'a':1,
  'why':'البطاقة فرضية سببية: تحسين التعلم يقود لتحسين العمليات، وهو يقود لرضا العميل، وهو يقود للنتيجة المالية.'},
 {'q':'لماذا ترتفع ROI أحيانًا مع تقادم الأصول؟',
  'opts':['لأن الربح يزيد','لأن القيمة الدفترية تتناقص بالإهلاك','لأن المبيعات تزيد','لأن تكلفة رأس المال تنخفض'],'a':1,
  'why':'الأصول المستثمرة بالقيمة الدفترية تتناقص مع الإهلاك، فيرتفع العائد حسابيًا دون تحسن حقيقي، وهو أثر يجب مراعاته عند المقارنة.'},
]

ar['essay'] = [
 {'q':'اشرح ROI وتحليله إلى هامش ودوران، وعيبه السلوكي، وكيف يعالجه الدخل المتبقي.',
  'a':['ROI = الربح التشغيلي ÷ الأصول المستثمرة، ويُفكك إلى هامش (ربح ÷ مبيعات) × دوران (مبيعات ÷ أصول)، فيوضح مساري التحسين: الهامش عبر السعر والتكلفة، والدوران عبر إدارة الأصول.',
      'عيبه أنه نسبة: مدير يحقق ٢٠٪ يرفض مشروعًا بـ١٨٪ مع أن تكلفة رأس المال ١٢٪، فيحمي نسبته ويضر بالشركة.',
      'الدخل المتبقي يعالج ذلك لأنه مبلغ: RI = الربح − (تكلفة رأس المال × الأصول)، فأي مشروع عائده أعلى من تكلفة رأس المال يزيد RI فيُقبل.']},
 {'q':'باستخدام أرقام قسم التوزيع، احسب ROI وRI قبل المشروع وبعده، وبيّن القرار في كل مقياس.',
  'a':['قبل: ROI = ٢٠٠٬٠٠٠ ÷ ١٬٠٠٠٬٠٠٠ = ٢٠٪، وRI = ٢٠٠٬٠٠٠ − ١٢٠٬٠٠٠ = ٨٠٬٠٠٠.',
      'بعد: ROI = ٢٧٢٬٠٠٠ ÷ ١٬٤٠٠٬٠٠٠ = ١٩٫٤٪، وRI = ٢٧٢٬٠٠٠ − ١٦٨٬٠٠٠ = ١٠٤٬٠٠٠.',
      'بمقياس ROI يرفض المدير المشروع لأن النسبة تنخفض، وبمقياس RI يقبله لأن الدخل المتبقي يزيد ٢٤٬٠٠٠، وهو القرار الصحيح للشركة لأن عائد المشروع ١٨٪ أعلى من ١٢٪.']},
 {'q':'اشرح بطاقة الأداء المتوازن وكيف تُستخدم لتوجيه الأداء بدل مطاردة رقم مالي واحد.',
  'a':['البطاقة أربعة منظورات: التعلم والنمو، العمليات الداخلية، العميل، والمالي، مرتبطة بعلاقة سببية من الأسفل إلى الأعلى.',
      'المؤشرات المتقدمة مثل ساعات التدريب ونسبة العيوب ومعدل الاحتفاظ تتنبأ بالنتيجة المالية، فتسمح بتصحيح المسار قبل ظهور الأثر في الربح.',
      'وتكشف التعارض بين المنظورات: خفض التدريب يحسّن المالية هذا العام ويضر بالعمليات والعملاء لاحقًا، وهو تعارض يجب أن تراه الإدارة قبل اختياره.']},
]

ar['summary'] = [
 {'type':'ul','items':[
   'ROI يقيس العائد على الأصول ويُفكك إلى هامش ودوران.',
   'عيبه السلوكي أنه يشجع رفض مشروعات مربحة تخفض النسبة.',
   'RI = الربح − تكلفة رأس المال، ويحل مشكلة القرار الاستثماري.',
   'RI مبلغ لا نسبة، فيصعّب المقارنة بين الأقسام.',
   'EVA تعمل بعد الضريبة وبعد تكلفة رأس المال وتقيس خلق القيمة.',
   'القيمة الدفترية تتناقص بالإهلاك فترفع ROI مع التقادم.',
   'المؤشرات المتقدمة تتنبأ والمتأخرة تصف.',
   'بطاقة الأداء علاقة سببية بين أربعة منظورات.']},
]

ar['formulas'] = [
 {'n':'العائد على الاستثمار','f':'الربح التشغيلي ÷ الأصول المستثمرة','note':'يُفكك إلى هامش × دوران'},
 {'n':'هامش الربح','f':'الربح التشغيلي ÷ المبيعات','note':'مسار السعر والتكلفة'},
 {'n':'دوران الأصول','f':'المبيعات ÷ الأصول المستثمرة','note':'مسار إدارة الأصول'},
 {'n':'الدخل المتبقي','f':'الربح التشغيلي − (تكلفة رأس المال × الأصول)','note':'مبلغ لا نسبة'},
 {'n':'القيمة الاقتصادية المضافة','f':'NOPAT − (WACC × رأس المال المستثمر)','note':'بعد الضريبة وتكلفة رأس المال'},
 {'n':'عائد المشروع','f':'الربح الإضافي ÷ الاستثمار الإضافي','note':'يُقارن بتكلفة رأس المال'},
 {'n':'معدل الاحتفاظ بالعملاء','f':'(عملاء نهاية الفترة − الجدد) ÷ عملاء بداية الفترة','note':'مؤشر متقدم'},
]

# ---------- English ----------
en = {}
en['title'] = 'Performance Measures: ROI, RI, KPIs and the Balanced Scorecard'
en['sub'] = 'Part 1 · Section C — return on investment and its margin and turnover drivers, residual income, why the manager’s decision differs between them, and KPIs with the balanced scorecard, with a numeric investment decision.'
en['tree'] = [
 {'t':'Return on investment','kids':['ROI = operating profit ÷ assets employed','ROI = margin × asset turnover','Encourages rejecting good projects']},
 {'t':'Residual income','kids':['RI = profit − (cost of capital × assets)','Aligned with company goals','Hard to compare divisions']},
 {'t':'Economic value added','kids':['NOPAT − (WACC × capital employed)','Capital adjustments']},
 {'t':'KPIs','kids':['Financial and non-financial','Leading and lagging','Measurable and influenceable']},
 {'t':'Balanced scorecard','kids':['Financial perspective','Customer perspective','Internal process perspective','Learning and growth perspective']},
]
e1 = [
 {'type':'p','t':'Performance is not one number. Profit alone says how much the company earned but not how much capital it used. Sales alone say how much was sold but not at what margin. Management therefore needs measures that combine result with resources, and non-financial measures that anticipate the result before it appears.'},
 {'type':'p','t':'Three financial measures govern the topic: return on investment (ROI), residual income (RI) and economic value added (EVA). All three answer one question — does the return justify the capital used — and differ in how they answer it and how they shape a manager’s behaviour.'},
 {'type':'p','t':'Then come the non-financial measures: customer satisfaction, retention, cycle time, defect rates, staff turnover. These are leading measures that signal the financial result before it happens, which is why the balanced scorecard combines them with financial measures rather than replacing them.'},
 {'type':'note','t':'A rule for the chapter: every measure has a behavioural flaw. ROI encourages rejecting projects that dilute the ratio, RI fixes that but makes comparison across different sizes hard, and EVA is closer to economics but needs adjustments. A good measure is one whose flaw you know and bound.'},
]
e2 = [
 {'type':'h','t':'1) Return on investment'},
 {'type':'p','t':'ROI = operating profit ÷ assets employed, and it splits into margin (profit ÷ sales) × asset turnover (sales ÷ assets). The split shows that improvement comes from margin, turnover or both, each a different management action: price and cost for margin, inventory and receivables reduction or better asset utilisation for turnover.'},
 {'type':'p','t':'Its behavioural flaw is well known: a manager at 20% rejects a project returning 18% because accepting it lowers the ratio, even though the project beats the cost of capital and would benefit the company. This is the classic goal congruence problem, caused by ROI being a ratio rather than an amount.'},
 {'type':'p','t':'The asset base matters: book value, present value of cash flows or market value each change the answer. Book value falls with depreciation, so ROI rises as assets age, an effect to watch when comparing divisions of different asset ages.'},
 {'type':'h','t':'2) Residual income'},
 {'type':'p','t':'RI = operating profit − (cost of capital × assets employed). The idea is to charge the division for the funds it uses, leaving an amount that represents value added after covering the cost of capital. Any project earning above the cost of capital increases RI, so the manager accepts it even if ROI falls.'},
 {'type':'p','t':'Its weakness is that RI is an absolute amount: a large division earning 100,000 may be less efficient than a small one earning 40,000. ROI is therefore used for comparison and RI for investment decisions, or RI is read alongside capital employed.'},
 {'type':'h','t':'3) Economic value added'},
 {'type':'p','t':'EVA = NOPAT − (WACC × capital employed). It is closer to economic logic because it works on after-tax profit and on economic capital after adjustments such as capitalising research and development and adding off-balance-sheet obligations. It is used for divisional evaluation and for linking management rewards.'},
 {'type':'h','t':'4) KPIs'},
 {'type':'p','t':'A good KPI is measurable, influenceable by the manager, linked to strategy and hard to game. Lagging indicators (profit, margin, cash flow) report what happened; leading indicators (satisfaction, turnover, defect rates, cycle time) anticipate what will. Relying on lagging measures alone is managing by effect rather than by cause.'},
 {'type':'h','t':'5) The balanced scorecard'},
 {'type':'p','t':'Four perspectives in a cause-and-effect chain: learning and growth (training, turnover, staff satisfaction) drives internal process improvement (quality, cycle time), which drives customer outcomes (retention, share), which drives financial results (margin, growth, return). The scorecard is not a list of measures but a hypothesis: if training improves, quality improves, then customer satisfaction, then profit.'},
 {'type':'p','t':'Its value is that it prevents managing on financial numbers alone and exposes conflicts between perspectives: cutting training improves this year’s financials and damages processes and customers in later years. That conflict should be seen before it is chosen.'},
 {'type':'h','t':'6) Choosing the measure in practice'},
 {'type':'p','t':'No single measure fits every unit: a cost centre is measured on a flexible budget, a profit centre on margin, an investment centre on ROI or RI, and a strategic business unit on the balanced scorecard. The common error is using ROI to judge a production manager who does not control assets, or using a single non-financial measure to build a financial reward.'},
]
e3 = [
 {'type':'h','t':'Disclosure and presentation'},
 {'type':'p','t':'Performance measures are internal, but some appear in disclosure: the non-financial measures a company uses in its management report, segment profitability and returns on assets in financial analysis. When a reward is tied to a measure, the measure must be precisely defined and consistently applied, or it becomes a target to game.'},
 {'type':'h','t':'How a management accountant uses it'},
 {'type':'p','t':'Split ROI into margin and turnover to point to the right decision, use RI or EVA for investment decisions because a ratio distorts them, build a scorecard with four causally linked perspectives rather than a list, and test every measure with two questions: does it measure what matters, and can the manager influence it?'},
 {'type':'h','t':'Application errors'},
 {'type':'p','t':'Rejecting a profitable project because ROI falls, using RI to compare divisions of different size, ignoring the depreciation effect on book value, building a scorecard from unrelated indicators, using only lagging measures, and rewarding a measure the manager cannot influence.'},
]
e4 = [
 {'type':'p','t':'The distribution division: operating profit 200,000, sales 2,000,000, assets employed 1,000,000, cost of capital 12%. A new project needs 400,000 and earns 72,000 of operating profit a year.'},
 {'type':'h','t':'Step 1 — Current ROI and its drivers'},
 {'type':'calc','title':'ROI = profit ÷ assets','lines':[
   ['Current ROI = 200,000 ÷ 1,000,000','20%'],
   ['Margin = 200,000 ÷ 2,000,000','10%'],
   ['Asset turnover = 2,000,000 ÷ 1,000,000','2.0 times'],
   ['Check: 10% × 2.0','20%']]},
 {'type':'h','t':'Step 2 — The manager’s decision under ROI'},
 {'type':'calc','title':'After the project','lines':[
   ['New profit = 200,000 + 72,000','272,000'],
   ['New assets = 1,000,000 + 400,000','1,400,000'],
   ['ROI after the project','19.4%'],
   ['Project return alone = 72,000 ÷ 400,000','18%']]},
 {'type':'p','t':'The manager rejects because ROI falls from 20% to 19.4%, although the project returns 18% against a 12% cost of capital. The decision harms the company and protects the ratio — the behavioural flaw of ROI in its purest form.'},
 {'type':'h','t':'Step 3 — The same decision under residual income'},
 {'type':'calc','title':'RI = profit − (12% × assets)','lines':[
   ['Current RI = 200,000 − 120,000','80,000'],
   ['RI after = 272,000 − (12% × 1,400,000 = 168,000)','104,000'],
   ['Increase in RI','24,000']]},
 {'type':'p','t':'Under RI the manager accepts because residual income rises by 24,000, which is the right decision for the company. The difference is behavioural as much as arithmetic: ROI protects the ratio, RI protects value.'},
 {'type':'h','t':'Step 4 — Economic value added'},
 {'type':'calc','title':'EVA = NOPAT − (WACC × capital)','lines':[
   ['NOPAT after 20% tax = 200,000 × 0.8','160,000'],
   ['Capital charge = 12% × 1,000,000','120,000'],['EVA','40,000']]},
 {'type':'p','t':'Positive EVA means the division creates value after covering the cost of capital. A negative EVA with positive accounting profit is the case that profit alone cannot reveal.'},
 {'type':'h','t':'Step 5 — A scorecard for the division'},
 {'type':'table','title':'Causally linked measures','head':['Perspective','Measure','Target','Link'],'rows':[
   ['Learning and growth','Training hours per employee','40 hours','Raises execution quality'],
   ['Internal process','Defect rate','Below 1%','Cuts cost and returns'],
   ['Customer','Customer retention','90%','Raises recurring revenue'],
   ['Financial','Operating margin','12%','Result of the three above']]},
 {'type':'note','t':'The 12% financial target is not demanded directly; it is derived from improving training, quality and retention. The scorecard turns the financial target into an executable path rather than a number to chase at year end.'},
]
e5 = [
 {'type':'h','t':'Memory points'},
 {'type':'ul','items':['ROI = profit ÷ assets = margin × turnover.','ROI encourages rejecting projects above the cost of capital but below current ROI.','RI = profit − (cost of capital × assets) and fixes the decision problem.','RI is an amount, not a ratio, so cross-division comparison is harder.','EVA = NOPAT − (WACC × capital employed).','Book value falls with depreciation and lifts ROI as assets age.','Leading indicators anticipate; lagging indicators describe.','The scorecard is a causal chain across four perspectives.']},
 {'type':'h','t':'Common mistakes'},
 {'type':'ul','items':['Judging a project on ROI alone.','Comparing divisions by RI without size.','Ignoring the depreciation effect on book value.','Using ROI to judge a manager who does not control assets.','Building a scorecard from unrelated measures.','Relying on financial measures only.','Rewarding a measure the manager cannot influence.','Confusing NOPAT with accounting profit in EVA.']},
]
en['summary'] = [
 {'type':'ul','items':[
   'ROI measures return on assets and splits into margin and turnover.',
   'Its flaw is encouraging rejection of profitable projects that dilute the ratio.',
   'RI = profit − cost of capital, and it fixes the investment decision.',
   'RI is an amount rather than a ratio, which complicates comparison.',
   'EVA works after tax and after the cost of capital and measures value creation.',
   'Book value falls with depreciation and lifts ROI as assets age.',
   'Leading indicators anticipate and lagging indicators describe.',
   'The scorecard is a causal chain across four perspectives.']},
]
en['mcq'] = [
 {'q':'Operating profit 200,000, assets 1,000,000 and sales 2,000,000. ROI is:',
  'opts':['10%','20%','2.0','5%'],'a':1,
  'why':'200,000 ÷ 1,000,000 = 20%, which is also a 10% margin times 2.0 asset turnover.'},
 {'q':'A project returns 18%, the cost of capital is 12% and the division’s current ROI is 20%. A manager measured on ROI will:',
  'opts':['Accept because the return beats the cost of capital','Reject because the ratio falls','Accept because RI rises','Be unable to decide'],'a':1,
  'why':'The ROI manager rejects because the ratio falls from 20% to 19.4%, although the decision harms the company since the return beats the cost of capital.'},
 {'q':'With profit of 200,000, assets of 1,000,000 and a 12% cost of capital, RI is:',
  'opts':['80,000','120,000','200,000','40,000'],'a':0,
  'why':'200,000 − (12% × 1,000,000 = 120,000) = 80,000, rising to 104,000 after the project, which is why the manager accepts.'},
 {'q':'The main weakness of residual income is that it:',
  'opts':['Ignores the cost of capital','Is an absolute amount, making comparison across sizes hard','Encourages rejecting good projects','Cannot be computed'],'a':1,
  'why':'RI is an amount rather than a ratio, so a large division can show a higher RI with lower efficiency; ROI is used for comparison.'},
 {'q':'NOPAT is 160,000, WACC 12% and capital 1,000,000. EVA is:',
  'opts':['40,000','160,000','120,000','280,000'],'a':0,
  'why':'160,000 − 120,000 = 40,000, meaning the division creates value after covering its capital charge.'},
 {'q':'Which is a leading indicator?',
  'opts':['Operating profit','Defect rate and cycle time','Return on assets','Cash flow'],'a':1,
  'why':'Defect rate and cycle time are operational measures that anticipate the financial result, while profit, return and cash flow are lagging.'},
 {'q':'In the balanced scorecard the perspectives are related by:',
  'opts':['Independent measures added together','A causal chain from learning and growth to processes, customers and financials','Alphabetical order','Monthly reporting only'],'a':1,
  'why':'The scorecard is a causal hypothesis: better learning improves processes, which improves customer outcomes, which improves financial results.'},
 {'q':'Why can ROI rise as assets age?',
  'opts':['Because profit rises','Because book value falls with depreciation','Because sales rise','Because the cost of capital falls'],'a':1,
  'why':'Assets measured at book value fall with depreciation, so the ratio rises without any real improvement, an effect to consider when comparing divisions.'},
]
en['essay'] = [
 {'q':'Explain ROI and its split into margin and turnover, its behavioural flaw, and how residual income addresses it.',
  'a':['ROI = operating profit ÷ assets employed, split into margin × turnover, which shows the two routes to improvement: price and cost, or asset utilisation.',
      'Its flaw is that it is a ratio: a manager at 20% rejects an 18% project even though the cost of capital is 12%, protecting the ratio and harming the company.',
      'Residual income fixes it because it is an amount: RI = profit − (cost of capital × assets), so any project above the cost of capital raises RI and is accepted.']},
 {'q':'Using the distribution division data, compute ROI and RI before and after the project and state the decision under each.',
  'a':['Before: ROI = 200,000 ÷ 1,000,000 = 20% and RI = 200,000 − 120,000 = 80,000.',
      'After: ROI = 272,000 ÷ 1,400,000 = 19.4% and RI = 272,000 − 168,000 = 104,000.',
      'Under ROI the manager rejects because the ratio falls; under RI the manager accepts because RI rises 24,000, which is right for the company since the project returns 18% against 12%.']},
 {'q':'Explain the balanced scorecard and how it guides performance instead of chasing a single financial number.',
  'a':['The scorecard has four perspectives — learning and growth, internal process, customer and financial — linked in a causal chain.',
      'Leading measures such as training hours, defect rates and retention anticipate the financial result and allow course correction before it appears in profit.',
      'It exposes conflicts between perspectives: cutting training improves this year’s financials and harms processes and customers later, a conflict management should see before choosing.']},
]
en['formulas'] = [
 {'n':'Return on investment','f':'Operating profit ÷ assets employed','note':'Split into margin × turnover'},
 {'n':'Profit margin','f':'Operating profit ÷ sales','note':'Price and cost route'},
 {'n':'Asset turnover','f':'Sales ÷ assets employed','note':'Asset management route'},
 {'n':'Residual income','f':'Operating profit − (cost of capital × assets)','note':'An amount, not a ratio'},
 {'n':'Economic value added','f':'NOPAT − (WACC × capital employed)','note':'After tax and capital charge'},
 {'n':'Project return','f':'Incremental profit ÷ incremental investment','note':'Compared with the cost of capital'},
 {'n':'Customer retention','f':'(Closing customers − new) ÷ opening customers','note':'Leading indicator'},
]

data = {
 'slug':'p1-11',
 'crumb_ar':'الجزء الأول · القسم ج · الموضوع ١١',
 'crumb_en':'Part 1 · Section C · Topic 11',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p1-11.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
