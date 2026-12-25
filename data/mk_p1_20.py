# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'حوكمة البيانات وجودتها'
ar['sub'] = 'الجزء الأول · القسم و — البيانات كأصل، والأدوار من المالك إلى المشرف، وأبعاد جودة البيانات وقياسها، والبيانات الرئيسية ومخزن البيانات، ودورة حياة البيانات وضوابطها، مع أمثلة رقمية لتكلفة رداءة البيانات ولوحة قياس الجودة.'

ar['tree'] = [
 {'t':'البيانات كأصل','kids':[
   'لها مالك ومسؤول ومدة حياة','تُدار بقرار لا بالصدفة',
   'قيمتها في استخدامها لا في تخزينها']},
 {'t':'الأدوار','kids':[
   'مالك البيانات يقر السياسة','المشرف ينفذها يوميًا',
   'لجنة حوكمة تعالج التعارض','مستخدمون بصلاحيات محددة']},
 {'t':'جودة البيانات','kids':[
   'اكتمال ودقة وتوقيت واتساق وتميز','تُقاس بنسب لا بالانطباع',
   'تكلفة الخطأ تتضاعف مع انتشاره']},
 {'t':'البيانات الرئيسية','kids':[
   'عميل ومورد وصنف وحساب','مصدر واحد ومعرّف واحد',
   'إزالة التكرار قبل التحليل']},
 {'t':'دورة الحياة والضوابط','kids':[
   'إنشاء وتخزين واستخدام وأرشفة وإتلاف','قاموس بيانات وتوثيق المعنى',
   'ضوابط على الإدخال والتغيير والتكامل']},
]

s1 = [
 {'type':'p','t':'حوكمة البيانات هي من يملك البيانات ومن يقر قواعدها ومن يجيب عن جودتها. وهي لا تُشترى ببرنامج، لأن المشكلة ليست في التخزين بل في الاتفاق: من يعرّف العميل؟ ومن يقرر أي نسخة صحيحة عندما تختلف نسختان؟ ومن يوقف تقريرًا مبنيًا على بيانات خاطئة؟'},
 {'type':'p','t':'الفكرة التي يقوم عليها الفصل: البيانات أصل مثل المخزون والآلات، ولها مالك ومسؤول ومدة حياة وتكلفة صيانة. والأصل الذي لا مالك له لا يُصان، والبيانات التي لا مالك لها تُكرر وتتقادم وتتناقض، ثم يُبنى عليها قرار يُنسب إلى الإدارة بينما العيب في المصدر.'},
 {'type':'p','t':'والجودة هنا ليست كمالًا بل قرارًا اقتصاديًا: تحسين الدقة من ٩٥٪ إلى ٩٨٪ له تكلفة، وفائدته في قرارات أقل خطأً. ولذلك تُقاس الجودة بأبعاد محددة وتُربط بتكلفة الخطأ، ويُصرف التحسين حيث يظهر أثره في القرار لا حيث يسهل قياسه.'},
 {'type':'note','t':'القاعدة الحاكمة: لا تقرير بلا تعريف موثق. كل رقم في تقرير إداري يجب أن يُجاب عن ثلاثة أسئلة: من مصدره، وما تعريفه الدقيق، ومن المسؤول عن صحته. الرقم الذي لا يُجاب عنه لا يُناقش في اجتماع.'},
]

