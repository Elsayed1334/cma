# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'النسب المالية'
ar['sub'] = 'الجزء الثاني · القسم أ — نسب السيولة والنشاط والمديونية والربحية ونسب السوق، وتحليل دوبونت، ودورة التشغيل والتحويل النقدي، وأثر المعاملات على النسب، مع مثال رقمي كامل محلول.'

ar['tree'] = [
 {'t':'لماذا النسب','kids':[
   'تحويل الأرقام إلى علاقات تُقارن','النسبة بلا سياق لا تعني شيئًا',
   'مقارنة بفترة أو قطاع أو خطة']},
 {'t':'السيولة','kids':[
   'المتداولة والسريعة والنقدية','الأصول السائلة مقابل الالتزامات قصيرة الأجل',
   'السيولة ليست الربحية']},
 {'t':'النشاط','kids':[
   'دوران المخزون والمدينين والدائنين','دورة التشغيل ودورة التحويل النقدي',
   'الدوران يقيس الكفاءة لا الربح']},
 {'t':'المديونية والربحية','kids':[
   'الدين إلى الأصول وإلى الحقوق','تغطية الفوائد',
   'هوامش الربح والعائد على الأصول والحقوق']},
 {'t':'دوبونت والسوق','kids':[
   'العائد = هامش × دوران × رافعة','ربحية السهم ومكرر الربحية',
   'توزيعات الأرباح والقيمة الدفترية']},
]

s1 = [
 {'type':'p','t':'النسب المالية هي تحويل القوائم إلى علاقات: نسبة الأصل المتداول إلى الالتزام المتداول، ونسبة الربح إلى رأس المال، ونسبة المخزون إلى تكلفة المبيعات. وقيمتها أنها تجعل المقارنة ممكنة بين سنوات مختلفة الحجم وبين شركات مختلفة الحجم، وتكشف ما لا تكشفه الأرقام المطلقة: شركة بربح مليون قد تكون أضعف من شركة بربح نصف مليون، لأن الأولى تستخدم رأس مال عشرة ملايين والثانية مليونين.'},
 {'type':'p','t':'الفكرة التي يقوم عليها الفصل: النسبة ليست جوابًا بل سؤالًا موجّهًا. النسبة الحالية ٢٫٣ لا تقول إن الشركة جيدة؛ تقول إن أصولها المتداولة تغطي التزاماتها المتداولة ٢٫٣ مرة، ويبقى السؤال: هل هذا مناسب لهذا القطاع، وهل الأصول المتداولة قابلة للتحويل فعلًا؟ والنسبة التي تُقرأ بلا سياق تُنتج ثقة زائفة، لأن كل نسبة لها مستوى صحي يختلف بالقطاع وبالنموذج وبحجم النشاط.'},
 {'type':'p','t':'والنسب تُقرأ في مجموعات لا فرادى: نسبة سيولة عالية مع دوران مخزون بطيء تعني سيولة محتجزة في مخزون لا يُبيع، وربحية عالية مع مديونية عالية تعني ربحًا مبنًا على مخاطرة. والقاعدة أن كل نسبة تُقرأ مع أختها في المجموعة نفسها، ثم مع النسب في المجموعات الأخرى.'},
 {'type':'note','t':'القاعدة الحاكمة: لا نسبة بلا مقارنة. كل نسبة تُعرض بجانب: الفترة السابقة، أو متوسط القطاع، أو الخطة. والنسبة الواحدة في فراغ ليست تحليلًا بل رقمًا إضافيًا.'},
]

