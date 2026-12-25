# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'تحليل التكلفة والحجم والربح'
ar['sub'] = 'الجزء الثاني · القسم ج — هامش المساهمة ونقطة التعادل وربح الهدف وهامش الأمان، وتعدد المنتجات والمزيج، والتكاليف الثابتة المتدرجة، وتحليل الحساسية، وافتراضات النموذج وحدوده، مع أمثلة رقمية محلولة.'

ar['tree'] = [
 {'t':'المنطق الأساسي','kids':[
   'الإيراد ناقص المتغير يساوي المساهمة','الثابت يُغطى من المساهمة',
   'ما بعد التعادل كله ربح']},
 {'t':'نقطة التعادل','kids':[
   'بالوحدات وبالقيمة','ربح الهدف قبل الضريبة وبعدها',
   'هامش الأمان كنسبة']},
 {'t':'تعدد المنتجات','kids':[
   'مزيج البيع يحدد المساهمة','المتوسط المرجح أو حسبة الحزمة',
   'تغير المزيج يغيّر التعادل']},
 {'t':'التكاليف المتدرجة','kids':[
   'الثابت يقفز عند مستوى نشاط','تعادل لكل نطاق',
   'الحذر من خطأ الاستقراء']},
 {'t':'الحساسية والحدود','kids':[
   'أثر تغير السعر أو التكلفة','افتراضات النموذج',
   'الفرق بين المحاسبي والاقتصادي']},
]

s1 = [
 {'type':'p','t':'تحليل التكلفة والحجم والربح يجيب عن سؤال واحد: عند أي حجم بيع يصبح النشاط مربحًا، وما أثر تغير السعر أو التكلفة أو المزيج على ذلك؟ وأداته هامش المساهمة، أي الإيراد ناقص التكاليف المتغيرة، وهو المبلغ الذي يساهم به كل ريال بيع في تغطية التكاليف الثابتة ثم في الربح.'},
 {'type':'p','t':'الفكرة التي يقوم عليها الفصل: الربح لا يتحرك مع المبيعات بنسبة واحدة، بل يتحرك بعد تغطية الثابت. وهذا هو الرفع التشغيلي: قبل التعادل، كل ريال مبيعات إضافي يقلل الخسارة بنسبة المساهمة؛ وبعد التعادل، كل ريال إضافي يصبح ربحًا بنسبة المساهمة. ولذلك يكون أثر التغير كبيرًا في المنشآت ذات التكاليف الثابتة العالية.'},
 {'type':'p','t':'وحدود النموذج يجب أن تُعلن: يفترض ثبات السعر والتكلفة المتغيرة داخل النطاق، وثبات المزيج، وتصنيفًا واضحًا للتكلفة إلى ثابتة ومتغيرة، ونشاطًا داخل نطاق ملائم. وتجاوز هذه الافتراضات يجعل النتيجة مضللة، لا لأن الحساب خاطئ بل لأن الواقع تغيّر.'},
 {'type':'note','t':'القاعدة الحاكمة: كل تحليل تعادل يُعلن نطاق النشاط الذي يعمل فيه. خارج النطاق تتغير التكاليف الثابتة والمتغيرة والسعر، ويصبح الرقم حسابًا صحيحًا لسؤال لم يعد قائمًا.'},
]

