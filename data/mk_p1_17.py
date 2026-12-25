# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'الحوكمة والمخاطر والرقابة الداخلية'
ar['sub'] = 'الجزء الأول · القسم هـ — مجلس الإدارة ولجنة المراجعة، وإدارة المخاطر وشهيتها والاستجابة لها، وإطار الرقابة الداخلية بمكوناته الخمسة، وأنواع الضوابط وحدودها، مع أمثلة رقمية لحساب المخاطرة المتبقية وجدوى الضابط.'

ar['tree'] = [
 {'t':'الحوكمة','kids':[
   'مجلس الإدارة يمثل المالكين ويراقب الإدارة','لجنة المراجعة ومراجع داخلي مستقل',
   'فصل الرئيس عن المدير التنفيذي','الإفصاح والشفافية والمساءلة']},
 {'t':'إدارة المخاطر','kids':[
   'شهية المخاطر قبل قائمة المخاطر','التعرف والتقييم والاستجابة والمراقبة',
   'المخاطرة الكامنة والمتبقية','تجنب أو تخفيض أو مشاركة أو قبول']},
 {'t':'إطار الرقابة الداخلية','kids':[
   'بيئة الرقابة أساس كل شيء','تقييم المخاطر وتحديد ما يُضبط',
   'أنشطة الضبط ومبدأ فصل المهام','المعلومات والتواصل ثم المتابعة']},
 {'t':'أنواع الضوابط','kids':[
   'وقائية وكاشفة وتصحيحية','يدوية وآلية',
   'ضوابط عامة على الأنظمة وضوابط تطبيقية']},
 {'t':'حدود الرقابة','kids':[
   'التواطؤ وتجاوز الإدارة','الكلفة مقابل المنفعة',
   'الضابط على الورق لا يعمل بلا إشراف']},
]

s1 = [
 {'type':'p','t':'الحوكمة هي مجموعة الترتيبات التي تحكم من يتخذ القرار في الشركة وكيف يُراقب: مجلس الإدارة، ولجانه، والمراجع الداخلي والخارجي، والإفصاح. وهي لا تُدار يوميًا، لكنها تحدد هل تُدار الشركة لمصلحة مالكيها أم لمصلحة من يديرها. والرقابة الداخلية هي الأدوات التي تجعل قرارات المجلس والإدارة تُنفذ فعلًا في العمليات، والمخاطر هي ما يهدد ذلك كله.'},
 {'type':'p','t':'الفكرة التي يقوم عليها الفصل: الرقابة ليست إجراءات إدارية منفصلة عن الأرقام، بل هي ما يجعل الأرقام قابلة للتصديق. أي قائمة مالية مبنية على نظام بلا فصل مهام ولا ضوابط على الأنظمة هي قائمة مبنية على ثقة لا على دليل. ولهذا يبدأ المراجع من فهم بيئة الرقابة قبل أن ينظر في أي رقم.'},
 {'type':'p','t':'وفي المخاطر، المبدأ أن المخاطرة تُقاس قبل أن تُدار: احتمالية الحدوث مضروبة في الأثر، وتُقارن بعد ذلك بشهية الشركة، فإن تجاوزتها استُجيب لها بتجنب أو تخفيض أو مشاركة أو قبول. والضابط الجديد يُضاف إذا كانت تكلفته أقل من الانخفاض المتوقع في الخسارة، لا لأنه «ممارسة جيدة» فقط.'},
 {'type':'note','t':'القاعدة الحاكمة: لا رقابة بلا هدف مخاطرة محدد. الضابط الذي لا يمنع خطأً معروفًا أو لا يكشفه ليس رقابة بل إجراء، وتكرار الإجراءات لا يعوّض غياب التصميم.'},
]