s2 = [
 {'type':'h','t':'١) البيانات كأصل وأدوار الحوكمة'},
 {'type':'p','t':'الأدوار أربعة. مالك البيانات: مدير تنفيذي مسؤول عن نطاق بيانات معين كالمبيعات أو الموردين، يقر التعريفات وسياسة الجودة والصلاحيات. مشرف البيانات: يعمل يوميًا على التصحيح والمطابقة والتوثيق. لجنة حوكمة: تعالج التعارض بين الإدارات وتقر القرار النهائي في تعريف مشترك. والمستخدمون: يصلون إلى ما يحتاجونه فقط وبصلاحية موثقة.'},
 {'type':'p','t':'وأهم ما تنتجه الحوكمة ثلاثة مستندات: قاموس البيانات الذي يعرّف كل حقل بمعناه ومصدره وقواعده، ومصفوفة الصلاحيات التي تحدد من يقرأ ومن يكتب، وسياسة دورة الحياة التي تحدد مدة الاحتفاظ وطريقة الإتلاف. المستندات الثلاثة هي الفرق بين حوكمة مكتوبة وحوكمة مُعلنة.'},
 {'type':'h','t':'٢) أبعاد جودة البيانات'},
 {'type':'table','title':'أبعاد الجودة ومقياسها','head':['البعد','المعنى','مثال على القياس'],
  'rows':[['الاكتمال','لا حقول جوهرية فارغة','نسبة السجلات التي بها رقم ضريبي'],
          ['الدقة','القيمة تطابق الواقع','عينة مطابقة مع العميل'],
          ['التوقيت','البيانات متاحة حين يحتاجها القرار','تأخر تحديث المخزون بالساعات'],
          ['الاتساق','الرقم نفسه في نظامين','مطابقة أرصدة العملاء بين الأنظمة'],
          ['التميز','لا تكرار','نسبة العملاء المكررين'],
          ['الصلاحية','القيمة داخل النطاق المسموح','تاريخ غير مستقبلي أو كود غير موجود']]},
 {'type':'p','t':'والقياس هو ما يحوّل الجودة من شكوى إلى رقم: نسبة الاكتمال، ونسبة الدقة في عينة، وزمن التأخر، وعدد التعارضات، ونسبة التكرار. ولوحة القياس تُعرض على مالك البيانات دوريًا، لأن الجودة تتحسن عندما تصبح مرئية لمن يملك قرارها.'},
 {'type':'h','t':'٣) البيانات الرئيسية ومخزن البيانات'},
 {'type':'p','t':'البيانات الرئيسية هي الكيانات المشتركة بين الأنظمة: العميل، والمورد، والصنف، والحساب، والموظف. وهي أكثر مصادر الخطأ لأنها تُنشأ في أكثر من نظام بمعرّفات مختلفة، فتصبح نفس الشركة ثلاثة عملاء بثلاثة أرصدة. والحل ليس تنظيف الملفات دوريًا فقط، بل مصدر واحد ومعرّف واحد وقاعدة إنشاء موحدة.'},
 {'type':'p','t':'ومخزن البيانات يجمع البيانات من الأنظمة التشغيلية للتحليل، ويُنقل إليها بتحويل واستخراج مجدول. وقيمته في أنه يفصل التحليل عن النظام التشغيلي فلا يبطئه، وخطرُه في أنه يجمّد الخطأ: خطأ في المصدر يتكرر في المخزن ويظهر في كل تقرير لاحق، ويصبح تصحيحه أصعب لأن أحدًا لا يعرف من أين جاء.'},
 {'type':'p','t':'ومع البيانات الكبيرة تزيد الحاجة إلى الحوكمة لا تقل: حجم أكبر وسرعة وصول وتنوع مصادر يعني أن الخطأ ينتشر أسرع وأن التحقق اليدوي يصبح مستحيلًا، فلا بديل عن ضوابط آلية على الإدخال والتكامل والمعنى.'},
 {'type':'h','t':'٤) دورة حياة البيانات وضوابطها'},
 {'type':'p','t':'الدورة خمس مراحل: الإنشاء، والتخزين، والاستخدام، والأرشفة، والإتلاف. ولكل مرحلة ضابط: الإنشاء بقواعد إدخال وتحقق، والتخزين بتصنيف وصلاحيات ونسخ، والاستخدام بحدود الغرض ومن يستطيع التصدير، والأرشفة بمدة وسياسة وصول، والإتلاف بطريقة تمنع الاسترجاع.'},
 {'type':'p','t':'وضوابط الجودة الفعالة تقع عند نقطة الإدخال لا في نهاية التقارير: قائمة قيم مغلقة بدل حقل حر، وتحقق من الكود المرجعي، ومنع التكرار بمعرّف وطني أو رقم ضريبي، وإلزام حقول جوهرية، وتصريح قبل تغيير بيانات رئيسية. وكل ضابط في النهاية يكلف أكثر ويصحح أقل، لأن الخطأ يكون قد انتشر في تقارير وقرارات.'},
 {'type':'h','t':'٥) البيانات غير المهيكلة والمستندات'},
 {'type':'p','t':'لا تقتصر حوكمة البيانات على الجداول. العقود والفواتير الممسوحة والمراسلات والمستندات المرفقة بيانات أيضًا، وهي غالبًا بلا فهرس ولا سياسة احتفاظ، فتصبح قابلة للبحث بالصدفة لا بالتصميم. والضوابط العملية: فهرس موحد يحدد نوع المستند ومرتبطه بالمعاملة، وتسمية موحدة تمنع النسخ المتعددة، وصلاحية وصول بحسب التصنيف، ومدة احتفاظ واضحة، وربط المستند بالقيد الذي يستند إليه حتى يمكن تتبع أي رقم إلى دليله.'},
 {'type':'p','t':'والربط هو الفرق بين أرشيف ومصدر دليل. أرشيف يحفظ الملفات يجيب عن سؤال «هل عندنا نسخة؟»، ومصدر دليل يجيب عن سؤال «على أي مستند استند هذا القيد؟». والثاني هو ما يحتاجه المراجع وما تحتاجه المحكمة، والأول هو ما تنتجه معظم المنشآت.'},
]

