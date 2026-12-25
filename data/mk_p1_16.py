# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'تحسين العمليات والجودة'
ar['sub'] = 'الجزء الأول · القسم د — قياس العملية وزمن الدورة والطاقة، وتحسينها بمنهجيات دورة التحسين وستة سيجما والكايزن والمقارنة المرجعية، وتكاليف الجودة الأربعة ومقايضتها، مع أمثلة رقمية محلولة.'

ar['tree'] = [
 {'t':'قياس العملية','kids':[
   'الطاقة يحددها أبطأ خطوة','زمن الدورة يحدد سرعة التسليم',
   'الانتظار هو أكبر جزء مخفي في الزمن']},
 {'t':'منهجيات التحسين','kids':[
   'دورة التخطيط والتنفيذ والفحص والتصحيح','ستة سيجما: تعريف وقياس وتحليل وتحسين وضبط',
   'الكايزن تحسين صغير مستمر','المقارنة المرجعية تبحث عن الأفضل خارجًا']},
 {'t':'تكاليف الجودة','kids':[
   'الوقاية والتقييم والفشل الداخلي والخارجي','الأربعة تُجمع في تكلفة الجودة',
   'الاستثمار في الوقاية يخفض الفشل أكثر من قيمته']},
 {'t':'سلسلة القيمة','kids':[
   'الأنشطة التي تضيف قيمة والتي لا تضيف','التحسين يستهدف ما لا يضيف قيمة',
   'العميل هو من يحدد القيمة']},
 {'t':'قياس الأثر','kids':[
   'الوفر والتكلفة والمخاطرة','مؤشرات لا تتحسن إلا على حساب غيرها',
   'التحسين المستدام يحتاج ضابطًا لا حملة']},
]

s1 = [
 {'type':'p','t':'تحسين العمليات هو العمل على الطريقة التي يُنتج بها العمل، لا على المنتج نفسه: كيف ينتقل الطلب من الاستلام إلى التسليم، وأين ينتظر، وأين يُعاد العمل، وأين تُستهلك الموارد بلا مقابل. وتحسين الجودة هو الوجه الآخر للعملة نفسه: كل عيب يُكتشف متأخرًا يستهلك موارد لم تنتج قيمة، وكل عيب يصل إلى العميل يستهلك سمعتك أيضًا.'},
 {'type':'p','t':'الفكرة التي يقوم عليها الفصل: لا تُحسّن ما لا تقيسه، ولا تقيس ما لا يؤثر في العميل. العملية تُقاس بأربعة أرقام: الطاقة، أي أقصى ما يمكن إنتاجه في زمن معين؛ وزمن الدورة، أي الزمن بين بداية أول خطوة ونهاية آخرها؛ ونسبة الوقت الذي يضيف قيمة؛ ومعدل العيوب أو نسبة الإنجاز من المرة الأولى. وكل تحسين يجب أن يحرك واحدًا منها على الأقل، وإلا فهو نشاط لا نتيجة.'},
 {'type':'p','t':'وفي الجودة، الخطأ الشائع هو التعامل معها كتكلفة إضافية: فحص أكثر، مواصفات أشد، موظفون أكثر. والصحيح أن الجودة مزيج من تكاليف: تكلفة الوقاية وتكلفة التقييم وتكلفة الفشل الداخلي وتكلفة الفشل الخارجي، والتحسين هو إعادة توزيع هذا المزيج بحيث ينخفض مجموعه، لا زيادة بند على حساب لا شيء.'},
 {'type':'note','t':'القاعدة الحاكمة: كل تحسين يُقاس بثلاثة أرقام قبل وبعد: الزمن، والتكلفة، ومعدل العيب. التحسين الذي لا يُظهر رقمًا متحسنًا ليس تحسينًا بل تغييرًا، ولو شعر الفريق أنه أنجز شيئًا.'},
]

