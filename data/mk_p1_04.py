# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'مفاهيم الموازنة'
ar['sub'] = 'الجزء الأول · القسم ب — لماذا نُعدّ الموازنة، وكيف تُدار عملية ناجحة، وكيف تُوزّع الموارد عند وجود قيد، مع مثال رقمي لتخصيص ساعات آلة محدودة وكشف فائض الموازنة.'

ar['tree'] = [
 {'t':'أغراض الموازنة','kids':[
   'التخطيط','التنسيق بين الإدارات','الرقابة بمقارنة الأداء','التحفيز وتقييم المسؤولين','توزيع الموارد']},
 {'t':'دورة الموازنة','kids':[
   'تحديد الإرشادات والأهداف','إعداد الموازنات الفرعية','المراجعة والتوفيق','الاعتماد','التنفيذ والمتابعة']},
 {'t':'من يشارك','kids':[
   'لجنة الموازنة','الإدارة العليا','مديرو المراكز','المحاسب الإداري كمُنسّق']},
 {'t':'اتجاه الإعداد','kids':[
   'من أعلى لأسفل (توجيه)','من أسفل لأعلى (مشاركة)','مزيج تفاوضي']},
 {'t':'مشكلات سلوكية','kids':[
   'فائض الموازنة (slack)','تحقيق الهدف الشخصي بدل هدف المنشأة',
   'المقاومة والتلاعب','أثر المشاركة على الالتزام']},
 {'t':'قيد الموارد','kids':[
   'ترتيب البدائل بهامش المساهمة لكل وحدة قيد',
   'ساعات الآلة، المواد، العمالة الماهرة','قرار الإنتاج الأمثل']},
 {'t':'حدود الموازنة التقليدية','kids':[
   'الجمود أمام التغير السريع','التركيز على السنة المالية',
   'التنبؤات المتجددة وبدائل ما بعد الموازنة']},
]

s1 = [
 {'type':'p','t':'الموازنة خطة مالية كمية لفترة قادمة، لكن قيمتها ليست في الأرقام نفسها بل في العملية: هي الوسيلة التي تتفق بها الإدارات على ما ستفعله، وبها يُقاس الأداء لاحقًا، وبها تُوزَّع الموارد المحدودة. ولهذا يبدأ منهج CMA بمفاهيم الموازنة قبل أدواتها التفصيلية.'},
 {'type':'p','t':'للموازنة خمسة أغراض تتشابك: التخطيط (ما سنفعله)، والتنسيق (من يفعل ماذا ومتى)، والرقابة (مقارنة المتحقق بالمخطط)، والتحفيز (ربط الأداء بالمكافأة)، وتوزيع الموارد (من يحصل على النقد والطاقة والوقت). ويحدث أكثر الخلل حين يُطلب من الموازنة أن تخدم كل الأغراض في وقت واحد دون الاعتراف بالتعارض بينها: الموازنة الصارمة للرقابة قد تُضعف التحفيز، والموازنة المتساهمة للتحفيز قد تُفقد الرقابة معناها.'},
 {'type':'p','t':'العملية الناجحة تُبنى على مشاركة المديرين في الإعداد مع توجيه واضح من الإدارة العليا، وتقويم زمني مكتوب، ونموذج موازنة موحّد، ومراجعة تُوفّق بين الموازنات الفرعية، ثم اعتماد رسمي. المشاركة ترفع الالتزام لكنها تفتح الباب لفائض الموازنة؛ والتوجيه يمنع الفائض لكنه قد يُضعف الالتزام. الموازنة الجيدة توازن بين الاثنين.'},
 {'type':'note','t':'القاعدة التي تحكم الفصل: الموازنة ليست تنبؤًا. التنبؤ يقول ما يُتوقع أن يحدث، والموازنة تقول ما نخطط لفعله وما نُريد أن يحدث. الخلط بينهما يجعل المدير يعدّل خطته لتطابق توقعه، فيفقد التخطيط وظيفته.'},
]