s3 = [
 {'type':'p','t':'أثر جودة البيانات على القوائم مباشر في بنود التقدير: مخصص الديون المشكوك فيها مبني على أعمار العملاء، وتقييم المخزون مبني على حركة الأصناف، وتكلفة المنتج مبنية على استهلاك المواد. فإن كانت البيانات الرئيسية مكررة أو ناقصة، كان التقدير مبنيًا على أساس ضعيف ولو كانت طريقة الحساب صحيحة.'},
 {'type':'p','t':'وفي الإفصاح، يهم ذكر مصادر التقدير وافتراضاته، وأي تغيير في تعريف بند أو في طريقة تجميع البيانات. وحين تُبنى التقارير على بيانات من أنظمة متعددة، يهم ذكر كيف وُوفق بينها، لأن القارئ يفترض أن الرقم واحد وأن التعريف ثابت.'},
 {'type':'p','t':'وفي التطبيق الإداري، تُقاس الحوكمة بأثرها: نسبة السجلات المكررة، ونسبة الحقول الجوهرية المكتملة، وعدد التعارضات المفتوحة بين الأنظمة، وزمن معالجة طلب تصحيح بيانات، وعدد التقارير التي تُبنى يدويًا خارج النظام. والرقم الأخير هو الأصدق، لأنه يكشف كم من العمل ما زال يعتمد على اجتهاد فرد لا على بيانات موثوقة.'},
 {'type':'p','t':'وتكلفة الحوكمة ليست صفرًا: وقت المالكين، وأدوات الجودة، وجهود التوثيق، وتأخير إدخال بيانات جديدة بسبب التحقق. ولهذا تُخصص الحوكمة للأصول التي تُبنى عليها قرارات أو التزامات نظامية، ويُبسّط ما دون ذلك. الحوكمة الشاملة لكل حقل في المنشأة تُنتج بيروقراطية تُتجاوز بالعمل الموازي في ملفات شخصية، وهو أسوأ من غياب الحوكمة لأنه يخلق ثقة زائفة.'},
 {'type':'p','t':'ويُحذر من مؤشر مضلل: حجم البيانات المخزنة. كثرة البيانات لا تعني جودة ولا قيمة؛ بيانات كثيرة غير موثقة تزيد تكلفة الحوكمة وتخفض الثقة، والأصل أن يُحتفظ بما يُستخدم ويُوثق ما يُحتفظ به.'},
]

s4 = [
 {'type':'h','t':'المثال ١: تكلفة رداءة البيانات'},
 {'type':'p','t':'ملف عملاء ٥٠٬٠٠٠ سجل، ونسبة السجلات التي بها خطأ في حقل جوهري ٤٪. تكلفة تصحيح السجل عند الإدخال ٥، وعند الاستخدام في الفوترة ٥٠، وعند العميل بعد الشكوى ٥٠٠.'},
 {'type':'calc','title':'الحساب','lines':[
   ['عدد السجلات المعيبة = ٥٠٬٠٠٠ × ٤٪','٢٬٠٠٠ سجل'],
   ['التصحيح عند الإدخال = ٢٬٠٠٠ × ٥','١٠٬٠٠٠'],
   ['التصحيح عند الفوترة = ٢٬٠٠٠ × ٥٠','١٠٠٬٠٠٠'],
   ['التصحيح عند العميل = ٢٬٠٠٠ × ٥٠٠','١٬٠٠٠٬٠٠٠'],
   ['الفرق بين أول مرحلة وآخرها','١٠٠ ضعف']]},
 {'type':'p','t':'هذا هو ما يُسمى قاعدة ١ : ١٠ : ١٠٠: تكلفة الخطأ تتضاعف كلما تحرك بعيدًا عن نقطة إنشائه. ولذلك فإن الاستثمار في التحقق عند الإدخال أرخص بمرات من أي مشروع تنظيف لاحق، ومع ذلك يُموّل التنظيف عادةً لأنه مرئي ومشروع التنظيف يُقاس بنتيجته السريعة.'},
 {'type':'h','t':'المثال ٢: تكرار البيانات الرئيسية'},
 {'type':'p','t':'١٢٬٠٠٠ سجل عميل، منها ٨٪ مكرر. وتكلفة معالجة السجل المكرر سنويًا (فوترة مزدوجة، وشحن خاطئ، ووقت خدمة) ١٢٠. وتكلفة مشروع التوحيد ٩٠٬٠٠٠ لمرة واحدة، ثم ٢٤٬٠٠٠ سنويًا للمراقبة.'},
 {'type':'calc','title':'الحساب','lines':[
   ['السجلات المكررة = ١٢٬٠٠٠ × ٨٪','٩٦٠ سجلًا'],
   ['التكلفة السنوية الحالية = ٩٦٠ × ١٢٠','١١٥٬٢٠٠'],
   ['التكلفة السنوية بعد التوحيد (١٪ متبقٍ)','١١٬٥٢٠ + ٢٤٬٠٠٠ = ٣٥٬٥٢٠'],
   ['الوفر السنوي','٧٩٬٦٨٠'],
   ['فترة الاسترداد = ٩٠٬٠٠٠ ÷ ٧٩٬٦٨٠','١٫١٣ سنة']]},
 {'type':'p','t':'المشروع مبرر بسرعة، لكن الأهم أن جزءًا من التكلفة لا يظهر في الجدول: العميل الذي يصله فاتورتان يعتقد أن الشركة غير منظمة، وهذا أثر لا يُحسب في تكلفة معالجة السجل ولكنه يظهر في المبيعات لاحقًا.'},
 {'type':'h','t':'المثال ٣: لوحة قياس جودة'},
 {'type':'p','t':'أربعة أبعاد بأوزان مختلفة بحسب أثرها على القرار: الاكتمال ٣٠٪، والدقة ٤٠٪، والتوقيت ٢٠٪، والتميز ١٠٪. والنسب الحالية ٩٢٪ و٨٨٪ و٩٥٪ و٩٧٪.'},
 {'type':'calc','title':'الدرجة المرجحة','lines':[
   ['الاكتمال: ٩٢٪ × ٣٠٪','٢٧٫٦'],
   ['الدقة: ٨٨٪ × ٤٠٪','٣٥٫٢'],
   ['التوقيت: ٩٥٪ × ٢٠٪','١٩٫٠'],
   ['التميز: ٩٧٪ × ١٠٪','٩٫٧'],
   ['الدرجة الإجمالية','٩١٫٥٪']]},
 {'type':'p','t':'الرقم الإجمالي وحده لا يكفي: الدرجة ٩١٫٥٪ تبدو مقبولة، لكن الدقة ٨٨٪ هي البعد الأثقل وزنًا وهي الأضعف، فالتحسين يجب أن يبدأ بها. واللوحة تُقرأ بعدين: الدرجة الكلية للاتجاه، والبعد الأضعف بالقيمة المطلقة للتحسين.'},
]