s2 = [
 {'type':'h','t':'١) قياس العملية: الطاقة وعنق الزجاجة وزمن الدورة'},
 {'type':'p','t':'العملية سلسلة خطوات، ولكل خطوة طاقة. وطاقة العملية كلها تساوي طاقة أضعف خطوة، وليست مجموع الطاقات ولا متوسطها. وهذه الخطوة هي عنق الزجاجة، وهي وحدها التي يرفع تحسينها مخرجات العملية. وتحسين خطوة أخرى يزيد المخزون العالق أمام عنق الزجاجة ولا يزيد التسليم.'},
 {'type':'p','t':'وزمن الدورة هو مجموع زمن المعالجة وزمن الانتظار وزمن النقل وزمن الفحص. وفي معظم العمليات الإدارية والإنتاجية يكون الانتظار أكبر بكثير من المعالجة، ولهذا فإن تقصير الانتظار يعطي أكبر مكسب بأقل استثمار. ونسبة الوقت الذي يضيف قيمة هي زمن المعالجة مقسومًا على زمن الدورة، وهي غالبًا نسبة صغيرة تُفاجئ من يقيسها أول مرة.'},
 {'type':'p','t':'ومعدل الإنجاز من المرة الأولى يقيس نسبة الوحدات التي تعبر العملية كاملة بلا إعادة عمل. وهو أدق من نسبة العيوب، لأن إعادة العمل تستهلك طاقة العملية مرتين ولا تظهر في عدّ العيوب إذا كان العيب قد أُصلح قبل التسليم.'},
 {'type':'h','t':'٢) منهجيات التحسين'},
 {'type':'p','t':'دورة التحسين الأساسية أربع خطوات: خطط، ثم نفّذ على نطاق صغير، ثم افحص النتيجة، ثم ثبّت أو صحّح. وقوتها في أنها تمنع التحسين الكبير بلا اختبار، وتجعل التعلّم سريعًا ورخيصًا. وستة سيجما تتبع المنطق نفسه بخمس مراحل: تعريف المشكلة وأثرها على العميل، وقياس الوضع الحالي رقميًا، وتحليل أسباب الجذر، وتحسين العملية، ثم ضبط التحسين بضوابط تمنع الارتداد.'},
 {'type':'p','t':'والكايزن هو التحسين المستمر الصغير الذي يقوم به من يعملون في العملية، لا مشروع كبير من إدارة عليا. وقيمته أنه يبني عادة النظر إلى الهدر كل يوم، وأنه لا يحتاج استثمارًا. والمقارنة المرجعية هي البحث عن أفضل ممارسة خارج المنشأة، سواء عند منافس أو في قطاع آخر، وقياس الفجوة بين أدائك وأداء الأفضل، ثم تكييف الممارسة لا نسخها.'},
 {'type':'p','t':'وتحليل سلسلة القيمة يقسّم الأنشطة إلى ما يضيف قيمة في نظر العميل وما لا يضيفها، وما لا يضيف قيمة إما يُلغى أو يُقلّص أو يُعاد ترتيبه. والاختبار: هل يدفع العميل مقابل هذا النشاط؟ إن كان الجواب لا، فهو مرشح للإلغاء أو التبسيط، ما لم يكن لازمًا لسبب تنظيمي أو قانوني.'},
 {'type':'h','t':'٣) تكاليف الجودة الأربعة'},
 {'type':'table','title':'بندات تكلفة الجودة','head':['البند','أمثلة','اتجاهه مع التحسين'],
  'rows':[['الوقاية','تدريب، تصميم العملية، صيانة وقائية، اختيار المورد','يرتفع'],
          ['التقييم','فحص، اختبار، تدقيق جودة','يرتفع قليلًا ثم ينخفض'],
          ['الفشل الداخلي','إعادة عمل، خردة، توقف','ينخفض'],
          ['الفشل الخارجي','ضمان، إرجاع، شكاوى، فقدان عميل','ينخفض كثيرًا']]},
 {'type':'p','t':'وتُجمع البنود الأربعة في تكلفة الجودة، وتُقاس كنسبة من المبيعات. والملاحظة العملية الثابتة: كل ريال يُستثمر في الوقاية يخفض الفشل بأكثر من قيمته، لأن تكلفة العيب تزيد كلما تحرك في العملية بعيدًا عن مصدره؛ عيب في التصميم يُصلح بجنيه، وفي الإنتاج بعشرة، وعند العميل بمئة.'},
 {'type':'p','t':'ولذلك يُقاس الأداء بتكلفة الجودة الإجمالية لا بند واحد منها. منشأة تخفض الفحص لخفض التكلفة قد تخفض التقييم وترفع الفشل الخارجي أضعافًا، فتظهر وفورة في بند وخسارة في الإجمالي، وغالبًا لا تظهر الخسارة في نفس الفترة.'},
 {'type':'h','t':'٤) الجودة في الخدمات'},
 {'type':'p','t':'الخدمة تُقاس بأبعاد مختلفة: الموثوقية، والاستجابة، والكفاءة، والتعاطف، والملموسية، وزمن الانتظار. والفرق الجوهري أن الخدمة تُنتج وتُستهلك في اللحظة نفسها، فلا يوجد فحص قبل التسليم؛ ولهذا ينتقل التركيز من فحص المخرج إلى تصميم العملية والتدريب والتوحيد، أي إلى الوقاية بالكامل تقريبًا.'},
]

s3 = [
 {'type':'p','t':'أثر تحسين العمليات على القوائم يظهر في ثلاثة مواضع: انخفاض تكلفة المبيعات بسبب تقليل الهدر وإعادة العمل، وانخفاض المخزون بسبب تقصير زمن الدورة، وانخفاض المصروفات البيعية والإدارية بسبب تقليل الأخطاء والاستفسارات المتكررة. وكلها تحسينات حقيقية إذا ظهرت في الفترة اللاحقة، لا في تقرير المشروع.'},
 {'type':'p','t':'وفي الإفصاح، تكاليف الجودة ليست بندًا في القوائم، لكنها تُكشف في التقارير الإدارية لأنها مؤشر إداري لا محاسبي. أما ما يظهر في القوائم فهو أثرها: خردة وإعادة عمل داخل تكلفة الإنتاج، وضمانات ومخصصات في الالتزامات، وشهرة أو التزام إذا كان العيب جوهرًا في منتج مُباع.'},
 {'type':'p','t':'وفي التطبيق الإداري، مشروع التحسين يُقيّم بثلاثة أرقام: الوفر السنوي المتوقع، وتكلفة التنفيذ، والمخاطرة التي يخفضها أو يرفعها. والوفر يُحسب بالفرق في التكلفة والطاقة والساعات، لا بالنسبة المئوية للتحسن، لأن النسبة قد تبدو كبيرة على قاعدة صغيرة. ويُفضّل مشروع صغير بوفر مؤكد على مشروع كبير بوفر متوقع.'},
 {'type':'p','t':'ويُحذر من مؤشر واحد: خفض زمن الدورة بتقليل الفحص يرفع العيوب، وخفض التكلفة بإلغاء الصيانة يرفع التوقف، ورفع معدل الإنجاز من المرة الأولى بزيادة الفحص يرفع تكلفة التقييم. لذلك تُقرأ المؤشرات معًا، ويُكتب أثر كل تحسين على المؤشرات الأخرى قبل تنفيذه.'},
]