s2 = [
 {'type':'h','t':'١) أغراض الموازنة وأغراضها المتعارضة'},
 {'type':'p','t':'التخطيط يترجم الأهداف إلى كميات وأسعار وتكاليف. التنسيق يمنع أن تخطط المبيعات لبيع ما لا تستطيع الإنتاج إنتاجه. الرقابة تقارن المتحقق بالمخطط وتفسر الانحراف. التحفيز يجعل الأداء الجيد مرئيًا وقابلًا للمكافأة. وتوزيع الموارد يمنع أن تستهلك إدارة موارد لا تعطي عائدًا.'},
 {'type':'p','t':'التعارض يظهر في ثلاث نقاط: موازنة متحفظة جدًا تدفع المديرين إلى التصرف بتحفظ مبالغ فيه، وموازنة متساهمة تجعل الرقم المخطط بلا معنى، وربط المكافأة بتحقيق الموازنة يشجع على الطلب الزائد للموارد وعلى تأخير الإنفاق غير الضروري إلى ما بعد نهاية السنة.'},
 {'type':'h','t':'٢) دورة الموازنة والتقويم'},
 {'type':'p','t':'تبدأ الدورة بإرشادات الإدارة العليا: افتراضات النمو والتضخم وأسعار الصرف والفائدة، وسقوف الإنفاق الرأسمالي. ثم تُعدّ كل إدارة موازنتها الفرعية وفق نموذج موحد، وتُجمع في موازنة تشغيلية ومالية، وتُراجع في لجنة الموازنة التي توفّق التعارضات، ثم تُعتمد وتُنشر، وتُتابع شهريًا بانحرافات موثقة.'},
 {'type':'p','t':'التقويم الزمني جزء من نجاح العملية: إعداد متأخر يعني أن الموازنة تُعتمد بعد بداية السنة، فتفقد وظيفة التوجيه وتصبح تمرينًا إداريًا. القاعدة العملية أن يُعتمد قبل بداية الفترة بشهر على الأقل.'},
 {'type':'h','t':'٣) من يشارك: لجنة الموازنة'},
 {'type':'p','t':'لجنة الموازنة تضم الإدارة المالية والتشغيل والمبيعات والإدارة العليا، ومهمتها ليست الإعداد بل التوفيق: حل التعارض بين خطة مبيعات وخطة إنتاج، وتحديد أولويات الاستثمار، ومراجعة الافتراضات، وإقرار التعديلات. ودور المحاسب الإداري هنا تنسيقي: يضع النموذج والتقويم ويجمع البيانات ويحلل الفروق، لا يفرض الأرقام.'},
 {'type':'h','t':'٤) من أعلى لأسفل أم من أسفل لأعلى'},
 {'type':'p','t':'الإعداد من أعلى لأسفل يعني أن الإدارة العليا تضع الأرقام وتُبلّغها؛ ميزته الاتساق مع الاستراتيجية وسرعة الإنجاز، وعيبه ضعف الالتزام ودقة أقل في التفاصيل التشغيلية. الإعداد من أسفل لأعلى يعني أن المديرين يقدّمون موازناتهم؛ ميزته الدقة والالتزام، وعيبه فائض الموازنة وتضخم الطلبات. الأكثر شيوعًا عمليًا هو المزيج: أهداف عليا وسقوف، ثم إعداد تفصيلي من الإدارات، ثم تفاوض في اللجنة.'},
 {'type':'h','t':'٥) المشكلات السلوكية وفائض الموازنة'},
 {'type':'p','t':'فائض الموازنة (slack) هو الفرق بين الموارد المطلوبة والحاجة الفعلية، أو بين الهدف السهل والهدف الممكن. يظهر في تقدير مبيعات منخفض وتكاليف مرتفعة، وهدفه حماية المدير من عدم تحقيق الموازنة. أثره أن المنشأة تخصص موارد أقل مما تستطيع وتحصل على أداء أقل من الممكن، ويصبح الأداء الظاهر جيدًا بينما الأداء الحقيقي متوسط.'},
 {'type':'p','t':'العلاج ليس تشديد المراجعة فقط، بل تغيير الحوافز: مكافأة على الدقة في التنبؤ لا على تحقيق رقم منخفض، ومراجعة الافتراضات بالبيانات التاريخية والمقارنات المرجعية، وربط التقييم بمؤشرات خارج الموازنة (جودة، رضا عميل، حصة سوق)، والسماح بتعديل الموازنة عند تغير جوهري حتى لا يضطر المدير إلى التلاعب.'},
 {'type':'h','t':'٦) توزيع الموارد عند وجود قيد'},
 {'type':'p','t':'عندما يكون هناك قيد (ساعات آلة، مواد، عمالة ماهرة، مساحة)، لا يكفي ترتيب البدائل بهامش المساهمة للوحدة. القاعدة أن يُرتّب الإنتاج بهامش المساهمة لكل وحدة من وحدات القيد: هامش مساهمة الوحدة ÷ كمية القيد التي تستهلكها. المنتج الذي يعطي أعلى مساهمة لكل ساعة آلة يُنتج أولًا، حتى لو كان هامشه للوحدة أقل من منتج آخر.'},
 {'type':'p','t':'هذه القاعدة تُغيّر قرارات كثيرة في الواقع: منتج بهامش مرتفع لكنه يستهلك وقتًا طويلًا قد يكون أقل ربحية من منتج بهامش أقل يمر سريعًا على نفس الآلة. والقيد الحقيقي يجب تحديده أولًا؛ ترتيب المنتجات وفق قيد غير حقيقي يستهلك الطاقة في المكان الخطأ.'},
 {'type':'h','t':'٧) حدود الموازنة التقليدية'},
 {'type':'p','t':'الموازنة السنوية تفترض استقرارًا نسبيًا، وتصبح عبئًا حين تتغير البيئة أسرع من الدورة. لذلك ظهرت بدائل: التنبؤ المتجدد (تحديث التوقع كل شهر أو ربع لأفق ١٢ شهرًا) بدل الانتظار لنهاية السنة، والموازنة المستمرة، والموازنة على أساس الأنشطة، ونهج ما بعد الموازنة الذي يستبدل التخصيص السنوي بأهداف نسبية ومؤشرات مقارنة. وكل بديل يعالج ضعفًا محددًا، ولا يُلغي الحاجة إلى خطة ورقابة.'},
]