s5 = [
 {'type':'ul','items':[
  'البيانات أصل له مالك ومسؤول ومدة حياة.',
  'الأدوار: مالك يقر، ومشرف ينفذ، ولجنة تحل التعارض، ومستخدم بصلاحية محددة.',
  'المستندات الثلاثة: قاموس البيانات، ومصفوفة الصلاحيات، وسياسة دورة الحياة.',
  'أبعاد الجودة: اكتمال، دقة، توقيت، اتساق، تميز، صلاحية.',
  'الجودة تُقاس بنسب لا بانطباع، وتُعرض على مالك البيانات.',
  'البيانات الرئيسية: مصدر واحد ومعرّف واحد وقاعدة إنشاء موحدة.',
  'مخزن البيانات يفصل التحليل عن التشغيل ويجمّد الخطأ إن كان المصدر خاطئًا.',
  'الضوابط تقع عند الإدخال لأن تكلفة الخطأ تتضاعف مع انتشاره.',
  'قاعدة ١ : ١٠ : ١٠٠ تفسر لماذا التنظيف اللاحق أغلى من التحقق المبكر.'],
 },
 {'type':'note','t':'خطأ شائع: مشروع تنظيف بيانات بدل حوكمة. التنظيف يعالج النتيجة مرة، ثم يعود الخطأ لأن قواعد الإدخال لم تتغير ولم يُحدد مالك. الصواب: ضابط عند المصدر أولًا، ثم تنظيف لمرة واحدة لتصفية القديم.'},
 {'type':'note','t':'خطأ شائع آخر: قياس جودة البيانات بعدد الأخطاء المكتشفة. انخفاضه قد يعني تحسنًا أو ضعف كشف؛ الصحيح قياس الأبعاد بنسب ومقارنتها بمصدر مستقل كعينة مطابقة مع العميل أو الجرد الفعلي.'},
]

ar['summary'] = [
 {'type':'ul','items':[
  'حوكمة البيانات قرار واتفاق لا برنامج.',
  'كل نطاق بيانات له مالك يقر التعريف والسياسة.',
  'قاموس البيانات يجعل للرقم معنى واحدًا لكل الإدارات.',
  'الجودة تُقاس بستة أبعاد، ولكل بعد مقياس ورقم.',
  'البيانات الرئيسية أخطر مصدر خطأ لأنها تُنشأ في أنظمة متعددة.',
  'مخزن البيانات يجمّد خطأ المصدر ويضخمه في التقارير.',
  'الضوابط عند الإدخال أرخص من التنظيف اللاحق بمرات.',
  'دورة الحياة خمس مراحل ولكل مرحلة ضابط.',
  'لوحة الجودة تُقرأ كاتجاه وبالبعد الأضعف الأثقل وزنًا.'],
 },
 {'type':'p','t':'الخلاصة: عيّن مالكًا لكل نطاق، ووثّق التعريف، ووحّد المعرّف، وضع الضابط عند الإدخال، وقِس الجودة بنسب تُعرض على من يملك قرارها.'},
]

ar['formulas'] = [
 {'n':'نسبة السجلات المعيبة','f':'السجلات المعيبة ÷ إجمالي السجلات','note':'أساس تقدير التكلفة'},
 {'n':'تكلفة رداءة البيانات','f':'عدد السجلات المعيبة × تكلفة التصحيح في مرحلتها','note':'تتضاعف مع التأخر'},
 {'n':'الدرجة المرجحة للجودة','f':'مجموع (نسبة كل بعد × وزنه)','note':'تُقرأ مع البعد الأضعف'},
 {'n':'نسبة التكرار','f':'السجلات المكررة ÷ إجمالي السجلات','note':'مؤشر البيانات الرئيسية'},
 {'n':'فترة استرداد مشروع التوحيد','f':'تكلفة المشروع ÷ الوفر السنوي','note':'يشمل تكلفة المراقبة'},
 {'n':'زمن تأخر البيانات','f':'وقت القرار − وقت تحديث المصدر','note':'بعد التوقيت'},
 {'n':'نسبة التقارير اليدوية','f':'التقارير المبنية خارج النظام ÷ إجمالي التقارير','note':'أصدق مؤشر على ضعف الثقة'},
]