s2 = [
 {'type':'h','t':'١) نسب السيولة'},
 {'type':'p','t':'النسبة المتداولة = الأصول المتداولة ÷ الالتزامات المتداولة، وتقيس تغطية الالتزامات قصيرة الأجل بالأصول التي تُحوَّل إلى نقد خلال سنة. والنسبة السريعة تستبعد المخزون لأنه أقل الأصول المتداولة سيولة، وهي أدق في المنشآت الصناعية. والنسبة النقدية تكتفي بالنقد وما يعادله، وهي اختبار الحالة القصوى.'},
 {'type':'p','t':'ومخاطر النسب الثلاث أنها تقيس الرصيد لا التدفق: مخزون بقيمة ١٨٠٬٠٠٠ قد يحتاج سنة ليُبيع، ومدينون بقيمة ١٢٠٬٠٠٠ قد يكون نصفهم متأخرًا. ولهذا تُقرأ السيولة مع دوران المخزون وأعمار المدينين، لأن السيولة الحقيقية هي سرعة التحويل لا حجم الرصيد.'},
 {'type':'h','t':'٢) نسب النشاط ودورة التحويل النقدي'},
 {'type':'p','t':'دوران المخزون = تكلفة المبيعات ÷ متوسط المخزون، ويُحوَّل إلى أيام بالقسمة على ٣٦٥. ودوران المدينين = الإيراد ÷ متوسط المدينين، ويُحوَّل إلى أيام التحصيل. ودوران الدائنين = تكلفة المبيعات ÷ متوسط الدائنين، ويُحوَّل إلى أيام السداد. ودورة التشغيل = أيام المخزون + أيام التحصيل، ودورة التحويل النقدي = دورة التشغيل − أيام السداد.'},
 {'type':'p','t':'ودورة التحويل النقدي هي أهم رقم في إدارة رأس المال العامل: كم يومًا يبقى نقد الشركة محتجزًا في العملية قبل أن يعود. تقصيرها يحرر نقدًا بلا اقتراض ولا زيادة رأس مال، ولهذا يُقاس أداء إدارة رأس المال العامل بها لا بالنسبة المتداولة. وتقصيرها لا يكون على حساب العميل أو المورد بلا حدود، لأن الضغط المفرط على المورد يرفع السعر ويخفض الجودة.'},
 {'type':'h','t':'٣) نسب المديونية'},
 {'type':'p','t':'الدين إلى الأصول = إجمالي الالتزامات ÷ إجمالي الأصول، والدين إلى الحقوق = إجمالي الالتزامات ÷ حقوق الملكية. والثاني أكثر استخدامًا لأنه يقارن تمويل الدائنين بتمويل المالكين. ويُضاف إليهما تغطية الفوائد = الربح قبل الفوائد والضريبة ÷ مصروف الفوائد، وهو اختبار القدرة على خدمة الدين من التشغيل لا من الأصول.'},
 {'type':'p','t':'والرفع المالي يضاعف النتيجة في الاتجاهين: يرفع العائد على الحقوق عندما يكون العائد على الأصول أعلى من تكلفة الدين، ويخفضه ويُسرّع التعثر في الاتجاه المعاكس. ولهذا لا تُقرأ المديونية كرقم مطلق بل مع ثبات التدفق واستقرار القطاع: شركة مرافق بتدفق ثابت تتحمل دينًا لا تتحمله شركة دورة اقتصادية.'},
 {'type':'h','t':'٤) نسب الربحية ودوبونت'},
 {'type':'p','t':'هوامش الربح ثلاثة: الإجمالي = (الإيراد − تكلفة المبيعات) ÷ الإيراد، والتشغيلي = الربح التشغيلي ÷ الإيراد، والصافي = صافي الربح ÷ الإيراد. والعائد على الأصول = صافي الربح ÷ إجمالي الأصول، والعائد على الحقوق = صافي الربح ÷ حقوق الملكية.'},
 {'type':'p','t':'وتحليل دوبونت يفكك العائد على الحقوق إلى ثلاثة محركات: هامش الربح الصافي، ودوران الأصول، ومضاعف الحقوق (الأصول ÷ الحقوق). والعائد = الثلاثة مضروبة. وقيمته أنه يشرح من أين جاء العائد: من التسعير وكفاءة التكلفة، أم من استخدام الأصول، أم من الرفع المالي. وشركتان بعائد واحد قد تكونان مختلفتين تمامًا في المخاطرة، ومن يقرأ الرقم وحده لا يرى الفرق.'},
 {'type':'h','t':'٥) نسب السوق'},
 {'type':'p','t':'ربحية السهم = صافي الربح ÷ عدد الأسهم، ومكرر الربحية = سعر السهم ÷ ربحية السهم، ونسبة التوزيع = توزيعات الأرباح ÷ صافي الربح، والقيمة الدفترية للسهم = حقوق الملكية ÷ عدد الأسهم. وهذه النسب تهم المستثمر لا المدير فقط، لأنها تُقارن بين شركات في السوق نفسه.'},
 {'type':'p','t':'ومكرر الربحية المرتفع يعني توقعات نمو عالية أو سعرًا مبالغًا فيه؛ ولا يُفسر وحده. ونسبة التوزيع المرتفعة قد تعني نضجًا وتدفقًا نقديًا قويًا، أو نقصًا في فرص الاستثمار، أو محاولة لإرضاء المساهمين على حساب إعادة الاستثمار. والسياق هو ما يفرق.'},
 {'type':'h','t':'٦) أثر المعاملات على النسب'},
 {'type':'p','t':'المعاملات تغيّر النسب بطرق غير بديهية: سداد مورد نقدًا يخفض الأصول المتداولة والالتزامات المتداولة بالقيمة نفسها، فإن كانت النسبة أعلى من واحد ارتفعت النسبة المتداولة رغم أن النقد خرج. والاقتراض طويل الأجل لشراء أصل يرفع المديونية بلا تغير في الربحية، فيبدو الأداء أسوأ بلا تغير في التشغيل. وشراء مخزون بالأجل يخفض النسبة السريعة ويرفع النسبة المتداولة.'},
 {'type':'p','t':'والقاعدة أن يُختبر أثر أي معاملة كبيرة على النسب قبل تنفيذها: أي نسبة ستتغير، وهل التغير حقيقي في الجودة المالية أم شكلي في الحساب. وهذا ما يفرق بين إدارة النسب وإدارة النشاط.'},
]

s3 = [
 {'type':'p','t':'أثر النسب على القوائم أنها لا تغيّرها، لكنها تكشف ما يحتاج تعديلًا أو إفصاحًا: نسبة سيولة منخفضة قد تكشف حاجة إلى إعادة هيكلة دين قصير إلى طويل، ودوران مخزون بطيء قد يكشف حاجة إلى تخفيض قيمة، ونسبة مدينين متأخرة تكشف حاجة إلى مخصص أعلى. النسب أداة إنذار مبكر قبل أن يصبح الأثر بندًا في القوائم.'},
 {'type':'p','t':'وفي الإفصاح، يهم ذكر النسب التي تعتمد عليها اتفاقيات التمويل (Covenants) وأي اقتراب من اختراقها، لأن ذلك قد يُصنّف الدين قصير الأجل ويغيّر تصنيف الالتزامات. ويكشف الإفصاح أيضًا أي تغيير في السياسات أثّر في النسب، لأن المقارنة بين سنوات بسياسات مختلفة مضللة.'},
 {'type':'p','t':'وفي التطبيق الإداري، تُستخدم النسب في ثلاثة مواضع: تقييم الأداء الدوري، واختبار الجدوى قبل قرار (شراء أصل، اقتراض، توزيع أرباح)، ومتابعة اتفاقيات التمويل. والقاعدة أن تُختار نسب قليلة معبرة وتُتابع باستمرار، بدل لوحة بعشرين نسبة لا يقرأها أحد. والاختيار يتبع نموذج العمل: منشأة تجزئة تُتابع دوران المخزون ودورة التحويل النقدي، ومنشأة خدمية تُتابع أعمار المدينين والهوامش.'},
]

