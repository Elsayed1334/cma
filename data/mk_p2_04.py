# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'قضايا خاصة: العملة والتضخم وجودة الربح'
ar['sub'] = 'الجزء الثاني · القسم أ — أثر تغير أسعار الصرف على القوائم، والتحليل بأسعار ثابتة، وأثر التضخم على الهامش والمخزون، وجودة الربح ومؤشراتها الحمراء، مع أمثلة رقمية محلولة.'

ar['tree'] = [
 {'t':'العملة','kids':[
   'تعرض المعاملة وتعرض الترجمة','التحليل بعملة ثابتة',
   'أثر التغير على الهامش والالتزامات']},
 {'t':'التضخم','kids':[
   'الإيراد الاسمي مقابل الحقيقي','تكلفة مخزون قديمة وهوامش مضللة',
   'التحليل بأسعار ثابتة']},
 {'t':'جودة الربح','kids':[
   'الربح المتكرر مقابل العابر','الاستحقاقات مقابل النقد',
   'الخيارات المحاسبية وأثرها']},
 {'t':'مؤشرات حمراء','kids':[
   'مدينون ينمون أسرع من الإيراد','مخزون يتراكم وتدفق يضعف',
   'رسملة مصروفات وإفراج مخصصات']},
 {'t':'التعديلات','kids':[
   'ربح معدل قابل للمقارنة','إعادة صياغة أرقام سابقة',
   'الإفصاح عن الأثر']},
]

s1 = [
 {'type':'p','t':'هذا الفصل يعالج ثلاثة أشياء تُفسد المقارنة والتحليل: تغير أسعار الصرف، والتضخم، وجودة الربح. والثلاثة تشترك في صفة واحدة: تجعل الرقم صحيحًا محاسبيًا ومضللًا تحليليًا إن قُرئ كما هو. فشركة نمت ١٠٪ بالعملة الأجنبية قد تنمو ٥٪ بعملة التقارير، وشركة ربحها زاد قد يكون ربحها الجوهري انخفض، وشركة إيرادها ارتفع قد يكون حجمها انخفض بعد استبعاد التضخم.'},
 {'type':'p','t':'الفكرة التي يقوم عليها الفصل: قبل الحكم على الأداء، تُحوّل الأرقام إلى أساس قابل للمقارنة. الأساس الزمني (نفس الفترة)، وأساس العملة (عملة ثابتة)، وأساس الأسعار (أسعار ثابتة)، وأساس التكرار (بنود متكررة فقط). والتحليل الذي يقفز إلى النسب بلا هذه التحويلات يقارن أشياء غير متماثلة ويخرج بحكم لا يصمد.'},
 {'type':'p','t':'وجودة الربح ليست تهمة ولا شكًا، بل سؤال فني: هل الربح المُعلن قابل للتكرار، وهل يدعمه نقد، وهل يعتمد على خيار محاسبي يمكن تغييره؟ والجواب يحدد الوزن الذي يُعطى للرقم في التقييم والتوقع. وربح عالٍ بلا نقد متكرر ليس ربحًا منخفض الجودة فقط، بل إشارة إلى مشكلة في التحصيل أو في الاعتراف.'},
 {'type':'note','t':'القاعدة الحاكمة: قبل أي مقارنة بين فترتين، أعلن الأساس: نفس العملة، نفس القوة الشرائية، نفس السياسات، نفس نطاق التجميع. وإن تعذر ذلك، عدّل أو صرّح بأن المقارنة محدودة.'},
]

