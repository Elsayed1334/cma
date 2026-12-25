# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'تحليل الربحية'
ar['sub'] = 'الجزء الثاني · القسم أ — تحليل الإيراد بالحجم والسعر والمزيج، وتدرج الهوامش، ونقطة التعادل وهامش الأمان، والرفع التشغيلي، وربحية القطاعات، ومعدل النمو المستدام، مع أمثلة رقمية محلولة.'

ar['tree'] = [
 {'t':'من أين يأتي الربح','kids':[
   'حجم وسعر ومزيج','كل عامل يتحرك باتجاه مختلف',
   'تحليل الإيراد قبل تحليل التكلفة']},
 {'t':'تدرج الهوامش','kids':[
   'إجمالي ثم تشغيلي ثم صافي','كل هامش يكشف طبقة مختلفة',
   'الفرق بين الهوامش يشرح مصدر التآكل']},
 {'t':'التعادل والرفع','kids':[
   'نقطة التعادل وهامش الأمان','الرفع التشغيلي يضاعف الأثر',
   'تكلفة ثابتة أعلى تعني مخاطرة أعلى']},
 {'t':'القطاعات','kids':[
   'ربحية كل منتج وقناة وعميل','التكلفة المباشرة قبل التوزيع',
   'القطاع الذي يستهلك موارد أكثر']},
 {'t':'النمو المستدام','kids':[
   'ما تستطيع الشركة تمويله داخليًا','العائد × نسبة الاحتفاظ',
   'النمو فوقه يحتاج تمويلًا خارجيًا']},
]

s1 = [
 {'type':'p','t':'تحليل الربحية يسأل سؤالًا واحدًا: من أين يأتي الربح، وأي جزء منه قابل للتكرار؟ والرقم النهائي وحده لا يجيب، لأن ربحًا زاد بسبب بند غير متكرر ليس تحسنًا، وربحًا زاد بسبب خفض مصروف صيانة مؤجل ليس ربحًا بل استهلاكًا مؤجلًا. والتحليل يفكك الربح إلى مصادره: حجم، وسعر، ومزيج، وتكلفة، وكفاءة.'},
 {'type':'p','t':'الفكرة التي يقوم عليها الفصل: الإيراد ليس رقمًا واحدًا بل ثلاثة متغيرات مضروبة: الكمية × السعر، ثم المزيج الذي يحدد متوسط السعر ومتوسط التكلفة. فارتفاع الإيراد ١٠٪ قد يكون بزيادة كمية ١٥٪ وانخفاض سعر ٤٪، أو بزيادة سعر ١٢٪ وفقدان كمية. والاثنان يظهران في القوائم بالرقم نفسه، ويختلفان تمامًا في الأثر على الربح المستقبلي.'},
 {'type':'p','t':'والهوامش تُقرأ متدرجة لا منفردة: الهامش الإجمالي يكشف التسعير وتكلفة الإنتاج، والهامش التشغيلي يكشف كفاءة المصروفات الإدارية والبيعية، والهامش الصافي يكشف أثر التمويل والضريبة. وتآكل الهامش الإجمالي مع ثبات التشغيلي يعني مشكلة في التسعير أو التكلفة، لا في الإدارة؛ وثبات الإجمالي مع تآكل التشغيلي يعني مشكلة في المصروفات الإدارية.'},
 {'type':'note','t':'القاعدة الحاكمة: كل تحليل ربحية يبدأ بفصل ما يتكرر عن ما لا يتكرر. الربح الذي يعتمد على بند غير متكرر (بيع أصل، تسوية، تعويض) لا يُبنى عليه توقع، ويُعرض منفصلًا حتى يُعرف الربح التشغيلي الحقيقي.'},
]