s2 = [
 {'type':'h','t':'١) الحوكمة: من يراقب ومن يُحاسب'},
 {'type':'p','t':'مجلس الإدارة يمثل المالكين ويراقب الإدارة العليا، ويقر الاستراتيجية وشهية المخاطر والقوائم المالية. ولجنة المراجعة لجنة من المجلس، أعضاؤها مستقلون غالبًا وأحدهم خبير محاسبي، وتتولى الإشراف على المراجعة الخارجية والداخلية ونظام الرقابة والإبلاغ المالي. واستقلالها هو ما يجعلها أداة رقابة حقيقية لا أداة تصديق.'},
 {'type':'p','t':'ومن مبادئ الحوكمة السليمة: فصل منصب رئيس المجلس عن منصب المدير التنفيذي حتى لا يراقب الشخص نفسه؛ ووجود أعضاء مستقلين بلا مصلحة إدارية؛ ولجان متخصصة للمراجعة والترشيح والمكافآت؛ وسياسة واضحة لتضارب المصالح؛ وقناة إبلاغ عن المخالفات تصل إلى لجنة المراجعة مباشرة؛ وإفصاح عن هيكل الملكية والمعاملات مع الأطراف ذات العلاقة.'},
 {'type':'h','t':'٢) إدارة المخاطر'},
 {'type':'p','t':'إدارة المخاطر عملية متصلة لا قائمة تُعد مرة: تحديد السياق والأهداف، ثم التعرف على المخاطر، ثم تقييمها باحتمالية وأثر، ثم الاستجابة، ثم المراقبة والإبلاغ. وشهية المخاطر هي مقدار المخاطرة التي تقبلها الشركة قبل أن تتصرف، وتُقرر من المجلس وتُترجم إلى حدود عملية لكل نشاط.'},
 {'type':'table','title':'خيارات الاستجابة للمخاطر','head':['الاستجابة','المعنى','مثال'],
  'rows':[['التجنب','إلغاء النشاط الذي ينشئ المخاطرة','الانسحاب من سوق عالية المخاطرة'],
          ['التخفيض','ضوابط تقلل الاحتمالية أو الأثر','فصل المهام وتأمين على الأصول'],
          ['المشاركة','نقل جزء من المخاطرة لطرف آخر','تأمين أو تعاقد من الباطن'],
          ['القبول','لا إجراء لأن المخاطرة داخل الشهية','مخاطرة صغيرة معروفة ومقاسة']]},
 {'type':'p','t':'والمخاطرة الكامنة هي المخاطرة قبل الضوابط، والمتبقية هي بعدها. والفرق بينهما هو ما يبرر تكلفة الضابط. والخطأ الشائع هو تقييم المخاطرة بعد الضوابط فقط، فتظهر الشركة آمنة وهي لم تقِس حجم ما تعرضت له أصلًا.'},
 {'type':'p','t':'ويُجمع ذلك في سجل مخاطر: وصف المخاطرة، ومالكها، واحتماليتها وأثرها، والمخاطرة الكامنة، والضوابط القائمة، والمخاطرة المتبقية، والاستجابة المخطط لها وتاريخها. والسجل بلا مالك محدد يصبح قائمة أمنيات لا أداة إدارة.'},
 {'type':'h','t':'٣) إطار الرقابة الداخلية'},
 {'type':'p','t':'الإطار المعتمد يقوم على خمسة مكونات متكاملة. بيئة الرقابة: النزاهة والقيم والهيكل التنظيمي وتوزيع السلطات وسياسة الموارد البشرية، وهي الأساس الذي يقف عليه الباقي. تقييم المخاطر: تحديد الأهداف والمخاطر التي تهددها وتحليلها لتحديد ما يحتاج ضبطًا. أنشطة الضبط: السياسات والإجراءات التي تمنع الخطأ أو تكشفه، وفي مقدمتها فصل المهام والتصاريح والمطابقات. المعلومات والتواصل: الحصول على معلومات ملائمة وتوصيلها في الوقت المناسب داخل الشركة وخارجها. المتابعة: تقييم مستمر أو دوري لقيام الضوابط بعملها.'},
 {'type':'p','t':'وأنشطة الضبط تُصنّف بثلاثة أوجه: وقائية تمنع الحدث قبل وقوعه كالتصريح المسبق وفصل المهام؛ وكاشفة تكشفه بعده كالمطابقة والتسوية والجرد المفاجئ؛ وتصحيحية تعالج أثره بعد اكتشافه كتصحيح القيد واسترداد المبلغ. والوجه الثاني: يدوية وآلية، والآلية أسرع وأثبت في الأحجام الكبيرة لكنها تحتاج ضوابط عامة على النظام نفسه كالصلاحيات وسجل التغييرات والنسخ الاحتياطي.'},
 {'type':'p','t':'وفصل المهام هو الضابط الأهم في دورة النقد: لا يجمع شخص واحد بين التصريح بالمعاملة وتسجيلها والاحتفاظ بالأصل. ومن يجمع الثلاثة يستطيع أن يختلس ويخفي الأثر. ويُختبر الفصل بسؤال بسيط: لو أراد هذا الموظف ارتكاب خطأ متعمد، هل يستطيع إخفاءه وحده؟'},
 {'type':'h','t':'٤) حدود الرقابة الداخلية'},
 {'type':'p','t':'لا يوجد نظام رقابة كامل. فالضوابط تُصمم للعمليات المتوقعة لا لكل احتمال؛ والكلفة تحدّ من حجمها؛ والخطأ البشري يحدث في تشغيلها؛ والتواطؤ بين شخصين يهدم فصل المهام؛ وتجاوز الإدارة يستطيع تعطيل أي ضابط لأنه يملك السلطة. ولهذا يقول الإطار إن الرقابة تعطي تأكيدًا معقولًا لا مطلقًا.'},
 {'type':'p','t':'والخطر الأكبر عمليًا هو الضابط الموجود على الورق ولا يعمل: إجراء مكتوب يوقّعه الجميع بلا فحص، أو مطابقة تُنجز آليًا بلا نظر. ولذلك لا يكفي تصميم الضابط بل يُختبر عمله، ويُختبر عشوائيًا لا في المواعيد المتوقعة.'},
]