s4 = [
 {'type':'h','t':'المثال ١: عنق الزجاجة وطاقة العملية'},
 {'type':'p','t':'عملية من ثلاث خطوات: الاستلام ١٢٠ وحدة في الساعة، والتجميع ٩٠، والتغليف ١٥٠. الطلب ١٠٠ وحدة في الساعة.'},
 {'type':'calc','title':'الطاقة والاستغلال','lines':[
   ['طاقة العملية = أقل الخطوات','٩٠ وحدة في الساعة'],
   ['عنق الزجاجة','التجميع'],
   ['الاستغلال عند طلب ١٠٠','١٠٠٪ من الطاقة، والعملية لا تلبي الطلب'],
   ['الوحدات المفقودة في وردية ٨ ساعات','٨٠ وحدة'],
   ['رفع التغليف إلى ٢٠٠','لا يزيد المخرجات شيئًا']]},
 {'type':'p','t':'الخلاصة: استثمار ٥٠ ألفًا في التغليف لا يحرك مخرجات العملية، واستثمار أقل في التجميع يرفعها. وتحديد عنق الزجاجة قبل الاستثمار هو الفرق بين تحسين وتبديد.'},
 {'type':'h','t':'المثال ٢: تكلفة الجودة ومقايضتها'},
 {'type':'p','t':'مبيعات ١٠٬٠٠٠٬٠٠٠. تكاليف الجودة الحالية: وقاية ٨٠٬٠٠٠، وتقييم ٦٠٬٠٠٠، وفشل داخلي ٩٠٬٠٠٠، وفشل خارجي ١٥٠٬٠٠٠.'},
 {'type':'calc','title':'الوضع الحالي','lines':[
   ['إجمالي تكلفة الجودة = ٨٠٬٠٠٠ + ٦٠٬٠٠٠ + ٩٠٬٠٠٠ + ١٥٠٬٠٠٠','٣٨٠٬٠٠٠'],
   ['كنسبة من المبيعات','٣٫٨٪'],
   ['نسبة الوقاية من الإجمالي','٢١٪'],
   ['نسبة الفشل من الإجمالي','٦٣٪']]},
 {'type':'calc','title':'بعد استثمار ٦٠٬٠٠٠ في الوقاية','lines':[
   ['وقاية ١٤٠٬٠٠٠، تقييم ٥٠٬٠٠٠',''],
   ['فشل داخلي ينخفض إلى ٥٠٬٠٠٠، وخارجي إلى ٧٠٬٠٠٠',''],
   ['الإجمالي الجديد','٣١٠٬٠٠٠ (٣٫١٪)'],
   ['الوفر الصافي','٧٠٬٠٠٠ سنويًا']]},
 {'type':'p','t':'لاحظ أن التقييم انخفض أيضًا، لأن العملية صارت تُنتج صحيحًا من المرة الأولى فقلّت حاجة الفحص. هذا هو نمط التحسين الناضج: الوقاية ترتفع، والفشل ينهار، والإجمالي ينخفض. أما خفض التقييم وحده فعادةً يرفع الفشل الخارجي بأكثر مما وُفّر.'},
 {'type':'h','t':'المثال ٣: إعادة العمل وأثرها على الطاقة'},
 {'type':'p','t':'معدل الإنجاز من المرة الأولى ٩٢٪، والوحدات المطلوبة ١٠٬٠٠٠، وزمن إعادة العمل يساوي زمن التصنيع.'},
 {'type':'calc','title':'الحساب','lines':[
   ['الوحدات المعاد تصنيعها = ١٠٬٠٠٠ × ٨٪','٨٠٠ وحدة'],
   ['الطاقة المستهلكة فعليًا = ١٠٬٠٠٠ + ٨٠٠','١٠٬٨٠٠ وحدة'],
   ['تكلفة متغيرة ٤٠ للوحدة: ٨٠٠ × ٤٠','٣٢٬٠٠٠ هدر'],
   ['الطاقة المفقودة كنسبة','٨٪ من الطاقة']]},
 {'type':'p','t':'الـ٨٪ تبدو صغيرة، لكنها تعني ٨٪ من الطاقة لا تُسلّم للعميل، و٣٢٬٠٠٠ تكلفة متغيرة تذهب إلى لا شيء، قبل حساب الأثر على المواعيد. ولهذا يُقاس التحسين بمعدل الإنجاز من المرة الأولى لا بنسبة العيوب المكتشفة.'},
]