s2 = [
 {'type':'h','t':'١) تحليل الإيراد: الحجم والسعر والمزيج'},
 {'type':'p','t':'أثر السعر = (السعر الحالي − السعر السابق) × الكمية الحالية. وأثر الحجم = (الكمية الحالية − الكمية السابقة) × السعر السابق. وأثر المزيج هو الباقي، ويظهر عندما تتغير نسب المنتجات أو العملاء. وتُحسب الآثار بهذا الترتيب أو بترتيب معاكس، والمهم أن يُعلن الترتيب لأن الأثر المتبقي (المزيج) يتغير بتغيّره.'},
 {'type':'p','t':'وهذا التحليل هو ما يفرق بين نمو صحي ونمو يستهلك رأس المال: زيادة الكمية بخصم قد تزيد الإيراد وتخفض الهامش وتستهلك مخزونًا ومدينين أكثر، فينمو الإيراد ويشح النقد. ولهذا تُقرأ زيادة الإيراد مع الهامش ومع دورة التحويل النقدي، لا وحدها.'},
 {'type':'h','t':'٢) تدرج الهوامش'},
 {'type':'p','t':'الهامش الإجمالي = (الإيراد − تكلفة المبيعات) ÷ الإيراد، والتشغيلي = الربح التشغيلي ÷ الإيراد، والصافي = صافي الربح ÷ الإيراد. والانتقال من الإجمالي إلى التشغيلي يستهلك المصروفات البيعية والإدارية والاستهلاك، والانتقال إلى الصافي يستهلك الفوائد والضريبة. وكل انتقال يخبر عن طبقة مختلفة من الإدارة.'},
 {'type':'p','t':'ويمكن أيضًا حساب هامش المساهمة = (الإيراد − التكاليف المتغيرة) ÷ الإيراد، وهو أنسب للقرارات قصيرة الأجل لأنه يفصل المتغير عن الثابت. والهامش الإجمالي يختلف عنه في أن التكاليف غير المباشرة المتغيرة قد تكون في الإجمالي ضمن تكلفة المبيعات أو خارجه بحسب نظام التكلفة.'},
 {'type':'h','t':'٣) التعادل والرفع التشغيلي'},
 {'type':'p','t':'نقطة التعادل بالوحدات = التكاليف الثابتة ÷ هامش المساهمة للوحدة، وبالقيمة = التكاليف الثابتة ÷ نسبة هامش المساهمة. وهامش الأمان = (المبيعات الفعلية − مبيعات التعادل) ÷ المبيعات الفعلية، ويقيس المسافة بين الوضع الحالي والخسارة. وهامش أمان ٥٪ يعني أن انخفاض المبيعات ٥٪ يمحو الربح كله.'},
 {'type':'p','t':'والرفع التشغيلي = هامش المساهمة ÷ الربح التشغيلي، ويقيس حساسية الربح لتغير المبيعات: رفع ٤ يعني أن زيادة المبيعات ١٠٪ ترفع الربح التشغيلي ٤٠٪، وانخفاضها ١٠٪ يخفضه ٤٠٪. وهو سلاح في الاتجاهين، وارتفاعه نتيجة تكلفة ثابتة أعلى، أي مخاطرة أعلى، لا مجرد كفاءة.'},
 {'type':'h','t':'٤) ربحية القطاعات'},
 {'type':'p','t':'تحليل الربحية على مستوى المنتج والقناة والعميل يكشف ما يخفيه الإجمالي: قطاع يبدو مربحًا قد يكون خاسرًا بعد تخصيص التكاليف التي يستهلكها. والقاعدة أن يُبدأ بالتكاليف المباشرة القابلة للتتبع، ثم تُضاف التكاليف غير المباشرة بأساس يعكس الاستهلاك، لا بنسبة من الإيراد لأنها تفترض تماثل الاستهلاك.'},
 {'type':'p','t':'والمؤشر العملي هو هامش المساهمة لكل وحدة من المورد النادر: ساعة آلة، أو ساعة عمل، أو متر مربع، أو ريال من رأس المال العامل. فمنتج بهامش مرتفع يستهلك موردًا نادرًا بكثافة قد يكون أقل ربحية من منتج بهامش أقل يستهلكه بقدر ضئيل.'},
 {'type':'h','t':'٥) معدل النمو المستدام'},
 {'type':'p','t':'معدل النمو المستدام = العائد على الحقوق × نسبة الاحتفاظ بالأرباح، ونسبة الاحتفاظ = ١ − نسبة التوزيع. وهو أقصى نمو تستطيع الشركة تمويله داخليًا بلا زيادة رفع مالي أو إصدار أسهم. والنمو فوقه يعني حاجة إلى تمويل خارجي، أو إلى تحسين العائد، أو إلى رفع نسبة الاحتفاظ.'},
 {'type':'p','t':'وقيمة هذا الرقم أنه يربط الطموح بالتمويل: خطة نمو ٢٥٪ مع معدل مستدام ١٢٪ تعني فجوة تمويل تُذكر صريحة، لا أن تُترك لتظهر في صورة نقص نقدي لاحقًا. وكثير من حالات التعثر لا تنتج عن خسارة بل عن نمو أسرع من قدرة التمويل.'},
]

s3 = [
 {'type':'p','t':'أثر تحليل الربحية على القوائم يظهر في التقديرات والسياسات: هامش متآكل قد يستدعي مراجعة تسعير أو تخفيض قيمة مخزون، وربحية قطاع سلبية بعد التخصيص قد تستدعي قرارًا بالانسحاب أو إعادة التسعير. والتحليل لا يغيّر الرقم، لكنه يقود إلى تعديل يُغيّره.'},
 {'type':'p','t':'وفي الإفصاح، يهم ذكر البنود غير المتكررة وأثرها، وتحليل الإيراد حسب القطاع أو المنطقة حيث يكون جوهريًا، وأي اعتماد على عميل أو منتج رئيسي. والقارئ لا يستطيع أن يعرف أن ٣٠٪ من الربح جاء من بيع أصل إن لم يُفصح عنه، وسيبنى على الرقم توقعًا خاطئًا.'},
 {'type':'p','t':'وفي التطبيق الإداري، يُتابع تحليل الربحية شهريًا بثلاثة أسئلة: هل تغير الهامش، وهل التغير في السعر أم التكلفة أم المزيج، وهل هو متكرر. والقاعدة أن تُقارن الربحية بالخطة وبالفترة السابقة معًا، لأن الخطة قد تكون متحفظة فتبدو النتيجة جيدة وهي متدهورة عن العام الماضي.'},
 {'type':'p','t':'ويُضاف سؤال رابع في المنشآت التي تعمل في بيئة أسعار متغيرة: هل تحرك الهامش لأن السعر تحرك أم لأن التكلفة تحركت أسرع؟ فإذا ارتفع سعر البيع ٨٪ وارتفعت تكلفة المادة ١٥٪، فالهامش ينخفض رغم أن كلا الرقمين «زاد»، والقرار الصحيح هو تعديل السعر أو إعادة التفاوض على التكلفة، لا انتظار عودة الهامش. وتُقاس هذه الفجوة بمقارنة نسبة تغير السعر بنسبة تغير التكلفة لكل وحدة، وهي أسرع مؤشر على ضغط الهامش قبل أن يظهر في القوائم السنوية.'},
]