s3 = [
 {'type':'p','t':'أثر الحوكمة والرقابة على القوائم يظهر في موثوقية الأرقام وفي الإفصاح: هل هناك ضوابط على الإيرادات والاعتراف بها، وعلى المخزون والجرد، وعلى تقديرات القيمة العادلة. والضعف الجوهري في الرقابة الداخلية يُفصح عنه مع خطة معالجته، لأنه معلومة للمستثمر لا شأن داخلي.'},
 {'type':'p','t':'وفي الإفصاح أيضًا: هيكل الحوكمة وأعضاؤها واستقلالهم، وسياسة المخاطر وشهيتها، والمعاملات مع الأطراف ذات العلاقة، وأي مخالفة جوهرية، وأي ضعف جوهري في الرقابة. والقاعدة أن ما لا يُفصح عنه يُفترض أنه غير موجود، لا أن يُفترض أنه سليم.'},
 {'type':'p','t':'وفي التطبيق الإداري، الرقابة تُقاس بأثرها لا بعدد إجراءاتها: انخفاض حالات الخطأ والاحتيال، وسرعة اكتشافها، ونسبة التسويات المفتوحة، وعدد الاستثناءات غير المعالجة. والرقابة التي تكتشف الخطأ بعد ستة أشهر تعمل نظريًا ولا تحمي شيئًا عمليًا، لأن الأثر يكون قد استقر في القوائم.'},
 {'type':'p','t':'وربط المخاطر بالرقابة هو ما يجعل الميزانية معقولة: كل ضابط يُربط بمخاطرة محددة، وتكلفته تُقارن بالخسارة المتوقعة التي يخفضها. وبهذا يُصرف الإنفاق على المخاطر الكبيرة الاحتمال والكبير الأثر، لا على ما يسهل قياسه.'},
]

s4 = [
 {'type':'h','t':'المثال ١: المخاطرة الكامنة والمتبقية'},
 {'type':'p','t':'خطر اختلاس نقدي: الاحتمالية ١٥٪ سنويًا، والأثر ٤٠٠٬٠٠٠. الضوابط القائمة تخفض الاحتمالية إلى ٣٪.'},
 {'type':'calc','title':'الحساب','lines':[
   ['الخسارة المتوقعة الكامنة = ١٥٪ × ٤٠٠٬٠٠٠','٦٠٬٠٠٠'],
   ['الخسارة المتوقعة المتبقية = ٣٪ × ٤٠٠٬٠٠٠','١٢٬٠٠٠'],
   ['الانخفاض في الخسارة المتوقعة','٤٨٬٠٠٠'],
   ['تكلفة الضوابط السنوية','٣٠٬٠٠٠'],
   ['المنفعة الصافية','١٨٬٠٠٠']]},
 {'type':'p','t':'هذا هو الاختبار الصحيح لأي ضابط: هل يخفض الخسارة المتوقعة بأكثر من تكلفته؟ ولو كانت تكلفة الضوابط ٦٠٬٠٠٠ لكان الضابط غير مبرر اقتصاديًا، ويُقبل الخطر بدلًا منه أو يُشارك مع طرف آخر كالتأمين.'},
 {'type':'h','t':'المثال ٢: مصفوفة تقييم المخاطر'},
 {'type':'p','t':'تُقيّم الاحتمالية والأثر من ١ إلى ٥، والدرجة = الاحتمالية × الأثر.'},
 {'type':'table','title':'سجل مخاطر مختصر','head':['المخاطرة','الاحتمالية','الأثر','الدرجة','الاستجابة'],
  'rows':[['توقف مورد رئيسي','٣','٥','١٥','تخفيض: مورد بديل ومخزون أمان'],
          ['خطأ في الاعتراف بالإيراد','٤','٤','١٦','تخفيض: ضابط آلي على الشروط'],
          ['سرقة أصول ثابتة','٢','٢','٤','قبول: داخل الشهية'],
          ['مخالفة حماية البيانات','٢','٥','١٠','مشاركة: تأمين وتعهيد مراجعة']]},
 {'type':'p','t':'الحد المتفق عليه للشهية في هذا المثال هو ١٢: ما فوقه يحتاج استجابة إلزامية وخطة، وما دونه يُقبل ويُراقب. لاحظ أن «خطأ الاعتراف بالإيراد» أعلى درجة من توقف المورد، لأن احتماليته أعلى، وهذا يخالف الحدس الذي يهتم بالكوارث الكبيرة ويغفل الأخطاء المتكررة.'},
 {'type':'h','t':'المثال ٣: اختبار فصل المهام'},
 {'type':'p','t':'في شركة صغيرة، موظف واحد يستلم النقد، ويسجل في السجلات، ويُعد التسوية البنكية، ويحتفظ بمفاتيح الخزنة.'},
 {'type':'calc','title':'تحليل الخطر','lines':[
   ['عدد الوظائف المتعارضة لدى شخص واحد','٤'],
   ['القدرة على الاختلاس','نعم'],
   ['القدرة على إخفاء الأثر','نعم، لأن التسوية بيده'],
   ['الضابط المقترح الأدنى تكلفة','فصل التسوية البنكية إلى المالك']]},
 {'type':'p','t':'في المنشآت الصغيرة لا يكفي عدد الموظفين لفصل كامل، فيُستخدم بديل: مراجعة المالك للتسوية والتوقيع، أو جرد مفاجئ، أو تفويض طرف خارجي بمهمة محددة. والقاعدة أن الضابط البديل يجب أن يكسر الجمع بين الوظائف المتعارضة، لا أن يضيف توقيعًا شكليًا.'},
]