s2 = [
 {'type':'h','t':'١) أثر تغير أسعار الصرف'},
 {'type':'p','t':'يظهر أثر العملة في موضعين. تعرض المعاملة: التزام أو حق بعملة أجنبية يُترجم عند السداد، فينشأ فرق يُعترف به في النتيجة. وتعرض الترجمة: قوائم فرع أجنبي تُترجم إلى عملة الأم، فيتغير الإيراد والربح بمجرد تغير السعر بلا تغير في النشاط. والثاني هو ما يفسد المقارنة، لأن نموًا بالعملة المحلية قد يتحول إلى انخفاض بعملة التقارير.'},
 {'type':'p','t':'والحل التحليلي هو المقارنة بعملة ثابتة: تُترجم السنة الحالية بسعر السنة السابقة (أو بمتوسط مشابه)، فيُعزل أثر السعر ويظهر النمو الحقيقي. وهذا ما تفعله الشركات في تقاريرها حين تعلن «نموًا عضويًا بعملة ثابتة»، وهو رقم تحليلي لا رقم محاسبي، ويجب أن يُذكر أنه كذلك.'},
 {'type':'p','t':'وفي الالتزامات، الدين بالعملة الأجنبية يخلق مخاطرة مضاعفة: مخاطرة السعر ومخاطرة القدرة على السداد. وارتفاع عملة الدين يرفع قيمته بالعملة المحلية بلا اقتراض جديد، وقد يخترق اتفاقيات التمويل. ولهذا تُقرأ المديونية بعملة الالتزام لا برقمها المترجم فقط.'},
 {'type':'h','t':'٢) أثر التضخم'},
 {'type':'p','t':'في التضخم المرتفع، الإيراد الاسمي يزيد لأن الأسعار زادت لا لأن الكمية زادت، والنمو الحقيقي = النمو الاسمي − التضخم (تقريبًا). والتكلفة تتحرك بفارق زمني: المخزون المُقيّم بتكلفة قديمة يُباع بسعر جديد، فتظهر هوامش مرتفعة مؤقتًا ثم تنقلب عندما يُستبدل المخزون بتكلفة أعلى. وهذا ما يسمى مكسب المخزون الوهمي.'},
 {'type':'p','t':'والأثر الثاني في الأصول الثابتة والإهلاك: الإهلاك المبني على تكلفة تاريخية لا يعوّض استبدال الأصل، فالربح المُعلن قد لا يكفي لاستبدال الطاقة الإنتاجية. والأثر الثالث في رأس المال العامل: المديونون والدائنون يتضخمان اسميًا، فتبدو النسب طبيعية بينما النقد الحقيقي محتجز.'},
 {'type':'p','t':'والمعالجة التحليلية: تحويل الأرقام إلى أسعار ثابتة باستخدام رقم قياسي للأسعار، أو تقييم الهامش بمقارنة تكلفة الاستبدال بسعر البيع. والقوائم المعدلة بالتضخم تُنتجها بعض المعايير في اقتصادات شديدة التضخم، وتُقرأ على أنها محاولة لتصحيح الوحدة النقدية لا تغيير في الأداء.'},
 {'type':'h','t':'٣) جودة الربح'},
 {'type':'p','t':'جودة الربح تُقاس بثلاثة أسئلة. هل هو متكرر؟ الربح الذي جاء من بيع أصل أو تسوية أو إفراج مخصص لن يتكرر. هل يدعمه نقد؟ نسبة التدفق التشغيلي إلى صافي الربح تقيس ذلك، والقيمة قريبة من واحد أو أعلى مؤشر جيد، وانخفاضها المستمر مؤشر على اعتراف إيراد لا يُحصّل أو تكلفة مؤجلة. هل يعتمد على خيار محاسبي؟ تغيير العمر الإنتاجي أو تقدير المخصص أو توقيت الاعتراف يغيّر الربح بلا تغيير في النشاط.'},
 {'type':'p','t':'والاستحقاقات (الفرق بين الربح والنقد) هي جوهر التحليل: ربح بلا نقد يعني أن جزءًا من الربح ما زال في شكل مدينين أو مخزون أو أصل مرسمل. والاستحقاقات المرتفعة المستمرة تُنبئ بضعف الجودة، حتى لو كانت القوائم مطابقة للمعايير، لأن المعيار يسمح بتقديرات متفائلة.'},
 {'type':'h','t':'٤) المؤشرات الحمراء'},
 {'type':'table','title':'مؤشرات تستحق التحقق','head':['المؤشر','ما يعنيه','ما يُفحص'],
  'rows':[['مدينون ينمون أسرع من الإيراد','تحصيل أضعف أو اعتراف متعجل','أعمار المدينين والمخصص'],
          ['مخزون يتراكم مع ثبات المبيعات','تقادم أو إنتاج زائد','دوران المخزون وحركة الأصناف'],
          ['تدفق تشغيلي أقل من الربح','ربح غير نقدي','بنود الاستحقاق والتسويات'],
          ['رسملة مصروفات كانت تُصرف','تحسين الربح بتأجيل الاعتراف','السياسة وتغيرها وأثرها'],
          ['إفراج مخصصات سابقة','ربح من تقدير لا من نشاط','حركة المخصصات في الإفصاح'],
          ['تغير تقديرات متكرر','إدارة النتيجة','أثر كل تغيير بالأرقام']]},
 {'type':'p','t':'وكل مؤشر من هذه يحتاج تحققًا لا استنتاجًا: مدينون ينمون أسرع من الإيراد قد يكون بسبب عميل حكومي جديد بشروط سداد طويلة، وهو مبرر مشروع. والتحليل الجيد يعرض المؤشر ثم يبحث عن التفسير في الإفصاح، ولا يحوّل المؤشر إلى تهمة.'},
 {'type':'h','t':'٥) التعديلات للتحليل'},
 {'type':'p','t':'التعديل هو إعادة بناء رقم قابل للمقارنة: استبعاد البنود غير المتكررة، وتحويل العملة إلى أساس ثابت، وتصحيح أثر تغير التقديرات، وإضافة الالتزامات خارج الميزانية إذا كانت جوهرية. والنتيجة ربح معدل يُستخدم في التقييم والتوقع، مع الاحتفاظ بالرقم المُعلن لأنه الأساس النظامي.'},
 {'type':'p','t':'والقاعدة أن كل تعديل يُعرض بجانب الرقم المُعلن مع أثره بالأرقام، لا أن يُستبدل به بلا تفسير. فالتحليل الذي يعرض «ربحًا معدلًا» بلا جدول تسوية غير قابل للتحقق، ويصبح رأيًا لا تحليلًا.'},
]

s3 = [
 {'type':'p','t':'أثر هذه القضايا على القوائم مباشر: فروق العملة تُعترف في النتيجة أو في حقوق الملكية بحسب نوع البند، والتضخم الشديد يفرض إعادة تقييم وفق معيار خاص، وتغير التقديرات يُعترف به مستقبلًا ويُفصح عن أثره. والقارئ يحتاج أن يعرف أي أثر مرّ في النتيجة وأي أثر مرّ في حقوق الملكية، لأن الأول يؤثر في الربح الموزع والثاني لا.'},
 {'type':'p','t':'وفي الإفصاح، يهم ذكر عملة التقارير وأسعار الترجمة المستخدمة، وأثر تغير السعر على الإيراد والربح، وأي تغير في التقديرات وأثره بالأرقام، وأي معاملة بعملة أجنبية جوهرية. وفي التضخم، يهم ذكر أن الأرقام تاريخية وأن قيمتها الشرائية تغيرت، وهو ما لا يستنتجه القارئ من الأرقام وحدها.'},
 {'type':'p','t':'وفي التطبيق الإداري، تُبنى المتابعة على ثلاثة أرقام: النمو بعملة ثابتة، والتدفق التشغيلي إلى الربح، وأثر التغيرات غير المتكررة. والثلاثة تُعرض كل شهر أو كل ربع، لأن اكتشاف ضعف الجودة بعد نهاية السنة يعني أن القرارات بُنيت على رقم لم يكن يستحق الثقة.'},
]