s3 = [
 {'type':'h','t':'الإفصاح والعرض'},
 {'type':'p','t':'الموازنة داخلية ولا تُنشر، لكن أثرها يظهر في الإفصاح: الالتزامات الرأسمالية التعاقدية، والالتزامات المحتملة، والافتراضات الجوهرية في التقديرات، وتحليل الإدارة للأداء. وفي الشركات المساهمة يُقارن الأداء الفعلي بالموازنة في تقرير مجلس الإدارة، وهو ما يجعل دقة الموازنة مسألة مصداقية لا مسألة داخلية فقط.'},
 {'type':'h','t':'كيف يستخدمه المحاسب الإداري'},
 {'type':'p','t':'يحدد القيد الحقيقي قبل أي قرار تخصيص، ويستخدم هامش المساهمة لكل وحدة قيد. يبني الموازنة على افتراضات مكتوبة قابلة للاختبار. يقيس فائض الموازنة بمقارنة الطلبات بالاستهلاك الفعلي في السنوات السابقة. ويستخدم الموازنة المرنة للفصل بين انحراف الحجم وانحراف الكفاءة، وهو ما يُغطى تفصيلًا في قسم إدارة الأداء.'},
 {'type':'h','t':'أخطاء في التطبيق'},
 {'type':'p','t':'ترتيب المنتجات بهامش المساهمة للوحدة مع وجود قيد، واعتبار الموازنة تنبؤًا، وإغفال أثر المشاركة على الالتزام، وقبول الطلبات دون مقارنتها بالاستهلاك التاريخي، وإعداد الموازنة بعد بداية السنة، وفصل الموازنة عن الاستراتيجية بحيث تصبح أرقامًا لا تعبّر عن خطة.'},
]

s4 = [
 {'type':'p','t':'مصنع لديه ٤٬٠٠٠ ساعة آلة متاحة شهريًا، وثلاثة منتجات: أ هامش مساهمته ١٢٠ للوحدة ويستهلك ٤ ساعات، ب هامشه ٩٠ ويستهلك ساعتين، ج هامشه ٢٠٠ ويستهلك ١٠ ساعات. الطلب الشهري: أ ٦٠٠ وحدة، ب ٨٠٠ وحدة، ج ٣٠٠ وحدة — أي ٧٬٠٠٠ ساعة مطلوبة مقابل ٤٬٠٠٠ متاحة.'},
 {'type':'h','t':'الخطوة ١ — هامش المساهمة لكل ساعة آلة'},
 {'type':'table','title':'الترتيب الصحيح بحسب القيد','head':['المنتج','الهامش للوحدة','ساعات الآلة','الهامش لكل ساعة','الترتيب'],'rows':[
   ['أ','١٢٠','٤','٣٠','٢'],
   ['ب','٩٠','٢','٤٥','١'],
   ['ج','٢٠٠','١٠','٢٠','٣']]},
 {'type':'h','t':'الخطوة ٢ — خطة الإنتاج المثلى'},
 {'type':'calc','title':'تخصيص ٤٬٠٠٠ ساعة','lines':[
   ['ب: ٨٠٠ وحدة × ٢ ساعة','١٬٦٠٠ ساعة → هامش ٧٢٬٠٠٠'],
   ['أ: ٦٠٠ وحدة × ٤ ساعات','٢٬٤٠٠ ساعة → هامش ٧٢٬٠٠٠'],
   ['الإجمالي المستهلك','٤٬٠٠٠ ساعة'],
   ['إجمالي هامش المساهمة','١٤٤٬٠٠٠'],
   ['ج: لا يُنتج هذا الشهر','صفر']]},
 {'type':'h','t':'الخطوة ٣ — ماذا يحدث لو رُتّبت بالهامش للوحدة؟'},
 {'type':'calc','title':'الترتيب الخاطئ (ج أولًا لأنه الأعلى هامشًا)','lines':[
   ['ج: ٣٠٠ × ١٠ ساعات','٣٬٠٠٠ ساعة → هامش ٦٠٬٠٠٠'],
   ['ب: ٥٠٠ وحدة × ٢ ساعة (المتبقي)','١٬٠٠٠ ساعة → هامش ٤٥٬٠٠٠'],
   ['أ: لا يُنتج','صفر'],
   ['إجمالي هامش المساهمة','١٠٥٬٠٠٠']]},
 {'type':'note','t':'الفرق ٣٩٬٠٠٠ شهريًا — أي ٤٦٨٬٠٠٠ سنويًا — يأتي من خطأ ترتيب واحد. القاعدة: عند وجود قيد، رتّب بهامش المساهمة لكل وحدة قيد، لا بهامش الوحدة.'},
 {'type':'h','t':'الخطوة ٤ — قياس فائض الموازنة'},
 {'type':'p','t':'أحد الأقسام طلب موازنة ١٢٠٬٠٠٠ للإنفاق التشغيلي، وبيانات السنة السابقة تُظهر استهلاكًا فعليًا ١٠٠٬٠٠٠ مع حجم نشاط مشابه. الفرق ٢٠٬٠٠٠ = ٢٠٪ فائض موازنة محتمل. المعالجة ليست الخصم التلقائي، بل مراجعة الافتراضات: هل زاد حجم النشاط؟ هل ارتفعت الأسعار؟ فإن لم يكن، يُثبت الفائض ويُطلب تبرير بندًا بندًا.'},
 {'type':'table','title':'تحليل طلب الموازنة','head':['البند','السنة السابقة','المطلوب','الفرق'],'rows':[
   ['مواد وأدوات','٤٠٬٠٠٠','٤٦٬٠٠٠','٦٬٠٠٠'],
   ['صيانة','٢٥٬٠٠٠','٣٢٬٠٠٠','٧٬٠٠٠'],
   ['تدريب','١٠٬٠٠٠','١٢٬٠٠٠','٢٬٠٠٠'],
   ['مصاريف أخرى','٢٥٬٠٠٠','٣٠٬٠٠٠','٥٬٠٠٠'],
   ['الإجمالي','١٠٠٬٠٠٠','١٢٠٬٠٠٠','٢٠٬٠٠٠']]},
]