s2 = [
 {'type':'h','t':'١) هامش المساهمة ونقطة التعادل'},
 {'type':'p','t':'هامش المساهمة للوحدة = سعر البيع − التكلفة المتغيرة للوحدة، ونسبته = هامش المساهمة ÷ سعر البيع. ونقطة التعادل بالوحدات = التكاليف الثابتة ÷ هامش المساهمة للوحدة، وبالقيمة = التكاليف الثابتة ÷ نسبة هامش المساهمة. والنتيجتان متكافئتان، والثانية أنسب للمنشآت متعددة المنتجات.'},
 {'type':'p','t':'وهامش الأمان = (المبيعات الفعلية − مبيعات التعادل) ÷ المبيعات، ويقيس المسافة إلى الخسارة. وهو رقم أهم من نقطة التعادل نفسها في المتابعة الدورية، لأن التعادل ثابت ما لم تتغير التكاليف، وهامش الأمان يتغير مع كل انخفاض في المبيعات.'},
 {'type':'h','t':'٢) ربح الهدف'},
 {'type':'p','t':'للوصول إلى ربح هدف قبل الضريبة: الحجم المطلوب = (التكاليف الثابتة + الربح الهدف) ÷ هامش المساهمة للوحدة. وإذا كان الهدف صافي ربح بعد الضريبة، يُحوّل إلى ما قبل الضريبة بالقسمة على (١ − معدل الضريبة)، ثم يُستخدم في المعادلة. والخطأ الشائع إدخال الصافي مباشرة، فتكون النتيجة أقل من المطلوب بمقدار الضريبة.'},
 {'type':'h','t':'٣) تعدد المنتجات والمزيج'},
 {'type':'p','t':'عند تعدد المنتجات، تُحسب نقطة التعادل بمتوسط مساهمة مرجح بأوزان المزيج، أو بحسبة «حزمة» من الوحدات تُباع معًا بنسبة المزيج. والطريقتان تعطيان النتيجة نفسها إذا ثبت المزيج. والخطر أن المزيج يتغير، وعندها تتغير نقطة التعادل بلا تغير في السعر أو التكلفة.'},
 {'type':'p','t':'ولهذا يُراقب المزيج كمحرك مستقل: تحوّل البيع إلى منتجات أقل هامشًا يرفع التعادل ويخفض الربح حتى لو زادت الكميات. والقرار السليم لا يكون بزيادة عدد الوحدات بل بزيادة المساهمة الكلية، وقد تتحقق الثانية ببيع كميات أقل من المنتجات الأعلى هامشًا.'},
 {'type':'h','t':'٤) التكاليف الثابتة المتدرجة'},
 {'type':'p','t':'كثير من التكاليف الثابتة لا تكون ثابتة مطلقًا، بل تقفز عند مستوى نشاط معين: مستودع إضافي، وردية ثانية، ومشرف جديد. وفي هذه الحالة يوجد تعادل لكل نطاق، والقفز نفسه يجب أن يُغطى قبل أن يستفيد النشاط من الحجم الإضافي. والتحليل الذي يفترض ثابتًا واحدًا يبالغ في تقدير الربح عند الأحجام العالية.'},
 {'type':'h','t':'٥) تحليل الحساسية'},
 {'type':'p','t':'ومن التطبيقات المباشرة قرار الطلب الإضافي: عميل يعرض سعرًا أقل من السعر العادي على كمية إضافية. القاعدة أن يُقبل إذا كان السعر أعلى من التكلفة المتغيرة وكانت هناك طاقة غير مستخدمة، لأن المساهمة الإضافية تساهم في تغطية الثابت المدفوع أصلًا. لكن القبول يصبح خطأً إذا كان السعر أقل من التكلفة المتغيرة، أو إذا استهلك الطلب الإضافي طاقة كان يستخدمها منتج أعلى مساهمة، أو إذا أضعف السعر العادي عندما يعلم به العملاء الآخرون.'},
 {'type':'p','t':'وهنا يظهر فرق جوهري بين المنطق المحاسبي والمنطق الاقتصادي: المحاسبة توزع الثابت على كل الوحدات، فيبدو الطلب الإضافي خاسرًا لأنه لا يغطي التكلفة الكاملة؛ والاقتصاد يسأل عن التغير في التكلفة الكلية وعن التكلفة الفرصية للطاقة. والقرار الصحيح قصير الأجل يستخدم المنطق الثاني بشرطين: طاقة فائضة، وعدم أثر على السعر السائد. وإذا اختل شرط، عادت التكلفة الكاملة إلى الصدارة.'},
 {'type':'p','t':'الحساسية تعني حساب أثر تغير كل مدخل على الربح منفردًا: انخفاض السعر ٥٪، وارتفاع التكلفة المتغيرة ٨٪، وانخفاض الحجم ١٠٪. والغرض معرفة المدخل الأكثر تأثيرًا، لأن الجهد الإداري يجب أن يتوجه إليه. وفي الغالب يكون السعر هو المدخل الأقوى، لأن كل ريال انخفاض فيه يخفض المساهمة بنسبة أكبر من نسبة الانخفاض.'},
 {'type':'p','t':'ويُستخدم لذلك أيضًا حجم التعادل بعد التغير: كم يجب أن تبيع لتعوّض خفض السعر؟ والجواب غالبًا أكبر مما تتحمله الطاقة أو السوق، وهو ما يجعل القرار واضحًا قبل تنفيذه لا بعده.'},
]

s3 = [
 {'type':'p','t':'أثر تحليل التعادل على القوائم غير مباشر: هو أداة تخطيط وقرار لا بند محاسبي. لكنه يؤثر في التقديرات: مبيعات أقل من التعادل تُنبئ بخسارة قبل ظهورها، وقد تُدفع إلى مراجعة قرار الاستمرار أو تخفيض قيمة أصول. وهو أيضًا أساس تسعير العروض الخاصة وقرارات قبول الطلبات الإضافية.'},
 {'type':'p','t':'وفي الإفصاح، لا يُطلب عرض نقطة التعادل، لكن يُعرض ما يقود إليها: تصنيف التكاليف، وتكوين المبيعات، وأي اعتماد على منتج أو عميل رئيسي. والمنشأة التي يعتمد ربحها على منتج واحد بهامش مرتفع يجب أن تذكر ذلك، لأنه مخاطرة تركّز لا يراها القارئ في الأرقام.'},
 {'type':'p','t':'وفي التطبيق الإداري، يُستخدم التحليل في أربعة قرارات: تسعير، وقبول طلب إضافي، وإدخال منتج أو سحبه، وتخطيط الطاقة. والقاعدة أن يُستخدم هامش المساهمة للقرارات قصيرة الأجل داخل الطاقة المتاحة، وأن تُستخدم التكلفة الكاملة للقرارات طويلة الأجل التي تغيّر الطاقة أو تضيف أصولًا.'},
 {'type':'p','t':'ويُضاف استخدام خامس في المتابعة الشهرية: مقارنة المبيعات الفعلية بمبيعات التعادل، وقراءة الفرق كرقم نقدي لا كنسبة. فإذا كانت مبيعات الشهر أعلى من التعادل بـ٢٠٠٬٠٠٠ وهامش المساهمة ٤٠٪، فربح الشهر ٨٠٬٠٠٠، وهذا الربح هو ما يُفسر انحراف الشهر عن الخطة لا حجم المبيعات وحده. والمدير الذي يقرأ المبيعات دون التعادل يفرح بحجم قد يكون تحت الخط، أو يقلق من حجم قد يكون أعلاه بكثير.'},
]