s4 = [
 {'type':'h','t':'المثال ١: تفكيك تغير الإيراد'},
 {'type':'p','t':'السنة الأولى: ١٠٬٠٠٠ وحدة بسعر ١٠٠. السنة الثانية: ١٢٬٠٠٠ وحدة بسعر ٩٥.'},
 {'type':'calc','title':'الأثر','lines':[
   ['أثر السعر = (٩٥ − ١٠٠) × ١٢٬٠٠٠','−٦٠٬٠٠٠'],
   ['أثر الحجم = (١٢٬٠٠٠ − ١٠٬٠٠٠) × ١٠٠','+٢٠٠٬٠٠٠'],
   ['صافي التغير = ٢٠٠٬٠٠٠ − ٦٠٬٠٠٠','+١٤٠٬٠٠٠'],
   ['الإيراد: من ١٬٠٠٠٬٠٠٠ إلى ١٬١٤٠٬٠٠٠','+١٤٪']]},
 {'type':'p','t':'الإيراد زاد ١٤٪ لكن السعر انخفض ٥٪. والسؤال التالي: هل انخفضت التكلفة المتغيرة بما يعوّض؟ إن كانت التكلفة المتغيرة ٦٠ للوحدة، فالهامش للوحدة انخفض من ٤٠ إلى ٣٥، والهامش الإجمالي ارتفع بالقيمة (من ٤٠٠٬٠٠٠ إلى ٤٢٠٬٠٠٠) لكن نسبته انخفضت من ٤٠٪ إلى ٣٦٫٨٪. النمو حقيقي لكنه أقل جودة.'},
 {'type':'h','t':'المثال ٢: التعادل والرفع التشغيلي'},
 {'type':'p','t':'تكاليف ثابتة ٤٨٠٬٠٠٠، وسعر ١٠٠، وتكلفة متغيرة ٦٠ للوحدة، والمبيعات الحالية ١٥٬٠٠٠ وحدة.'},
 {'type':'calc','title':'الحساب','lines':[
   ['هامش المساهمة للوحدة = ١٠٠ − ٦٠','٤٠'],
   ['نقطة التعادل = ٤٨٠٬٠٠٠ ÷ ٤٠','١٢٬٠٠٠ وحدة'],
   ['الربح الحالي = (١٥٬٠٠٠ × ٤٠) − ٤٨٠٬٠٠٠','١٢٠٬٠٠٠'],
   ['هامش الأمان = (١٥٬٠٠٠ − ١٢٬٠٠٠) ÷ ١٥٬٠٠٠','٢٠٪'],
   ['الرفع التشغيلي = ٦٠٠٬٠٠٠ ÷ ١٢٠٬٠٠٠','٥ مرات']]},
 {'type':'p','t':'الرفع ٥ يعني أن زيادة المبيعات ١٠٪ ترفع الربح ٥٠٪، وانخفاضها ١٠٪ يخفضه ٥٠٪. وهامش الأمان ٢٠٪ يعني أن الشركة تحتمل انخفاض مبيعات خُمس قبل أن تخسر. والرقمان معًا يصفان المخاطرة أفضل من الربح وحده.'},
 {'type':'h','t':'المثال ٣: ربحية قطاعين'},
 {'type':'p','t':'قطاع (أ): إيراد ١٬٠٠٠٬٠٠٠، تكلفة متغيرة ٦٠٠٬٠٠٠، تكاليف مباشرة متتبعة ٢٠٠٬٠٠٠. قطاع (ب): إيراد ٤٠٠٬٠٠٠، تكلفة متغيرة ١٨٠٬٠٠٠، تكاليف مباشرة متتبعة ٦٠٬٠٠٠. والتكاليف غير المباشرة المشتركة ٢٠٠٬٠٠٠.'},
 {'type':'calc','title':'قبل التوزيع','lines':[
   ['(أ): ١٬٠٠٠٬٠٠٠ − ٦٠٠٬٠٠٠ − ٢٠٠٬٠٠٠','٢٠٠٬٠٠٠'],
   ['(ب): ٤٠٠٬٠٠٠ − ١٨٠٬٠٠٠ − ٦٠٬٠٠٠','١٦٠٬٠٠٠'],
   ['هامش المساهمة (أ)','٤٠٪'],
   ['هامش المساهمة (ب)','٥٥٪']]},
 {'type':'calc','title':'بعد التوزيع بنسبة الإيراد','lines':[
   ['حصة (أ) من المشترك = ٢٠٠٬٠٠٠ × (١٬٠٠٠ ÷ ١٬٤٠٠)','١٤٢٬٨٥٧'],
   ['حصة (ب) = ٢٠٠٬٠٠٠ × (٤٠٠ ÷ ١٬٤٠٠)','٥٧٬١٤٣'],
   ['نتيجة (أ)','٥٧٬١٤٣'],
   ['نتيجة (ب)','١٠٢٬٨٥٧']]},
 {'type':'p','t':'القطاع (ب) أصغر حجمًا وأعلى ربحية نسبيًا. والتوزيع بنسبة الإيراد حمّل (أ) أكثر لأنه أكبر، لا لأنه يستهلك موارد أكثر. ولو كان أساس التوزيع ساعات الدعم أو عدد الطلبات لتغيّرت النتيجة. والدرس أن قرار توسيع (ب) أو تقليص (أ) يحتاج أساس توزيع يعكس الاستهلاك.'},
 {'type':'h','t':'المثال ٤: النمو المستدام'},
 {'type':'p','t':'العائد على الحقوق ٢٦٫٧٪ ونسبة توزيع الأرباح ٣٠٪.'},
 {'type':'calc','title':'الحساب','lines':[
   ['نسبة الاحتفاظ = ١ − ٣٠٪','٧٠٪'],
   ['معدل النمو المستدام = ٢٦٫٧٪ × ٧٠٪','١٨٫٧٪'],
   ['خطة نمو ٢٥٪ تعني فجوة','٦٫٣ نقطة'],
   ['الأثر','حاجة إلى تمويل خارجي أو رفع العائد']]},
 {'type':'p','t':'الفجوة ليست عيبًا في الخطة بل معلومة تمويلية: كم تحتاج الشركة، وأي مزيج من دين وحقوق، وهل العائد على الاستثمار الجديد يبرر تكلفة التمويل. والخطة التي لا تذكر الفجوة تُنفذ ثم تظهر أزمة سيولة في منتصف السنة.'},
]