s5 = [
 {'type':'ul','items':[
  'طاقة العملية تساوي طاقة أبطأ خطوة، وليست مجموع الطاقات.',
  'تحسين غير عنق الزجاجة يزيد المخزون العالق لا المخرجات.',
  'زمن الدورة = معالجة + انتظار + نقل + فحص، والانتظار أكبر عادةً.',
  'معدل الإنجاز من المرة الأولى أدق من نسبة العيوب.',
  'ستة سيجما: تعريف، قياس، تحليل، تحسين، ضبط.',
  'تكاليف الجودة أربعة: وقاية، تقييم، فشل داخلي، فشل خارجي.',
  'تكلفة العيب تتضاعف كلما تحرك بعيدًا عن مصدره.',
  'خفض الفحص وحده يرفع الفشل الخارجي بأكثر مما يوفر.',
  'المقارنة المرجعية تبحث عن الأفضل خارجًا ثم تكيّف لا تنسخ.',
  'التحسين بلا ضابط يرتد إلى الحالة الأولى.'],
 },
 {'type':'note','t':'خطأ شائع: قياس التحسين بالنسبة المئوية للتحسن لا بالوفر المطلق. تحسن ٥٠٪ في بند قيمته ٤٬٠٠٠ لا يعني شيئًا أمام تحسن ٥٪ في بند قيمته ٤٠٠٬٠٠٠، والقرار يجب أن يتبع الوفر لا النسبة.'},
 {'type':'note','t':'خطأ شائع آخر: إعلان نجاح المشروع عند نهاية التنفيذ. التحسين يُقاس بعد ثلاث دورات على الأقل من التشغيل، وبعد أن تُثبت الضوابط أنها تمنع الارتداد.'},
]

ar['summary'] = [
 {'type':'ul','items':[
  'تحسين العمليات يهدف إلى الزمن والتكلفة والجودة معًا لا إلى واحد منها.',
  'عنق الزجاجة يحدد طاقة العملية، وتحسينه وحده يرفع المخرجات.',
  'الانتظار أكبر مكوّن في زمن الدورة عادةً، وتقصيره أرخص تحسين.',
  'دورة التحسين وستة سيجما والكايزن تختلف في الحجم لا في المنطق.',
  'سلسلة القيمة تفصل ما يدفع العميل مقابله عما لا يدفع.',
  'تكلفة الجودة = وقاية + تقييم + فشل داخلي + فشل خارجي.',
  'الوقاية أرخص من الفشل، وكلما تأخر اكتشاف العيب تضاعفت تكلفته.',
  'التحسين يحتاج ضابطًا يمنع الارتداد ويحتاج قياسًا بعد التنفيذ.'],
 },
 {'type':'p','t':'الخلاصة: قِس العملية قبل تحسينها، واستهدف عنق الزجاجة والانتظار وإعادة العمل، وانقل الإنفاق من الفشل إلى الوقاية، وأغلق كل تحسين بضابط يثبته.'},
]

ar['formulas'] = [
 {'n':'طاقة العملية','f':'أقل طاقة بين خطوات العملية','note':'هي عنق الزجاجة'},
 {'n':'الاستغلال','f':'المخرجات الفعلية ÷ الطاقة','note':'لا يتجاوز ١٠٠٪'},
 {'n':'زمن الدورة','f':'معالجة + انتظار + نقل + فحص','note':'الانتظار أكبر عادة'},
 {'n':'نسبة الوقت المضيف للقيمة','f':'زمن المعالجة ÷ زمن الدورة','note':'نسبة صغيرة في الغالب'},
 {'n':'معدل الإنجاز من المرة الأولى','f':'الوحدات السليمة أول مرة ÷ الوحدات الداخلة','note':'أدق من نسبة العيوب'},
 {'n':'تكلفة الجودة','f':'وقاية + تقييم + فشل داخلي + فشل خارجي','note':'تُقاس كنسبة من المبيعات'},
 {'n':'تكلفة الفشل','f':'فشل داخلي + فشل خارجي','note':'تتضاعف كلما تأخر الاكتشاف'},
 {'n':'وفر مشروع تحسين','f':'(التكلفة قبل − التكلفة بعد) × حجم النشاط','note':'بالقيمة لا بالنسبة'},
 {'n':'الوحدات المعاد تصنيعها','f':'الوحدات المطلوبة × (١ − معدل الإنجاز أول مرة)','note':'تستهلك طاقة إضافية'},
]