s4 = [
 {'type':'h','t':'المثال ١: التعادل وربح الهدف'},
 {'type':'p','t':'سعر ١٢٠، وتكلفة متغيرة ٧٢، وتكاليف ثابتة ٦٠٠٬٠٠٠، والضريبة ٢٥٪.'},
 {'type':'calc','title':'الحساب','lines':[
   ['هامش المساهمة للوحدة = ١٢٠ − ٧٢','٤٨'],
   ['نسبة المساهمة = ٤٨ ÷ ١٢٠','٤٠٪'],
   ['التعادل بالوحدات = ٦٠٠٬٠٠٠ ÷ ٤٨','١٢٬٥٠٠ وحدة'],
   ['التعادل بالقيمة = ٦٠٠٬٠٠٠ ÷ ٤٠٪','١٬٥٠٠٬٠٠٠'],
   ['لتحقيق صافي ربح ١٨٠٬٠٠٠: ما قبل الضريبة = ٢٤٠٬٠٠٠','الحجم = (٦٠٠٬٠٠٠ + ٢٤٠٬٠٠٠) ÷ ٤٨ = ١٧٬٥٠٠ وحدة']]},
 {'type':'p','t':'لو أُدخل صافي الربح ١٨٠٬٠٠٠ مباشرة لكانت النتيجة ١٦٬٢٥٠ وحدة، أي أقل بـ١٬٢٥٠ وحدة، وهو الفرق الذي تستهلكه الضريبة. وهذا خطأ شائع يبدو صغيرًا في الأرقام وكبيرًا في التخطيط.'},
 {'type':'h','t':'المثال ٢: تعدد المنتجات'},
 {'type':'p','t':'منتجان: (أ) سعر ١٠٠ وتكلفة متغيرة ٦٠، و(ب) سعر ٥٠ وتكلفة متغيرة ٣٥. المزيج ٦٠٪ من الوحدات للمنتج (أ) و٤٠٪ لـ(ب). التكاليف الثابتة ٥٤٠٬٠٠٠.'},
 {'type':'calc','title':'المتوسط المرجح','lines':[
   ['مساهمة (أ) = ٤٠، و(ب) = ١٥',''],
   ['المتوسط المرجح = (٤٠ × ٦٠٪) + (١٥ × ٤٠٪)','٣٠'],
   ['التعادل بالوحدات = ٥٤٠٬٠٠٠ ÷ ٣٠','١٨٬٠٠٠ وحدة'],
   ['منها (أ) ٦٠٪ = ١٠٬٨٠٠ وحدة','و(ب) ٧٬٢٠٠ وحدة']]},
 {'type':'calc','title':'لو تحول المزيج إلى ٤٠٪ / ٦٠٪','lines':[
   ['المتوسط = (٤٠ × ٤٠٪) + (١٥ × ٦٠٪)','٢٥'],
   ['التعادل = ٥٤٠٬٠٠٠ ÷ ٢٥','٢١٬٦٠٠ وحدة'],
   ['الزيادة في التعادل','٣٬٦٠٠ وحدة']]},
 {'type':'p','t':'تحول المزيج وحده رفع التعادل ٣٬٦٠٠ وحدة بلا تغير في السعر أو التكلفة. وهذا يفسر حالات يزيد فيها الإيراد وينخفض الربح: الكميات زادت لكن مساهمة الوحدة انخفضت.'},
 {'type':'h','t':'المثال ٣: التكلفة الثابتة المتدرجة'},
 {'type':'p','t':'الثابت الحالي ٤٠٠٬٠٠٠ حتى طاقة ٢٠٬٠٠٠ وحدة. ولزيادة الإنتاج فوقها يلزم مستودع إضافي بـ١٢٠٬٠٠٠ سنويًا. المساهمة للوحدة ٤٠.'},
 {'type':'calc','title':'الحساب','lines':[
   ['التعادل في النطاق الأول = ٤٠٠٬٠٠٠ ÷ ٤٠','١٠٬٠٠٠ وحدة'],
   ['بعد إضافة المستودع = ٥٢٠٬٠٠٠ ÷ ٤٠','١٣٬٠٠٠ وحدة'],
   ['الوحدات من ٢٠٬٠٠١ إلى ٢٣٬٠٠٠','تحت التعادل الجديد']]},
 {'type':'p','t':'القفز في الثابت يرفع التعادل ٣٬٠٠٠ وحدة، فإن كانت الزيادة في المبيعات ٢٬٥٠٠ وحدة فقط، فالتوسع يخفض الربح لا يرفعه. والتحليل الذي يفترض ثابتًا واحدًا كان سيُظهر ربحًا وهميًا.'},
 {'type':'h','t':'المثال ٤: حساسية السعر'},
 {'type':'p','t':'بالمعطيات الأولى (سعر ١٢٠، متغير ٧٢، ثابت ٦٠٠٬٠٠٠)، يُدرس خفض السعر ٥٪ لزيادة الحجم.'},
 {'type':'calc','title':'الحساب','lines':[
   ['السعر الجديد ١١٤ والمساهمة = ١١٤ − ٧٢','٤٢'],
   ['التعادل الجديد = ٦٠٠٬٠٠٠ ÷ ٤٢','١٤٬٢٨٦ وحدة'],
   ['الزيادة المطلوبة في الحجم = (١٤٬٢٨٦ ÷ ١٢٬٥٠٠) − ١','١٤٫٣٪'],
   ['وللحفاظ على ربح سابق ١٢٠٬٠٠٠','الحجم = ٧٢٠٬٠٠٠ ÷ ٤٢ = ١٧٬١٤٣']]},
 {'type':'p','t':'خفض السعر ٥٪ يحتاج زيادة حجم ١٤٫٣٪ فقط للبقاء عند التعادل، و٣٧٪ للحفاظ على الربح السابق. والسؤال الإداري هو: هل السوق يتحمل زيادة بهذا الحجم؟ فإن كانت الطاقة لا تسمح، فالقرار خاطئ من بدايته.'},
]