s4 = [
 {'type':'h','t':'المثال ١: النمو بعملة التقارير مقابل عملة ثابتة'},
 {'type':'p','t':'فرع أجنبي: إيراد السنة الأولى ١٬٠٠٠ بالعملة الأجنبية وسعر الترجمة ٣٫٧٥. والسنة الثانية ١٬١٠٠ وسعر الترجمة ٣٫٦٠.'},
 {'type':'calc','title':'الحساب','lines':[
   ['السنة الأولى بعملة التقارير = ١٬٠٠٠ × ٣٫٧٥','٣٬٧٥٠'],
   ['السنة الثانية بعملة التقارير = ١٬١٠٠ × ٣٫٦٠','٣٬٩٦٠'],
   ['النمو بعملة التقارير = (٣٬٩٦٠ − ٣٬٧٥٠) ÷ ٣٬٧٥٠','٥٫٦٪'],
   ['النمو بعملة ثابتة = (١٬١٠٠ − ١٬٠٠٠) ÷ ١٬٠٠٠','١٠٪'],
   ['أثر السعر','−٤٫٤ نقطة']]},
 {'type':'p','t':'النمو الحقيقي ١٠٪، لكن التقارير أظهرت ٥٫٦٪ لأن العملة الأجنبية انخفضت. ومن يقارن الرقمين بلا تعديل سيحكم على الإدارة بأنها أضعفت الأداء، والحقيقة أن الأداء تحسن والسعر تغير. ولهذا تُعلن الأرقام بعملة ثابتة في التقارير الإدارية.'},
 {'type':'h','t':'المثال ٢: تعرض المعاملة'},
 {'type':'p','t':'التزام مورد بمبلغ ١٠٠٬٠٠٠ دولار، سُجل عند ٣٫٧٥ وأُغلق عند ٣٫٨٥.'},
 {'type':'calc','title':'الحساب','lines':[
   ['القيمة عند التسجيل = ١٠٠٬٠٠٠ × ٣٫٧٥','٣٧٥٬٠٠٠'],
   ['القيمة عند السداد = ١٠٠٬٠٠٠ × ٣٫٨٥','٣٨٥٬٠٠٠'],
   ['خسارة فرق العملة','١٠٬٠٠٠'],
   ['أثرها على هامش ربح ١٬٠٠٠٬٠٠٠','١ نقطة']]},
 {'type':'p','t':'الخسارة حقيقية وتُعترف في النتيجة، لكنها ليست ضعفًا في التشغيل. وعرضها منفصلة عن الهامش التشغيلي هو ما يسمح بمقارنة الأداء بين الفترات، ويوضح أن الخسارة كانت نتيجة تعرض لم يُتحوط له.'},
 {'type':'h','t':'المثال ٣: التضخم والنمو الحقيقي'},
 {'type':'p','t':'الإيراد ارتفع ٢٠٪، ومؤشر أسعار القطاع ارتفع ١٥٪، وتكلفة المبيعات ارتفعت ٢٢٪.'},
 {'type':'calc','title':'الحساب','lines':[
   ['النمو الحقيقي = (١٢٠ ÷ ١١٥) − ١','٤٫٣٪ تقريبًا'],
   ['الهامش الإجمالي قبل: ٣٥٪',''],
   ['الهامش بعد: (١٢٠ − ٧٨) ÷ ١٢٠','٣٥٪ إن ارتفعت التكلفة ٢٠٪ فقط'],
   ['لكن التكلفة ارتفعت ٢٢٪ والهامش','٣٤٫٢٪']]},
 {'type':'p','t':'الحجم الحقيقي نما ٤٫٣٪ لا ٢٠٪، والهامش تآكل ٠٫٨ نقطة لأن التكلفة سبقت السعر. وهذا هو الفرق بين نمو بالكمية ونمو بالأسعار: الأول يستحق التوسع، والثاني مجرد حفاظ على المكان، وأحيانًا تآكل مقنّع.'},
 {'type':'h','t':'المثال ٤: جودة الربح'},
 {'type':'p','t':'صافي الربح ١٬٢٠٠٬٠٠٠، والتدفق النقدي التشغيلي ٨٤٠٬٠٠٠، ومدينون ارتفعوا ٤٠٪ مع نمو إيراد ١٢٪.'},
 {'type':'calc','title':'الحساب','lines':[
   ['نسبة التدفق إلى الربح = ٨٤٠ ÷ ١٬٢٠٠','٠٫٧'],
   ['أي أن ٣٠٪ من الربح لم يتحول إلى نقد','٣٦٠٬٠٠٠'],
   ['نمو المدينين ٤٠٪ مقابل إيراد ١٢٪','فارق ٢٨ نقطة'],
   ['الاستنتاج','جودة ربح منخفضة تحتاج تحققًا']]},
 {'type':'p','t':'الرقم لا يثبت تلاعبًا، لكنه يفرض سؤالًا: هل هناك عميل كبير بشروط سداد طويلة، أم أن هناك اعترافًا متعجلًا بإيراد لم يُحصّل؟ والجواب يأتي من أعمار المدينين ومن الإفصاح، لا من نسبة التدفق وحدها.'},
]