s4 = [
 {'type':'h','t':'المثال ١: مجموعة نسب من قوائم مختصرة'},
 {'type':'table','title':'القوائم (بالآلاف)','head':['البند','المبلغ','البند','المبلغ'],
  'rows':[['النقد','٥٠','الالتزامات المتداولة','١٥٠'],
          ['المدينون','١٢٠','الدين طويل الأجل','٢٠٠'],
          ['المخزون','١٨٠','حقوق الملكية','٤٥٠'],
          ['الأصول غير المتداولة','٤٥٠','إجمالي الأصول','٨٠٠'],
          ['الإيراد','١٬٢٠٠','تكلفة المبيعات','٧٢٠'],
          ['الربح التشغيلي','١٨٠','مصروف الفوائد','٢٠'],
          ['صافي الربح','١٢٠','عدد الأسهم (ألف)','٦٠']]},
 {'type':'calc','title':'السيولة والمديونية','lines':[
   ['المتداولة = ٣٥٠ ÷ ١٥٠','٢٫٣٣'],
   ['السريعة = (٣٥٠ − ١٨٠) ÷ ١٥٠','١٫١٣'],
   ['النقدية = ٥٠ ÷ ١٥٠','٠٫٣٣'],
   ['الدين إلى الحقوق = ٣٥٠ ÷ ٤٥٠','٠٫٧٨'],
   ['تغطية الفوائد = ١٨٠ ÷ ٢٠','٩ مرات']]},
 {'type':'calc','title':'النشاط والربحية','lines':[
   ['دوران المخزون = ٧٢٠ ÷ ١٨٠','٤ مرات = ٩١ يومًا'],
   ['أيام التحصيل = (١٢٠ ÷ ١٬٢٠٠) × ٣٦٥','٣٦٫٥ يومًا'],
   ['أيام السداد = (١٠٠ ÷ ٧٢٠) × ٣٦٥','٥٠٫٧ يومًا'],
   ['دورة التحويل النقدي = ٩١ + ٣٦٫٥ − ٥٠٫٧','٧٦٫٨ يومًا'],
   ['هامش صافي = ١٢٠ ÷ ١٬٢٠٠','١٠٪'],
   ['العائد على الحقوق = ١٢٠ ÷ ٤٥٠','٢٦٫٧٪']]},
 {'type':'p','t':'القراءة: سيولة مقبولة (٢٫٣٣) لكن السريعة ١٫١٣ تكشف أن نصف الأصول المتداولة مخزون، ودورة التحويل ٧٧ يومًا تعني أن النقد يبقى محتجزًا أكثر من شهرين ونصف قبل أن يعود. وتحسن بسيط في أيام التحصيل من ٣٦ إلى ٣٠ يحرر نقدًا يعادل ٦ أيام من الإيراد، أي نحو ٢٠٬٠٠٠، بلا اقتراض.'},
 {'type':'h','t':'المثال ٢: دوبونت — عائد واحد وطريقان'},
 {'type':'p','t':'الشركة (أ) هامشها ١٠٪ ودوران أصولها ١٫٥ ومضاعف حقوقها ١٫٧٨. والشركة (ب) هامشها ٥٪ ودوران أصولها ٣٫٠ ومضاعف حقوقها ١٫٧٨.'},
 {'type':'calc','title':'التفكيك','lines':[
   ['(أ): ١٠٪ × ١٫٥ × ١٫٧٨','٢٦٫٧٪'],
   ['(ب): ٥٪ × ٣٫٠ × ١٫٧٨','٢٦٫٧٪'],
   ['مصدر العائد في (أ)','هامش تسعير أعلى'],
   ['مصدر العائد في (ب)','دوران أصول أعلى']]},
 {'type':'p','t':'العائد متساوٍ والمخاطرة مختلفة: الشركة (ب) تعمل بهامش رقيق، فأي ارتفاع في التكلفة أو انخفاض في الطلب يمحو ربحها بسرعة، والشركة (أ) تحتمل تقلبًا أكبر لكنها أكثر حساسية لتقلب الأسعار. والقرار لا يُبنى على العائد وحده بل على مصدره وثباته.'},
 {'type':'h','t':'المثال ٣: أثر معاملة على النسب'},
 {'type':'p','t':'الشركة في المثال ١ سدّدت موردًا بمبلغ ٥٠٬٠٠٠ نقدًا.'},
 {'type':'calc','title':'قبل وبعد','lines':[
   ['قبل: ٣٥٠ ÷ ١٥٠','٢٫٣٣'],
   ['بعد: ٣٠٠ ÷ ١٠٠','٣٫٠٠'],
   ['التغير','ارتفاع النسبة المتداولة'],
   ['هل تحسنت السيولة؟','لا، النقد خرج والالتزام نقص']]},
 {'type':'p','t':'هذه هي المفارقة التي تُضلل من يقرأ النسبة وحدها: النسبة ارتفعت والسيولة النقدية انخفضت. والسبب أن النسبة تقيس رصيدًا نسبيًا لا تدفقًا، والقاعدة أن تُقرأ مع النسبة النقدية ومع التدفق التشغيلي، لا بدلًا عنهما.'},
]