ar['mcq'] = [
 {'q':'ما الدور الذي يقر تعريفات البيانات وسياسة جودتها في نطاق معين؟','opts':['مالك البيانات','مشرف البيانات','مستخدم التقرير','مزود البرنامج'],'a':0,'why':'المالك مدير مسؤول عن النطاق يقر التعريف والسياسة والصلاحيات.'},
 {'q':'٥٠٬٠٠٠ سجل ونسبة الخطأ ٤٪ وتكلفة التصحيح عند العميل ٥٠٠. ما التكلفة في هذه المرحلة؟','opts':['١٬٠٠٠٬٠٠٠','١٠٠٬٠٠٠','١٠٬٠٠٠','٥٠٠٬٠٠٠'],'a':0,'why':'٥٠٬٠٠٠ × ٤٪ = ٢٬٠٠٠ سجل × ٥٠٠ = ١٬٠٠٠٬٠٠٠.'},
 {'q':'ماذا تعني قاعدة ١ : ١٠ : ١٠٠؟','opts':['تكلفة الخطأ تتضاعف كلما تحرك بعيدًا عن نقطة إنشائه','تكلفة البيانات تنخفض مع الوقت','كل خطأ يتكرر ١٠٠ مرة','١٠٠٪ من الأخطاء تُكتشف'],'a':0,'why':'التحقق عند الإدخال أرخص بمرات من التصحيح عند العميل.'},
 {'q':'أي بند يتأثر مباشرة بجودة بيانات العملاء؟','opts':['مخصص الديون المشكوك فيها','الإيراد النقدي فقط','رأس المال المدفوع','الاحتياطي النظامي'],'a':0,'why':'أعمار العملاء وأرصدتهم أساس تقدير المخصص، وسوء البيانات يُضعف التقدير.'},
 {'q':'لماذا تُعد البيانات الرئيسية أخطر مصادر الخطأ؟','opts':['لأنها تُنشأ في أنظمة متعددة بمعرّفات مختلفة','لأنها لا تُخزن','لأنها تُحذف دوريًا','لأنها لا تدخل التقارير'],'a':0,'why':'تعدد المصادر والمعرّفات يُنتج نسخًا متعارضة لنفس الكيان.'},
 {'q':'أين توضع ضوابط الجودة الأكثر فعالية؟','opts':['عند نقطة الإدخال','في تقرير نهاية الشهر','في المراجعة الخارجية','في أرشيف البيانات'],'a':0,'why':'كلما تأخر الكشف انتشر الخطأ وارتفعت تكلفته.'},
 {'q':'١٢٬٠٠٠ سجل و٨٪ مكرر وتكلفة السجل المكرر ١٢٠ سنويًا. ما التكلفة السنوية؟','opts':['١١٥٬٢٠٠','٩٦٬٠٠٠','١٢٠٬٠٠٠','١٤٤٬٠٠٠'],'a':0,'why':'١٢٬٠٠٠ × ٨٪ = ٩٦٠ سجلًا × ١٢٠ = ١١٥٬٢٠٠.'},
 {'q':'لماذا يزيد مخزن البيانات من أثر خطأ المصدر؟','opts':['لأنه يكرر الخطأ في كل تقرير لاحق ويصعب تتبعه','لأنه يحذف البيانات الأصلية','لأنه يمنع الوصول','لأنه يبطئ النظام التشغيلي'],'a':0,'why':'المخزن يجمع وينسخ، فالخطأ ينتشر في التحليلات ويصعب رده إلى مصدره.'},
]

ar['essay'] = [
 {'q':'اشرح أدوار حوكمة البيانات والمستندات التي تنتجها.','a':[
   'المالك: مدير مسؤول عن نطاق بيانات يقر التعريفات وسياسة الجودة والصلاحيات.',
   'المشرف: ينفذ التصحيح والمطابقة والتوثيق يوميًا.',
   'لجنة الحوكمة: تحل التعارض بين الإدارات وتقر التعريف المشترك.',
   'المستخدمون: وصول بصلاحية موثقة، والمستندات هي قاموس البيانات ومصفوفة الصلاحيات وسياسة دورة الحياة.']},
 {'q':'كيف تُقاس جودة البيانات، وكيف تُربط بتكلفة الخطأ؟','a':[
   'تُقاس بستة أبعاد: الاكتمال والدقة والتوقيت والاتساق والتميز والصلاحية، ولكل بعد نسبة.',
   'تُجمع في لوحة مرجحة بأوزان تعكس أثر البعد على القرار، وتُقرأ كاتجاه وبالبعد الأضعف الأثقل وزنًا.',
   'تكلفة الخطأ = عدد السجلات المعيبة × تكلفة التصحيح في مرحلتها، وتتضاعف كلما تأخر الكشف.',
   'المقارنة بين تكلفة التحقق عند الإدخال وتكلفة التصحيح اللاحق هي ما يبرر الاستثمار في الجودة.']},
 {'q':'ما ضوابط دورة حياة البيانات من الإنشاء إلى الإتلاف؟','a':[
   'الإنشاء: قوائم قيم مغلقة، تحقق من الكود المرجعي، منع التكرار بمعرّف واحد، وإلزام الحقول الجوهرية.',
   'التخزين: تصنيف البيانات وصلاحيات ونسخ احتياطي مختبر.',
   'الاستخدام: حدود الغرض ومن يستطيع التصدير، ومراقبة الوصول.',
   'الأرشفة والإتلاف: مدة احتفاظ محددة، وسياسة وصول للأرشيف، وإتلاف يمنع الاسترجاع.']},
]