s5 = [
 {'type':'ul','items':[
  'تعرض المعاملة يُعترف به في النتيجة، وتعرض الترجمة يغيّر الأرقام بلا تغير نشاط.',
  'المقارنة بعملة ثابتة تعزل أثر السعر وتُظهر النمو الحقيقي.',
  'الدين بالعملة الأجنبية يخلق مخاطرة سعر ومخاطرة سداد.',
  'النمو الحقيقي = النمو الاسمي − التضخم تقريبًا.',
  'مكسب المخزون الوهمي يظهر في التضخم ثم ينقلب.',
  'الإهلاك التاريخي لا يعوّض استبدال الأصل.',
  'جودة الربح: متكرر؟ مدعوم بنقد؟ مستقل عن الخيارات؟',
  'نسبة التدفق التشغيلي إلى الربح قريبة من واحد مؤشر جيد.',
  'مدينون ينمون أسرع من الإيراد مؤشر يستحق التحقق لا تهمة.',
  'الرقم المعدل يُعرض بجانب المُعلن مع جدول تسوية.'],
 },
 {'type':'note','t':'خطأ شائع: مقارنة إيراد سنة بعملة أجنبية بسنة أخرى بلا تعديل. النمو يظهر أقل أو أكثر بلا تغير في النشاط. الصواب: تحويل السنة الحالية بسعر سنة الأساس أو الإعلان عن نمو بعملة ثابتة.'},
 {'type':'note','t':'خطأ شائع آخر: اعتبار الربح المرتفع دليل جودة. الربح المرتفع مع تدفق ضعيف ومدينين متزايدين قد يكون ربحًا على الورق. الصواب: قراءة الربح مع التدفق والاستحقاقات وأعمار المدينين.'},
]

ar['summary'] = [
 {'type':'ul','items':[
  'ثلاثة عوامل تُفسد المقارنة: العملة، والتضخم، وجودة الربح.',
  'العملة تؤثر في المعاملة وفي الترجمة، والثاني أخطر على المقارنة.',
  'النمو بعملة ثابتة هو الرقم التحليلي الصحيح.',
  'التضخم يجعل النمو الاسمي مضللًا والهامش مؤقتًا مرتفعًا.',
  'التحليل بأسعار ثابتة يكشف الحجم الحقيقي.',
  'جودة الربح تُقاس بالتكرار والنقد والاستقلال عن الخيارات.',
  'نسبة التدفق التشغيلي إلى الربح مقياس مركزي للجودة.',
  'المؤشرات الحمراء تُفحص لا تُستنتج.',
  'التعديلات تُعرض مع جدول تسوية بجانب الرقم المُعلن.'],
 },
 {'type':'p','t':'الخلاصة: أعلن أساس المقارنة، واعزل أثر العملة والتضخم، واقرأ الربح مع النقد، وافحص المؤشرات الحمراء في الإفصاح قبل الحكم.'},
]

ar['formulas'] = [
 {'n':'النمو بعملة التقارير','f':'(الإيراد الحالي المترجم − السابق المترجم) ÷ السابق','note':'يتأثر بسعر الصرف'},
 {'n':'النمو بعملة ثابتة','f':'(الكمية أو الإيراد بالعملة الأجنبية الحالي ÷ السابق) − ١','note':'يعزل أثر السعر'},
 {'n':'فرق عملة المعاملة','f':'(سعر الإغلاق − سعر التسجيل) × المبلغ الأجنبي','note':'يُعترف في النتيجة'},
 {'n':'النمو الحقيقي','f':'(١ + النمو الاسمي) ÷ (١ + التضخم) − ١','note':'أدق من الطرح'},
 {'n':'نسبة التدفق إلى الربح','f':'التدفق التشغيلي ÷ صافي الربح','note':'قريبة من واحد أو أعلى'},
 {'n':'نسبة الاستحقاقات','f':'(صافي الربح − التدفق التشغيلي) ÷ إجمالي الأصول','note':'مرتفعة مستمرة = جودة ضعيفة'},
 {'n':'الربح المعدل','f':'الربح المُعلن − البنود غير المتكررة ± أثر التقديرات','note':'مع جدول تسوية'},
 {'n':'فارق نمو المدينين عن الإيراد','f':'نمو المدينين − نمو الإيراد','note':'موجب يستحق التحقق'},
]