s5 = [
 {'type':'ul','items':[
  'الإيراد = كمية × سعر، والمزيج يحدد متوسط السعر والتكلفة.',
  'أثر السعر وأثر الحجم يُحسبان ويُعلن ترتيبهما.',
  'الهوامش تُقرأ متدرجة: إجمالي ثم تشغيلي ثم صافي.',
  'تآكل الإجمالي مشكلة تسعير أو تكلفة، وتآكل التشغيلي مشكلة مصروفات.',
  'نقطة التعادل = الثابت ÷ هامش المساهمة للوحدة.',
  'هامش الأمان يقيس المسافة إلى الخسارة.',
  'الرفع التشغيلي = هامش المساهمة ÷ الربح التشغيلي.',
  'ربحية القطاع تُقاس بالتكلفة المتتبعة قبل التوزيع.',
  'هامش المساهمة لكل وحدة من المورد النادر هو أساس الترتيب.',
  'النمو المستدام = العائد × نسبة الاحتفاظ.'],
 },
 {'type':'note','t':'خطأ شائع: الحكم على تحسن الأداء من ارتفاع صافي الربح. الربح قد يرتفع ببيع أصل أو بتسوية أو بخفض مصروف صيانة، وكلها ليست أداءً تشغيليًا. الصواب: فصل البنود غير المتكررة وعرض الربح التشغيلي المعدل.'},
 {'type':'note','t':'خطأ شائع آخر: توزيع التكاليف المشتركة بنسبة الإيراد ثم الحكم على ربحية القطاعات. هذا يفترض أن القطاع الأكبر يستهلك موارد أكثر، وهو افتراض غير صحيح في الغالب.'},
]

ar['summary'] = [
 {'type':'ul','items':[
  'تحليل الربحية يفكك الربح إلى حجم وسعر ومزيج وتكلفة.',
  'ارتفاع الإيراد قد يكون بخصم يخفض الهامش ويستهلك رأس المال.',
  'الهوامش الثلاثة تكشف طبقات مختلفة من الإدارة.',
  'نقطة التعادل وهامش الأمان يصفان المخاطرة مع الربح.',
  'الرفع التشغيلي يضاعف الأثر في الاتجاهين.',
  'ربحية القطاعات تحتاج أساس توزيع يعكس الاستهلاك.',
  'الترتيب يتبع هامش المساهمة لكل وحدة من المورد النادر.',
  'معدل النمو المستدام يربط الطموح بالتمويل الداخلي.',
  'البنود غير المتكررة تُفصل عن الربح التشغيلي.'],
 },
 {'type':'p','t':'الخلاصة: فكك الإيراد إلى عوامله، واقرأ الهوامش متدرجة، واحسب التعادل والرفع معًا، وقيّم القطاعات بالتكلفة المتتبعة، واذكر فجوة التمويل في أي خطة نمو.'},
]

ar['formulas'] = [
 {'n':'أثر السعر','f':'(السعر الحالي − السابق) × الكمية الحالية','note':'يُعلن الترتيب'},
 {'n':'أثر الحجم','f':'(الكمية الحالية − السابقة) × السعر السابق','note':'الباقي مزيج'},
 {'n':'الهامش الإجمالي','f':'(الإيراد − تكلفة المبيعات) ÷ الإيراد','note':'تسعير وتكلفة'},
 {'n':'هامش المساهمة','f':'(الإيراد − التكاليف المتغيرة) ÷ الإيراد','note':'للقرارات قصيرة الأجل'},
 {'n':'نقطة التعادل بالوحدات','f':'التكاليف الثابتة ÷ هامش المساهمة للوحدة','note':'وبالقيمة ÷ نسبة الهامش'},
 {'n':'هامش الأمان','f':'(المبيعات − مبيعات التعادل) ÷ المبيعات','note':'مسافة الخسارة'},
 {'n':'الرفع التشغيلي','f':'هامش المساهمة ÷ الربح التشغيلي','note':'حساسية الربح'},
 {'n':'ربحية القطاع','f':'الإيراد − المتغير − التكلفة المتتبعة','note':'قبل التوزيع'},
 {'n':'معدل النمو المستدام','f':'العائد على الحقوق × نسبة الاحتفاظ','note':'الاحتفاظ = ١ − التوزيع'},
]