ar['mcq'] = [
 {'q':'عملية بخطوات ١٢٠ و٩٠ و١٥٠ وحدة في الساعة. ما طاقة العملية؟','opts':['٩٠ وحدة في الساعة','١٢٠ وحدة في الساعة','١٥٠ وحدة في الساعة','٣٦٠ وحدة في الساعة'],'a':0,'why':'طاقة العملية تساوي طاقة أبطأ خطوة، وهي ٩٠.'},
 {'q':'أين يُستثمر أولًا في العملية السابقة؟','opts':['في خطوة التجميع لأنها عنق الزجاجة','في خطوة التغليف لأنها الأبطأ في التكلفة','في الاستلام لرفع المخزون','في الثلاث خطوات بالتساوي'],'a':0,'why':'تحسين غير عنق الزجاجة لا يزيد مخرجات العملية.'},
 {'q':'تكلفة الجودة: وقاية ٨٠٬٠٠٠، تقييم ٦٠٬٠٠٠، فشل داخلي ٩٠٬٠٠٠، فشل خارجي ١٥٠٬٠٠٠. ما الإجمالي؟','opts':['٣٨٠٬٠٠٠','٣٠٠٬٠٠٠','٢٤٠٬٠٠٠','٤٢٠٬٠٠٠'],'a':0,'why':'٨٠٬٠٠٠ + ٦٠٬٠٠٠ + ٩٠٬٠٠٠ + ١٥٠٬٠٠٠ = ٣٨٠٬٠٠٠.'},
 {'q':'لماذا تكون الوقاية أرخص من الفشل؟','opts':['لأن تكلفة العيب تتضاعف كلما تحرك بعيدًا عن مصدره','لأن الوقاية لا تحتاج موازنة','لأن الفحص يغني عنها','لأن العميل يتحمل التكلفة'],'a':0,'why':'العيب المُصلح في التصميم أرخص بكثير من العيب المكتشف عند العميل.'},
 {'q':'ما مراحل ستة سيجما بالترتيب؟','opts':['تعريف، قياس، تحليل، تحسين، ضبط','تخطيط، تنفيذ، فحص، تصحيح','تحليل، تعريف، ضبط، قياس','قياس، ضبط، تحليل، تعريف'],'a':0,'why':'DMAIC: تعريف وقياس وتحليل وتحسين وضبط.'},
 {'q':'معدل الإنجاز من المرة الأولى ٩٢٪ وطلب ١٠٬٠٠٠ وحدة. كم وحدة تُعاد؟','opts':['٨٠٠','٩٢٠','٨٠','١٬٠٠٠'],'a':0,'why':'١٠٬٠٠٠ × ٨٪ = ٨٠٠ وحدة.'},
 {'q':'ما أكبر مكوّن في زمن الدورة عادةً في العمليات الإدارية؟','opts':['زمن الانتظار','زمن المعالجة','زمن النقل','زمن الفحص'],'a':0,'why':'الانتظار يستهلك معظم الزمن عادة، وتقصيره يعطي أكبر مكسب بأقل تكلفة.'},
 {'q':'ما الفرق الجوهري في الجودة بين الخدمة والمنتج؟','opts':['الخدمة تُنتج وتُستهلك في اللحظة نفسها فلا فحص قبل التسليم','الخدمة لا تُقاس','الخدمة لا تحتاج وقاية','الخدمة لا عيوب فيها'],'a':0,'why':'غياب الفحص قبل التسليم ينقل التركيز إلى تصميم العملية والوقاية.'},
]

ar['essay'] = [
 {'q':'اشرح كيف تُقاس العملية، ولماذا يجب استهداف عنق الزجاجة قبل أي استثمار تحسين.','a':[
   'تُقاس العملية بالطاقة وزمن الدورة ونسبة الوقت الذي يضيف قيمة ومعدل الإنجاز من المرة الأولى.',
   'طاقة العملية تساوي طاقة أبطأ خطوة، وتحسين أي خطوة أخرى يزيد المخزون العالق أمام عنق الزجاجة ولا يزيد التسليم.',
   'الانتظار أكبر مكوّن في زمن الدورة عادة، وتقصيره أرخص تحسين وأسرعه أثرًا.',
   'الأولوية: رفع طاقة عنق الزجاجة، ثم تقليل الانتظار، ثم تقليل إعادة العمل، وكل خطوة تُقاس برقم قبل وبعد.']},
 {'q':'اشرح بنود تكلفة الجودة الأربعة وكيف تتفاعل عند الاستثمار في الوقاية، مع مثال رقمي.','a':[
   'الوقاية تكاليف منع العيب: تدريب وتصميم العملية وصيانة وقائية واختيار مورد.',
   'التقييم تكاليف كشف العيب: فحص واختبار وتدقيق.',
   'الفشل الداخلي تكاليف العيب قبل التسليم: إعادة عمل وخردة وتوقف، والفشل الخارجي بعده: ضمان وإرجاع وشكاوى وفقدان عميل.',
   'في المثال: استثمار ٦٠٬٠٠٠ في الوقاية خفض الإجمالي من ٣٨٠٬٠٠٠ إلى ٣١٠٬٠٠٠، أي وفر صافٍ ٧٠٬٠٠٠، مع انخفاض التقييم لأن العملية صارت تُنتج صحيحًا أول مرة.']},
 {'q':'ما ضوابط نجاح مشروع تحسين، وكيف يُمنع ارتداده بعد انتهاء المشروع؟','a':[
   'قياس الوضع قبل وبعد بثلاثة أرقام على الأقل: الزمن والتكلفة ومعدل العيب، والوفر بالقيمة لا بالنسبة.',
   'تجربة على نطاق صغير أولًا ثم التوسيع، لتقليل تكلفة الفشل واختبار الافتراضات.',
   'ضابط يمنع الارتداد: إجراء موثق، ومسؤولية محددة، ومؤشر يُراقب دوريًا، ومراجعة عند تغير الظروف.',
   'قياس بعد ثلاث دورات تشغيل على الأقل، لأن أثر التحسين يظهر متأخرًا ولا يظهر في تقرير الإنجاز.']},
]

en = {}
en['title'] = 'Process Improvement and Quality'
en['sub'] = 'Part 1 · Section D — measuring a process through capacity, cycle time and first-pass yield, improving it with the plan-do-check-act cycle, six sigma, kaizen and benchmarking, and the four cost-of-quality categories and their trade-off, with worked numeric examples.'