ar['mcq'] = [
 {'q':'إيراد بالعملة الأجنبية ١٬٠٠٠ بسعر ٣٫٧٥ ثم ١٬١٠٠ بسعر ٣٫٦٠. ما النمو بعملة التقارير؟','opts':['٥٫٦٪','١٠٪','٤٫٤٪','١٥٫٦٪'],'a':0,'why':'٣٬٩٦٠ ÷ ٣٬٧٥٠ − ١ = ٥٫٦٪، مقابل نمو ١٠٪ بعملة ثابتة.'},
 {'q':'التزام ١٠٠٬٠٠٠ دولار سُجل عند ٣٫٧٥ وأُغلق عند ٣٫٨٥. ما الأثر؟','opts':['خسارة ١٠٬٠٠٠','ربح ١٠٬٠٠٠','لا أثر','خسارة ١٠٠٬٠٠٠'],'a':0,'why':'(٣٫٨٥ − ٣٫٧٥) × ١٠٠٬٠٠٠ = ١٠٬٠٠٠ خسارة فرق عملة.'},
 {'q':'إيراد نما ٢٠٪ والتضخم ١٥٪. ما النمو الحقيقي تقريبًا؟','opts':['٤٫٣٪','٥٪','٣٥٪','٢٠٪'],'a':0,'why':'(١٢٠ ÷ ١١٥) − ١ ≈ ٤٫٣٪.'},
 {'q':'صافي الربح ١٬٢٠٠٬٠٠٠ والتدفق التشغيلي ٨٤٠٬٠٠٠. ماذا يعني ذلك؟','opts':['٣٠٪ من الربح لم يتحول إلى نقد','الشركة خاسرة','الربح مرتفع الجودة','الضريبة غير مسددة'],'a':0,'why':'النسبة ٠٫٧، أي أن جزءًا من الربح ما زال في المدينين أو المخزون.'},
 {'q':'ماذا يعني «مكسب المخزون الوهمي» في التضخم؟','opts':['ربح ناتج عن بيع مخزون بتكلفة قديمة بسعر جديد','ربح من بيع أصل','خسارة من صرف العملة','ربح من إفراج مخصص'],'a':0,'why':'الهامش يبدو مرتفعًا مؤقتًا ثم ينقلب عند استبدال المخزون بتكلفة أعلى.'},
 {'q':'أي مؤشر يستحق التحقق بخصوص جودة الربح؟','opts':['نمو المدينين أسرع من نمو الإيراد','ارتفاع عدد الموظفين','تغير اسم المورد','زيادة رأس المال المدفوع'],'a':0,'why':'قد يعني تحصيلًا أضعف أو اعترافًا متعجلًا، ويُفحص في أعمار المدينين.'},
 {'q':'كيف تُعرض التعديلات في التحليل؟','opts':['بجانب الرقم المُعلن مع جدول تسوية','بدلًا من الرقم المُعلن بلا تفسير','في الحواشي فقط','لا تُعرض'],'a':0,'why':'التعديل بلا تسوية يصبح رأيًا لا تحليلًا.'},
 {'q':'أين يظهر أثر ترجمة قوائم فرع أجنبي؟','opts':['في حقوق الملكية أو في النتيجة بحسب نوع البند','في الإيراد فقط','في الضريبة فقط','لا يظهر'],'a':0,'why':'فروق الترجمة تُعترف في مكون منفصل من حقوق الملكية، وفروق المعاملة في النتيجة.'},
]

ar['essay'] = [
 {'q':'اشرح أثر تغير أسعار الصرف على القوائم، وكيف يُعزل في التحليل.','a':[
   'تعرض المعاملة: بند بعملة أجنبية يُترجم عند التسوية فينشأ فرق يُعترف به في النتيجة.',
   'تعرض الترجمة: قوائم فرع أجنبي تُترجم إلى عملة الأم فيتغير الإيراد والربح بلا تغير نشاط.',
   'يُعزل بالمقارنة بعملة ثابتة: تُترجم السنة الحالية بسعر سنة الأساس ويُعلن النمو الناتج كرقم تحليلي.',
   'الدين بالعملة الأجنبية يضيف مخاطرة سعر إلى مخاطرة السداد، وتُقرأ المديونية بعملة الالتزام.']},
 {'q':'اشرح أثر التضخم على النمو والهامش والمخزون، وكيف يُصحح التحليل.','a':[
   'النمو الاسمي يزيد بالأسعار لا بالكمية، والنمو الحقيقي يُحسب بقسمة (١ + الاسمي) على (١ + التضخم).',
   'المخزون بتكلفة قديمة يُباع بسعر جديد فتظهر هوامش مرتفعة مؤقتًا ثم تنقلب عند الاستبدال.',
   'الإهلاك التاريخي لا يعوّض استبدال الأصل، فرأس المال قد يتآكل مع ربح مُعلن.',
   'يُصحح التحليل بأسعار ثابتة أو بمقارنة تكلفة الاستبدال، مع التصريح بأن الأرقام تاريخية.']},
 {'q':'ما أسئلة جودة الربح الثلاثة، وما المؤشرات التي تدفع إلى التحقق؟','a':[
   'هل الربح متكرر؟ الربح من بيع أصل أو تسوية أو إفراج مخصص لن يتكرر.',
   'هل يدعمه نقد؟ نسبة التدفق التشغيلي إلى الربح قريبة من واحد أو أعلى مؤشر جيد.',
   'هل يعتمد على خيار محاسبي؟ تغيير التقديرات والأعمار وتوقيت الاعتراف يغيّر الربح بلا تغيير نشاط.',
   'المؤشرات: مدينون ينمون أسرع من الإيراد، مخزون يتراكم، رسملة مصروفات، إفراج مخصصات، تغير تقديرات متكرر — تُفحص في الإفصاح لا تُستنتج.']},
]

en = {}
en['title'] = 'Special Issues: Foreign Currency, Inflation and Earnings Quality'
en['sub'] = 'Part 2 · Section A — the effect of exchange rate changes on the statements, analysis at constant currency, the effect of inflation on margin and inventory, and earnings quality with its red flags, with worked numeric examples.'

en['tree'] = [
 {'t':'Currency','kids':['Transaction and translation exposure','Analysis at constant currency','Effect on margin and liabilities']},
 {'t':'Inflation','kids':['Nominal against real revenue','Old inventory cost and misleading margins','Analysis at constant prices']},
 {'t':'Earnings quality','kids':['Recurring against one-off profit','Accruals against cash','Accounting choices and their effect']},
 {'t':'Red flags','kids':['Receivables growing faster than revenue','Inventory building and weak cash flow','Capitalised costs and reserve releases']},
 {'t':'Adjustments','kids':['Adjusted comparable profit','Restating prior figures','Disclosing the effect']},
]