ar['mcq'] = [
 {'q':'الكمية ارتفعت من ١٠٬٠٠٠ إلى ١٢٬٠٠٠ والسعر انخفض من ١٠٠ إلى ٩٥. ما أثر السعر؟','opts':['−٦٠٬٠٠٠','+٢٠٠٬٠٠٠','+١٤٠٬٠٠٠','−٥٠٬٠٠٠'],'a':0,'why':'(٩٥ − ١٠٠) × ١٢٬٠٠٠ = −٦٠٬٠٠٠.'},
 {'q':'تكاليف ثابتة ٤٨٠٬٠٠٠ وسعر ١٠٠ وتكلفة متغيرة ٦٠. ما نقطة التعادل؟','opts':['١٢٬٠٠٠ وحدة','٨٬٠٠٠ وحدة','٤٬٨٠٠ وحدة','١٥٬٠٠٠ وحدة'],'a':0,'why':'هامش المساهمة ٤٠، و٤٨٠٬٠٠٠ ÷ ٤٠ = ١٢٬٠٠٠.'},
 {'q':'مبيعات ١٥٬٠٠٠ وحدة وتعادي ١٢٬٠٠٠. ما هامش الأمان؟','opts':['٢٠٪','٢٥٪','٨٠٪','٣٬٠٠٠٪'],'a':0,'why':'(١٥٬٠٠٠ − ١٢٬٠٠٠) ÷ ١٥٬٠٠٠ = ٢٠٪.'},
 {'q':'هامش مساهمة ٦٠٠٬٠٠٠ وربح تشغيلي ١٢٠٬٠٠٠. ما الرفع التشغيلي؟','opts':['٥','١٫٢','٠٫٢','١٢'],'a':0,'why':'٦٠٠٬٠٠٠ ÷ ١٢٠٬٠٠٠ = ٥، فزيادة ١٠٪ في المبيعات ترفع الربح ٥٠٪.'},
 {'q':'تآكل الهامش الإجمالي مع ثبات الهامش التشغيلي يعني مشكلة في','opts':['التسعير أو تكلفة الإنتاج','المصروفات الإدارية','الفوائد','الضريبة'],'a':0,'why':'الإجمالي يقيس التسعير وتكلفة المبيعات، والتشغيلي يضيف المصروفات.'},
 {'q':'العائد على الحقوق ٢٦٫٧٪ ونسبة التوزيع ٣٠٪. ما النمو المستدام؟','opts':['١٨٫٧٪','٢٦٫٧٪','٣٠٪','٨٪'],'a':0,'why':'٢٦٫٧٪ × ٧٠٪ = ١٨٫٧٪.'},
 {'q':'لماذا يُفضل قياس ربحية القطاع بالتكلفة المتتبعة أولًا؟','opts':['لأن التوزيع بنسبة الإيراد يفترض تماثل الاستهلاك','لأن التكاليف المشتركة لا تُدفع','لأن الإيراد غير معروف','لأن الضريبة تُحسب لاحقًا'],'a':0,'why':'التوزيع بنسبة الإيراد يحمّل القطاع الأكبر أكثر لا الأكثر استهلاكًا.'},
 {'q':'الربح ارتفع بسبب بيع أصل. كيف يُعرض في تحليل الربحية؟','opts':['بند غير متكرر يُفصل عن الربح التشغيلي','ضمن الهامش الإجمالي','ضمن هامش المساهمة','لا يُعرض'],'a':0,'why':'البند غير المتكرر لا يُبنى عليه توقع، ويُعرض منفصلًا.'},
]

ar['essay'] = [
 {'q':'اشرح كيف يُفكك تغير الإيراد إلى سعر وحجم ومزيج، ولماذا لا يكفي رقم الإيراد.','a':[
   'أثر السعر = (السعر الحالي − السابق) × الكمية الحالية، وأثر الحجم = (الكمية الحالية − السابقة) × السعر السابق، والباقي مزيج.',
   'يُعلن الترتيب لأن الأثر المتبقي يتغير بترتيب الحساب.',
   'نمو بخصم يزيد الإيراد ويخفض الهامش ويستهلك مخزونًا ومدينين، فينمو الإيراد ويشح النقد.',
   'يُقرأ الإيراد مع الهامش ودورة التحويل النقدي، لا وحدها.']},
 {'q':'اشرح نقطة التعادل والرفع التشغيلي وهامش الأمان، وكيف تصف المخاطرة.','a':[
   'نقطة التعادل = التكاليف الثابتة ÷ هامش المساهمة للوحدة، وبالقيمة ÷ نسبة الهامش.',
   'هامش الأمان = (المبيعات − مبيعات التعادل) ÷ المبيعات، ويقيس المسافة إلى الخسارة.',
   'الرفع التشغيلي = هامش المساهمة ÷ الربح التشغيلي، ويقيس حساسية الربح لتغير المبيعات في الاتجاهين.',
   'الثلاثة معًا تصف المخاطرة: تكلفة ثابتة أعلى ترفع التعادل والرفع وتخفض هامش الأمان.']},
 {'q':'كيف تُقاس ربحية القطاعات، وما حدود التوزيع بنسبة الإيراد؟','a':[
   'يُبدأ بالتكلفة المتغيرة والتكلفة المباشرة المتتبعة لحساب ربحية القطاع قبل التوزيع.',
   'التكاليف المشتركة تُوزع بأساس يعكس الاستهلاك: ساعات دعم، عدد طلبات، مساحة.',
   'التوزيع بنسبة الإيراد يفترض أن القطاع الأكبر يستهلك موارد أكثر، وهو غير صحيح غالبًا.',
   'الترتيب النهائي يتبع هامش المساهمة لكل وحدة من المورد النادر.']},
]