en = {}
en['title'] = 'Data Governance and Data Quality'
en['sub'] = 'Part 1 · Section F — data as an asset, the roles from owner to steward, the dimensions of data quality and how they are measured, master data and the data warehouse, the data lifecycle and its controls, with numeric examples on the cost of poor data and a quality scorecard.'

en['tree'] = [
 {'t':'Data as an asset','kids':['It has an owner, a custodian and a life','Managed by decision, not by accident','Value is in use, not in storage']},
 {'t':'Roles','kids':['The owner sets policy','The steward runs it daily','A committee resolves conflict','Users with defined access']},
 {'t':'Data quality','kids':['Completeness, accuracy, timeliness, consistency, uniqueness','Measured in percentages, not impressions','Error cost multiplies as it spreads']},
 {'t':'Master data','kids':['Customer, supplier, item, account','One source and one identifier','Deduplicate before analysis']},
 {'t':'Lifecycle and controls','kids':['Create, store, use, archive, dispose','Data dictionary and documented meaning','Controls on entry, change and integration']},
]

e1 = [
 {'type':'p','t':'Data governance is who owns the data, who sets its rules and who answers for its quality. It is not bought as software, because the problem is not storage but agreement: who defines a customer, who decides which version is right when two disagree, and who stops a report built on wrong data?'},
 {'type':'p','t':'The idea this chapter rests on: data is an asset like inventory and machinery, with an owner, a custodian, a life and a maintenance cost. An asset with no owner is not maintained, and data with no owner is duplicated, becomes stale and contradicts itself, and decisions are then attributed to management when the fault is at the source.'},
 {'type':'p','t':'Quality here is not perfection but an economic decision: raising accuracy from 95% to 98% has a cost, and its benefit is fewer wrong decisions. Quality is therefore measured on defined dimensions and tied to the cost of error, and improvement spending goes where the effect shows in decisions rather than where it is easy to measure.'},
 {'type':'note','t':'The governing rule: no report without a documented definition. Every number in a management report answers three questions: what is its source, what is its exact definition, and who is accountable for its accuracy. A number that cannot answer them is not debated in a meeting.'},
]

e2 = [
 {'type':'h','t':'1) Data as an asset and the governance roles'},
 {'type':'p','t':'There are four roles. The data owner: an executive accountable for a domain such as sales or suppliers, who approves definitions, quality policy and access. The data steward: works daily on correction, matching and documentation. The governance committee: resolves conflict between departments and makes the final call on a shared definition. Users: reach only what they need, under documented access.'},
 {'type':'p','t':'Governance produces three documents above all: the data dictionary defining every field, its meaning, source and rules; the access matrix stating who reads and who writes; and the lifecycle policy setting retention and disposal. Those three are the difference between governance written down and governance announced.'},
 {'type':'h','t':'2) Dimensions of data quality'},
 {'type':'table','title':'Quality dimensions and their measures','head':['Dimension','Meaning','Example measure'],
  'rows':[['Completeness','No critical fields empty','Share of records with a tax number'],
          ['Accuracy','The value matches reality','A sample matched to the customer'],
          ['Timeliness','Available when the decision needs it','Hours of delay in inventory updates'],
          ['Consistency','The same number in two systems','Customer balance match across systems'],
          ['Uniqueness','No duplication','Share of duplicate customers'],
          ['Validity','The value is within allowed range','A future date or a missing code']]},
 {'type':'p','t':'Measurement turns quality from a complaint into a number: completion rate, accuracy on a sample, delay time, count of conflicts, duplication rate. The scorecard is shown to the data owner periodically, because quality improves once it is visible to whoever holds the decision.'},
 {'type':'h','t':'3) Master data and the data warehouse'},
 {'type':'p','t':'Master data are the entities shared across systems: customer, supplier, item, account, employee. They are the biggest source of error because they are created in more than one system with different identifiers, so the same company becomes three customers with three balances. The answer is not only periodic file cleaning but one source, one identifier and a single creation rule.'},
 {'type':'p','t':'A data warehouse gathers operational data for analysis and moves it through scheduled extraction and transformation. Its value is separating analysis from the operating system so it is not slowed, and its risk is freezing the error: a source error is repeated in the warehouse and appears in every later report, and becomes harder to fix because nobody knows where it came from.'},
 {'type':'p','t':'With big data the need for governance grows rather than shrinks: more volume, faster access and more sources mean an error spreads faster and manual verification becomes impossible, so there is no substitute for automated controls on entry, integration and meaning.'},
 {'type':'h','t':'4) The data lifecycle and its controls'},
 {'type':'p','t':'The lifecycle has five stages: create, store, use, archive, dispose. Each has a control: creation by input rules and validation; storage by classification, access and backup; use by purpose limits and control over who can export; archiving by defined period and access policy; disposal by a method that prevents recovery.'},
 {'type':'p','t':'Effective quality controls sit at the point of entry, not at the end of reporting: a closed value list instead of a free field, validation of the reference code, prevention of duplicates by a national or tax identifier, mandatory critical fields, and approval before a master record changes. Every control placed later costs more and corrects less, because the error has already spread into reports and decisions.'},
]