en['tree'] = [
 {'t':'Measuring the process','kids':['Capacity is set by the slowest step','Cycle time sets delivery speed','Waiting is the largest hidden part of time']},
 {'t':'Improvement methods','kids':['Plan, do, check, act','Six sigma: define, measure, analyse, improve, control','Kaizen is small continuous improvement','Benchmarking looks outside for the best']},
 {'t':'Cost of quality','kids':['Prevention, appraisal, internal and external failure','The four add up to cost of quality','Prevention spend cuts failure by more than its cost']},
 {'t':'Value chain','kids':['Activities that add value and those that do not','Improvement targets non-value activity','The customer defines value']},
 {'t':'Measuring the effect','kids':['Saving, cost and risk','Indicators that only improve at another\'s expense','Sustainable improvement needs a control']},
]

e1 = [
 {'type':'p','t':'Process improvement works on the way work is done, not on the product itself: how an order travels from receipt to delivery, where it waits, where it is reworked, and where resources are consumed for nothing. Quality improvement is the other side of the same coin: every defect found late consumes resources that produced no value, and every defect reaching the customer consumes your reputation too.'},
 {'type':'p','t':'The idea this chapter rests on: do not improve what you do not measure, and do not measure what does not affect the customer. A process is measured by four numbers: capacity, the most it can produce in a given time; cycle time, from the start of the first step to the end of the last; the share of time that adds value; and the defect rate or first-pass yield. Every improvement must move at least one of them, or it is activity without a result.'},
 {'type':'p','t':'In quality, the common error is to treat it as an added cost: more inspection, tighter specification, more staff. Quality is really a mix of costs: prevention, appraisal, internal failure and external failure, and improvement is a redistribution of that mix so its total falls, not one line raised at nothing else\'s expense.'},
 {'type':'note','t':'The governing rule: every improvement is measured with three numbers before and after: time, cost and defect rate. An improvement that shows no improved number is a change, not an improvement, however much the team feels it achieved.'},
]

e2 = [
 {'type':'h','t':'1) Measuring a process: capacity, bottleneck and cycle time'},
 {'type':'p','t':'A process is a chain of steps, and each step has capacity. Process capacity equals the capacity of its weakest step, not the sum or the average of the steps. That step is the bottleneck, and improving it alone raises process output. Improving any other step only builds inventory in front of the bottleneck without raising delivery.'},
 {'type':'p','t':'Cycle time is processing time plus waiting, transport and inspection. In most administrative and production processes waiting is far larger than processing, which is why cutting waiting gives the largest gain for the smallest investment. The value-added share is processing time divided by cycle time, usually a small fraction that surprises whoever measures it first.'},
 {'type':'p','t':'First-pass yield measures the share of units that cross the whole process without rework. It is more accurate than a defect rate, because rework consumes process capacity twice and does not appear in a defect count if the defect was fixed before delivery.'},
 {'type':'h','t':'2) Improvement methods'},
 {'type':'p','t':'The basic improvement cycle has four steps: plan, then run it on a small scale, then check the result, then standardise or correct. Its strength is that it prevents a large untested change and makes learning fast and cheap. Six sigma follows the same logic in five stages: define the problem and its effect on the customer, measure the current state numerically, analyse root causes, improve the process, then control the improvement so it cannot slip back.'},
 {'type':'p','t':'Kaizen is small continuous improvement done by the people who work in the process, not a large project from senior management. Its value is that it builds the daily habit of looking for waste and needs no investment. Benchmarking looks for best practice outside the organisation, at a competitor or in another sector, measures the gap between your performance and the best, then adapts the practice rather than copying it.'},
 {'type':'p','t':'Value chain analysis splits activities into those the customer pays for and those the customer does not, and the latter are eliminated, reduced or reordered. The test: does the customer pay for this activity? If not, it is a candidate for removal or simplification unless a regulatory or organisational reason requires it.'},
 {'type':'h','t':'3) The four cost-of-quality categories'},
 {'type':'table','title':'Cost of quality items','head':['Item','Examples','Direction with improvement'],
  'rows':[['Prevention','Training, process design, preventive maintenance, supplier selection','Rises'],
          ['Appraisal','Inspection, testing, quality audit','Rises slightly then falls'],
          ['Internal failure','Rework, scrap, downtime','Falls'],
          ['External failure','Warranty, returns, complaints, lost customer','Falls sharply']]},
 {'type':'p','t':'The four items add up to cost of quality and are measured as a share of sales. The consistent practical observation: every unit invested in prevention cuts failure by more than its cost, because defect cost grows as the defect travels further from its source; a design defect fixed for one unit costs ten in production and a hundred at the customer.'},
 {'type':'p','t':'Performance is therefore measured on total cost of quality, not one item. A plant that cuts inspection to cut cost may lower appraisal and raise external failure several times over, showing a saving on one line and a loss in the total, often in a later period.'},
 {'type':'h','t':'4) Quality in services'},
 {'type':'p','t':'Service quality is measured on different dimensions: reliability, responsiveness, competence, empathy, tangibles and waiting time. The essential difference is that a service is produced and consumed at the same moment, so there is no inspection before delivery; the focus therefore moves from inspecting output to designing the process, training and standardisation, which is almost entirely prevention.'},
]