en = {}
en['title'] = 'Profitability Analysis'
en['sub'] = 'Part 2 · Section A — revenue analysis by volume, price and mix, the margin hierarchy, break-even and margin of safety, operating leverage, segment profitability and the sustainable growth rate, with worked numeric examples.'

en['tree'] = [
 {'t':'Where profit comes from','kids':['Volume, price and mix','Each driver moves differently','Analyse revenue before cost']},
 {'t':'The margin hierarchy','kids':['Gross, operating, net','Each margin reveals a different layer','The gap between margins explains erosion']},
 {'t':'Break-even and leverage','kids':['Break-even point and margin of safety','Operating leverage magnifies the effect','More fixed cost means more risk']},
 {'t':'Segments','kids':['Profit by product, channel and customer','Traceable cost before allocation','The segment that consumes more resources']},
 {'t':'Sustainable growth','kids':['What the company can fund internally','Return × retention','Growth above it needs external funding']},
]

e1 = [
 {'type':'p','t':'Profitability analysis asks one question: where does the profit come from, and how much of it is repeatable? The final number alone does not answer, because profit that rose on a non-recurring item is not improvement, and profit that rose by deferring maintenance is not profit but deferred consumption. The analysis breaks profit into its sources: volume, price, mix, cost and efficiency.'},
 {'type':'p','t':'The idea this chapter rests on: revenue is not one number but three variables multiplied: quantity × price, then the mix that sets average price and average cost. A 10% rise in revenue may come from 15% more volume at 4% lower price, or from a 12% price rise with volume lost. Both appear in the statements as the same number and differ entirely in their effect on future profit.'},
 {'type':'p','t':'Margins are read in steps, not singly: the gross margin shows pricing and production cost, the operating margin shows the efficiency of selling and administrative expense, and the net margin shows the effect of finance and tax. Eroding gross margin with a stable operating margin means a pricing or cost problem, not an administrative one; a stable gross margin with an eroding operating margin means an administrative expense problem.'},
 {'type':'note','t':'The governing rule: every profitability analysis starts by separating the recurring from the non-recurring. Profit that depends on a one-off item, such as an asset sale, a settlement or compensation, cannot support a forecast and is shown separately so that true operating profit is visible.'},
]

e2 = [
 {'type':'h','t':'1) Revenue analysis: volume, price and mix'},
 {'type':'p','t':'The price effect is (current price − prior price) × current quantity, and the volume effect is (current quantity − prior quantity) × prior price. The mix effect is the remainder and appears when the proportions of products or customers change. The effects are computed in that order or the reverse, and what matters is stating the order, because the residual mix effect changes with it.'},
 {'type':'p','t':'This analysis separates healthy growth from growth that consumes capital: raising volume through discounting may raise revenue, lower the margin and consume more inventory and receivables, so revenue grows while cash tightens. Revenue growth is therefore read with the margin and the cash conversion cycle, never alone.'},
 {'type':'h','t':'2) The margin hierarchy'},
 {'type':'p','t':'Gross margin is (revenue − cost of sales) ÷ revenue, operating margin is operating profit ÷ revenue, and net margin is net profit ÷ revenue. Moving from gross to operating consumes selling, administrative and depreciation expense, and moving to net consumes interest and tax. Each step reports on a different layer of management.'},
 {'type':'p','t':'Contribution margin can also be computed as (revenue − variable costs) ÷ revenue, and is better for short-term decisions because it separates variable from fixed. It differs from gross margin in that some variable indirect costs may sit inside or outside cost of sales depending on the costing system.'},
 {'type':'h','t':'3) Break-even and operating leverage'},
 {'type':'p','t':'Break-even in units is fixed costs ÷ contribution per unit, and in value fixed costs ÷ contribution margin ratio. The margin of safety is (actual sales − break-even sales) ÷ actual sales, measuring the distance between the current position and a loss. A 5% margin of safety means a 5% fall in sales erases the entire profit.'},
 {'type':'p','t':'Operating leverage is contribution ÷ operating profit, and measures the sensitivity of profit to a change in sales: leverage of 4 means a 10% rise in sales raises operating profit 40%, and a 10% fall cuts it 40%. It cuts both ways, and a higher figure comes from higher fixed cost, meaning higher risk, not merely efficiency.'},
 {'type':'h','t':'4) Segment profitability'},
 {'type':'p','t':'Analysing profitability by product, channel and customer reveals what the total hides: a segment that looks profitable may be loss-making once the costs it consumes are allocated. The rule is to start with variable and directly traceable costs, then add indirect costs on a basis that reflects consumption, not as a percentage of revenue, which assumes equal consumption.'},
 {'type':'p','t':'The practical measure is contribution per unit of the scarce resource: a machine hour, a labour hour, a square metre, or a riyal of working capital. A high-margin product that consumes a scarce resource intensively may be less profitable than a lower-margin product that consumes it lightly.'},
 {'type':'h','t':'5) The sustainable growth rate'},
 {'type':'p','t':'The sustainable growth rate is return on equity × the earnings retention ratio, where retention is 1 − payout ratio. It is the maximum growth the company can fund internally without raising leverage or issuing shares. Growth above it means a need for external funding, a higher return, or a higher retention ratio.'},
 {'type':'p','t':'The value of the number is that it ties ambition to funding: a 25% growth plan against a 12% sustainable rate means a funding gap stated explicitly rather than left to appear later as a cash shortage. Many failures come not from a loss but from growth faster than the funding capacity.'},
]