e3 = [
 {'type':'p','t':'The effect of data quality on the statements is direct in the estimation lines: the allowance for doubtful debts rests on customer ageing, inventory valuation on item movement, and product cost on material consumption. If the master data are duplicated or incomplete, the estimate rests on a weak base even when the calculation method is correct.'},
 {'type':'p','t':'On disclosure, the sources of estimation and their assumptions matter, as does any change in the definition of a line or in how data are aggregated. Where reports are built from several systems, how they were reconciled matters, because the reader assumes one number and a stable definition.'},
 {'type':'p','t':'In management use, governance is measured by effect: the duplicate record rate, the completion rate of critical fields, the count of open conflicts between systems, the time to process a data correction request, and the number of reports still built by hand outside the system. The last is the most honest, because it shows how much work still depends on one person\'s judgement rather than dependable data.'},
 {'type':'p','t':'One measure misleads: the volume of stored data. More data does not mean more quality or value; a large undocumented store raises governance cost and lowers trust, and the principle is to keep what is used and document what is kept.'},
]

e4 = [
 {'type':'h','t':'Example 1: the cost of poor data'},
 {'type':'p','t':'A customer file has 50,000 records, and 4% carry an error in a critical field. Correcting a record at entry costs 5, at invoicing 50, and at the customer after a complaint 500.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Defective records = 50,000 × 4%','2,000 records'],
   ['Correction at entry = 2,000 × 5','10,000'],
   ['Correction at invoicing = 2,000 × 50','100,000'],
   ['Correction at the customer = 2,000 × 500','1,000,000'],
   ['Gap between the first stage and the last','100 times']]},
 {'type':'p','t':'This is the 1 : 10 : 100 rule: error cost multiplies the further it travels from its creation point. Investment in validation at entry is far cheaper than any later cleansing project, yet cleansing is usually the one funded because it is visible and its result is quick.'},
 {'type':'h','t':'Example 2: master data duplication'},
 {'type':'p','t':'12,000 customer records, 8% duplicated. The annual cost of handling a duplicate record (double invoicing, wrong shipment, service time) is 120. A consolidation project costs 90,000 once, then 24,000 a year to monitor.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Duplicate records = 12,000 × 8%','960 records'],
   ['Current annual cost = 960 × 120','115,200'],
   ['Annual cost after consolidation (1% remaining)','11,520 + 24,000 = 35,520'],
   ['Annual saving','79,680'],
   ['Payback = 90,000 ÷ 79,680','1.13 years']]},
 {'type':'p','t':'The project pays back quickly, but part of the cost is not in the table: a customer who receives two invoices believes the company is disorganised, an effect that does not appear in the cost per record but does appear in later sales.'},
 {'type':'h','t':'Example 3: a quality scorecard'},
 {'type':'p','t':'Four dimensions with weights reflecting their effect on decisions: completeness 30%, accuracy 40%, timeliness 20%, uniqueness 10%. Current rates are 92%, 88%, 95% and 97%.'},
 {'type':'calc','title':'The weighted score','lines':[
   ['Completeness: 92% × 30%','27.6'],
   ['Accuracy: 88% × 40%','35.2'],
   ['Timeliness: 95% × 20%','19.0'],
   ['Uniqueness: 97% × 10%','9.7'],
   ['Overall score','91.5%']]},
 {'type':'p','t':'The single number is not enough: 91.5% looks acceptable, but accuracy carries the heaviest weight and is the weakest, so improvement starts there. The scorecard is read on two axes: the overall score for direction, and the weakest heavily weighted dimension for action.'},
]

e5 = [
 {'type':'ul','items':[
  'Data is an asset with an owner, a custodian and a life.',
  'Roles: owner sets policy, steward executes, committee resolves conflict, users hold defined access.',
  'Three documents: data dictionary, access matrix, lifecycle policy.',
  'Quality dimensions: completeness, accuracy, timeliness, consistency, uniqueness, validity.',
  'Quality is measured in percentages and shown to the data owner.',
  'Master data: one source, one identifier, one creation rule.',
  'A data warehouse separates analysis from operations and freezes source error.',
  'Controls sit at entry because error cost multiplies as it spreads.',
  'The 1 : 10 : 100 rule explains why later cleansing costs more than early validation.'],
 },
 {'type':'note','t':'Common mistake: a data cleansing project instead of governance. Cleansing fixes the result once, then the error returns because entry rules never changed and no owner was named. Correct: a control at the source first, then a one-off clean-up of the legacy data.'},
 {'type':'note','t':'Another common mistake: measuring quality by the number of errors found. A fall may mean improvement or weaker detection; the right measure is each dimension as a percentage compared against an independent source such as a sample matched to the customer or a physical count.'},
]