s5 = [
 {'type':'ul','items':[
  'هامش المساهمة = الإيراد − التكاليف المتغيرة.',
  'التعادل بالوحدات = الثابت ÷ المساهمة للوحدة، وبالقيمة ÷ نسبة المساهمة.',
  'هامش الأمان يقيس المسافة إلى الخسارة ويُتابع دوريًا.',
  'ربح الهدف بعد الضريبة يُحوّل إلى ما قبل الضريبة أولًا.',
  'تعدد المنتجات يحتاج متوسط مساهمة مرجحًا بأوزان المزيج.',
  'تغير المزيج يغيّر التعادل بلا تغير في السعر أو التكلفة.',
  'التكلفة الثابتة المتدرجة تعني تعادلًا لكل نطاق.',
  'خفض السعر يحتاج زيادة حجم قد تتجاوز الطاقة.',
  'السعر هو المدخل الأقوى أثرًا عادة.',
  'هامش المساهمة للقرارات قصيرة الأجل، والتكلفة الكاملة للطويلة.'].copy(),
 },
 {'type':'note','t':'خطأ شائع: إدخال صافي الربح المطلوب في معادلة التعادل بلا تحويل إلى ما قبل الضريبة. النتيجة حجم أقل من المطلوب، والفرق هو الضريبة.'},
 {'type':'note','t':'خطأ شائع آخر: استخدام التعادل بلا نطاق. عند تجاوز الطاقة أو تغير المزيج تتغير التكاليف والمساهمة، والرقم القديم يصبح مضللًا.'},
]

ar['summary'] = [
 {'type':'ul','items':[
  'التعادل هو الحجم الذي تغطي عنده المساهمة التكاليف الثابتة.',
  'المساهمة للوحدة أساس كل الحسابات.',
  'هامش الأمان أهم من التعادل في المتابعة الدورية.',
  'ربح الهدف بعد الضريبة يُحوّل إلى ما قبلها.',
  'المزيج محرك مستقل لنقطة التعادل.',
  'التكاليف المتدرجة تعني تعادلًا متعدد النطاقات.',
  'خفض السعر يحتاج زيادة حجم قد تكون غير متاحة.',
  'الحساسية تحدد المدخل الأكثر تأثيرًا.',
  'النموذج يفترض ثبات السعر والتكلفة والمزيج داخل النطاق.',
  'القرارات قصيرة الأجل بالمساهمة والطويلة بالتكلفة الكاملة.'],
 },
 {'type':'p','t':'الخلاصة: احسب المساهمة أولًا، وأعلن النطاق، وحوّل ربح الهدف إلى ما قبل الضريبة، وراقب المزيج، واختبر أثر كل مدخل قبل تنفيذ القرار.'},
]

ar['formulas'] = [
 {'n':'هامش المساهمة للوحدة','f':'سعر البيع − التكلفة المتغيرة للوحدة','note':'أساس التحليل'},
 {'n':'نسبة المساهمة','f':'هامش المساهمة ÷ سعر البيع','note':'تُستخدم للتعادل بالقيمة'},
 {'n':'التعادل بالوحدات','f':'التكاليف الثابتة ÷ هامش المساهمة للوحدة','note':'داخل النطاق'},
 {'n':'التعادل بالقيمة','f':'التكاليف الثابتة ÷ نسبة المساهمة','note':'متعدد المنتجات'},
 {'n':'هامش الأمان','f':'(المبيعات − التعادل) ÷ المبيعات','note':'مسافة الخسارة'},
 {'n':'حجم ربح الهدف','f':'(الثابت + الربح قبل الضريبة) ÷ المساهمة للوحدة','note':'حوّل الصافي أولًا'},
 {'n':'المساهمة المرجحة','f':'مجموع (مساهمة المنتج × وزنه في المزيج)','note':'لتعدد المنتجات'},
 {'n':'الحجم المطلوب بعد خفض السعر','f':'الثابت ÷ المساهمة الجديدة','note':'يُقارن بالطاقة'},
]