s5 = [
 {'type':'h','t':'نقاط للحفظ'},
 {'type':'ul','items':[
   'الموازنة خطة لا تنبؤ؛ التنبؤ يصف المتوقع والموازنة تحدد المطلوب.',
   'أغراضها: تخطيط، تنسيق، رقابة، تحفيز، توزيع موارد.',
   'المشاركة ترفع الالتزام وتفتح باب فائض الموازنة.',
   'فائض الموازنة = موارد مطلوبة أكثر من الحاجة أو هدف أسهل من الممكن.',
   'لجنة الموازنة توفّق ولا تُعدّ.',
   'عند وجود قيد: الترتيب بهامش المساهمة لكل وحدة قيد.',
   'الموازنة المرنة تفصل انحراف الحجم عن انحراف الكفاءة.',
   'التنبؤ المتجدد يعالج جمود الموازنة السنوية.']},
 {'type':'h','t':'أخطاء شائعة'},
 {'type':'ul','items':[
   'الترتيب بهامش المساهمة للوحدة مع وجود قيد.',
   'اعتبار فائض الموازنة سلوكًا شخصيًا فقط دون معالجة الحوافز.',
   'إعداد الموازنة بعد بداية السنة.',
   'قبول طلبات الإدارات دون مقارنة بالاستهلاك التاريخي.',
   'الخلط بين الموازنة والتوقع.',
   'تجاهل تحديد القيد الحقيقي قبل التخصيص.',
   'ربط المكافأة بتحقيق الموازنة فقط دون مؤشرات أخرى.',
   'إغفال أثر الموازنة على سلوك الإنفاق في نهاية السنة.']},
]

s6 = [
 {'type':'h','t':'أسئلة اختيار من متعدد'},
 {'type':'p','t':'اختر إجابة واحدة. الإجابة والتفسير يظهران عند فتح السؤال.'},
]

ar['mcq'] = [
 {'q':'منتج هامش مساهمته ١٢٠ ويستهلك ٤ ساعات آلة، وآخر هامشه ٩٠ ويستهلك ساعتين. عند وجود قيد على ساعات الآلة، أي المنتجين يُنتج أولًا؟',
  'opts':['الأول لأن هامشه أعلى','الثاني لأن هامشه لكل ساعة أعلى (٤٥ مقابل ٣٠)','لا فرق بينهما','يُنتج كلاهما بنسب متساوية'],'a':1,
  'why':'الترتيب الصحيح بهامش المساهمة لكل وحدة قيد: ٩٠ ÷ ٢ = ٤٥ و١٢٠ ÷ ٤ = ٣٠، فيُنتج صاحب الـ٤٥ أولًا لأن كل ساعة تُستخدم فيه تعطي مساهمة أعلى.'},
 {'q':'أي مما يلي ليس من أغراض الموازنة؟',
  'opts':['التنسيق بين الإدارات','الرقابة على الأداء','التنبؤ بما سيحدث في الاقتصاد','توزيع الموارد'],'a':2,
  'why':'التنبؤ بوظيفة التوقعات الاقتصادية، والموازنة تحدد ما نخطط لفعله. التخطيط والتنسيق والرقابة والتحفيز وتوزيع الموارد هي أغراضها.'},
 {'q':'قسم طلب ١٢٠٬٠٠٠ بينما استهلاكه الفعلي في سنة مماثلة ١٠٠٬٠٠٠. الفرق ٢٠٬٠٠٠ يُسمى:',
  'opts':['انحراف موازنة','فائض موازنة','تكلفة غارقة','تكلفة فرصة بديلة'],'a':1,
  'why':'الفائض هو الفرق بين الموارد المطلوبة والحاجة الفعلية، وهو سلوك يهدف لحماية المدير من عدم تحقيق الموازنة.'},
 {'q':'ما دور لجنة الموازنة؟',
  'opts':['إعداد كل الموازنات الفرعية','التوفيق بين الموازنات وإقرار الأولويات','تدقيق الحسابات','تنفيذ الموازنة'],'a':1,
  'why':'اللجنة توفّق بين خطط الإدارات وتحدد الأولويات وتقر التعديلات، أما الإعداد فيقوم به مديرو المراكز.'},
 {'q':'الموازنة التي تُعدّ من أعلى لأسفل تتميز بـ:',
  'opts':['دقة تفصيلية أعلى','التزام أكبر من المديرين','اتساق مع الاستراتيجية وسرعة','فائض موازنة أكبر'],'a':2,
  'why':'الإعداد من أعلى لأسفل يضمن الاتساق مع الاستراتيجية والسرعة، لكنه يضعف الالتزام ويقلل الدقة التشغيلية. الفائض عادةً يرتبط بالإعداد من أسفل لأعلى.'},
 {'q':'ما الفرق بين الموازنة والتنبؤ؟',
  'opts':['لا فرق','الموازنة خطة لما نريد تحقيقه والتنبؤ تقدير لما سيحدث','التنبؤ أدق دائمًا','الموازنة تُعدّ بعد نهاية السنة'],'a':1,
  'why':'الموازنة أداة تخطيط ورقابة تحدد المطلوب، والتنبؤ تقدير للنتيجة المتوقعة. الخلط بينهما يجعل المدير يعدّل الخطة لتطابق التوقع.'},
 {'q':'عندما تزيد ساعات الآلة المطلوبة على المتاحة، فإن الإنتاج الأمثل:',
  'opts':['يُنتج المنتج الأعلى سعرًا','يُنتج المنتج الأعلى هامشًا لكل ساعة','يُوزع بالتساوي','يُنتج المنتج الأقل تكلفة'],'a':1,
  'why':'القيد هو ساعات الآلة، فتُرتب البدائل بهامش المساهمة لكل ساعة. السعر أو الهامش للوحدة أو التكلفة وحدها لا يعطي الترتيب الصحيح.'},
 {'q':'الموازنة المرنة تفيد في:',
  'opts':['إلغاء الحاجة إلى الموازنة السنوية','الفصل بين انحراف الحجم وانحراف الكفاءة','تحديد سعر البيع','حساب الإهلاك'],'a':1,
  'why':'الموازنة المرنة تُعاد على الحجم الفعلي، فيظهر الفرق بين ما كان يجب أن يُنفق على الحجم الفعلي وما أُنفق فعلًا، أي انحراف الكفاءة منفصلًا عن أثر الحجم.'},
]