e1 = [
 {'type':'p','t':'This chapter deals with three things that spoil comparison and analysis: exchange rate changes, inflation, and earnings quality. All three share one property: they make a number accounting-correct and analytically misleading when read as it stands. A company growing 10% in a foreign currency may grow 5% in the reporting currency, a company whose profit rose may have seen underlying profit fall, and a company whose revenue rose may have shrunk in volume once inflation is removed.'},
 {'type':'p','t':'The idea this chapter rests on: before judging performance, the numbers are converted to a comparable basis. A time basis (the same period), a currency basis (constant currency), a price basis (constant prices), and a recurrence basis (recurring items only). Analysis that jumps to ratios without those conversions compares unlike things and reaches a judgement that does not hold.'},
 {'type':'p','t':'Earnings quality is not an accusation or a suspicion but a technical question: is the reported profit repeatable, is it supported by cash, and does it depend on an accounting choice that could change? The answer sets the weight given to the number in valuation and forecasting. High profit without recurring cash is not only low-quality profit, it is a signal of a collection or recognition problem.'},
 {'type':'note','t':'The governing rule: before any comparison between periods, declare the basis: same currency, same purchasing power, same policies, same consolidation scope. Where that is impossible, adjust or state that the comparison is limited.'},
]

e2 = [
 {'type':'h','t':'1) The effect of exchange rate changes'},
 {'type':'p','t':'Currency affects two places. Transaction exposure: a liability or right in a foreign currency is translated on settlement, creating a difference recognised in profit. Translation exposure: a foreign subsidiary\'s statements are translated into the parent currency, so revenue and profit change merely because the rate changed, with no change in activity. The second is what spoils comparison, because growth in local currency can become a decline in the reporting currency.'},
 {'type':'p','t':'The analytical answer is comparison at constant currency: current-year figures are translated at the prior year\'s rate, isolating the price effect and revealing real growth. This is what companies do when they report "organic growth at constant currency", a analytical figure rather than an accounting one, and it must be stated as such.'},
 {'type':'p','t':'In liabilities, foreign currency debt creates a double risk: price risk and repayment capacity risk. A rise in the debt currency raises its local value with no new borrowing and can breach a financing covenant. Leverage is therefore read in the currency of the liability, not only in its translated number.'},
 {'type':'h','t':'2) The effect of inflation'},
 {'type':'p','t':'Under high inflation, nominal revenue rises because prices rose, not because volume did, and real growth is nominal growth less inflation, approximately. Cost moves with a lag: inventory carried at old cost sells at a new price, so margins look high temporarily and then reverse when inventory is replaced at a higher cost. This is the inventory holding gain that is not real.'},
 {'type':'p','t':'The second effect is in fixed assets and depreciation: depreciation on historical cost does not fund replacement, so reported profit may not be enough to replace productive capacity. The third is in working capital: receivables and payables inflate nominally, so ratios look normal while real cash is tied up.'},
 {'type':'p','t':'The analytical treatment: restate to constant prices using a price index, or assess margin by comparing replacement cost with selling price. Inflation-adjusted statements are produced under some standards in highly inflationary economies, and are read as an attempt to correct the monetary unit, not a change in performance.'},
 {'type':'h','t':'3) Earnings quality'},
 {'type':'p','t':'Earnings quality is measured by three questions. Is it recurring? Profit from an asset sale, a settlement or a reserve release will not repeat. Is it supported by cash? The ratio of operating cash flow to net profit measures that, and a figure near or above one is a good sign while a persistent fall points to revenue recognised but not collected, or cost deferred. Does it depend on an accounting choice? Changing a useful life, an allowance estimate or the timing of recognition changes profit with no change in activity.'},
 {'type':'p','t':'Accruals, the difference between profit and cash, are the core of the analysis: profit without cash means part of the profit is still in receivables, inventory or a capitalised asset. Persistently high accruals predict weak quality, even where the statements comply with standards, because the standard permits optimistic estimates.'},
 {'type':'h','t':'4) Red flags'},
 {'type':'table','title':'Signals that warrant checking','head':['Signal','What it may mean','What to check'],
  'rows':[['Receivables growing faster than revenue','Weaker collection or early recognition','Ageing and the allowance'],
          ['Inventory building with flat sales','Obsolescence or overproduction','Turnover and item movement'],
          ['Operating cash flow below profit','Profit that is not cash','Accrual items and reconciliations'],
          ['Capitalising costs previously expensed','Improving profit by deferring recognition','The policy, its change and effect'],
          ['Releasing prior reserves','Profit from an estimate, not activity','Reserve movement in disclosure'],
          ['Frequent changes in estimates','Earnings management','The effect of each change in numbers']]},
 {'type':'p','t':'Each signal needs verification, not inference: receivables growing faster than revenue may come from a new government customer with long payment terms, a legitimate reason. Good analysis presents the signal then looks for the explanation in disclosure, and does not turn the signal into an accusation.'},
 {'type':'h','t':'5) Analytical adjustments'},
 {'type':'p','t':'An adjustment rebuilds a comparable number: excluding non-recurring items, converting to a constant currency basis, correcting the effect of changed estimates, and adding off-balance-sheet obligations where material. The result is adjusted profit used for valuation and forecasting, while the reported number is retained because it is the statutory basis.'},
 {'type':'p','t':'The rule is that every adjustment is shown beside the reported number with its effect in figures, never substituted for it without explanation. Analysis that presents "adjusted profit" without a reconciliation table is not verifiable, and becomes an opinion rather than analysis.'},
]