ar['mcq'] = [
 {'q':'سعر ١٢٠ وتكلفة متغيرة ٧٢ وثابت ٦٠٠٬٠٠٠. ما التعادل بالوحدات؟','opts':['١٢٬٥٠٠','١٠٬٠٠٠','١٥٬٠٠٠','٨٬٣٣٣'],'a':0,'why':'المساهمة ٤٨، و٦٠٠٬٠٠٠ ÷ ٤٨ = ١٢٬٥٠٠.'},
 {'q':'لتحقيق صافي ربح ١٨٠٬٠٠٠ بضريبة ٢٥٪، ما الربح المطلوب قبل الضريبة؟','opts':['٢٤٠٬٠٠٠','١٨٠٬٠٠٠','١٣٥٬٠٠٠','٢٢٥٬٠٠٠'],'a':0,'why':'١٨٠٬٠٠٠ ÷ ٠٫٧٥ = ٢٤٠٬٠٠٠.'},
 {'q':'منتجان بمساهمة ٤٠ و١٥ ومزيج ٦٠/٤٠ وثابت ٥٤٠٬٠٠٠. ما التعادل؟','opts':['١٨٬٠٠٠ وحدة','١٣٬٥٠٠ وحدة','٢١٬٦٠٠ وحدة','١٥٬٠٠٠ وحدة'],'a':0,'why':'المتوسط ٣٠، و٥٤٠٬٠٠٠ ÷ ٣٠ = ١٨٬٠٠٠.'},
 {'q':'ماذا يحدث للتعادل عند تحول المزيج إلى منتجات أقل مساهمة؟','opts':['يرتفع بلا تغير في السعر أو التكلفة','ينخفض','لا يتغير','يصبح صفرًا'],'a':0,'why':'المتوسط المرجح للمساهمة ينخفض، فيحتاج حجمًا أكبر لتغطية الثابت.'},
 {'q':'قفزت التكلفة الثابتة ١٢٠٬٠٠٠ عند تجاوز الطاقة والمساهمة ٤٠. كم وحدة إضافية للتعادل؟','opts':['٣٬٠٠٠','١٬٢٠٠','٤٨٠','٥٬٠٠٠'],'a':0,'why':'١٢٠٬٠٠٠ ÷ ٤٠ = ٣٬٠٠٠ وحدة.'},
 {'q':'خفض السعر ٥٪ من ١٢٠ إلى ١١٤ رفع التعادل إلى ١٤٬٢٨٦ من ١٢٬٥٠٠. كم زيادة الحجم المطلوبة؟','opts':['١٤٫٣٪','٥٪','١٠٪','٢٥٪'],'a':0,'why':'(١٤٬٢٨٦ ÷ ١٢٬٥٠٠) − ١ ≈ ١٤٫٣٪.'},
 {'q':'أي مدخل يكون أثره على الربح أقوى عادة؟','opts':['السعر','عدد الموظفين','الإيجار','اسم المنتج'],'a':0,'why':'كل انخفاض في السعر يخفض المساهمة بنسبة أكبر، ولذلك يُختبر أولًا.'},
 {'q':'متى تُستخدم التكلفة الكاملة بدل هامش المساهمة؟','opts':['في القرارات طويلة الأجل التي تغيّر الطاقة أو تضيف أصولًا','في قبول طلب إضافي داخل الطاقة','في التسعير المؤقت','في تحليل المزيج'],'a':0,'why':'قرارات الطاقة تحتاج تغطية كاملة، والقصيرة داخل الطاقة تكفيها المساهمة.'},
]

ar['essay'] = [
 {'q':'اشرح تحليل التعادل وهامش المساهمة، وكيف يُحسب ربح الهدف.','a':[
   'هامش المساهمة = الإيراد − التكاليف المتغيرة، وهو ما يساهم في تغطية الثابت.',
   'التعادل بالوحدات = الثابت ÷ المساهمة للوحدة، وبالقيمة ÷ نسبة المساهمة.',
   'هامش الأمان = (المبيعات − التعادل) ÷ المبيعات ويقيس مسافة الخسارة.',
   'ربح الهدف بعد الضريبة يُحوّل إلى ما قبل الضريبة بالقسمة على (١ − الضريبة) قبل استخدامه.']},
 {'q':'كيف يُحسب التعادل عند تعدد المنتجات، وما أثر تغير المزيج؟','a':[
   'يُحسب بمتوسط مساهمة مرجح بأوزان المزيج، أو بحسبة حزمة من الوحدات.',
   'تغير المزيج إلى منتجات أقل مساهمة يرفع نقطة التعادل بلا تغير في السعر أو التكلفة.',
   'يزيد الإيراد وينخفض الربح إذا زادت الكميات الأقل مساهمة.',
   'المزيج يُراقب كمحرك مستقل، والقرار بزيادة المساهمة الكلية لا عدد الوحدات.']},
 {'q':'ما افتراضات تحليل التعادل وحدوده، وكيف تُعالج التكاليف المتدرجة؟','a':[
   'الافتراضات: ثبات السعر والتكلفة المتغيرة والمزيج، وتصنيف واضح للثابت والمتغير، ونشاط داخل نطاق ملائم.',
   'خارج النطاق تتغير التكاليف والسعر، والنتيجة تصبح حسابًا لسؤال غير قائم.',
   'التكاليف المتدرجة تقفز عند مستوى نشاط، فيوجد تعادل لكل نطاق.',
   'يُعلن النطاق ويُعاد الحساب عند القفز، وإلا بُوّل الربح عند الأحجام العالية.']},
]