ar['essay'] = [
 {'q':'اشرح أغراض الموازنة الخمسة، وكيف يتعارض بعضها مع بعض.',
  'a':['الأغراض: التخطيط لترجمة الأهداف إلى كميات وأسعار وتكاليف، والتنسيق بين الإدارات، والرقابة بمقارنة المتحقق بالمخطط، والتحفيز بربط الأداء بالمكافأة، وتوزيع الموارد المحدودة.',
      'التعارض يظهر في ثلاث نقاط: موازنة متحفظة جدًا تدفع للتحفظ المبالغ فيه، وموازنة متساهمة تُفقد الرقم معناه، وربط المكافأة بالرقم وحده يشجع طلب موارد زائدة وتأخير الإنفاق لنهاية السنة.',
      'المعالجة أن يُفصل بين استخدام الموازنة للرقابة واستخدامها للتحفيز، وأن تُكمل مؤشرات أخرى كالجودة ورضا العميل وحصة السوق، وأن تُراجع الافتراضات بالبيانات لا بالتفاوض وحده.']},
 {'q':'باستخدام مثال المصنع، احسب خطة الإنتاج المثلى وقارنها بالترتيب الخاطئ بهامش الوحدة.',
  'a':['الهامش لكل ساعة: ب ٤٥، أ ٣٠، ج ٢٠. فيُنتج ب كاملًا ٨٠٠ وحدة تستهلك ١٬٦٠٠ ساعة، ثم أ ٦٠٠ وحدة تستهلك ٢٬٤٠٠ ساعة، فتكتمل ٤٬٠٠٠ ساعة.',
      'إجمالي هامش المساهمة ٧٢٬٠٠٠ + ٧٢٬٠٠٠ = ١٤٤٬٠٠٠، ولا يُنتج ج.',
      'الترتيب بهامش الوحدة يبدأ بج فيستهلك ٣٬٠٠٠ ساعة مقابل ٦٠٬٠٠٠، ويتبقى للـب ٥٠٠ وحدة بـ٤٥٬٠٠٠، فيكون الإجمالي ١٠٥٬٠٠٠ بخسارة ٣٩٬٠٠٠ شهريًا.']},
 {'q':'كيف تكشف فائض الموازنة وتعالجه؟ اشرح بالاستناد إلى بيانات القسم في المثال.',
  'a':['الكشف يبدأ بمقارنة الطلب بالاستهلاك التاريخي عند حجم نشاط مماثل، ثم بمراجعة الافتراضات بندًا بندًا: هل زاد الحجم؟ هل ارتفعت الأسعار؟ هل تغيّر النطاق؟',
      'في المثال الطلب ١٢٠٬٠٠٠ مقابل ١٠٠٬٠٠٠ سابقًا بفرق ٢٠٪، وأكبر بندي زيادة هما المواد (٦٬٠٠٠) والصيانة (٧٬٠٠٠)، فيُطلب تبرير مكتوب لهما تحديدًا.',
      'المعالجة تشمل تغيير الحوافز: مكافأة على دقة التنبؤ لا على تحقيق رقم منخفض، ومقارنات مرجعية، والسماح بتعديل الموازنة عند تغير جوهري حتى لا يُضطر المدير إلى التلاعب.']},
]

ar['summary'] = [
 {'type':'ul','items':[
   'الموازنة خطة كمية لأغراض التخطيط والتنسيق والرقابة والتحفيز وتوزيع الموارد.',
   'المشاركة ترفع الالتزام وتفتح باب فائض الموازنة، والتوجيه يقلل الفائض ويضعف الالتزام.',
   'لجنة الموازنة توفّق وتقر، ولا تُعدّ الموازنات بنفسها.',
   'الموازنة تُعتمد قبل بداية الفترة، وإلا فقدت وظيفة التوجيه.',
   'فائض الموازنة يُكشف بمقارنة الطلب بالاستهلاك التاريخي وبمراجعة الافتراضات.',
   'عند وجود قيد، الترتيب بهامش المساهمة لكل وحدة قيد لا للوحدة.',
   'القيد الحقيقي يُحدد أولًا، وإلا وُزّعت الموارد على المكان الخطأ.',
   'التنبؤ المتجدد والموازنة المستمرة بدائل تعالج جمود الدورة السنوية.']},
]