s5 = [
 {'type':'ul','items':[
  'النسبة تحوّل الأرقام إلى علاقات تُقارن بين الأحجام.',
  'السيولة: متداولة وسريعة ونقدية، والأخيرة اختبار الحالة القصوى.',
  'دورة التحويل النقدي = أيام المخزون + أيام التحصيل − أيام السداد.',
  'النسب تقيس الأرصدة لا التدفقات، فتُقرأ مع الدوران والأعمار.',
  'الدين إلى الحقوق يقارن تمويل الدائنين بتمويل المالكين.',
  'تغطية الفوائد تقيس خدمة الدين من التشغيل.',
  'دوبونت: العائد على الحقوق = هامش × دوران أصول × مضاعف حقوق.',
  'عائد واحد قد يأتي من التسعير أو من الدوران أو من الرفع.',
  'سداد مورد نقدًا يرفع النسبة المتداولة ويخفض النقد.',
  'النسب تُقرأ في مجموعات ومع سياق القطاع والخطة.'],
 },
 {'type':'note','t':'خطأ شائع: الحكم على الشركة بنسبة سيولة عالية. النسبة المرتفعة قد تكون مخزونًا بطيئًا ومدينين متأخرين، أي أصول لا تتحول إلى نقد. الصواب: قراءة النسبة مع دوران المخزون وأيام التحصيل.'},
 {'type':'note','t':'خطأ شائع آخر: مقارنة نسب شركتين في قطاعين مختلفين. هوامش التجزئة غير هوامش الخدمات، ودوران الأصول في الصناعة غير دورانها في الخدمات، والمقارنة بلا تماثل تُنتج حكمًا خاطئًا.'},
]

ar['summary'] = [
 {'type':'ul','items':[
  'النسب تُقارن ولا تُقرأ فرادى، ولكل قطاع مستوياته.',
  'السيولة ثلاثة مستويات: متداولة، سريعة، نقدية.',
  'النشاط يُقاس بالدوران ويُترجم إلى أيام.',
  'دورة التحويل النقدي هي مقياس إدارة رأس المال العامل.',
  'المديونية تُقرأ مع ثبات التدفق واستقرار القطاع.',
  'الهوامش تقيس التسعير والكفاءة، والعوائد تقيس استخدام رأس المال.',
  'دوبونت يشرح مصدر العائد: هامش أم دوران أم رافعة.',
  'نسب السوق تهم المستثمر وتُقرأ بسياق النمو والتوزيع.',
  'المعاملات تغيّر النسب بطرق غير بديهية تُختبر قبل التنفيذ.',
  'اتفاقيات التمويل تجعل بعض النسب التزامًا لا مؤشرًا.'],
 },
 {'type':'p','t':'الخلاصة: اختر نسبًا قليلة معبرة عن نموذج العمل، واقرأها في مجموعات مع السياق، وفكك العائد إلى مصادره، واختبر أثر أي معاملة كبيرة قبل تنفيذها.'},
]

ar['formulas'] = [
 {'n':'النسبة المتداولة','f':'الأصول المتداولة ÷ الالتزامات المتداولة','note':'رصيد لا تدفق'},
 {'n':'النسبة السريعة','f':'(الأصول المتداولة − المخزون) ÷ الالتزامات المتداولة','note':'أدق في الصناعة'},
 {'n':'النسبة النقدية','f':'النقد ÷ الالتزامات المتداولة','note':'اختبار الحالة القصوى'},
 {'n':'دوران المخزون','f':'تكلفة المبيعات ÷ متوسط المخزون','note':'الأيام = ٣٦٥ ÷ الدوران'},
 {'n':'أيام التحصيل','f':'(المدينون ÷ الإيراد) × ٣٦٥','note':'متوسط أو نهاية الفترة'},
 {'n':'أيام السداد','f':'(الدائنون ÷ تكلفة المبيعات) × ٣٦٥','note':'يُقارن بأيام التحصيل'},
 {'n':'دورة التحويل النقدي','f':'أيام المخزون + أيام التحصيل − أيام السداد','note':'مقياس رأس المال العامل'},
 {'n':'الدين إلى الحقوق','f':'إجمالي الالتزامات ÷ حقوق الملكية','note':'مقياس الرفع'},
 {'n':'تغطية الفوائد','f':'الربح قبل الفوائد والضريبة ÷ الفوائد','note':'خدمة الدين من التشغيل'},
 {'n':'دوبونت','f':'هامش صافي × دوران الأصول × مضاعف الحقوق','note':'يفسر مصدر العائد'},
 {'n':'ربحية السهم','f':'صافي الربح ÷ عدد الأسهم','note':'أساس مكرر الربحية'},
 {'n':'مكرر الربحية','f':'سعر السهم ÷ ربحية السهم','note':'يُقرأ مع النمو'},
]