e3 = [
 {'type':'p','t':'The effect of process improvement reaches the statements in three places: lower cost of sales from less waste and rework, lower inventory from a shorter cycle time, and lower selling and administrative expense from fewer errors and repeated enquiries. All are real improvements if they appear in the following period, not in the project report.'},
 {'type':'p','t':'On disclosure, cost of quality is not a statement line but is reported in management information because it is a management indicator, not an accounting one. What appears in the statements is its effect: scrap and rework inside production cost, warranties and provisions in liabilities, and a reputation or obligation entry where a defect was material in a product already sold.'},
 {'type':'p','t':'In management use, an improvement project is judged on three numbers: expected annual saving, implementation cost, and the risk it lowers or raises. The saving is computed from the change in cost, capacity and hours, not as a percentage improvement, because a percentage can look large on a small base. A small project with a certain saving beats a large project with an expected one.'},
 {'type':'p','t':'One indicator alone misleads: cutting cycle time by cutting inspection raises defects, cutting cost by cancelling maintenance raises downtime, and raising first-pass yield by adding inspection raises appraisal cost. Indicators are therefore read together, and each improvement\'s effect on the others is written down before it is implemented.'},
]

e4 = [
 {'type':'h','t':'Example 1: bottleneck and process capacity'},
 {'type':'p','t':'A three-step process: receiving 120 units an hour, assembly 90, packing 150. Demand is 100 units an hour.'},
 {'type':'calc','title':'Capacity and utilisation','lines':[
   ['Process capacity = the lowest step','90 units an hour'],
   ['Bottleneck','Assembly'],
   ['Utilisation at demand of 100','100% of capacity, and the process cannot meet demand'],
   ['Units short in an 8-hour shift','80 units'],
   ['Raising packing to 200','Raises output by nothing']]},
 {'type':'p','t':'The conclusion: a 50,000 investment in packing does not move process output, and a smaller investment in assembly does. Finding the bottleneck before investing is the difference between improvement and waste.'},
 {'type':'h','t':'Example 2: cost of quality and its trade-off'},
 {'type':'p','t':'Sales are 10,000,000. Current quality costs: prevention 80,000, appraisal 60,000, internal failure 90,000, external failure 150,000.'},
 {'type':'calc','title':'Current position','lines':[
   ['Total cost of quality = 80,000 + 60,000 + 90,000 + 150,000','380,000'],
   ['As a share of sales','3.8%'],
   ['Prevention share of the total','21%'],
   ['Failure share of the total','63%']]},
 {'type':'calc','title':'After investing 60,000 in prevention','lines':[
   ['Prevention 140,000, appraisal 50,000',''],
   ['Internal failure falls to 50,000 and external to 70,000',''],
   ['New total','310,000 (3.1%)'],
   ['Net saving','70,000 a year']]},
 {'type':'p','t':'Note that appraisal fell too, because the process now produces correctly the first time and needs less inspection. That is the pattern of mature improvement: prevention rises, failure collapses, and the total falls. Cutting appraisal alone usually raises external failure by more than it saves.'},
 {'type':'h','t':'Example 3: rework and its effect on capacity'},
 {'type':'p','t':'First-pass yield is 92%, required output is 10,000 units, and rework takes as long as making the unit.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Units reworked = 10,000 × 8%','800 units'],
   ['Capacity actually consumed = 10,000 + 800','10,800 units'],
   ['Variable cost 40 a unit: 800 × 40','32,000 of waste'],
   ['Capacity lost as a share','8% of capacity']]},
 {'type':'p','t':'Eight per cent looks small, but it means 8% of capacity never reaches the customer and 32,000 of variable cost goes to nothing, before any effect on delivery dates. That is why improvement is measured on first-pass yield rather than on detected defects.'},
]

e5 = [
 {'type':'ul','items':[
  'Process capacity is the slowest step\'s capacity, not the sum of the steps.',
  'Improving a non-bottleneck builds inventory, not output.',
  'Cycle time = processing + waiting + transport + inspection, and waiting usually dominates.',
  'First-pass yield is more accurate than a defect rate.',
  'Six sigma: define, measure, analyse, improve, control.',
  'Cost of quality has four items: prevention, appraisal, internal failure, external failure.',
  'Defect cost multiplies the further it travels from its source.',
  'Cutting inspection alone raises external failure by more than it saves.',
  'Benchmarking looks outside and adapts rather than copies.',
  'Improvement without a control drifts back to the old state.'],
 },
 {'type':'note','t':'Common mistake: measuring improvement as a percentage rather than an absolute saving. A 50% improvement on a 4,000 line means little against 5% on a 400,000 line, and the decision should follow the saving, not the percentage.'},
 {'type':'note','t':'Another common mistake: declaring success at the end of implementation. Improvement is measured after at least three operating cycles, and after the controls have shown they prevent the drift back.'},
]

en['summary'] = [
 {'type':'ul','items':[
  'Process improvement targets time, cost and quality together, not one of them.',
  'The bottleneck sets process capacity, and improving it alone raises output.',
  'Waiting is usually the largest part of cycle time, and the cheapest thing to cut.',
  'The improvement cycle, six sigma and kaizen differ in scale, not in logic.',
  'Value chain analysis separates what the customer pays for from what they do not.',
  'Cost of quality = prevention + appraisal + internal failure + external failure.',
  'Prevention is cheaper than failure, and defect cost multiplies with delay.',
  'Improvement needs a control against drift and measurement after implementation.'],
 },
 {'type':'p','t':'The conclusion: measure the process before improving it, target the bottleneck, waiting and rework, shift spending from failure to prevention, and close every improvement with a control that holds it.'},
]