e3 = [
 {'type':'p','t':'The effect of these issues on the statements is direct: exchange differences are recognised in profit or in equity depending on the item, severe inflation requires restatement under a specific standard, and a change in estimate is recognised prospectively with its effect disclosed. The reader needs to know which effect passed through profit and which through equity, because the first affects distributable profit and the second does not.'},
 {'type':'p','t':'On disclosure, the reporting currency and translation rates matter, as does the effect of a rate change on revenue and profit, any change in estimates with its effect in figures, and any material foreign currency transaction. Under inflation, it matters that the figures are historical and their purchasing power has changed, which the reader cannot infer from the numbers alone.'},
 {'type':'p','t':'In management use, monitoring rests on three numbers: growth at constant currency, operating cash flow to profit, and the effect of non-recurring changes. These are shown monthly or quarterly, because discovering weak quality at year end means decisions were built on a number that did not deserve trust.'},
]

e4 = [
 {'type':'h','t':'Example 1: growth in the reporting currency against constant currency'},
 {'type':'p','t':'A foreign subsidiary: year one revenue 1,000 in the foreign currency at a translation rate of 3.75, and year two 1,100 at 3.60.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Year one in reporting currency = 1,000 × 3.75','3,750'],
   ['Year two in reporting currency = 1,100 × 3.60','3,960'],
   ['Growth in reporting currency = (3,960 − 3,750) ÷ 3,750','5.6%'],
   ['Growth at constant currency = (1,100 − 1,000) ÷ 1,000','10%'],
   ['Effect of the rate','−4.4 points']]},
 {'type':'p','t':'Real growth is 10%, but the statements show 5.6% because the foreign currency weakened. Anyone comparing the two figures without adjustment will judge management as having weakened performance, when in fact performance improved and the rate moved. That is why management reports state constant currency figures.'},
 {'type':'h','t':'Example 2: transaction exposure'},
 {'type':'p','t':'A supplier liability of 100,000 dollars was recorded at 3.75 and settled at 3.85.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Value when recorded = 100,000 × 3.75','375,000'],
   ['Value on settlement = 100,000 × 3.85','385,000'],
   ['Exchange loss','10,000'],
   ['Effect on a profit of 1,000,000','1 point']]},
 {'type':'p','t':'The loss is real and is recognised in profit, but it is not an operating weakness. Showing it separately from operating margin is what allows performance to be compared across periods, and shows the loss came from unhedged exposure.'},
 {'type':'h','t':'Example 3: inflation and real growth'},
 {'type':'p','t':'Revenue rose 20%, the sector price index rose 15%, and cost of sales rose 22%.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Real growth = (120 ÷ 115) − 1','about 4.3%'],
   ['Gross margin before','35%'],
   ['Margin after if cost rose only 20%: (120 − 78) ÷ 120','35%'],
   ['But cost rose 22%, so the margin is','34.2%']]},
 {'type':'p','t':'Real volume grew 4.3%, not 20%, and the margin eroded 0.8 points because cost outran price. That is the difference between growth by volume and growth by price: the first deserves expansion, the second is merely holding position, and sometimes concealed erosion.'},
 {'type':'h','t':'Example 4: earnings quality'},
 {'type':'p','t':'Net profit 1,200,000, operating cash flow 840,000, and receivables up 40% against revenue growth of 12%.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Cash to profit ratio = 840 ÷ 1,200','0.7'],
   ['So 30% of profit did not become cash','360,000'],
   ['Receivables growth 40% against revenue 12%','a 28-point gap'],
   ['The conclusion','Low earnings quality needing verification']]},
 {'type':'p','t':'The number does not prove manipulation, but it forces a question: is there a large customer with long payment terms, or is revenue being recognised before collection? The answer comes from receivable ageing and disclosure, not from the cash ratio alone.'},
]

e5 = [
 {'type':'ul','items':[
  'Transaction exposure is recognised in profit; translation exposure changes figures with no change in activity.',
  'Constant currency comparison isolates the rate effect and shows real growth.',
  'Foreign currency debt adds price risk to repayment risk.',
  'Real growth = nominal growth less inflation, approximately.',
  'Inventory holding gains appear under inflation and then reverse.',
  'Historical depreciation does not fund asset replacement.',
  'Earnings quality: recurring? cash-supported? independent of choices?',
  'Operating cash flow to profit near one or above is a good sign.',
  'Receivables growing faster than revenue warrants checking, not accusation.',
  'Adjusted figures are shown beside reported ones with a reconciliation.'],
 },
 {'type':'note','t':'Common mistake: comparing revenue in a foreign currency across years without adjustment. Growth appears lower or higher with no change in activity. Correct: translate the current year at the base year rate, or report constant currency growth.'},
 {'type':'note','t':'Another common mistake: treating high profit as proof of quality. High profit with weak cash flow and rising receivables may be profit on paper. Correct: read profit with cash flow, accruals and receivable ageing.'},
]