e3 = [
 {'type':'p','t':'The effect of profitability analysis on the statements appears in estimates and policies: an eroding margin may call for a pricing review or an inventory write-down, and a negative segment result after allocation may call for withdrawal or repricing. The analysis does not change the number, but it drives an adjustment that does.'},
 {'type':'p','t':'On disclosure, non-recurring items and their effect matter, as does revenue analysis by segment or region where material, and dependence on a major customer or product. The reader cannot know that 30% of profit came from an asset sale unless it is disclosed, and will build a forecast on the wrong number.'},
 {'type':'p','t':'In management use, profitability is reviewed monthly with three questions: did the margin change, is the change in price, cost or mix, and is it recurring? The rule is to compare against plan and the prior period together, because a conservative plan can make a deteriorating result look good against the plan alone.'},
]

e4 = [
 {'type':'h','t':'Example 1: decomposing a revenue change'},
 {'type':'p','t':'Year one: 10,000 units at 100. Year two: 12,000 units at 95.'},
 {'type':'calc','title':'The effects','lines':[
   ['Price effect = (95 − 100) × 12,000','−60,000'],
   ['Volume effect = (12,000 − 10,000) × 100','+200,000'],
   ['Net change = 200,000 − 60,000','+140,000'],
   ['Revenue: 1,000,000 to 1,140,000','+14%']]},
 {'type':'p','t':'Revenue rose 14% while price fell 5%. The next question is whether variable cost fell enough to compensate: with variable cost of 60 a unit, unit contribution fell from 40 to 35, and gross margin rose in value from 400,000 to 420,000 while the ratio fell from 40% to 36.8%. The growth is real but of lower quality.'},
 {'type':'h','t':'Example 2: break-even and operating leverage'},
 {'type':'p','t':'Fixed costs 480,000, price 100, variable cost 60, and current sales 15,000 units.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Contribution per unit = 100 − 60','40'],
   ['Break-even = 480,000 ÷ 40','12,000 units'],
   ['Current profit = (15,000 × 40) − 480,000','120,000'],
   ['Margin of safety = (15,000 − 12,000) ÷ 15,000','20%'],
   ['Operating leverage = 600,000 ÷ 120,000','5 times']]},
 {'type':'p','t':'Leverage of 5 means a 10% rise in sales raises profit 50% and a 10% fall cuts it 50%. A 20% margin of safety means the company absorbs a one-fifth fall in sales before making a loss. Together the two numbers describe risk better than profit alone.'},
 {'type':'h','t':'Example 3: profitability of two segments'},
 {'type':'p','t':'Segment A: revenue 1,000,000, variable cost 600,000, traceable direct cost 200,000. Segment B: revenue 400,000, variable cost 180,000, traceable direct cost 60,000. Shared indirect cost 200,000.'},
 {'type':'calc','title':'Before allocation','lines':[
   ['A: 1,000,000 − 600,000 − 200,000','200,000'],
   ['B: 400,000 − 180,000 − 60,000','160,000'],
   ['Contribution margin, A','40%'],
   ['Contribution margin, B','55%']]},
 {'type':'calc','title':'After allocating on revenue','lines':[
   ['A share of shared cost = 200,000 × (1,000 ÷ 1,400)','142,857'],
   ['B share = 200,000 × (400 ÷ 1,400)','57,143'],
   ['Result, A','57,143'],
   ['Result, B','102,857']]},
 {'type':'p','t':'Segment B is smaller and relatively more profitable. Allocating on revenue charged A more because it is larger, not because it consumes more resources. Had the basis been support hours or number of orders, the result would change. The lesson is that a decision to grow B or shrink A needs an allocation basis that reflects consumption.'},
 {'type':'h','t':'Example 4: sustainable growth'},
 {'type':'p','t':'Return on equity is 26.7% and the dividend payout ratio 30%.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Retention ratio = 1 − 30%','70%'],
   ['Sustainable growth = 26.7% × 70%','18.7%'],
   ['A 25% growth plan leaves a gap of','6.3 points'],
   ['The effect','A need for external funding or a higher return']]},
 {'type':'p','t':'The gap is not a flaw in the plan but funding information: how much the company needs, and in what mix of debt and equity, and whether the return on new investment justifies the cost of funding. A plan that omits the gap is executed and then meets a cash crisis mid-year.'},
]

e5 = [
 {'type':'ul','items':[
  'Revenue = quantity × price, and mix sets average price and cost.',
  'Price and volume effects are computed and their order stated.',
  'Margins are read in steps: gross, operating, net.',
  'Gross margin erosion is pricing or cost; operating erosion is expense.',
  'Break-even = fixed cost ÷ contribution per unit.',
  'The margin of safety measures the distance to a loss.',
  'Operating leverage = contribution ÷ operating profit.',
  'Segment profitability uses traceable cost before allocation.',
  'Contribution per unit of the scarce resource is the ranking basis.',
  'Sustainable growth = return on equity × retention ratio.'],
 },
 {'type':'note','t':'Common mistake: judging improved performance from a higher net profit. Profit may rise on an asset sale, a settlement or deferred maintenance, none of which is operating performance. Correct: separate non-recurring items and show adjusted operating profit.'},
 {'type':'note','t':'Another common mistake: allocating shared costs on revenue and then judging segment profitability. That assumes the larger segment consumes more resources, which is usually untrue.'},
]