en = {}
en['title'] = 'Cost-Volume-Profit Analysis'
en['sub'] = 'Part 2 · Section C — contribution margin, break-even, target profit and margin of safety, multiple products and mix, step fixed costs, sensitivity analysis and the assumptions and limits of the model, with worked numeric examples.'

en['tree'] = [
 {'t':'The basic logic','kids':['Revenue less variable equals contribution','Fixed cost is covered by contribution','Everything beyond break-even is profit']},
 {'t':'Break-even','kids':['In units and in value','Target profit before and after tax','Margin of safety as a ratio']},
 {'t':'Multiple products','kids':['The sales mix sets contribution','Weighted average or a bundle','A mix change moves break-even']},
 {'t':'Step fixed costs','kids':['Fixed cost jumps at an activity level','A break-even per range','Beware of extrapolation']},
 {'t':'Sensitivity and limits','kids':['The effect of price or cost change','Model assumptions','Accounting against economic']},
]

e1 = [
 {'type':'p','t':'Cost-volume-profit analysis answers one question: at what sales volume does the activity become profitable, and what does a change in price, cost or mix do to that? Its tool is the contribution margin, revenue less variable costs, the amount each riyal of sales contributes to covering fixed cost and then to profit.'},
 {'type':'p','t':'The idea this chapter rests on: profit does not move with sales in a single proportion, it moves after fixed cost is covered. That is operating leverage: below break-even every extra riyal of sales reduces the loss by the contribution ratio, and above break-even every extra riyal becomes profit at the contribution ratio. That is why the effect is large in entities with high fixed costs.'},
 {'type':'p','t':'The limits of the model must be stated: it assumes a constant price and variable cost within the range, a constant mix, a clear split of cost into fixed and variable, and activity inside a relevant range. Going beyond those assumptions makes the result misleading, not because the arithmetic is wrong but because reality changed.'},
 {'type':'note','t':'The governing rule: every break-even analysis states the activity range it works in. Outside the range fixed and variable costs and price change, and the number becomes a correct calculation of a question that no longer applies.'},
]

e2 = [
 {'type':'h','t':'1) Contribution margin and break-even'},
 {'type':'p','t':'Contribution per unit is selling price less variable cost per unit, and the ratio is contribution divided by selling price. Break-even in units is fixed costs divided by contribution per unit, and in value fixed costs divided by the contribution ratio. The two results are equivalent, and the second suits multi-product entities.'},
 {'type':'p','t':'The margin of safety is (actual sales − break-even sales) ÷ actual sales, measuring the distance to a loss. It matters more than break-even itself in periodic monitoring, because break-even is fixed until costs change while the margin of safety moves with every fall in sales.'},
 {'type':'h','t':'2) Target profit'},
 {'type':'p','t':'To reach a target profit before tax: required volume = (fixed costs + target profit) ÷ contribution per unit. Where the target is net profit after tax, it is converted to before-tax by dividing by (1 − tax rate), then used in the equation. The common error is inserting net profit directly, which gives a result short of the target by the tax.'},
 {'type':'h','t':'3) Multiple products and mix'},
 {'type':'p','t':'With several products, break-even is computed on a contribution average weighted by mix, or by a bundle of units sold together in the mix proportion. Both give the same answer where the mix is constant. The risk is that the mix changes, and then break-even moves with no change in price or cost.'},
 {'type':'p','t':'The mix is therefore monitored as an independent driver: a shift toward lower-margin products raises break-even and lowers profit even when units rise. The right decision is not to raise the number of units but the total contribution, and the second may be achieved by selling fewer units of higher-margin products.'},
 {'type':'h','t':'4) Step fixed costs'},
 {'type':'p','t':'Many fixed costs are not fixed at all but jump at a level of activity: an extra warehouse, a second shift, a new supervisor. In that case there is a break-even for each range, and the jump itself must be covered before the activity benefits from the extra volume. Analysis that assumes one fixed amount overstates profit at higher volumes.'},
 {'type':'h','t':'5) Sensitivity analysis'},
 {'type':'p','t':'Sensitivity means computing the effect of changing each input separately: a 5% price cut, an 8% rise in variable cost, a 10% fall in volume. Its purpose is to identify the input with the greatest effect, because management effort should go there. Price is usually the strongest, because every riyal cut reduces contribution by a larger proportion than the cut.'},
 {'type':'p','t':'Break-even after the change is also used: how much must you sell to make up for a price cut? The answer is often more than capacity or the market can bear, which makes the decision clear before it is taken rather than after.'},
]