ar['mcq'] = [
 {'q':'أصول متداولة ٣٥٠٬٠٠٠ منها مخزون ١٨٠٬٠٠٠، والتزامات متداولة ١٥٠٬٠٠٠. ما النسبة السريعة؟','opts':['١٫١٣','٢٫٣٣','٠٫٣٣','١٫٥٠'],'a':0,'why':'(٣٥٠٬٠٠٠ − ١٨٠٬٠٠٠) ÷ ١٥٠٬٠٠٠ = ١٫١٣.'},
 {'q':'تكلفة مبيعات ٧٢٠٬٠٠٠ ومخزون ١٨٠٬٠٠٠. كم يومًا يستغرق المخزون تقريبًا؟','opts':['٩١ يومًا','٤ أيام','١٢٠ يومًا','٦٠ يومًا'],'a':0,'why':'الدوران ٤ مرات، و٣٦٥ ÷ ٤ ≈ ٩١ يومًا.'},
 {'q':'أيام المخزون ٩١ وأيام التحصيل ٣٦ وأيام السداد ٥١. ما دورة التحويل النقدي؟','opts':['٧٦ يومًا','١٢٧ يومًا','٥ يومًا','١٧٨ يومًا'],'a':0,'why':'٩١ + ٣٦ − ٥١ = ٧٦ يومًا.'},
 {'q':'شركتان بعائد على الحقوق ٢٦٫٧٪، إحداهما بهامش ١٠٪ وأخرى ٥٪. ما الذي يفسر الفرق؟','opts':['دوران الأصول الأعلى في الشركة ذات الهامش الأقل','الرفع المالي المختلف','عدد الأسهم','الضريبة'],'a':0,'why':'دوبونت: الهامش الأقل يُعوَّض بدوران أصول أعلى، والعائد نفسه بمخاطرة مختلفة.'},
 {'q':'سداد مورد نقدًا بمبلغ ٥٠٬٠٠٠ والنسبة المتداولة كانت ٢٫٣٣. ماذا يحدث؟','opts':['ترتفع النسبة المتداولة والنقد ينخفض','تنخفض النسبة المتداولة','لا تتغير','ترتفع السيولة النقدية'],'a':0,'why':'انخفاض البسط والمقام بالقيمة نفسها يرفع النسبة حين تكون أكبر من واحد، والنقد خرج.'},
 {'q':'ما الذي تقيسه تغطية الفوائد؟','opts':['القدرة على خدمة الدين من التشغيل','نسبة الدين إلى الأصول','سرعة تحصيل المدينين','ربحية السهم'],'a':0,'why':'تقارن الربح قبل الفوائد والضريبة بمصروف الفوائد.'},
 {'q':'لماذا تُستبعد النسبة المتداولة وحدها للحكم على السيولة؟','opts':['لأنها تقيس رصيدًا لا سرعة تحويل','لأنها تُحسب بالتكلفة','لأنها تعتمد على الضريبة','لأنها لا تشمل النقد'],'a':0,'why':'المخزون والمدينون قد يكونان بطيئين، فتُقرأ مع الدوران والأعمار.'},
 {'q':'أي رقم يُعد الأهم في إدارة رأس المال العامل؟','opts':['دورة التحويل النقدي','النسبة النقدية','مكرر الربحية','هامش الربح الإجمالي'],'a':0,'why':'دورة التحويل النقدي تقيس مدة احتجاز النقد وتقصيرها يحرر نقدًا بلا تمويل جديد.'},
]

ar['essay'] = [
 {'q':'اشرح مجموعات النسب المالية الأربع الرئيسية وما تقيسه كل مجموعة.','a':[
   'السيولة: المتداولة والسريعة والنقدية، وتقيس تغطية الالتزامات قصيرة الأجل بالأصول القابلة للتحويل.',
   'النشاط: دوران المخزون والمدينين والدائنين ودورة التحويل النقدي، وتقيس كفاءة استخدام الأصول.',
   'المديونية: الدين إلى الأصول وإلى الحقوق وتغطية الفوائد، وتقيس الرفع والقدرة على خدمة الدين.',
   'الربحية: الهوامش والعائد على الأصول والحقوق، وتقيس الربح مقابل الإيراد ورأس المال المستخدم.']},
 {'q':'اشرح تحليل دوبونت ولماذا لا يكفي العائد على الحقوق وحده للحكم على الأداء.','a':[
   'العائد على الحقوق = هامش الربح الصافي × دوران الأصول × مضاعف الحقوق.',
   'التفكيك يبين مصدر العائد: التسعير والكفاءة، أو استخدام الأصول، أو الرفع المالي.',
   'شركتان بعائد واحد قد تختلفان في المخاطرة: هامش رقيق مع دوران عالٍ أكثر حساسية لتقلب التكلفة، ورفع عالٍ يزيد خطر التعثر.',
   'القرار يُبنى على مصدر العائد وثباته، لا على الرقم النهائي.']},
 {'q':'كيف تُستخدم النسب في التطبيق الإداري، وما حدودها؟','a':[
   'تُستخدم في تقييم الأداء الدوري، واختبار الجدوى قبل قرار، ومتابعة اتفاقيات التمويل.',
   'الحدود: تقيس الأرصدة لا التدفقات، وتتأثر بالسياسات المحاسبية وبالتجميل قبل تاريخ القوائم.',
   'لا تُقارن بين قطاعات مختلفة بلا تعديل، ولا تُقرأ فرادى بلا سياق أو خطة.',
   'الاختيار يتبع نموذج العمل: نسب قليلة معبرة تُتابع باستمرار أفضل من لوحة بعشرين نسبة.']},
]

en = {}
en['title'] = 'Financial Ratios'
en['sub'] = 'Part 2 · Section A — liquidity, activity, leverage, profitability and market ratios, DuPont analysis, the operating and cash conversion cycles, and how transactions move the ratios, with a full worked example.'

en['tree'] = [
 {'t':'Why ratios','kids':['Turning numbers into comparable relationships','A ratio without context means nothing','Compare with a period, a sector or a plan']},
 {'t':'Liquidity','kids':['Current, quick and cash','Liquid assets against short-term liabilities','Liquidity is not profitability']},
 {'t':'Activity','kids':['Inventory, receivable and payable turnover','Operating and cash conversion cycles','Turnover measures efficiency, not profit']},
 {'t':'Leverage and profitability','kids':['Debt to assets and to equity','Interest coverage','Margins, return on assets and on equity']},
 {'t':'DuPont and market','kids':['Return = margin × turnover × leverage','EPS and price-earnings','Dividend payout and book value']},
]