ar['formulas'] = [
 {'n':'هامش المساهمة للوحدة','f':'سعر البيع − التكلفة المتغيرة للوحدة','note':'أساس قرارات التخصيص'},
 {'n':'الهامش لكل وحدة قيد','f':'هامش المساهمة للوحدة ÷ وحدات القيد للوحدة','note':'قاعدة الترتيب عند وجود قيد'},
 {'n':'فائض الموازنة','f':'الموارد المطلوبة − الحاجة الفعلية المقدّرة','note':'يُقاس كنسبة من الطلب أيضًا'},
 {'n':'الموازنة المرنة','f':'التكلفة المخططة عند الحجم الفعلي = ثابتة + (متغيرة × الحجم الفعلي)','note':'تفصل انحراف الحجم عن الكفاءة'},
 {'n':'نسبة استهلاك الموازنة','f':'المصروف الفعلي ÷ الموازنة المعتمدة','note':'تُراجع شهريًا لا سنويًا'},
 {'n':'الطاقة العاطلة','f':'الطاقة المتاحة − الطاقة المستخدمة','note':'تكلفة فرصة بديلة عند القيد'},
]

# ---------- English ----------
en = {}
en['title'] = 'Budgeting Concepts'
en['sub'] = 'Part 1 · Section B — why budgets exist, how a sound process is run, and how resources are allocated under a constraint, with a numeric example on machine hours and budget slack.'
en['tree'] = [
 {'t':'Purposes of a budget','kids':['Planning','Coordination across departments','Control by comparing performance','Motivation and accountability','Resource allocation']},
 {'t':'The budget cycle','kids':['Guidelines and targets','Departmental budgets','Review and reconciliation','Approval','Execution and follow-up']},
 {'t':'Who takes part','kids':['Budget committee','Senior management','Responsibility centre managers','Management accountant as coordinator']},
 {'t':'Direction of preparation','kids':['Top-down (imposed)','Bottom-up (participative)','Negotiated blend']},
 {'t':'Behavioural issues','kids':['Budget slack','Personal rather than organisational targets','Resistance and gaming','Participation and commitment']},
 {'t':'Resource constraint','kids':['Rank by contribution per unit of constraint','Machine hours, materials, skilled labour','Optimal production plan']},
 {'t':'Limits of traditional budgeting','kids':['Rigidity in fast-changing markets','Fixed financial year','Rolling forecasts and beyond budgeting']},
]
e1 = [
 {'type':'p','t':'A budget is a quantified financial plan for a future period, but its value is in the process rather than the numbers: it is how departments agree what they will do, how performance is later measured, and how scarce resources are allocated. That is why the CMA outline covers budgeting concepts before budgeting mechanics.'},
 {'type':'p','t':'Budgets serve five overlapping purposes: planning, coordination, control, motivation and resource allocation. Most damage happens when one budget is asked to serve all five without acknowledging the conflicts: a tight budget for control weakens motivation, and a loose budget for motivation strips control of meaning.'},
 {'type':'p','t':'A sound process combines participation by managers with clear direction from senior management, a written calendar, a common template, a review that reconciles departmental plans, and formal approval. Participation raises commitment but opens the door to slack; imposed targets prevent slack but can weaken commitment. A good budget balances the two.'},
 {'type':'note','t':'A rule for the chapter: a budget is not a forecast. A forecast says what is expected to happen; a budget says what we plan to make happen. Confusing them lets a manager bend the plan to match the forecast and lose the point of planning.'},
]
e2 = [
 {'type':'h','t':'1) Purposes and their conflicts'},
 {'type':'p','t':'Planning turns objectives into quantities, prices and costs. Coordination stops sales from planning to sell what operations cannot produce. Control compares actual with planned and explains the variance. Motivation makes good performance visible and rewardable. Allocation keeps resources away from activities that do not return them.'},
 {'type':'p','t':'The conflicts show in three places: an overly conservative budget encourages conservative behaviour, an overly loose budget makes the target meaningless, and tying reward to hitting the budget encourages padding requests and pushing discretionary spend into the next year.'},
 {'type':'h','t':'2) The cycle and the calendar'},
 {'type':'p','t':'The cycle starts with senior management guidelines on growth, inflation, exchange and interest rates and the capital spending cap. Each department prepares its budget on the common template, the plans are consolidated into operating and financial budgets, the budget committee reconciles conflicts, and the result is approved and published and then tracked monthly with documented variances.'},
 {'type':'p','t':'Timing is part of success: a late budget is approved after the year starts, loses its directing role and becomes an administrative exercise. The working rule is approval at least a month before the period begins.'},
 {'type':'h','t':'3) The budget committee'},
 {'type':'p','t':'The committee brings together finance, operations, sales and senior management. Its job is not preparation but reconciliation: resolving the gap between a sales plan and a production plan, setting investment priorities, testing assumptions and approving changes. The management accountant coordinates: template, calendar, data and variance analysis, not imposed numbers.'},
 {'type':'h','t':'4) Top-down or bottom-up'},
 {'type':'p','t':'Top-down means senior management sets the numbers and hands them down; it is consistent with strategy and fast, but commitment and operational detail suffer. Bottom-up means managers submit their budgets; detail and commitment improve, but slack and inflated requests appear. In practice the blend dominates: senior targets and caps, detailed departmental preparation, then negotiation in committee.'},
 {'type':'h','t':'5) Behavioural issues and budget slack'},
 {'type':'p','t':'Budget slack is the gap between resources requested and the real need, or between an easy target and an achievable one. It shows up as understated sales and overstated costs, and its purpose is protecting the manager from missing the budget. The organisation then allocates fewer resources than it could and gets less performance than possible, while reported performance looks fine.'},
 {'type':'p','t':'The cure is not only tighter review but different incentives: reward forecast accuracy rather than hitting a soft number, test assumptions against history and benchmarks, add measures outside the budget such as quality, satisfaction and share, and allow a budget revision when conditions change materially so gaming is unnecessary.'},
 {'type':'h','t':'6) Allocating resources under a constraint'},
 {'type':'p','t':'With a constraint such as machine hours, materials, skilled labour or space, ranking by unit contribution is wrong. Rank by contribution per unit of the constraint: contribution per unit divided by constraint units consumed. The product with the highest contribution per machine hour is produced first even if its unit contribution is lower.'},
 {'type':'p','t':'This changes real decisions: a high-margin product that takes a long time on the bottleneck can be less profitable than a lower-margin product that passes through quickly. And the true constraint must be identified first; ranking against a false constraint spends effort in the wrong place.'},
 {'type':'h','t':'7) Limits of the annual budget'},
 {'type':'p','t':'The annual budget assumes relative stability and becomes a burden when the environment moves faster than the cycle. Alternatives include rolling forecasts updated monthly over a twelve-month horizon, continuous budgeting, activity-based budgeting, and beyond budgeting with relative targets and benchmarks. Each fixes a specific weakness; none removes the need for a plan and control.'},
]
e3 = [
 {'type':'h','t':'Disclosure and presentation'},
 {'type':'p','t':'Budgets are internal and unpublished, but their effects appear in disclosure: contractual capital commitments, contingent liabilities, key assumptions in estimates, and management’s performance commentary. Listed companies compare actual with budget in the board report, which makes budget accuracy a credibility issue rather than an internal one.'},
 {'type':'h','t':'How a management accountant uses it'},
 {'type':'p','t':'Identify the real constraint before allocating, and use contribution per unit of constraint. Build the budget on written, testable assumptions. Measure slack by comparing requests with prior consumption. Use flexible budgets to separate volume from efficiency variances, covered in detail in performance management.'},
 {'type':'h','t':'Application errors'},
 {'type':'p','t':'Ranking by unit contribution when a constraint exists, treating the budget as a forecast, ignoring participation effects on commitment, accepting requests without historical comparison, approving after the year begins, and separating the budget from strategy so it becomes numbers without a plan.'},
]
e4 = [
 {'type':'p','t':'A factory has 4,000 machine hours a month and three products: A contributes 120 per unit and uses 4 hours, B contributes 90 and uses 2 hours, C contributes 200 and uses 10 hours. Monthly demand is 600 units of A, 800 of B and 300 of C — 7,000 hours against 4,000 available.'},
 {'type':'h','t':'Step 1 — Contribution per machine hour'},
 {'type':'table','title':'Correct ranking by the constraint','head':['Product','Contribution per unit','Machine hours','Contribution per hour','Rank'],'rows':[
   ['A','120','4','30','2'],['B','90','2','45','1'],['C','200','10','20','3']]},
 {'type':'h','t':'Step 2 — The optimal production plan'},
 {'type':'calc','title':'Allocating 4,000 hours','lines':[
   ['B: 800 × 2 hours','1,600 hours → 72,000 contribution'],
   ['A: 600 × 4 hours','2,400 hours → 72,000 contribution'],
   ['Total hours used','4,000'],
   ['Total contribution','144,000'],
   ['C: not produced this month','nil']]},
 {'type':'h','t':'Step 3 — What if we ranked by unit contribution?'},
 {'type':'calc','title':'Wrong ranking, C first because its unit contribution is highest','lines':[
   ['C: 300 × 10 hours','3,000 hours → 60,000'],
   ['B: 500 units × 2 hours (remaining)','1,000 hours → 45,000'],
   ['A: not produced','nil'],
   ['Total contribution','105,000']]},
 {'type':'note','t':'A 39,000 monthly difference — 468,000 a year — from one ranking error. With a constraint, rank by contribution per unit of the constraint, never by unit contribution.'},
 {'type':'h','t':'Step 4 — Measuring budget slack'},
 {'type':'p','t':'One department requested 120,000 of operating spend, while last year’s actual at a similar activity level was 100,000. The 20,000 gap is likely slack of 20%. The treatment is not an automatic cut but a line-by-line test: did activity rise, did prices rise, did scope change? If not, the gap is documented and each line justified.'},
 {'type':'table','title':'Budget request analysis','head':['Line','Last year','Requested','Difference'],'rows':[
   ['Materials and supplies','40,000','46,000','6,000'],['Maintenance','25,000','32,000','7,000'],
   ['Training','10,000','12,000','2,000'],['Other','25,000','30,000','5,000'],['Total','100,000','120,000','20,000']]},
]
e5 = [
 {'type':'h','t':'Memory points'},
 {'type':'ul','items':['A budget is a plan, not a forecast.','Purposes: planning, coordination, control, motivation, allocation.','Participation raises commitment and creates slack.','Slack is excess resources requested or an easy target.','The budget committee reconciles; it does not prepare.','Under a constraint, rank by contribution per unit of the constraint.','A flexible budget separates volume from efficiency.','Rolling forecasts address the rigidity of the annual cycle.']},
 {'type':'h','t':'Common mistakes'},
 {'type':'ul','items':['Ranking by unit contribution when a constraint exists.','Treating slack as a personal failing without changing incentives.','Approving the budget after the year begins.','Accepting requests without historical comparison.','Confusing budget with forecast.','Allocating before identifying the true constraint.','Rewarding only budget attainment.','Ignoring year-end spending behaviour.']},
]
en['summary'] = [
 {'type':'ul','items':[
   'A budget is a quantified plan serving planning, coordination, control, motivation and allocation.',
   'Participation raises commitment and opens the door to slack; imposed targets do the reverse.',
   'The committee reconciles and approves, it does not prepare the budgets.',
   'The budget must be approved before the period starts to direct behaviour.',
   'Slack is exposed by comparing requests with prior consumption and testing assumptions.',
   'Under a constraint, rank by contribution per unit of the constraint.',
   'Identify the real constraint first, or resources go to the wrong place.',
   'Rolling forecasts and continuous budgeting address the rigidity of the annual cycle.']},
]
en['mcq'] = [
 {'q':'Product A contributes 120 and uses 4 machine hours; product B contributes 90 and uses 2 hours. With a machine-hour constraint, which is produced first?',
  'opts':['A, because its unit contribution is higher','B, because its contribution per hour is 45 against 30','No difference','Both in equal quantities'],'a':1,
  'why':'Rank by contribution per unit of constraint: 90 ÷ 2 = 45 against 120 ÷ 4 = 30, so B goes first because each hour earns more.'},
 {'q':'Which is not a purpose of a budget?',
  'opts':['Coordination between departments','Control of performance','Forecasting the economy','Resource allocation'],'a':2,
  'why':'Forecasting the economy is the job of economic forecasting; the budget sets what the organisation plans to do.'},
 {'q':'A department requests 120,000 while actual spend at a similar level was 100,000. The 20,000 gap is called:',
  'opts':['A variance','Budget slack','A sunk cost','An opportunity cost'],'a':1,
  'why':'Slack is the gap between requested resources and the real need, used to protect the manager from missing the budget.'},
 {'q':'What is the budget committee’s role?',
  'opts':['Preparing every departmental budget','Reconciling plans and approving priorities','Auditing the accounts','Executing the budget'],'a':1,
  'why':'The committee reconciles departmental plans, sets priorities and approves changes; preparation belongs to responsibility centre managers.'},
 {'q':'A top-down budget is characterised by:',
  'opts':['More operational detail','Greater commitment from managers','Strategic consistency and speed','More slack'],'a':2,
  'why':'Top-down budgets keep consistency with strategy and are fast, but reduce commitment and operational detail. Slack is more associated with bottom-up preparation.'},
 {'q':'The difference between a budget and a forecast is that:',
  'opts':['There is none','A budget plans what we intend to achieve while a forecast estimates what will happen','A forecast is always more accurate','A budget is prepared after year end'],'a':1,
  'why':'A budget is a planning and control tool setting what is required; a forecast estimates the likely outcome.'},
 {'q':'When machine hours are short, the optimal plan produces:',
  'opts':['The highest-priced product','The highest contribution per machine hour','Equal quantities of each','The lowest-cost product'],'a':1,
  'why':'The constraint is machine hours, so alternatives rank by contribution per machine hour; price, unit margin or cost alone mislead.'},
 {'q':'A flexible budget helps by:',
  'opts':['Removing the need for an annual budget','Separating volume effects from efficiency effects','Setting the selling price','Computing depreciation'],'a':1,
  'why':'A flexible budget is restated at actual volume, so the difference between what should have been spent and what was spent isolates efficiency from volume.'},
]
en['essay'] = [
 {'q':'Explain the five purposes of a budget and how they conflict.',
  'a':['The purposes are planning, coordination, control, motivation and resource allocation.',
      'Conflicts appear where a conservative budget encourages conservative behaviour, a loose budget empties the target of meaning, and reward tied only to the number encourages padding and year-end spending.',
      'The answer is to separate the control use from the motivational use, add measures such as quality, satisfaction and share, and review assumptions with data rather than negotiation alone.']},
 {'q':'Using the factory example, compute the optimal plan and compare it with ranking by unit contribution.',
  'a':['Contribution per hour: B 45, A 30, C 20. Produce B fully at 1,600 hours and A fully at 2,400 hours, using all 4,000 hours.',
      'Total contribution is 72,000 + 72,000 = 144,000, and C is not produced.',
      'Ranking by unit contribution produces C first for 3,000 hours and 60,000, leaving 1,000 hours for 500 units of B at 45,000, a total of 105,000 — 39,000 a month worse.']},
 {'q':'How do you detect and treat budget slack, using the department data in the example?',
  'a':['Detection compares the request with prior consumption at a similar activity level, then tests each assumption: volume, price and scope.',
      'Here the request is 120,000 against 100,000, with materials up 6,000 and maintenance up 7,000, so those two lines need written justification.',
      'Treatment includes incentives for forecast accuracy, benchmarking, and a permitted revision when conditions change materially so managers need not game the number.']},
]
en['formulas'] = [
 {'n':'Unit contribution','f':'Selling price − unit variable cost','note':'Basis of allocation decisions'},
 {'n':'Contribution per unit of constraint','f':'Unit contribution ÷ constraint units per unit','note':'Ranking rule under a constraint'},
 {'n':'Budget slack','f':'Resources requested − estimated real need','note':'Also expressed as a percentage'},
 {'n':'Flexible budget','f':'Fixed cost + (variable rate × actual volume)','note':'Separates volume from efficiency'},
 {'n':'Budget utilisation','f':'Actual spend ÷ approved budget','note':'Reviewed monthly'},
 {'n':'Idle capacity','f':'Available capacity − used capacity','note':'An opportunity cost at the constraint'},
]

data = {
 'slug':'p1-04',
 'crumb_ar':'الجزء الأول · القسم ب · الموضوع ٤',
 'crumb_en':'Part 1 · Section B · Topic 4',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p1-04.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