s5 = [
 {'type':'ul','items':[
  'مجلس الإدارة يراقب الإدارة، ولجنة المراجعة تراقب الإبلاغ والرقابة.',
  'فصل رئيس المجلس عن المدير التنفيذي شرط حوكمة أساسي.',
  'المخاطرة تُقاس بالاحتمالية × الأثر قبل الاستجابة وبعدها.',
  'المخاطرة الكامنة قبل الضوابط، والمتبقية بعدها، والفرق يبرر التكلفة.',
  'الاستجابات أربع: تجنب، تخفيض، مشاركة، قبول.',
  'مكونات الرقابة خمسة: بيئة، تقييم مخاطر، أنشطة ضبط، معلومات وتواصل، متابعة.',
  'الضوابط: وقائية وكاشفة وتصحيحية، يدوية وآلية.',
  'فصل المهام يمنع الجمع بين التصريح والتسجيل والاحتفاظ بالأصل.',
  'التواطؤ وتجاوز الإدارة والكلفة تحدّ من الرقابة، فلا تأكيد مطلق.',
  'الضعف الجوهري في الرقابة يُفصح عنه لا يُخفى.'],
 },
 {'type':'note','t':'خطأ شائع: تقييم المخاطرة بعد الضوابط فقط. النتيجة أن الشركة تعرض نفسها بلا قياس حجم التعرض الأصلي، فلا تعرف هل الضوابط ضرورية أصلًا ولا هل هي كافية. الصواب: قياس كامن ثم متبقٍ.'},
 {'type':'note','t':'خطأ شائع آخر: اعتبار وجود الإجراء رقابة. الإجراء المكتوب بلا اختبار لعملِه هو وثيقة لا ضابط، والاختبار العشوائي غير المعلن هو ما يكشف الفرق.'},
]

ar['summary'] = [
 {'type':'ul','items':[
  'الحوكمة تحدد من يقرر ومن يراقب ولمصلحة من.',
  'لجنة المراجعة المستقلة هي حلقة الوصل بين المجلس والمراجعة والرقابة.',
  'إدارة المخاطر: تحديد وتقييم واستجابة ومراقبة، في دورة مستمرة.',
  'شهية المخاطر تُقر من المجلس وتُترجم إلى حدود عملية.',
  'المخاطرة المتبقية هي ما يبقى بعد الضوابط، وهي ما يُدار فعلًا.',
  'الرقابة الداخلية خمسة مكونات تبدأ ببيئة الرقابة وتنتهي بالمتابعة.',
  'فصل المهام أساس الضوابط الوقائية في دورة النقد.',
  'التواطؤ وتجاوز الإدارة والكلفة حدود لا يمكن تجاوزها بالتصميم.',
  'الضعف الجوهري يُفصح عنه مع خطة معالجة.'],
 },
 {'type':'p','t':'الخلاصة: ابدأ من شهية المخاطر، واقِس الكامن قبل المتبقي، واربط كل ضابط بمخاطرة وتكلفة، واختبر الضوابط عشوائيًا، وأفصح عما لا يعمل بدل أن تُظهر ما كُتب.'},
]

ar['formulas'] = [
 {'n':'الخسارة المتوقعة','f':'الاحتمالية × الأثر','note':'كامنة أو متبقية'},
 {'n':'درجة المخاطرة','f':'الاحتمالية (١–٥) × الأثر (١–٥)','note':'تُقارن بحد الشهية'},
 {'n':'المنفعة الصافية للضابط','f':'انخفاض الخسارة المتوقعة − تكلفة الضابط','note':'موجبة تُبرر الضابط'},
 {'n':'المخاطرة المتبقية','f':'الخسارة المتوقعة بعد الضوابط','note':'هي ما يُدار'},
 {'n':'نسبة تغطية التأمين','f':'قيمة التغطية ÷ الأثر المحتمل','note':'المشاركة لا تنفي المخاطرة'},
 {'n':'كثافة الضوابط','f':'عدد الضوابط الفعالة ÷ المخاطر الجوهرية','note':'لا تُقاس بالعدد فقط'},
]