e3 = [
 {'type':'p','t':'The effect of break-even analysis on the statements is indirect: it is a planning and decision tool, not an accounting line. But it affects estimates: sales below break-even forecast a loss before it appears and may prompt a review of a continuation decision or an asset write-down. It is also the basis for pricing special offers and accepting incremental orders.'},
 {'type':'p','t':'On disclosure, break-even itself is not required, but what leads to it is: cost classification, sales composition, and dependence on a major product or customer. An entity whose profit depends on one high-margin product should say so, because it is a concentration risk the reader cannot see in the numbers.'},
 {'type':'p','t':'In management use, the analysis serves four decisions: pricing, accepting an incremental order, introducing or withdrawing a product, and capacity planning. The rule is to use contribution for short-term decisions within existing capacity, and full cost for long-term decisions that change capacity or add assets.'},
]

e4 = [
 {'type':'h','t':'Example 1: break-even and target profit'},
 {'type':'p','t':'Price 120, variable cost 72, fixed costs 600,000, tax 25%.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Contribution per unit = 120 − 72','48'],
   ['Contribution ratio = 48 ÷ 120','40%'],
   ['Break-even in units = 600,000 ÷ 48','12,500 units'],
   ['Break-even in value = 600,000 ÷ 40%','1,500,000'],
   ['For net profit of 180,000: before tax = 240,000','volume = (600,000 + 240,000) ÷ 48 = 17,500 units']]},
 {'type':'p','t':'Inserting the net profit of 180,000 directly would give 16,250 units, which is 1,250 short, the amount the tax consumes. That is a common error that looks small in the arithmetic and large in planning.'},
 {'type':'h','t':'Example 2: multiple products'},
 {'type':'p','t':'Two products: A at a price of 100 and variable cost of 60, and B at 50 and 35. The mix is 60% of units for A and 40% for B. Fixed costs are 540,000.'},
 {'type':'calc','title':'The weighted average','lines':[
   ['Contribution: A = 40, B = 15',''],
   ['Weighted average = (40 × 60%) + (15 × 40%)','30'],
   ['Break-even in units = 540,000 ÷ 30','18,000 units'],
   ['Of which A at 60% = 10,800 units','and B at 40% = 7,200 units']]},
 {'type':'calc','title':'If the mix shifts to 40/60','lines':[
   ['Average = (40 × 40%) + (15 × 60%)','25'],
   ['Break-even = 540,000 ÷ 25','21,600 units'],
   ['Increase in break-even','3,600 units']]},
 {'type':'p','t':'The mix shift alone raised break-even by 3,600 units with no change in price or cost. That explains cases where revenue rises and profit falls: units increased but contribution per unit fell.'},
 {'type':'h','t':'Example 3: step fixed cost'},
 {'type':'p','t':'Current fixed cost is 400,000 up to capacity of 20,000 units. Raising output above that needs an extra warehouse at 120,000 a year. Contribution per unit is 40.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Break-even in the first range = 400,000 ÷ 40','10,000 units'],
   ['After adding the warehouse = 520,000 ÷ 40','13,000 units'],
   ['Units from 20,001 to 23,000','below the new break-even']]},
 {'type':'p','t':'The jump raises break-even by 3,000 units, so if the sales increase is only 2,500 units the expansion lowers profit rather than raising it. Analysis assuming a single fixed amount would have shown a phantom profit.'},
 {'type':'h','t':'Example 4: price sensitivity'},
 {'type':'p','t':'With the first data (price 120, variable 72, fixed 600,000), a 5% price cut is being considered to raise volume.'},
 {'type':'calc','title':'The calculation','lines':[
   ['New price 114, contribution = 114 − 72','42'],
   ['New break-even = 600,000 ÷ 42','14,286 units'],
   ['Required volume increase = (14,286 ÷ 12,500) − 1','14.3%'],
   ['To hold the earlier profit of 120,000','volume = 720,000 ÷ 42 = 17,143 units']]},
 {'type':'p','t':'A 5% price cut needs 14.3% more volume just to stay at break-even and 37% to hold the previous profit. The management question is whether the market can absorb that increase, and if capacity cannot deliver it the decision is wrong from the start.'},
]

e5 = [
 {'type':'ul','items':[
  'Contribution margin = revenue − variable costs.',
  'Break-even units = fixed ÷ contribution per unit, and in value ÷ contribution ratio.',
  'The margin of safety measures the distance to a loss and is monitored periodically.',
  'A target net profit is converted to before-tax first.',
  'Multiple products need a contribution average weighted by mix.',
  'A mix change moves break-even with no change in price or cost.',
  'Step fixed costs mean a break-even for each range.',
  'A price cut needs a volume increase that may exceed capacity.',
  'Price is usually the strongest driver of profit.',
  'Contribution serves short-term decisions, full cost long-term ones.'],
 },
 {'type':'note','t':'Common mistake: inserting the required net profit into the break-even equation without converting to before tax. The result is a volume below the target, and the difference is the tax.'},
 {'type':'note','t':'Another common mistake: using a break-even figure without a range. Beyond capacity or after a mix change the costs and contribution change, and the old number misleads.'},
]