e1 = [
 {'type':'p','t':'Financial ratios turn the statements into relationships: current assets to current liabilities, profit to capital, inventory to cost of sales. Their value is that they make comparison possible across years of different size and across companies of different size, and reveal what absolute numbers cannot: a company earning one million may be weaker than one earning half a million, because the first uses ten million of capital and the second two.'},
 {'type':'p','t':'The idea this chapter rests on: a ratio is not an answer but a directed question. A current ratio of 2.3 does not say the company is sound; it says current assets cover current liabilities 2.3 times, and the question remains whether that is appropriate for the sector and whether those current assets are really convertible. A ratio read without context produces false confidence, because every ratio has a healthy level that varies by sector, model and scale.'},
 {'type':'p','t':'Ratios are read in groups, not singly: a high liquidity ratio with slow inventory turnover means liquidity trapped in inventory that does not sell, and a high return with high leverage means a return built on risk. The rule is that each ratio is read with its neighbour in the same group, then with the ratios in other groups.'},
 {'type':'note','t':'The governing rule: no ratio without a comparison. Every ratio is shown beside the prior period, the sector average or the plan. A single ratio in isolation is not analysis but an extra number.'},
]

e2 = [
 {'type':'h','t':'1) Liquidity ratios'},
 {'type':'p','t':'The current ratio is current assets divided by current liabilities, measuring coverage of short-term obligations by assets convertible to cash within a year. The quick ratio excludes inventory, the least liquid current asset, and is more informative in manufacturing. The cash ratio uses only cash and equivalents, the extreme test.'},
 {'type':'p','t':'The weakness of all three is that they measure a balance, not a flow: inventory of 180,000 may take a year to sell, and receivables of 120,000 may be half overdue. Liquidity is therefore read with inventory turnover and receivable ageing, because real liquidity is speed of conversion, not size of balance.'},
 {'type':'h','t':'2) Activity ratios and the cash conversion cycle'},
 {'type':'p','t':'Inventory turnover is cost of sales divided by average inventory, converted to days by dividing into 365. Receivable turnover is revenue divided by average receivables, converted to collection days. Payable turnover is cost of sales divided by average payables, converted to payment days. The operating cycle is inventory days plus collection days, and the cash conversion cycle is the operating cycle less payment days.'},
 {'type':'p','t':'The cash conversion cycle is the most important number in working capital management: how many days the company\'s cash stays tied up in the operation before returning. Shortening it releases cash without borrowing or raising capital, which is why working capital performance is measured on it rather than on the current ratio. It cannot be shortened at the customer\'s or supplier\'s expense without limit, because excessive pressure on a supplier raises price and lowers quality.'},
 {'type':'h','t':'3) Leverage ratios'},
 {'type':'p','t':'Debt to assets is total liabilities divided by total assets, and debt to equity is total liabilities divided by equity. The second is more used because it compares creditor funding with owner funding. Interest coverage is earnings before interest and tax divided by interest expense, a test of the ability to service debt from operations rather than from assets.'},
 {'type':'p','t':'Leverage multiplies the result in both directions: it raises return on equity when return on assets exceeds the cost of debt, and lowers it and accelerates distress in the opposite case. Leverage is therefore not read as an absolute number but with the stability of cash flow and the sector: a utility with steady flow carries debt a cyclical company cannot.'},
 {'type':'h','t':'4) Profitability ratios and DuPont'},
 {'type':'p','t':'There are three margins: gross, which is (revenue − cost of sales) ÷ revenue; operating, which is operating profit ÷ revenue; and net, which is net profit ÷ revenue. Return on assets is net profit ÷ total assets, and return on equity is net profit ÷ equity.'},
 {'type':'p','t':'DuPont analysis decomposes return on equity into three drivers: net profit margin, asset turnover and the equity multiplier (assets ÷ equity), with the return being their product. Its value is that it explains where the return comes from: pricing and cost efficiency, asset utilisation, or financial leverage. Two companies with the same return may be entirely different in risk, and a reader who sees only the number misses that.'},
 {'type':'h','t':'5) Market ratios'},
 {'type':'p','t':'Earnings per share is net profit divided by the number of shares, the price-earnings ratio is share price divided by EPS, the payout ratio is dividends divided by net profit, and book value per share is equity divided by shares. These matter to the investor as well as the manager, because they compare companies in the same market.'},
 {'type':'p','t':'A high price-earnings ratio implies high growth expectations or an overpriced share, and is not interpreted alone. A high payout ratio may mean maturity and strong cash flow, a shortage of investment opportunities, or an attempt to satisfy shareholders at the expense of reinvestment. Context is what distinguishes them.'},
 {'type':'h','t':'6) How transactions move the ratios'},
 {'type':'p','t':'Transactions change ratios in counter-intuitive ways: paying a supplier in cash reduces current assets and current liabilities by the same amount, so where the ratio is above one the current ratio rises even though cash has left. Borrowing long term to buy an asset raises leverage with no change in profitability, so performance looks worse with no change in operations. Buying inventory on credit lowers the quick ratio and raises the current ratio.'},
 {'type':'p','t':'The rule is to test the effect of any large transaction on the ratios before executing it: which ratio changes, and is the change real in financial quality or merely arithmetic. That is what separates managing ratios from managing the business.'},
]