ar['mcq'] = [
 {'q':'احتمالية الاختلاس ١٥٪ والأثر ٤٠٠٬٠٠٠. ما الخسارة المتوقعة الكامنة؟','opts':['٦٠٬٠٠٠','١٢٬٠٠٠','٤٠٬٠٠٠','٦٬٠٠٠'],'a':0,'why':'١٥٪ × ٤٠٠٬٠٠٠ = ٦٠٬٠٠٠.'},
 {'q':'بعد الضوابط انخفضت الاحتمالية إلى ٣٪ وتكلفة الضوابط ٣٠٬٠٠٠. ما المنفعة الصافية؟','opts':['١٨٬٠٠٠','٤٨٬٠٠٠','١٢٬٠٠٠','٣٠٬٠٠٠'],'a':0,'why':'الكامنة ٦٠٬٠٠٠ والمتبقية ١٢٬٠٠٠، فانخفاض ٤٨٬٠٠٠ ناقص ٣٠٬٠٠٠ = ١٨٬٠٠٠.'},
 {'q':'أي مكون من مكونات الرقابة يمثل الأساس الذي يقف عليه الباقي؟','opts':['بيئة الرقابة','المتابعة','أنشطة الضبط','المعلومات والتواصل'],'a':0,'why':'بيئة الرقابة تحدد النزاهة والهيكل والسلطات، وهي أساس بقية المكونات.'},
 {'q':'موظف يستلم النقد ويسجله ويُعد التسوية البنكية. ما الضابط الأدنى تكلفة في منشأة صغيرة؟','opts':['نقل التسوية البنكية إلى المالك','توظيف مراجع داخلي كامل','إلغاء استلام النقد','زيادة عدد الموظفين'],'a':0,'why':'نقل التسوية يكسر الجمع بين الوظائف المتعارضة بأقل تكلفة.'},
 {'q':'ما الفرق بين المخاطرة الكامنة والمتبقية؟','opts':['الكامنة قبل الضوابط والمتبقية بعدها','الكامنة المالية والمتبقية التشغيلية','الكامنة داخلية والمتبقية خارجية','لا فرق بينهما'],'a':0,'why':'الفرق هو أثر الضوابط، وهو ما يبرر تكلفتها.'},
 {'q':'أي الاستجابات تنقل جزءًا من المخاطرة إلى طرف آخر؟','opts':['المشاركة','التجنب','القبول','التخفيض'],'a':0,'why':'المشاركة كالتأمين أو التعاقد من الباطن تنقل جزءًا من الأثر.'},
 {'q':'لماذا لا تعطي الرقابة الداخلية تأكيدًا مطلقًا؟','opts':['بسبب التواطؤ وتجاوز الإدارة والكلفة والخطأ البشري','لأن المراجع الخارجي لا يعمل','لأن الأنظمة الآلية لا تُختبر','لأن المجلس لا يقر الضوابط'],'a':0,'why':'هذه الحدود تجعل التأكيد معقولًا لا مطلقًا.'},
 {'q':'كيف يُختبر عمل الضابط فعليًا؟','opts':['باختبار عشوائي غير معلن على عينة من المعاملات','بمراجعة الإجراء المكتوب','بعدد الضوابط الموجودة','بتوقيع المدير على الإجراء'],'a':0,'why':'الإجراء المكتوب لا يثبت أنه يعمل؛ الاختبار العشوائي هو الدليل.'},
]

ar['essay'] = [
 {'q':'اشرح مكونات الرقابة الداخلية الخمسة وموقع فصل المهام منها.','a':[
   'بيئة الرقابة: النزاهة والقيم والهيكل وتوزيع السلطات وسياسة الموارد البشرية، وهي الأساس.',
   'تقييم المخاطر: تحديد الأهداف والمخاطر التي تهددها ليعرف النظام ما يجب ضبطه.',
   'أنشطة الضبط: سياسات وإجراءات تمنع الخطأ أو تكشفه، وفي مقدمتها فصل المهام والتصاريح والمطابقات.',
   'المعلومات والتواصل: معلومات ملائمة تصل في وقتها داخل الشركة وخارجها، ثم المتابعة التي تختبر عمل الضوابط.',
   'فصل المهام يقع في أنشطة الضبط، ويقوم على منع جمع التصريح والتسجيل والاحتفاظ بالأصل في يد واحدة.']},
 {'q':'كيف تقيس جدوى ضابط رقابي جديد، وما الخطأ في تقييم المخاطرة بعد الضوابط فقط؟','a':[
   'تُحسب الخسارة المتوقعة الكامنة = الاحتمالية × الأثر، ثم المتبقية بعد الضابط، والفرق هو المنفعة.',
   'يُقارن الفرق بتكلفة الضابط السنوية؛ إن كان موجبًا فالضابط مبرر، وإن كان سالبًا يُقبل الخطر أو يُشارك.',
   'تقييم المخاطرة بعد الضوابط فقط يخفي حجم التعرض الأصلي، فلا يُعرف هل الضوابط ضرورية ولا هل هي كافية.',
   'القرار الصحيح يقارن الحالتين ويسجل الافتراضات، ويُعاد التقييم عند تغير الظروف.']},
 {'q':'ما حدود الرقابة الداخلية، وكيف تُعالج في منشأة صغيرة لا تكفي موظفيها لفصل كامل؟','a':[
   'الحدود: تصميم للعمليات المتوقعة، وقيود الكلفة، والخطأ البشري، والتواطؤ، وتجاوز الإدارة.',
   'في المنشأة الصغيرة يُستخدم بديل يكسر الجمع بين الوظائف: مراجعة المالك للتسوية، أو جرد مفاجئ، أو طرف خارجي لمهمة محددة.',
   'الضابط البديل يجب أن يكسر التعارض الفعلي لا أن يضيف توقيعًا شكليًا.',
   'يُختبر الضابط عشوائيًا، ويُفصح عن أي ضعف جوهري مع خطة معالجة.']},
]

en = {}
en['title'] = 'Governance, Risk and Internal Control'
en['sub'] = 'Part 1 · Section E — the board and audit committee, risk management with appetite and response, the five components of the internal control framework, control types and their limits, with numeric examples computing residual risk and control cost-effectiveness.'