en['formulas'] = [
 {'n':'Process capacity','f':'The lowest capacity among the process steps','note':'That step is the bottleneck'},
 {'n':'Utilisation','f':'Actual output ÷ capacity','note':'Cannot exceed 100%'},
 {'n':'Cycle time','f':'Processing + waiting + transport + inspection','note':'Waiting usually dominates'},
 {'n':'Value-added share','f':'Processing time ÷ cycle time','note':'Usually a small fraction'},
 {'n':'First-pass yield','f':'Units right first time ÷ units entering','note':'More accurate than defect rate'},
 {'n':'Cost of quality','f':'Prevention + appraisal + internal failure + external failure','note':'Measured as a share of sales'},
 {'n':'Failure cost','f':'Internal failure + external failure','note':'Multiplies with late detection'},
 {'n':'Improvement saving','f':'(Cost before − cost after) × activity volume','note':'In value, not percentage'},
 {'n':'Units reworked','f':'Required units × (1 − first-pass yield)','note':'Consumes extra capacity'},
]

en['mcq'] = [
 {'q':'A process has steps of 120, 90 and 150 units an hour. What is process capacity?','opts':['90 units an hour','120 units an hour','150 units an hour','360 units an hour'],'a':0,'why':'Process capacity is the slowest step, 90.'},
 {'q':'Where should the first investment go in that process?','opts':['Assembly, because it is the bottleneck','Packing, because its cost per unit is highest','Receiving, to raise inventory','Equally across all three steps'],'a':0,'why':'Improving a non-bottleneck does not raise process output.'},
 {'q':'Cost of quality: prevention 80,000, appraisal 60,000, internal failure 90,000, external failure 150,000. What is the total?','opts':['380,000','300,000','240,000','420,000'],'a':0,'why':'80,000 + 60,000 + 90,000 + 150,000 = 380,000.'},
 {'q':'Why is prevention cheaper than failure?','opts':['Because defect cost multiplies the further it travels from its source','Because prevention needs no budget','Because inspection replaces it','Because the customer bears the cost'],'a':0,'why':'A defect fixed at design costs far less than one found by the customer.'},
 {'q':'What are the six sigma stages in order?','opts':['Define, measure, analyse, improve, control','Plan, do, check, act','Analyse, define, control, measure','Measure, control, analyse, define'],'a':0,'why':'DMAIC: define, measure, analyse, improve, control.'},
 {'q':'First-pass yield is 92% and required output is 10,000 units. How many units are reworked?','opts':['800','920','80','1,000'],'a':0,'why':'10,000 × 8% = 800 units.'},
 {'q':'Which is usually the largest component of cycle time in administrative processes?','opts':['Waiting time','Processing time','Transport time','Inspection time'],'a':0,'why':'Waiting usually consumes most of the time, and cutting it gives the largest gain at the lowest cost.'},
 {'q':'What is the essential quality difference between a service and a product?','opts':['A service is produced and consumed at the same moment, so there is no inspection before delivery','A service cannot be measured','A service needs no prevention','A service has no defects'],'a':0,'why':'The absence of pre-delivery inspection shifts the focus to process design and prevention.'},
]

en['essay'] = [
 {'q':'Explain how a process is measured and why the bottleneck must be targeted before any improvement investment.','a':[
   'It is measured by capacity, cycle time, the value-added share, and first-pass yield.',
   'Process capacity equals the slowest step, and improving any other step only builds inventory in front of the bottleneck without raising delivery.',
   'Waiting is usually the largest component of cycle time, and cutting it is the cheapest and fastest improvement.',
   'Priority: raise bottleneck capacity, then cut waiting, then cut rework, measuring each with a number before and after.']},
 {'q':'Explain the four cost-of-quality items and how they interact when prevention is funded, with a numeric example.','a':[
   'Prevention prevents the defect: training, process design, preventive maintenance, supplier selection.',
   'Appraisal detects it: inspection, testing, audit.',
   'Internal failure is the defect before delivery (rework, scrap, downtime) and external failure after it (warranty, returns, complaints, lost customer).',
   'In the example, 60,000 invested in prevention cut the total from 380,000 to 310,000, a net saving of 70,000, with appraisal falling too because the process now produces correctly the first time.']},
 {'q':'What controls make an improvement project succeed, and how is drift prevented after the project ends?','a':[
   'Measure before and after on at least three numbers: time, cost and defect rate, with the saving in value rather than percentage.',
   'Pilot on a small scale before scaling, to cut the cost of failure and test assumptions.',
   'A control against drift: a documented procedure, a named owner, a monitored indicator, and review when conditions change.',
   'Measure after at least three operating cycles, because the effect appears late and never in the completion report.']},
]

data = {
 'slug':'p1-16',
 'crumb_ar':'الجزء الأول · القسم د · الموضوع ١٦',
 'crumb_en':'Part 1 · Section D · Topic 16',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p1-16.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