e3 = [
 {'type':'p','t':'Ratios do not change the statements, but they reveal what needs adjustment or disclosure: a weak current ratio may show a need to restructure short-term into long-term debt, slow inventory turnover may show a need for a write-down, and overdue receivables show a need for a higher allowance. Ratios are an early warning before the effect becomes a line in the statements.'},
 {'type':'p','t':'On disclosure, the ratios on which financing covenants depend matter, as does any approach to breaching them, because that may reclassify debt as current and change the classification of liabilities. Disclosure also covers any policy change that affected the ratios, because comparing years under different policies misleads.'},
 {'type':'p','t':'In management use, ratios serve three purposes: periodic performance assessment, feasibility testing before a decision such as buying an asset, borrowing or distributing dividends, and covenant monitoring. The rule is to choose a few telling ratios and follow them consistently rather than a dashboard of twenty that nobody reads. The choice follows the business model: a retailer follows inventory turnover and the cash conversion cycle, a service business follows receivable ageing and margins.'},
]

e4 = [
 {'type':'h','t':'Example 1: a ratio set from abbreviated statements'},
 {'type':'table','title':'Statements (thousands)','head':['Item','Amount','Item','Amount'],
  'rows':[['Cash','50','Current liabilities','150'],
          ['Receivables','120','Long-term debt','200'],
          ['Inventory','180','Equity','450'],
          ['Non-current assets','450','Total assets','800'],
          ['Revenue','1,200','Cost of sales','720'],
          ['Operating profit','180','Interest expense','20'],
          ['Net profit','120','Shares (thousands)','60']]},
 {'type':'calc','title':'Liquidity and leverage','lines':[
   ['Current = 350 ÷ 150','2.33'],
   ['Quick = (350 − 180) ÷ 150','1.13'],
   ['Cash = 50 ÷ 150','0.33'],
   ['Debt to equity = 350 ÷ 450','0.78'],
   ['Interest cover = 180 ÷ 20','9 times']]},
 {'type':'calc','title':'Activity and profitability','lines':[
   ['Inventory turnover = 720 ÷ 180','4 times = 91 days'],
   ['Collection days = (120 ÷ 1,200) × 365','36.5 days'],
   ['Payment days = (100 ÷ 720) × 365','50.7 days'],
   ['Cash conversion cycle = 91 + 36.5 − 50.7','76.8 days'],
   ['Net margin = 120 ÷ 1,200','10%'],
   ['Return on equity = 120 ÷ 450','26.7%']]},
 {'type':'p','t':'Reading: liquidity is acceptable at 2.33, but the quick ratio of 1.13 shows half of current assets is inventory, and a 77-day cycle means cash is tied up for more than two and a half months. A modest improvement in collection days from 36 to 30 releases cash equal to six days of revenue, about 20,000, with no borrowing.'},
 {'type':'h','t':'Example 2: DuPont, one return and two routes'},
 {'type':'p','t':'Company A has a 10% margin, asset turnover of 1.5 and an equity multiplier of 1.78. Company B has a 5% margin, turnover of 3.0 and the same multiplier.'},
 {'type':'calc','title':'Decomposition','lines':[
   ['A: 10% × 1.5 × 1.78','26.7%'],
   ['B: 5% × 3.0 × 1.78','26.7%'],
   ['Source of the return in A','Higher pricing margin'],
   ['Source of the return in B','Higher asset turnover']]},
 {'type':'p','t':'The return is identical and the risk is not: company B runs on a thin margin, so any rise in cost or fall in demand wipes out its profit quickly, while company A absorbs more variation but is more sensitive to price movements. The decision rests on the source and stability of the return, not on the number alone.'},
 {'type':'h','t':'Example 3: the effect of a transaction on the ratios'},
 {'type':'p','t':'The company in example 1 pays a supplier 50,000 in cash.'},
 {'type':'calc','title':'Before and after','lines':[
   ['Before: 350 ÷ 150','2.33'],
   ['After: 300 ÷ 100','3.00'],
   ['Change','Current ratio rises'],
   ['Has liquidity improved?','No, cash left and the liability fell']]},
 {'type':'p','t':'This is the paradox that misleads anyone reading the ratio alone: the ratio rose and cash liquidity fell. The cause is that the ratio measures a relative balance, not a flow, and the rule is to read it with the cash ratio and operating cash flow rather than instead of them.'},
]

e5 = [
 {'type':'ul','items':[
  'A ratio turns numbers into comparable relationships across sizes.',
  'Liquidity: current, quick and cash, the last being the extreme test.',
  'Cash conversion cycle = inventory days + collection days − payment days.',
  'Ratios measure balances, not flows, so read them with turnover and ageing.',
  'Debt to equity compares creditor funding with owner funding.',
  'Interest coverage tests debt service from operations.',
  'DuPont: return on equity = margin × asset turnover × equity multiplier.',
  'One return may come from pricing, from turnover or from leverage.',
  'Paying a supplier in cash raises the current ratio and lowers cash.',
  'Ratios are read in groups and against sector context and plan.'],
 },
 {'type':'note','t':'Common mistake: judging a company sound on a high current ratio. The high ratio may be slow inventory and overdue receivables, assets that do not become cash. Correct: read the ratio with inventory turnover and collection days.'},
 {'type':'note','t':'Another common mistake: comparing ratios of companies in different sectors. Retail margins are not service margins, and asset turnover in manufacturing is not that of services, so comparison without comparability produces a wrong judgement.'},
]