en['tree'] = [
 {'t':'Governance','kids':['The board represents owners and oversees management','Audit committee and independent internal audit','Chair separated from the chief executive','Disclosure, transparency and accountability']},
 {'t':'Risk management','kids':['Risk appetite before the risk register','Identify, assess, respond, monitor','Inherent and residual risk','Avoid, reduce, share or accept']},
 {'t':'Internal control framework','kids':['Control environment underpins everything','Risk assessment defines what to control','Control activities and segregation of duties','Information and communication, then monitoring']},
 {'t':'Control types','kids':['Preventive, detective, corrective','Manual and automated','IT general controls and application controls']},
 {'t':'Limits of control','kids':['Collusion and management override','Cost against benefit','A control on paper is not a control']},
]

e1 = [
 {'type':'p','t':'Governance is the set of arrangements that decide who makes decisions in a company and how they are overseen: the board, its committees, internal and external audit, and disclosure. It is not run daily, but it decides whether the company is run for its owners or for the people who manage it. Internal control is the set of tools that make board and management decisions actually happen in operations, and risk is what threatens all of it.'},
 {'type':'p','t':'The idea this chapter rests on: control is not a set of administrative procedures separate from the numbers, it is what makes the numbers believable. Any financial statement built on a system without segregation of duties and without controls over systems rests on trust rather than evidence. That is why an auditor starts with the control environment before looking at any number.'},
 {'type':'p','t':'In risk, the principle is that risk is measured before it is managed: probability of occurrence multiplied by impact, compared with the company\'s appetite, and if it exceeds appetite it is answered by avoiding, reducing, sharing or accepting. A new control is added when its cost is less than the expected reduction in loss, not merely because it is good practice.'},
 {'type':'note','t':'The governing rule: no control without a defined risk objective. A control that neither prevents nor detects a known error is a procedure, not a control, and repeating procedures does not make up for absent design.'},
]

e2 = [
 {'type':'h','t':'1) Governance: who oversees and who is accountable'},
 {'type':'p','t':'The board represents owners, oversees senior management, and approves strategy, risk appetite and the financial statements. The audit committee is a board committee, usually of independent members and with a financial expert among them, responsible for overseeing external and internal audit, the control system and financial reporting. Its independence is what makes it a real control rather than a rubber stamp.'},
 {'type':'p','t':'Sound governance principles: separating the chair from the chief executive so nobody oversees themselves; independent members with no executive interest; specialised committees for audit, nomination and remuneration; a clear conflict-of-interest policy; a whistleblowing channel reaching the audit committee directly; and disclosure of ownership structure and related-party transactions.'},
 {'type':'h','t':'2) Risk management'},
 {'type':'p','t':'Risk management is a continuous process, not a list prepared once: set context and objectives, identify risks, assess them by probability and impact, respond, then monitor and report. Risk appetite is the amount of risk the company accepts before acting, set by the board and translated into operating limits for each activity.'},
 {'type':'table','title':'Risk response options','head':['Response','Meaning','Example'],
  'rows':[['Avoid','End the activity that creates the risk','Exit a high-risk market'],
          ['Reduce','Controls that lower probability or impact','Segregation of duties and asset insurance'],
          ['Share','Transfer part of the risk to another party','Insurance or subcontracting'],
          ['Accept','No action because the risk is within appetite','A small, known, measured risk']]},
 {'type':'p','t':'Inherent risk is the risk before controls and residual risk is the risk after them. The difference between the two is what justifies the cost of a control. A common error is to assess risk only after controls, which makes the company look safe without ever measuring what it was exposed to.'},
 {'type':'p','t':'All of it is gathered in a risk register: description, owner, probability and impact, inherent risk, existing controls, residual risk, and planned response with a date. A register without a named owner becomes a wish list rather than a management tool.'},
 {'type':'h','t':'3) The internal control framework'},
 {'type':'p','t':'The accepted framework rests on five integrated components. Control environment: integrity, values, organisational structure, authority allocation and human resource policy, the foundation everything else stands on. Risk assessment: setting objectives and identifying and analysing the risks that threaten them, so the system knows what needs controlling. Control activities: the policies and procedures that prevent or detect error, foremost among them segregation of duties, authorisations and reconciliations. Information and communication: obtaining relevant information and passing it on in time, inside and outside the company. Monitoring: ongoing or periodic evaluation of whether controls are working.'},
 {'type':'p','t':'Control activities are classified three ways: preventive, stopping an event before it happens such as prior authorisation and segregation of duties; detective, finding it afterwards such as reconciliation, settlement and surprise counts; and corrective, fixing the effect after detection such as correcting an entry or recovering an amount. Second: manual and automated, where automated controls are faster and more consistent at volume but need general controls over the system itself such as access rights, change logs and backups.'},
 {'type':'p','t':'Segregation of duties is the most important control in the cash cycle: no single person combines authorising a transaction, recording it and holding the asset. Whoever holds all three can misappropriate and hide the trace. The test is a simple question: if this employee wanted to commit a deliberate error, could they hide it alone?'},
 {'type':'h','t':'4) Limits of internal control'},
 {'type':'p','t':'No control system is complete. Controls are designed for expected operations rather than every possibility; cost limits their extent; human error occurs in operating them; collusion between two people defeats segregation of duties; and management override can disable any control because management holds the authority. That is why the framework promises reasonable, not absolute, assurance.'},
 {'type':'p','t':'The greatest practical risk is the control that exists on paper and does not work: a written procedure everyone signs without checking, or a reconciliation completed automatically without being looked at. Designing a control is not enough; its operation is tested, and tested on a surprise basis rather than at expected times.'},
]