en['summary'] = [
 {'type':'ul','items':[
  'Three factors spoil comparison: currency, inflation and earnings quality.',
  'Currency affects transactions and translation, the second being worse for comparison.',
  'Growth at constant currency is the right analytical figure.',
  'Inflation makes nominal growth misleading and margin temporarily high.',
  'Analysis at constant prices reveals real volume.',
  'Earnings quality is measured by recurrence, cash and independence from choices.',
  'Operating cash flow to profit is a central quality measure.',
  'Red flags are checked, not inferred.',
  'Adjustments are shown with a reconciliation beside the reported figure.'],
 },
 {'type':'p','t':'The conclusion: declare the comparison basis, isolate the currency and inflation effects, read profit with cash, and check the red flags in disclosure before reaching a judgement.'},
]

en['formulas'] = [
 {'n':'Growth in reporting currency','f':'(Current translated revenue − prior translated) ÷ prior','note':'Affected by the rate'},
 {'n':'Growth at constant currency','f':'(Current foreign currency revenue ÷ prior) − 1','note':'Isolates the rate effect'},
 {'n':'Transaction exchange difference','f':'(Closing rate − recording rate) × foreign amount','note':'Recognised in profit'},
 {'n':'Real growth','f':'(1 + nominal growth) ÷ (1 + inflation) − 1','note':'More precise than subtraction'},
 {'n':'Cash to profit ratio','f':'Operating cash flow ÷ net profit','note':'Near one or above'},
 {'n':'Accruals ratio','f':'(Net profit − operating cash flow) ÷ total assets','note':'Persistently high means weak quality'},
 {'n':'Adjusted profit','f':'Reported profit − non-recurring items ± estimate effects','note':'With a reconciliation'},
 {'n':'Receivables growth gap','f':'Receivables growth − revenue growth','note':'A positive gap warrants checking'},
]

en['mcq'] = [
 {'q':'Foreign currency revenue 1,000 at 3.75 then 1,100 at 3.60. What is growth in the reporting currency?','opts':['5.6%','10%','4.4%','15.6%'],'a':0,'why':'3,960 ÷ 3,750 − 1 = 5.6%, against 10% at constant currency.'},
 {'q':'A 100,000 dollar liability recorded at 3.75 and settled at 3.85. What is the effect?','opts':['A 10,000 loss','A 10,000 gain','No effect','A 100,000 loss'],'a':0,'why':'(3.85 − 3.75) × 100,000 = a 10,000 exchange loss.'},
 {'q':'Revenue grew 20% and inflation was 15%. What is real growth approximately?','opts':['4.3%','5%','35%','20%'],'a':0,'why':'(120 ÷ 115) − 1 ≈ 4.3%.'},
 {'q':'Net profit 1,200,000 and operating cash flow 840,000. What does that mean?','opts':['30% of profit did not become cash','The company is loss-making','Profit is high quality','Tax is unpaid'],'a':0,'why':'The ratio is 0.7, so part of profit remains in receivables or inventory.'},
 {'q':'What is the inventory holding gain under inflation?','opts':['Profit from selling inventory at old cost at a new price','Profit from an asset sale','A loss on currency','Profit from a reserve release'],'a':0,'why':'The margin looks high temporarily and reverses when inventory is replaced at higher cost.'},
 {'q':'Which signal warrants checking earnings quality?','opts':['Receivables growing faster than revenue','More employees','A change of supplier name','An increase in paid-in capital'],'a':0,'why':'It may mean weaker collection or early recognition, checked in receivable ageing.'},
 {'q':'How are analytical adjustments presented?','opts':['Beside the reported figure with a reconciliation','Instead of the reported figure without explanation','Only in footnotes','They are not presented'],'a':0,'why':'An adjustment without reconciliation becomes an opinion rather than analysis.'},
 {'q':'Where does the translation effect on a foreign subsidiary appear?','opts':['In equity or profit depending on the item','In revenue only','In tax only','It does not appear'],'a':0,'why':'Translation differences go to a separate component of equity, transaction differences to profit.'},
]

en['essay'] = [
 {'q':'Explain the effect of exchange rate changes on the statements and how it is isolated in analysis.','a':[
   'Transaction exposure: a foreign currency item is translated on settlement, creating a difference recognised in profit.',
   'Translation exposure: a foreign subsidiary\'s statements are translated, so revenue and profit change with no change in activity.',
   'It is isolated by constant currency comparison: current-year figures translated at the base year rate, reported as an analytical figure.',
   'Foreign currency debt adds price risk to repayment risk, and leverage is read in the currency of the liability.']},
 {'q':'Explain the effect of inflation on growth, margin and inventory, and how analysis is corrected.','a':[
   'Nominal growth rises with prices, not volume, and real growth is (1 + nominal) ÷ (1 + inflation) − 1.',
   'Inventory at old cost sold at a new price shows temporarily high margins that reverse on replacement.',
   'Historical depreciation does not fund replacement, so capital may erode while profit is reported.',
   'Analysis is corrected by restating to constant prices or comparing replacement cost, stating that the figures are historical.']},
 {'q':'What are the three earnings quality questions, and which signals prompt verification?','a':[
   'Is the profit recurring? Profit from an asset sale, a settlement or a reserve release will not repeat.',
   'Is it cash-supported? Operating cash flow to profit near or above one is a good sign.',
   'Does it depend on an accounting choice? Changes in estimates, lives and recognition timing move profit with no change in activity.',
   'Signals: receivables outgrowing revenue, inventory building, capitalised costs, reserve releases, frequent estimate changes, all checked in disclosure rather than inferred.']},
]

data = {
 'slug':'p2-04',
 'crumb_ar':'الجزء الثاني · القسم أ · الموضوع ٤',
 'crumb_en':'Part 2 · Section A · Topic 4',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p2-04.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