en['summary'] = [
 {'type':'ul','items':[
  'Ratios are compared, not read alone, and each sector has its levels.',
  'Liquidity has three levels: current, quick, cash.',
  'Activity is measured by turnover and translated into days.',
  'The cash conversion cycle is the measure of working capital management.',
  'Leverage is read with cash flow stability and sector stability.',
  'Margins measure pricing and efficiency; returns measure capital use.',
  'DuPont explains the source of the return: margin, turnover or leverage.',
  'Market ratios matter to investors and are read with growth and payout.',
  'Transactions move ratios counter-intuitively and are tested before execution.',
  'Financing covenants make some ratios an obligation, not an indicator.'],
 },
 {'type':'p','t':'The conclusion: choose a few ratios that reflect the business model, read them in groups with context, decompose the return into its sources, and test the effect of any large transaction before it happens.'},
]

en['formulas'] = [
 {'n':'Current ratio','f':'Current assets ÷ current liabilities','note':'A balance, not a flow'},
 {'n':'Quick ratio','f':'(Current assets − inventory) ÷ current liabilities','note':'Sharper in manufacturing'},
 {'n':'Cash ratio','f':'Cash ÷ current liabilities','note':'The extreme test'},
 {'n':'Inventory turnover','f':'Cost of sales ÷ average inventory','note':'Days = 365 ÷ turnover'},
 {'n':'Collection days','f':'(Receivables ÷ revenue) × 365','note':'Average or period end'},
 {'n':'Payment days','f':'(Payables ÷ cost of sales) × 365','note':'Compare with collection days'},
 {'n':'Cash conversion cycle','f':'Inventory days + collection days − payment days','note':'Working capital measure'},
 {'n':'Debt to equity','f':'Total liabilities ÷ equity','note':'Leverage measure'},
 {'n':'Interest coverage','f':'EBIT ÷ interest expense','note':'Debt service from operations'},
 {'n':'DuPont','f':'Net margin × asset turnover × equity multiplier','note':'Explains the source of return'},
 {'n':'Earnings per share','f':'Net profit ÷ number of shares','note':'Basis of the P/E'},
 {'n':'Price-earnings','f':'Share price ÷ earnings per share','note':'Read with growth'},
]

en['mcq'] = [
 {'q':'Current assets 350,000 including inventory 180,000, current liabilities 150,000. What is the quick ratio?','opts':['1.13','2.33','0.33','1.50'],'a':0,'why':'(350,000 − 180,000) ÷ 150,000 = 1.13.'},
 {'q':'Cost of sales 720,000 and inventory 180,000. Roughly how many days of inventory?','opts':['91 days','4 days','120 days','60 days'],'a':0,'why':'Turnover of 4 times, and 365 ÷ 4 ≈ 91 days.'},
 {'q':'Inventory days 91, collection days 36 and payment days 51. What is the cash conversion cycle?','opts':['76 days','127 days','5 days','178 days'],'a':0,'why':'91 + 36 − 51 = 76 days.'},
 {'q':'Two companies have a 26.7% return on equity, one with a 10% margin and one with 5%. What explains it?','opts':['Higher asset turnover in the lower-margin company','Different leverage','Number of shares','Tax'],'a':0,'why':'DuPont: the lower margin is offset by higher asset turnover, same return with different risk.'},
 {'q':'Paying a supplier 50,000 in cash when the current ratio was 2.33. What happens?','opts':['The current ratio rises and cash falls','The current ratio falls','Nothing changes','Cash liquidity improves'],'a':0,'why':'Reducing numerator and denominator by the same amount raises a ratio above one, while cash leaves.'},
 {'q':'What does interest coverage measure?','opts':['Ability to service debt from operations','Debt to assets','Speed of collection','Earnings per share'],'a':0,'why':'It compares EBIT with the interest expense.'},
 {'q':'Why is the current ratio alone insufficient for liquidity?','opts':['Because it measures a balance, not speed of conversion','Because it is computed at cost','Because it depends on tax','Because it excludes cash'],'a':0,'why':'Inventory and receivables may be slow, so it is read with turnover and ageing.'},
 {'q':'Which figure is the most important in working capital management?','opts':['The cash conversion cycle','The cash ratio','The price-earnings ratio','The gross margin'],'a':0,'why':'The cash conversion cycle measures how long cash is tied up, and shortening it releases cash without new funding.'},
]

en['essay'] = [
 {'q':'Explain the four main groups of financial ratios and what each measures.','a':[
   'Liquidity: current, quick and cash, measuring coverage of short-term liabilities by convertible assets.',
   'Activity: inventory, receivable and payable turnover and the cash conversion cycle, measuring asset efficiency.',
   'Leverage: debt to assets and to equity and interest coverage, measuring leverage and debt service capacity.',
   'Profitability: margins, return on assets and return on equity, measuring profit against revenue and capital employed.']},
 {'q':'Explain DuPont analysis and why return on equity alone is not enough to judge performance.','a':[
   'Return on equity = net profit margin × asset turnover × equity multiplier.',
   'The decomposition shows the source of the return: pricing and efficiency, asset utilisation, or leverage.',
   'Two companies with the same return may differ in risk: a thin margin with high turnover is more sensitive to cost swings, and high leverage raises distress risk.',
   'The decision rests on the source and stability of the return, not on the final number.']},
 {'q':'How are ratios used in management, and what are their limits?','a':[
   'They are used in periodic performance assessment, feasibility testing before a decision, and covenant monitoring.',
   'Limits: they measure balances not flows, and they are affected by accounting policy and by window dressing before the statement date.',
   'They cannot be compared across different sectors without adjustment, and cannot be read alone without context or plan.',
   'The choice follows the business model: a few telling ratios followed consistently beat a dashboard of twenty.']},
]

data = {
 'slug':'p2-02',
 'crumb_ar':'الجزء الثاني · القسم أ · الموضوع ٢',
 'crumb_en':'Part 2 · Section A · Topic 2',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p2-02.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