e3 = [
 {'type':'p','t':'The effect of governance and control on the statements shows in the reliability of the numbers and in disclosure: whether controls exist over revenue and its recognition, over inventory and counting, and over fair value estimates. A material weakness in internal control is disclosed with its remediation plan, because it is information for the investor, not an internal matter.'},
 {'type':'p','t':'Disclosure also covers governance structure and members and their independence, risk policy and appetite, related-party transactions, any material breach, and any material weakness in control. The rule is that what is not disclosed is assumed absent, not assumed sound.'},
 {'type':'p','t':'In management use, control is measured by effect rather than by the number of procedures: fewer errors and frauds, faster detection, the share of open reconciliations, and the count of unresolved exceptions. A control that detects an error six months later works in theory and protects nothing in practice, because the effect has already settled into the statements.'},
 {'type':'p','t':'Linking risk to control is what makes the budget reasonable: each control is tied to a defined risk and its cost is compared with the expected loss it reduces. Spending then goes to risks of high probability and high impact, not to whatever is easiest to measure.'},
]

e4 = [
 {'type':'h','t':'Example 1: inherent and residual risk'},
 {'type':'p','t':'A cash misappropriation risk has 15% annual probability and 400,000 impact. Existing controls cut the probability to 3%.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Inherent expected loss = 15% × 400,000','60,000'],
   ['Residual expected loss = 3% × 400,000','12,000'],
   ['Reduction in expected loss','48,000'],
   ['Annual cost of the controls','30,000'],
   ['Net benefit','18,000']]},
 {'type':'p','t':'That is the right test for any control: does it cut expected loss by more than it costs? If the controls cost 60,000 the control is not economically justified, and the risk is accepted instead, or shared with another party such as an insurer.'},
 {'type':'h','t':'Example 2: a risk scoring matrix'},
 {'type':'p','t':'Probability and impact are scored 1 to 5, and the score is probability × impact.'},
 {'type':'table','title':'A short risk register','head':['Risk','Probability','Impact','Score','Response'],
  'rows':[['Key supplier shutdown','3','5','15','Reduce: backup supplier and safety stock'],
          ['Revenue recognition error','4','4','16','Reduce: automated control over terms'],
          ['Theft of fixed assets','2','2','4','Accept: within appetite'],
          ['Data protection breach','2','5','10','Share: insurance and outsourced audit']]},
 {'type':'p','t':'The agreed appetite threshold here is 12: anything above needs a mandatory response and a plan, and anything below is accepted and monitored. Note that the revenue recognition error scores above the supplier shutdown because its probability is higher, which contradicts the intuition that watches for large disasters and ignores frequent errors.'},
 {'type':'h','t':'Example 3: testing segregation of duties'},
 {'type':'p','t':'In a small company one employee receives cash, records it in the ledgers, prepares the bank reconciliation, and holds the safe keys.'},
 {'type':'calc','title':'Risk analysis','lines':[
   ['Conflicting duties held by one person','4'],
   ['Ability to misappropriate','Yes'],
   ['Ability to hide the trace','Yes, because the reconciliation is theirs'],
   ['Lowest-cost control','Move the bank reconciliation to the owner']]},
 {'type':'p','t':'Small entities lack the headcount for full segregation, so a substitute is used: the owner reviews and signs the reconciliation, a surprise count, or an external party given a specific task. The rule is that the substitute must break the combination of conflicting duties, not add a ceremonial signature.'},
]

e5 = [
 {'type':'ul','items':[
  'The board oversees management and the audit committee oversees reporting and control.',
  'Separating the chair from the chief executive is a basic governance requirement.',
  'Risk is measured as probability × impact, before and after response.',
  'Inherent risk is before controls and residual after them, and the gap justifies the cost.',
  'Four responses: avoid, reduce, share, accept.',
  'Five control components: environment, risk assessment, control activities, information and communication, monitoring.',
  'Controls are preventive, detective and corrective; manual and automated.',
  'Segregation of duties separates authorising, recording and custody of the asset.',
  'Collusion, override and cost limit control, so assurance is reasonable not absolute.',
  'A material weakness in control is disclosed, not hidden.'],
 },
 {'type':'note','t':'Common mistake: assessing risk only after controls. The company then never measures its original exposure and cannot tell whether the controls were needed or are sufficient. Correct: measure inherent, then residual.'},
 {'type':'note','t':'Another common mistake: treating the existence of a procedure as a control. A written procedure whose operation is never tested is a document, not a control, and a surprise test is what shows the difference.'},
]