en['summary'] = [
 {'type':'ul','items':[
  'Break-even is the volume where contribution covers fixed cost.',
  'Contribution per unit is the basis of every calculation.',
  'The margin of safety matters more than break-even in monitoring.',
  'A target net profit is converted to before-tax first.',
  'Mix is an independent driver of break-even.',
  'Step fixed costs mean multiple break-even ranges.',
  'A price cut needs a volume increase that may not be available.',
  'Sensitivity identifies the most influential input.',
  'The model assumes constant price, cost and mix within the range.',
  'Short-term decisions use contribution, long-term use full cost.'],
 },
 {'type':'p','t':'The conclusion: compute contribution first, state the range, convert the target profit to before-tax, monitor the mix, and test the effect of each input before taking the decision.'},
]

en['formulas'] = [
 {'n':'Contribution per unit','f':'Selling price − variable cost per unit','note':'The basis of the analysis'},
 {'n':'Contribution ratio','f':'Contribution ÷ selling price','note':'Used for break-even in value'},
 {'n':'Break-even units','f':'Fixed costs ÷ contribution per unit','note':'Within the range'},
 {'n':'Break-even value','f':'Fixed costs ÷ contribution ratio','note':'For multiple products'},
 {'n':'Margin of safety','f':'(Sales − break-even) ÷ sales','note':'Distance to a loss'},
 {'n':'Target profit volume','f':'(Fixed + before-tax profit) ÷ contribution per unit','note':'Convert net profit first'},
 {'n':'Weighted contribution','f':'Sum of (product contribution × its mix weight)','note':'For multiple products'},
 {'n':'Volume needed after a price cut','f':'Fixed ÷ new contribution','note':'Compared with capacity'},
]

en['mcq'] = [
 {'q':'Price 120, variable cost 72, fixed 600,000. What is break-even in units?','opts':['12,500','10,000','15,000','8,333'],'a':0,'why':'Contribution is 48, and 600,000 ÷ 48 = 12,500.'},
 {'q':'To achieve a net profit of 180,000 with a 25% tax rate, what before-tax profit is required?','opts':['240,000','180,000','135,000','225,000'],'a':0,'why':'180,000 ÷ 0.75 = 240,000.'},
 {'q':'Two products with contributions of 40 and 15 at a 60/40 mix, fixed 540,000. What is break-even?','opts':['18,000 units','13,500 units','21,600 units','15,000 units'],'a':0,'why':'Weighted average is 30, and 540,000 ÷ 30 = 18,000.'},
 {'q':'What happens to break-even when the mix shifts to lower-contribution products?','opts':['It rises with no change in price or cost','It falls','It does not change','It becomes zero'],'a':0,'why':'The weighted contribution falls, so more volume is needed to cover fixed cost.'},
 {'q':'Fixed cost jumps by 120,000 beyond capacity and contribution is 40. How many extra units to break even?','opts':['3,000','1,200','480','5,000'],'a':0,'why':'120,000 ÷ 40 = 3,000 units.'},
 {'q':'A 5% price cut from 120 to 114 raised break-even to 14,286 from 12,500. What volume increase is needed?','opts':['14.3%','5%','10%','25%'],'a':0,'why':'(14,286 ÷ 12,500) − 1 ≈ 14.3%.'},
 {'q':'Which input usually has the strongest effect on profit?','opts':['Price','Headcount','Rent','Product name'],'a':0,'why':'Any price fall cuts contribution by a larger proportion, so it is tested first.'},
 {'q':'When is full cost used instead of contribution?','opts':['For long-term decisions that change capacity or add assets','For an incremental order within capacity','For temporary pricing','For mix analysis'],'a':0,'why':'Capacity decisions need full recovery, while short-term ones within capacity need contribution only.'},
]

en['essay'] = [
 {'q':'Explain break-even analysis and contribution margin, and how target profit is computed.','a':[
   'Contribution margin = revenue − variable costs, and it covers fixed cost first.',
   'Break-even units = fixed ÷ contribution per unit, and in value ÷ contribution ratio.',
   'Margin of safety = (sales − break-even) ÷ sales, measuring the distance to a loss.',
   'A target net profit is converted to before-tax by dividing by (1 − tax) before use.']},
 {'q':'How is break-even computed for multiple products, and what is the effect of a mix change?','a':[
   'Computed on a contribution average weighted by mix, or by a bundle of units.',
   'A shift toward lower-contribution products raises break-even with no change in price or cost.',
   'Revenue can rise while profit falls if the extra units carry lower contribution.',
   'Mix is monitored as an independent driver, and the decision is on total contribution, not unit count.']},
 {'q':'What are the assumptions and limits of break-even analysis, and how are step costs handled?','a':[
   'Assumptions: constant price, variable cost and mix, a clear fixed-variable split, and activity within a relevant range.',
   'Outside the range costs and price change and the result answers a question that no longer applies.',
   'Step fixed costs jump at an activity level, so there is a break-even for each range.',
   'The range is stated and the calculation repeated at each jump, otherwise profit is overstated at high volumes.']},
]

data = {
 'slug':'p2-11',
 'crumb_ar':'الجزء الثاني · القسم ج · الموضوع ١١',
 'crumb_en':'Part 2 · Section C · Topic 11',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p2-11.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