en['summary'] = [
 {'type':'ul','items':[
  'Profitability analysis breaks profit into volume, price, mix and cost.',
  'A revenue rise may come from a discount that lowers margin and consumes capital.',
  'The three margins reveal different layers of management.',
  'Break-even and margin of safety describe risk alongside profit.',
  'Operating leverage magnifies the effect in both directions.',
  'Segment profitability needs an allocation basis that reflects consumption.',
  'Ranking follows contribution per unit of the scarce resource.',
  'The sustainable growth rate ties ambition to internal funding.',
  'Non-recurring items are separated from operating profit.'],
 },
 {'type':'p','t':'The conclusion: decompose revenue into its drivers, read the margins in steps, compute break-even and leverage together, judge segments on traceable cost, and state the funding gap in any growth plan.'},
]

en['formulas'] = [
 {'n':'Price effect','f':'(Current price − prior price) × current quantity','note':'State the order'},
 {'n':'Volume effect','f':'(Current quantity − prior quantity) × prior price','note':'The residual is mix'},
 {'n':'Gross margin','f':'(Revenue − cost of sales) ÷ revenue','note':'Pricing and cost'},
 {'n':'Contribution margin','f':'(Revenue − variable costs) ÷ revenue','note':'For short-term decisions'},
 {'n':'Break-even units','f':'Fixed costs ÷ contribution per unit','note':'In value ÷ margin ratio'},
 {'n':'Margin of safety','f':'(Sales − break-even sales) ÷ sales','note':'Distance to a loss'},
 {'n':'Operating leverage','f':'Contribution ÷ operating profit','note':'Profit sensitivity'},
 {'n':'Segment profitability','f':'Revenue − variable − traceable cost','note':'Before allocation'},
 {'n':'Sustainable growth','f':'Return on equity × retention ratio','note':'Retention = 1 − payout'},
]

en['mcq'] = [
 {'q':'Quantity rose from 10,000 to 12,000 and price fell from 100 to 95. What is the price effect?','opts':['−60,000','+200,000','+140,000','−50,000'],'a':0,'why':'(95 − 100) × 12,000 = −60,000.'},
 {'q':'Fixed costs 480,000, price 100, variable cost 60. What is break-even?','opts':['12,000 units','8,000 units','4,800 units','15,000 units'],'a':0,'why':'Contribution is 40, and 480,000 ÷ 40 = 12,000.'},
 {'q':'Sales 15,000 units and break-even 12,000. What is the margin of safety?','opts':['20%','25%','80%','3,000%'],'a':0,'why':'(15,000 − 12,000) ÷ 15,000 = 20%.'},
 {'q':'Contribution 600,000 and operating profit 120,000. What is operating leverage?','opts':['5','1.2','0.2','12'],'a':0,'why':'600,000 ÷ 120,000 = 5, so a 10% rise in sales lifts profit 50%.'},
 {'q':'Gross margin eroding with a stable operating margin means a problem in','opts':['pricing or production cost','administrative expense','interest','tax'],'a':0,'why':'Gross margin measures pricing and cost of sales, while operating adds expenses.'},
 {'q':'Return on equity 26.7% and payout 30%. What is sustainable growth?','opts':['18.7%','26.7%','30%','8%'],'a':0,'why':'26.7% × 70% = 18.7%.'},
 {'q':'Why is traceable cost preferred first in segment profitability?','opts':['Because allocating on revenue assumes equal consumption','Because shared costs are never paid','Because revenue is unknown','Because tax comes later'],'a':0,'why':'Revenue-based allocation charges the larger segment more, not the one consuming more.'},
 {'q':'Profit rose from an asset sale. How is it shown in profitability analysis?','opts':['As a non-recurring item separated from operating profit','Inside the gross margin','Inside contribution margin','Not shown'],'a':0,'why':'A non-recurring item cannot support a forecast and is shown separately.'},
]

en['essay'] = [
 {'q':'Explain how a revenue change is decomposed into price, volume and mix, and why the revenue number alone is not enough.','a':[
   'Price effect = (current price − prior price) × current quantity, volume effect = (current quantity − prior quantity) × prior price, and the remainder is mix.',
   'The order is stated because the residual mix effect changes with it.',
   'Growth by discounting raises revenue, lowers the margin and consumes inventory and receivables, so revenue grows while cash tightens.',
   'Revenue is read with the margin and the cash conversion cycle, never alone.']},
 {'q':'Explain break-even, operating leverage and the margin of safety, and how they describe risk.','a':[
   'Break-even = fixed costs ÷ contribution per unit, and in value fixed costs ÷ contribution margin ratio.',
   'Margin of safety = (sales − break-even sales) ÷ sales, measuring the distance to a loss.',
   'Operating leverage = contribution ÷ operating profit, measuring profit sensitivity to sales in both directions.',
   'Together they describe risk: higher fixed cost raises break-even and leverage and lowers the margin of safety.']},
 {'q':'How is segment profitability measured, and what are the limits of allocating on revenue?','a':[
   'Start with variable and directly traceable costs to compute segment profitability before allocation.',
   'Shared costs are allocated on a basis reflecting consumption: support hours, order counts, floor area.',
   'Allocating on revenue assumes the larger segment consumes more resources, which is usually untrue.',
   'The final ranking follows contribution per unit of the scarce resource.']},
]

data = {
 'slug':'p2-03',
 'crumb_ar':'الجزء الثاني · القسم أ · الموضوع ٣',
 'crumb_en':'Part 2 · Section A · Topic 3',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p2-03.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