en['summary'] = [
 {'type':'ul','items':[
  'Governance decides who decides, who oversees and for whose benefit.',
  'An independent audit committee links the board to audit and control.',
  'Risk management is identify, assess, respond and monitor, continuously.',
  'Risk appetite is set by the board and translated into operating limits.',
  'Residual risk is what remains after controls, and it is what gets managed.',
  'Internal control has five components, from control environment to monitoring.',
  'Segregation of duties is the foundation of preventive control in the cash cycle.',
  'Collusion, override and cost are limits that design cannot remove.',
  'A material weakness is disclosed with a remediation plan.'],
 },
 {'type':'p','t':'The conclusion: start from risk appetite, measure inherent before residual, tie each control to a risk and a cost, test controls on a surprise basis, and disclose what does not work instead of displaying what was written.'},
]

en['formulas'] = [
 {'n':'Expected loss','f':'Probability × impact','note':'Inherent or residual'},
 {'n':'Risk score','f':'Probability (1–5) × impact (1–5)','note':'Compared with the appetite threshold'},
 {'n':'Net benefit of a control','f':'Reduction in expected loss − control cost','note':'Positive justifies the control'},
 {'n':'Residual risk','f':'Expected loss after controls','note':'The risk actually managed'},
 {'n':'Insurance coverage ratio','f':'Cover ÷ potential impact','note':'Sharing does not remove the risk'},
 {'n':'Control density','f':'Effective controls ÷ material risks','note':'Not measured by count alone'},
]

en['mcq'] = [
 {'q':'Probability of misappropriation is 15% and impact 400,000. What is the inherent expected loss?','opts':['60,000','12,000','40,000','6,000'],'a':0,'why':'15% × 400,000 = 60,000.'},
 {'q':'After controls the probability falls to 3% and controls cost 30,000. What is the net benefit?','opts':['18,000','48,000','12,000','30,000'],'a':0,'why':'Inherent 60,000 and residual 12,000, so a reduction of 48,000 less 30,000 cost = 18,000.'},
 {'q':'Which internal control component is the foundation the others rest on?','opts':['Control environment','Monitoring','Control activities','Information and communication'],'a':0,'why':'The control environment sets integrity, structure and authority, and underpins the rest.'},
 {'q':'One employee receives cash, records it and prepares the bank reconciliation. What is the lowest-cost control in a small entity?','opts':['Move the bank reconciliation to the owner','Hire a full-time internal auditor','Stop accepting cash','Add more staff'],'a':0,'why':'Moving the reconciliation breaks the conflicting combination at the lowest cost.'},
 {'q':'What is the difference between inherent and residual risk?','opts':['Inherent is before controls and residual after them','Inherent is financial and residual operational','Inherent is internal and residual external','There is no difference'],'a':0,'why':'The difference is the effect of controls, which justifies their cost.'},
 {'q':'Which response transfers part of a risk to another party?','opts':['Share','Avoid','Accept','Reduce'],'a':0,'why':'Sharing, such as insurance or subcontracting, transfers part of the impact.'},
 {'q':'Why does internal control give reasonable rather than absolute assurance?','opts':['Because of collusion, management override, cost and human error','Because external audit does not operate','Because automated systems are untested','Because the board does not approve controls'],'a':0,'why':'These limits keep assurance reasonable rather than absolute.'},
 {'q':'How is a control actually tested?','opts':['By a surprise test on a sample of transactions','By reviewing the written procedure','By counting the controls in place','By the manager signing the procedure'],'a':0,'why':'A written procedure does not prove operation; a surprise sample is the evidence.'},
]

en['essay'] = [
 {'q':'Explain the five components of internal control and where segregation of duties sits among them.','a':[
   'Control environment: integrity, values, structure, authority allocation and HR policy, the foundation.',
   'Risk assessment: setting objectives and identifying the risks that threaten them, so the system knows what to control.',
   'Control activities: policies and procedures that prevent or detect error, foremost segregation of duties, authorisations and reconciliations.',
   'Information and communication: relevant information reaching the right people in time, then monitoring, which tests whether controls operate.',
   'Segregation of duties sits in control activities and rests on preventing one person from combining authorisation, recording and custody.']},
 {'q':'How do you assess whether a new control is worth its cost, and what is wrong with assessing risk only after controls?','a':[
   'Compute inherent expected loss as probability × impact, then residual after the control, and the difference is the benefit.',
   'Compare that difference with the annual cost; positive justifies the control, negative means accept the risk or share it.',
   'Assessing only after controls hides the original exposure, so nobody knows whether controls were needed or are sufficient.',
   'A sound assessment compares both states, records assumptions, and is repeated when conditions change.']},
 {'q':'What are the limits of internal control, and how are they addressed in a small entity that cannot fully segregate duties?','a':[
   'Limits: designed for expected operations, cost constraints, human error, collusion and management override.',
   'In a small entity a substitute breaks the conflicting combination: owner review of the reconciliation, a surprise count, or an external party for a specific task.',
   'The substitute must break the actual conflict rather than add a ceremonial signature.',
   'The control is tested on a surprise basis, and any material weakness is disclosed with a remediation plan.']},
]

data = {
 'slug':'p1-17',
 'crumb_ar':'الجزء الأول · القسم هـ · الموضوع ١٧',
 'crumb_en':'Part 1 · Section E · Topic 17',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p1-17.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