en['summary'] = [
 {'type':'ul','items':[
  'Data governance is a decision and an agreement, not software.',
  'Every data domain has an owner who approves definition and policy.',
  'The data dictionary gives each number one meaning across departments.',
  'Quality is measured on six dimensions, each with a metric and a number.',
  'Master data is the biggest error source because it is created in several systems.',
  'A warehouse freezes and amplifies a source error.',
  'Controls at entry cost far less than later cleansing.',
  'The lifecycle has five stages and a control for each.',
  'A scorecard is read for direction and for the weakest heavy dimension.'],
 },
 {'type':'p','t':'The conclusion: name an owner for each domain, document the definition, unify the identifier, put the control at entry, and measure quality in percentages shown to whoever holds the decision.'},
]

en['formulas'] = [
 {'n':'Defective record rate','f':'Defective records ÷ total records','note':'Basis for the cost estimate'},
 {'n':'Cost of poor data','f':'Defective records × correction cost at that stage','note':'Multiplies with delay'},
 {'n':'Weighted quality score','f':'Sum of (each dimension rate × its weight)','note':'Read with the weakest dimension'},
 {'n':'Duplication rate','f':'Duplicate records ÷ total records','note':'Master data indicator'},
 {'n':'Consolidation payback','f':'Project cost ÷ annual saving','note':'Includes monitoring cost'},
 {'n':'Data delay','f':'Decision time − source update time','note':'Timeliness dimension'},
 {'n':'Manual report share','f':'Reports built outside the system ÷ total reports','note':'The most honest trust indicator'},
]

en['mcq'] = [
 {'q':'Which role approves data definitions and quality policy for a domain?','opts':['The data owner','The data steward','The report user','The software vendor'],'a':0,'why':'The owner is the accountable executive for the domain who approves definition, policy and access.'},
 {'q':'50,000 records with a 4% error rate, and correction at the customer costs 500. What is that cost?','opts':['1,000,000','100,000','10,000','500,000'],'a':0,'why':'50,000 × 4% = 2,000 records × 500 = 1,000,000.'},
 {'q':'What does the 1 : 10 : 100 rule mean?','opts':['Error cost multiplies the further it travels from its creation point','Data cost falls over time','Every error repeats 100 times','100% of errors are detected'],'a':0,'why':'Validation at entry costs far less than correction at the customer.'},
 {'q':'Which line is directly affected by customer data quality?','opts':['The allowance for doubtful debts','Cash revenue only','Paid-in capital','The statutory reserve'],'a':0,'why':'Customer ageing and balances drive the allowance, so weak data weakens the estimate.'},
 {'q':'Why is master data the biggest error source?','opts':['Because it is created in several systems with different identifiers','Because it is never stored','Because it is deleted periodically','Because it never reaches reports'],'a':0,'why':'Multiple sources and identifiers produce conflicting versions of the same entity.'},
 {'q':'Where are the most effective quality controls placed?','opts':['At the point of entry','In the month-end report','In external audit','In the data archive'],'a':0,'why':'The later detection comes, the further the error has spread and the higher the cost.'},
 {'q':'12,000 records with 8% duplicated, at an annual cost of 120 per duplicate. What is the annual cost?','opts':['115,200','96,000','120,000','144,000'],'a':0,'why':'12,000 × 8% = 960 records × 120 = 115,200.'},
 {'q':'Why does a data warehouse increase the effect of a source error?','opts':['Because it repeats the error in every later report and is hard to trace back','Because it deletes the source data','Because it blocks access','Because it slows the operating system'],'a':0,'why':'The warehouse aggregates and copies, so the error spreads into analysis and is hard to trace to its source.'},
]

en['essay'] = [
 {'q':'Explain the roles of data governance and the documents it produces.','a':[
   'Owner: an executive accountable for a data domain who approves definitions, quality policy and access.',
   'Steward: performs correction, matching and documentation daily.',
   'Governance committee: resolves inter-department conflict and approves the shared definition.',
   'Users hold documented access, and the documents are the data dictionary, the access matrix and the lifecycle policy.']},
 {'q':'How is data quality measured, and how is it tied to the cost of error?','a':[
   'Measured on six dimensions: completeness, accuracy, timeliness, consistency, uniqueness and validity, each as a percentage.',
   'Combined in a weighted scorecard whose weights reflect the effect on decisions, read for direction and for the weakest heavy dimension.',
   'Cost of error = defective records × correction cost at that stage, multiplying as detection is delayed.',
   'Comparing validation cost at entry with later correction cost is what justifies investment in quality.']},
 {'q':'What controls cover the data lifecycle from creation to disposal?','a':[
   'Creation: closed value lists, reference code validation, duplicate prevention with one identifier, mandatory critical fields.',
   'Storage: data classification, access rights and tested backups.',
   'Use: purpose limits, control over who can export, and access monitoring.',
   'Archive and disposal: a defined retention period, an archive access policy, and disposal that prevents recovery.']},
]

data = {
 'slug':'p1-20',
 'crumb_ar':'الجزء الأول · القسم و · الموضوع ٢٠',
 'crumb_en':'Part 1 · Section F · Topic 20',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p1-20.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
