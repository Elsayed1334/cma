# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'نظم المعلومات المحاسبية وتخطيط موارد المؤسسة'
ar['sub'] = 'الجزء الأول · القسم و — مكونات نظام المعلومات المحاسبي ودورات المعاملات، وما يفعله نظام تخطيط موارد المؤسسة بالبيانات والرقابة، ومخاطر التنفيذ والترحيل، والسحابة والتكامل الإلكتروني والتقارير الرقمية، مع مثال رقمي لجدوى المشروع.'

ar['tree'] = [
 {'t':'نظام المعلومات المحاسبي','kids':[
   'أشخاص وإجراءات وبيانات وبرمجيات وبنية','دورات المعاملات هي وحدات التصميم',
   'دفتر أستاذ عام ودفاتر مساعدة','التقاط البيانات مرة واحدة']},
 {'t':'نظام تخطيط موارد المؤسسة','kids':[
   'قاعدة بيانات واحدة ووحدات مترابطة','الترحيل الفوري بدل الدفعات',
   'معلومة واحدة للحقيقة','الفائدة والحد من التخصيص']},
 {'t':'التنفيذ','kids':[
   'إعادة هندسة العملية قبل البرمجة','ترحيل البيانات ومطابقتها',
   'اختبار وتدريب ثم انتقال','مخاطر المستخدم الوحيد والاعتماد على مورد']},
 {'t':'الرقابة في النظام','kids':[
   'ضوابط مبنية في الإعداد لا في الورق','فصل المهام داخل النظام',
   'مسارات تصريح آلية وسجلات تدقيق','رقابة مستمرة على المعاملات']},
 {'t':'التكامل والتقارير','kids':[
   'التجارة الإلكترونية وتبادل البيانات','السحابة مقابل داخل المنشأة',
   'تقارير رقمية قابلة للقراءة آليًا','تكامل الأنظمة الفرعية']},
]

s1 = [
 {'type':'p','t':'نظام المعلومات المحاسبي هو الآلية التي تُجمع بها المعاملات وتُسجل وتُعالج وتُبلغ. ومكوناته خمسة: الأشخاص، والإجراءات، والبيانات، والبرمجيات، والبنية التقنية. والفكرة التي يخطئ فيها كثيرون أن النظام برنامج فقط؛ البرنامج بلا إجراءات مكتوبة وأشخاص مدربين وبيانات نظيفة هو أداة تُسرّع الخطأ لا أكثر.'},
 {'type':'p','t':'ونظام تخطيط موارد المؤسسة هو الجيل الذي يجمع هذه المكونات في قاعدة بيانات واحدة تشترك فيها الوحدات: المشتريات والمخازن والإنتاج والمبيعات والحسابات. وأثره الجوهري ليس السرعة بل وحدة المعلومة: تُسجل المعاملة مرة واحدة فيرى كل مستخدم النتيجة نفسها، وينتهي الاختلاف بين تقرير المخازن وتقرير المحاسبة، وهو الاختلاف الذي كان يُستهلك في التسويات الشهرية.'},
 {'type':'p','t':'والثمن أن النظام الموحد يجعل الخطأ الواحد ينتشر بسرعة الانتشار نفسها: قيد خاطئ في المخزون يظهر في تكلفة المبيعات وفي هامش المنتج وفي تقرير الأداء قبل أن يكتشفه أحد. ولهذا يزيد النظام الموحد الحاجة إلى الضوابط لا يقللها، لأن سرعة انتشار الخطأ صارت أعلى من سرعة اكتشافه اليدوي.'},
 {'type':'note','t':'القاعدة الحاكمة: لا يُشترى نظام لتسريع عملية سيئة التصميم. إعادة هندسة العملية تسبق اختيار البرنامج، وإلا صُبّت البيروقراطية القديمة في برنامج جديد وصارت أسرع وأصعب في التغيير.'},
]

s2 = [
 {'type':'h','t':'١) مكونات نظام المعلومات المحاسبي ودورات المعاملات'},
 {'type':'p','t':'النظام يُصمم على دورات: دورة الإيراد من الطلب إلى التحصيل، ودورة الشراء من الطلب إلى السداد، ودورة الإنتاج، ودورة الرواتب، ودورة الأستاذ العام والتقارير. وكل دورة تُلتقط فيها البيانات عند نقطة واحدة ثم تُستخدم في بقية المراحل، وهذا هو مبدأ التقاط البيانات مرة واحدة الذي يوفّر إعادة الإدخال ويمنع اختلاف النسخ.'},
 {'type':'p','t':'ويفصل النظام بين دفتر الأستاذ العام الذي يحمل الأرصدة الإجمالية، والدفاتر المساعدة التي تحمل تفاصيل العملاء والموردين والأصول والمخزون. ويُحكم هذا الفصل بالمطابقة الدورية بين الدفتر المساعد والأرصدة الاجمالية، وهي مطابقة كانت تُنجز شهريًا يدويًا وتُنجز الآن آليًا أو مستمرًا، لكن مبدأ التحقق نفسه لم يسقط.'},
 {'type':'h','t':'٢) ما يفعله نظام تخطيط موارد المؤسسة'},
 {'type':'p','t':'الوحدات المترابطة على قاعدة واحدة تُغيّر أربعة أشياء: التوقيت، إذ ينتقل الترحيل من دفعات نهاية الشهر إلى الفور، والمعلومة، إذ تصبح واحدة لكل المستخدمين، والعملية، إذ تُدمج خطوات كانت منفصلة، والرقابة، إذ تنتقل من الورق إلى الإعداد داخل النظام. والنتيجة العملية أن الإقفال الشهري يقصر، وأن المخزون يُرى في لحظته، وأن تكلفة المنتج تُحسب من بيانات فعلية لا من تقديرات مؤجلة.'},
 {'type':'p','t':'والخطر المقابل هو التخصيص المفرط: كل تعديل على البرنامج القياسي يجعله أبعد عن التحديثات القادمة وأغلى في الصيانة، ويصعب الترقية. والقاعدة أن يُخصّص ما يمثل ميزة تنافسية أو التزامًا نظاميًا، ويُكيّف ما دونه بتغيير الإجراء لا بتغيير الكود.'},
 {'type':'h','t':'٣) التنفيذ ومخاطره'},
 {'type':'p','t':'التنفيذ يمر بمراحل: تحديد النطاق، وإعادة هندسة الإجراءات، واختيار النظام، وتهيئته، وترحيل البيانات، والاختبار، والتدريب، ثم الانتقال. والانتقال إما دفعة واحدة في تاريخ محدد، وإما على مراحل بالوحدة أو بالموقع. الأول أسرع وأخطر، لأن كل الأخطاء تظهر معًا؛ والثاني أبطأ وأكثر أمانًا لكنه يُبقي تكاملًا مؤقتًا بين نظامين، وهو مصدر أخطاء خاص به.'},
 {'type':'p','t':'وترحيل البيانات هو أكثر نقطة تفشل: أرصدة افتتاحية غير مطابقة، وملفات عملاء مكررة، وأكواد أصناف متعارضة، وأرصدة مخزون لا تساوي الواقع. والضابط هو مطابقة ثلاثية قبل بدء التشغيل: عدد السجلات، ومجموع الأرصدة، وعينة يدوية من المعاملات. ولا يُقبل الترحيل لأن النظام «قبله»، بل لأن الأرقام طابقت.'},
 {'type':'p','t':'ومخاطر أخرى: الاعتماد على مورد واحد في التغيير والدعم، ونقص المستخدمين القادرين على فهم إعدادات النظام، وفقدان المعرفة عند رحيل فريق التنفيذ. ولهذا يُوثق الإعداد، ويُدرب أكثر من شخص على كل وظيفة حرجة، ويُحفظ عقد يحدد مستوى الخدمة وحق المنشأة في بياناتها.'},
 {'type':'h','t':'٤) الرقابة داخل النظام'},
 {'type':'p','t':'في نظام متكامل تنتقل الرقابة من المستند الورقي إلى الإعداد: من يستطيع ترحيل قيد، ومن يستطيع تعديل سعر، ومن يستطيع إلغاء فاتورة، ومن يعتمد أمر شراء فوق حد معين. وتُبنى هذه الحدود في الأدوار ومسارات التصريح، ويُسجل كل تغيير في سجل تدقيق لا يُحذف.'},
 {'type':'p','t':'وفصل المهام يبقى المبدأ نفسه لكنه يُنفذ داخل النظام: لا يستطيع من يُدخل المورد أن يعتمد الدفع، ولا من يعالج المرتجع أن يُصدر الإشعار الدائن بلا اعتماد. ويُختبر الفصل بمراجعة مصفوفة الأدوار لا بمراجعة الوصف الوظيفي، لأن الصلاحية الفعلية قد تكون أوسع من الوظيفة المكتوبة.'},
 {'type':'p','t':'والرقابة المستمرة هي إضافة النظام المتكامل: قواعد تُفحص عند كل معاملة أو يوميًا، كفاتورة بلا أمر شراء، أو سعر يختلف عن قائمة الأسعار، أو دفعة لمورد غير معتمد. وهي أرخص من الفحص الدوري وأسرع في الكشف، لكنها لا تكشف ما لم تُكتب له قاعدة.'},
 {'type':'h','t':'٥) التكامل الإلكتروني والتقارير'},
 {'type':'p','t':'التكامل يشمل تبادل أوامر الشراء والفواتير إلكترونيًا مع الموردين، والبيع عبر قنوات إلكترونية، وربط نقاط البيع بالمخزون. وأهم ضوابطه: التحقق من هوية المرسل، وسلامة الرسالة، ومنع التكرار، ومطابقة ما وصل بما طُلب. والرسالة الإلكترونية الصحيحة ليست حجة على وجود معاملة حقيقية بلا هذه الضوابط.'},
 {'type':'p','t':'والسحابة مقابل داخل المنشأة قرار يوازن الكلفة والمرونة والرقابة: السحابة تخفض الاستثمار الأولي وتنقل العبء التقني، لكنها تنقل جزءًا من الرقابة إلى المزود وتجعل الوصول مشروطًا بالشبكة والعقد. والقرار يُبنى على حساسية البيانات، ومتطلبات الإقامة النظامية، وقدرة المنشأة على إدارة الإعدادات، لا على السعر الاشتراكي وحده.'},
]

s3 = [
 {'type':'p','t':'أثر النظام على القوائم يظهر في التوقيت والدقة: ترحيل فوري يعني أرصدة لحظية، وإقفالًا أسرع، وتكلفة مبيعات مبنية على بيانات فعلية. وفي المقابل، رقابة أضعف على الإعداد تعني أن الرقم نفسه قابل للتغيير بلا أثر مستندي، وهنا يصبح سجل التدقيق هو الدليل الأساسي لا المستند الورقي.'},
 {'type':'p','t':'وفي الإفصاح، يهم ذكر أي تغيير جوهري في النظام أو في سياسة الاعتراف المرتبط به، وأثر أي تعطل جوهري، والالتزامات التعاقدية مع مزود الخدمة السحابية. ويُفصح عن المعاملات مع الأطراف ذات العلاقة التي قد تمر في النظام بلا رقابة كافية إذا كانت الصلاحيات واسعة.'},
 {'type':'p','t':'وفي التطبيق الإداري، تُقاس فائدة النظام بأرقام لا بشعور: أيام الإقفال الشهري، ونسبة القيود اليدوية من الإجمالي، وعدد التسويات المفتوحة، ونسبة المعاملات التي تحتاج تصحيحًا، وعدد التقارير التي تُعد يدويًا خارج النظام. والنظام الذي يستمر في إنتاج تقارير موازية في ملفات جداول يعني أن الثقة فيه لم تتحقق بعد.'},
 {'type':'p','t':'ويُحذر من مؤشر شائع: عدد الوحدات المنفذة. نظام بـ١٢ وحدة لا يعمل تكاملها الحقيقي أسوأ من نظام بـ٥ وحدات مترابطة فعلًا، لأن التكامل هو الفائدة لا عدد الشاشات.'},
]

s4 = [
 {'type':'h','t':'المثال ١: جدوى مشروع نظام'},
 {'type':'p','t':'تكلفة التنفيذ لمرة واحدة: ترخيص ١٬٢٠٠٬٠٠٠، وتنفيذ ٨٠٠٬٠٠٠، وتدريب ٢٠٠٬٠٠٠. والتكلفة السنوية للصيانة ١٨٠٬٠٠٠. والفوائد السنوية المتوقعة: خفض المخزون ٦٠٠٬٠٠٠، وتوفير عمالة ٣٠٠٬٠٠٠، وتقليل خسائر المخزون ١٢٠٬٠٠٠.'},
 {'type':'calc','title':'الاستثمار والعائد','lines':[
   ['الاستثمار الأولي = ١٬٢٠٠٬٠٠٠ + ٨٠٠٬٠٠٠ + ٢٠٠٬٠٠٠','٢٬٢٠٠٬٠٠٠'],
   ['الفوائد السنوية = ٦٠٠٬٠٠٠ + ٣٠٠٬٠٠٠ + ١٢٠٬٠٠٠','١٬٠٢٠٬٠٠٠'],
   ['صافي الفائدة السنوي = ١٬٠٢٠٬٠٠٠ − ١٨٠٬٠٠٠','٨٤٠٬٠٠٠'],
   ['فترة الاسترداد = ٢٬٢٠٠٬٠٠٠ ÷ ٨٤٠٬٠٠٠','٢٫٦ سنة']]},
 {'type':'p','t':'فترة الاسترداد أقل من ثلاث سنوات، والقرار يبدو مقبولًا. لكن الحساب يجب أن يشمل ما لا يظهر في الجدول: تكلفة تعطل أثناء الانتقال، وانخفاض الإنتاجية في أشهر التعلم، وتكلفة إعادة العمل بعد الترحيل. وهذه غالبًا ٢٠–٣٠٪ من التكلفة المعلنة، وإغفالها هو سبب فشل كثير من حالات الجدوى.'},
 {'type':'h','t':'المثال ٢: مطابقة الترحيل'},
 {'type':'p','t':'قبل التشغيل تُرحّل أرصدة العملاء. رصيد الدفتر القديم ٤٬٥٠٠٬٠٠٠ لـ١٢٠٠ عميل، والملف المُرحّل يحمل ٤٬٤٨٠٬٠٠٠ لـ١٢١٣ عميلًا.'},
 {'type':'calc','title':'المطابقة الثلاثية','lines':[
   ['فرق الأرصدة = ٤٬٥٠٠٬٠٠٠ − ٤٬٤٨٠٬٠٠٠','٢٠٬٠٠٠ ناقص'],
   ['فرق عدد السجلات = ١٢١٣ − ١٢٠٠','١٣ سجلًا زائدًا'],
   ['فرق متوسط الرصيد للعميل','٣٬٧٥٠ مقابل ٣٬٦٩٢'],
   ['القرار','لا تشغيل قبل تفسير الفرقين']]},
 {'type':'p','t':'الفرقان ليسا خطأً صغيرًا يمكن تجاوزه: ١٣ سجلًا زائدًا تعني عملاء مكررين أو أكوادًا مزدوجة ستُنتج فواتير مزدوجة لاحقًا، و٢٠٬٠٠٠ ناقصة تعني رصيدًا غير مُرحّل. والقاعدة أن الترحيل يُقبل بالمطابقة لا بالثقة، وأن كل فرق يُفسر قبل بدء التشغيل لا بعده.'},
 {'type':'h','t':'المثال ٣: تكلفة التخصيص'},
 {'type':'p','t':'تخصيص إضافي مطلوب: ٤٠٠ ساعة تطوير بمعدل ٢٥٠ للساعة، ويؤخر الترقية القادمة سنة، ويزيد تكلفة الصيانة السنوية ٤٥٬٠٠٠.'},
 {'type':'calc','title':'التكلفة الحقيقية','lines':[
   ['تكلفة التطوير = ٤٠٠ × ٢٥٠','١٠٠٬٠٠٠'],
   ['تكلفة الصيانة الإضافية على ٥ سنوات = ٤٥٬٠٠٠ × ٥','٢٢٥٬٠٠٠'],
   ['تكلفة تأجيل الترقية (دعم وإصلاحات يدوية)','٨٠٬٠٠٠'],
   ['الإجمالي على ٥ سنوات','٤٠٥٬٠٠٠']]},
 {'type':'p','t':'التخصيص الذي بدا ١٠٠٬٠٠٠ صار ٤٠٥٬٠٠٠ على خمس سنوات، قبل حساب مخاطرة تعطل الترقية. ولهذا يُقاس كل طلب تخصيص بتكلفته الكاملة على عمر النظام لا بتكلفة ساعات التطوير وحدها.'},
]

s5 = [
 {'type':'ul','items':[
  'نظام المعلومات المحاسبي خمسة مكونات: أشخاص وإجراءات وبيانات وبرمجيات وبنية.',
  'التصميم يقوم على دورات المعاملات لا على قائمة حسابات.',
  'دفتر أستاذ عام للأرصدة ودفاتر مساعدة للتفاصيل، والمطابقة بينهما.',
  'قاعدة بيانات واحدة تعني معلومة واحدة للحقيقة، وانتشارًا أسرع للخطأ.',
  'إعادة هندسة العملية تسبق اختيار البرنامج.',
  'التخصيص المفرط يبعد النظام عن التحديثات ويرفع كلفته على عمره.',
  'الترحيل يُقبل بمطابقة السجلات والأرصدة والعينة، لا بقبول النظام.',
  'الرقابة تنتقل إلى الإعداد والأدوار ومسارات التصريح وسجل التدقيق.',
  'فصل المهام يُختبر بمصفوفة الأدوار لا بالوصف الوظيفي.',
  'السحابة تنقل جزءًا من الرقابة إلى المزود، والقرار يوازن الحساسية والعقد.'],
 },
 {'type':'note','t':'خطأ شائع: شراء نظام لحل مشكلة إجرائية. النظام لا يُصلح عملية بلا مالك ولا حدود تصريح واضحة؛ ينفذها أسرع. والصواب: رسم العملية أولًا، ثم تحديد ما يحتاج نظامًا وما يحتاج قرارًا إداريًا.'},
 {'type':'note','t':'خطأ شائع آخر: اعتبار التكامل حاصلًا بمجرد تشغيل الوحدات. التكامل يُختبر بمعاملة تعبر الوحدات كاملة وتنتهي بقيد صحيح، وإلا فهو شاشات منفصلة على قاعدة واحدة.'},
]

ar['summary'] = [
 {'type':'ul','items':[
  'النظام المحاسبي مكونات متكاملة لا برنامج فقط.',
  'دورات المعاملات هي وحدة التصميم، والبيانات تُلتقط مرة واحدة.',
  'نظام تخطيط الموارد يجمع الوحدات على قاعدة واحدة بترحيل فوري.',
  'الفائدة وحدة المعلومة، والخطر سرعة انتشار الخطأ.',
  'التنفيذ يبدأ بإعادة هندسة الإجراءات وينتهي بانتقال مختبَر.',
  'ترحيل البيانات أخطر مرحلة، ويُقبل بالمطابقة الثلاثية.',
  'الرقابة تنتقل إلى الإعداد والأدوار ومسارات التصريح وسجل التدقيق.',
  'التخصيص يرفع الكلفة على عمر النظام ويؤخر التحديثات.',
  'السحابة قرار يوازن الكلفة والرقابة وحساسية البيانات.'],
 },
 {'type':'p','t':'الخلاصة: أعد هندسة العملية قبل الشراء، وقلّل التخصيص، وطابق الترحيل، وابنِ الرقابة في الإعداد، واختبر التكامل بمعاملة تعبر الوحدات كاملة.'},
]

ar['formulas'] = [
 {'n':'فترة الاسترداد','f':'الاستثمار الأولي ÷ صافي الفائدة السنوي','note':'تُقارن بحد المنشأة'},
 {'n':'صافي الفائدة السنوي','f':'الفوائد − تكلفة الصيانة والتشغيل','note':'بعد كل التكاليف الجارية'},
 {'n':'التكلفة الكلية للملكية','f':'ترخيص + تنفيذ + تدريب + صيانة × سنوات + تخصيص','note':'على عمر النظام'},
 {'n':'تكلفة التخصيص','f':'ساعات التطوير × المعدل + أثر الصيانة والتأخير','note':'تُحسب على ٥ سنوات'},
 {'n':'فرق الترحيل','f':'رصيد الدفتر القديم − رصيد الملف المُرحّل','note':'يُفسر قبل التشغيل'},
 {'n':'نسبة القيود اليدوية','f':'القيود اليدوية ÷ إجمالي القيود','note':'مؤشر ضعف التكامل'},
 {'n':'أيام الإقفال','f':'تاريخ اعتماد القوائم − تاريخ نهاية الفترة','note':'مؤشر كفاءة النظام'},
]

ar['mcq'] = [
 {'q':'ما الذي يجعل نظام تخطيط موارد المؤسسة مختلفًا جوهريًا عن الأنظمة المنفصلة؟','opts':['قاعدة بيانات واحدة ومعلومة واحدة للحقيقة','سرعة الشاشات','عدد التقارير','استخدامه للحوسبة السحابية'],'a':0,'why':'القاعدة الواحدة تُنهي اختلاف النسخ وتجعل المعلومة واحدة لكل المستخدمين.'},
 {'q':'استثمار أولي ٢٬٢٠٠٬٠٠٠ وصافي فائدة سنوي ٨٤٠٬٠٠٠. ما فترة الاسترداد؟','opts':['٢٫٦ سنة','١٫٦ سنة','٣٫٦ سنة','٤ سنوات'],'a':0,'why':'٢٬٢٠٠٬٠٠٠ ÷ ٨٤٠٬٠٠٠ = ٢٫٦ سنة تقريبًا.'},
 {'q':'ما أخطر مرحلة في تنفيذ النظام؟','opts':['ترحيل البيانات ومطابقتها','اختيار المورد','تدريب المستخدمين','إعداد التقارير'],'a':0,'why':'الأرصدة الافتتاحية والمكررة والأكواد المتعارضة تُنتج أخطاءً تستمر بعد التشغيل.'},
 {'q':'لماذا يُقلل التخصيص المفرط من قيمة النظام؟','opts':['لأنه يبعده عن التحديثات ويرفع كلفته على عمره','لأنه يبطئ الشبكة','لأنه يمنع الترحيل','لأنه يلغي سجل التدقيق'],'a':0,'why':'كل تعديل يجعل الترقية أصعب وأغلى ويضيف صيانة دائمة.'},
 {'q':'كيف تُختبر سلامة فصل المهام في نظام متكامل؟','opts':['بمراجعة مصفوفة الأدوار والصلاحيات الفعلية','بالوصف الوظيفي للموظف','بعدد المستخدمين','بتوقيع المدير على السياسة'],'a':0,'why':'الصلاحية الفعلية قد تكون أوسع من الوظيفة المكتوبة، فتُختبر المصفوفة.'},
 {'q':'ما أول خطوة قبل اختيار نظام جديد؟','opts':['إعادة هندسة الإجراءات وتحديد المتطلبات','توقيع عقد الترخيص','ترحيل البيانات','تدريب المستخدمين'],'a':0,'why':'النظام ينفذ العملية القائمة؛ فإن كانت سيئة صُبّت البيروقراطية في برنامج أسرع.'},
 {'q':'رصيد الدفتر القديم ٤٬٥٠٠٬٠٠٠ والملف المُرحّل ٤٬٤٨٠٬٠٠٠. ما القرار الصحيح؟','opts':['عدم التشغيل قبل تفسير فرق ٢٠٬٠٠٠','التشغيل لأن الفرق صغير','تسوية الفرق في حساب آخر','تجاهل الفرق لأنه تقريب'],'a':0,'why':'كل فرق في الترحيل يُفسر قبل التشغيل، لأن أثره يستمر في الأرصدة.'},
 {'q':'ما ميزة السحابة الرئيسية مقابل نظام داخل المنشأة؟','opts':['خفض الاستثمار الأولي ونقل العبء التقني','إلغاء الحاجة إلى الضوابط','زيادة سيطرة المنشأة على الإعدادات','إلغاء الحاجة إلى التدريب'],'a':0,'why':'السحابة تخفض الاستثمار الأولي، لكنها تنقل جزءًا من الرقابة إلى المزود.'},
]

ar['essay'] = [
 {'q':'اشرح مكونات نظام المعلومات المحاسبي، ودور دورات المعاملات في تصميمه.','a':[
   'المكونات خمسة: الأشخاص والإجراءات والبيانات والبرمجيات والبنية التقنية، والنظام برنامج بلا إجراءات وأشخاص وبيانات نظيفة لا يعمل.',
   'التصميم يقوم على دورات المعاملات: الإيراد والشراء والإنتاج والرواتب والأستاذ العام.',
   'في كل دورة تُلتقط البيانات مرة واحدة وتُستخدم في المراحل التالية، فتقل إعادة الإدخال وتنتفي اختلاف النسخ.',
   'دفتر الأستاذ العام يحمل الأرصدة الإجمالية والدفاتر المساعدة التفاصيل، ويُحكم الفصل بالمطابقة الدورية.']},
 {'q':'ما مخاطر تنفيذ نظام تخطيط موارد المؤسسة وكيف تُدار؟','a':[
   'مخاطر النطاق والتخصيص المفرط الذي يرفع الكلفة على عمر النظام ويؤخر التحديثات.',
   'مخاطر الترحيل: أرصدة غير مطابقة وسجلات مكررة وأكواد متعارضة، وتُدار بمطابقة السجلات والأرصدة والعينة قبل التشغيل.',
   'مخاطر الانتقال: دفعة واحدة تُظهر كل الأخطاء معًا، وعلى مراحل تُبقي تكاملًا مؤقتًا بين نظامين.',
   'مخاطر الاعتماد على مورد واحد وفقدان المعرفة، وتُدار بتوثيق الإعداد وتدريب أكثر من شخص وعقد يحدد مستوى الخدمة وحق المنشأة في بياناتها.']},
 {'q':'كيف تنتقل الرقابة من الورق إلى الإعداد في نظام متكامل، وكيف تُختبر؟','a':[
   'الحدود تُبنى في الأدوار ومسارات التصريح: من يرحّل قيدًا، ومن يعدل سعرًا، ومن يعتمد أمر شراء فوق حد.',
   'فصل المهام يبقى المبدأ نفسه ويُنفذ داخل النظام: من يُدخل المورد لا يعتمد الدفع، ومن يعالج المرتجع لا يُصدر الإشعار الدائن.',
   'سجل تدقيق لا يُحذف يسجل كل تغيير، والرقابة المستمرة تفحص قواعد مثل فاتورة بلا أمر شراء أو سعر يخالف القائمة.',
   'تُختبر بمراجعة مصفوفة الأدوار الفعلية، وبمحاولة تنفيذ معاملة متعارضة، وبفحص سجل التدقيق لعينة من التغييرات.']},
]

en = {}
en['title'] = 'Accounting Information Systems and ERP'
en['sub'] = 'Part 1 · Section F — the components of an accounting information system and transaction cycles, what an ERP system changes in data and control, implementation and migration risk, cloud, electronic integration and digital reporting, with a numeric business case.'

en['tree'] = [
 {'t':'The accounting information system','kids':['People, procedures, data, software, infrastructure','Transaction cycles are the design unit','General and subsidiary ledgers','Capture data once']},
 {'t':'ERP','kids':['One database and integrated modules','Immediate posting instead of batches','One version of the truth','Benefit and the limit on customisation']},
 {'t':'Implementation','kids':['Reengineer the process before coding','Migrate data and reconcile it','Test and train, then cut over','Vendor dependence and key-user risk']},
 {'t':'Control in the system','kids':['Controls configured, not papered','Segregation of duties inside the system','Automated approval paths and audit logs','Continuous control over transactions']},
 {'t':'Integration and reporting','kids':['E-commerce and electronic data interchange','Cloud against on-premise','Machine-readable digital reporting','Integration of subsystems']},
]

e1 = [
 {'type':'p','t':'An accounting information system is the mechanism by which transactions are captured, recorded, processed and reported. Its components are five: people, procedures, data, software and infrastructure. The idea many get wrong is that the system is only software; software without written procedures, trained people and clean data is a tool that speeds up error and nothing more.'},
 {'type':'p','t':'An ERP system is the generation that brings those components into one database shared by modules: purchasing, inventory, production, sales and accounts. Its essential effect is not speed but a single version of the information: a transaction is recorded once and every user sees the same result, ending the difference between the stock report and the accounting report that used to consume the monthly reconciliations.'},
 {'type':'p','t':'The price is that a unified system spreads a single error as fast as it spreads information: a wrong inventory entry shows in cost of sales, in the product margin and in the performance report before anyone finds it. A unified system therefore increases the need for controls rather than reducing it, because the speed of propagation is now higher than the speed of manual detection.'},
 {'type':'note','t':'The governing rule: do not buy a system to speed up a badly designed process. Reengineering comes before software selection, or the old bureaucracy is poured into a new program and becomes faster and harder to change.'},
]

e2 = [
 {'type':'h','t':'1) Components and transaction cycles'},
 {'type':'p','t':'The system is designed around cycles: the revenue cycle from order to collection, the purchasing cycle from requisition to payment, the production cycle, the payroll cycle, and the general ledger and reporting cycle. In each cycle data is captured at one point and used through the remaining stages, which is the capture-once principle that removes re-entry and prevents differing versions.'},
 {'type':'p','t':'The system separates the general ledger holding summary balances from subsidiary ledgers holding customer, supplier, asset and inventory detail. The separation is governed by periodic reconciliation between the subsidiary ledger and the control balance, a reconciliation once done monthly by hand and now done automatically or continuously, but the verification principle has not gone away.'},
 {'type':'h','t':'2) What an ERP system changes'},
 {'type':'p','t':'Integrated modules on one database change four things: timing, as posting moves from month-end batches to immediate; information, as it becomes one version for all users; process, as steps once separate are merged; and control, which moves from paper to configuration. The practical result is a shorter close, inventory visible in the moment, and product cost computed from actual data rather than deferred estimates.'},
 {'type':'p','t':'The matching risk is excessive customisation: every change to standard software moves it further from future updates, raises maintenance cost and complicates upgrades. The rule is to customise what is a competitive advantage or a statutory requirement, and to adapt everything else by changing the procedure rather than the code.'},
 {'type':'h','t':'3) Implementation and its risks'},
 {'type':'p','t':'Implementation runs through scoping, process reengineering, selection, configuration, data migration, testing, training, then cutover. Cutover is either a single date, or phased by module or site. The first is faster and riskier because all errors appear together; the second is slower and safer but keeps a temporary integration between two systems, itself a source of error.'},
 {'type':'p','t':'Data migration is the point that fails most: opening balances that do not agree, duplicated customer files, conflicting item codes, and inventory balances that do not match reality. The control is a three-way reconciliation before go-live: record counts, balance totals, and a manual sample of transactions. Migration is accepted because the numbers agree, not because the system accepted the file.'},
 {'type':'p','t':'Other risks: dependence on a single vendor for change and support, too few users who understand the configuration, and lost knowledge when the implementation team leaves. Configuration is therefore documented, more than one person is trained on every critical function, and the contract sets a service level and the entity\'s right to its own data.'},
 {'type':'h','t':'4) Control inside the system'},
 {'type':'p','t':'In an integrated system control moves from the paper document to the setting: who can post an entry, who can change a price, who can cancel an invoice, who approves a purchase order above a limit. These limits are built into roles and approval paths, and every change is written to an audit log that cannot be deleted.'},
 {'type':'p','t':'Segregation of duties keeps the same principle but is enforced inside the system: whoever enters a supplier cannot approve the payment, and whoever handles a return cannot issue the credit note without approval. It is tested by reviewing the role matrix, not the job description, because actual access may be wider than the written role.'},
 {'type':'p','t':'Continuous control is the addition an integrated system makes possible: rules checked at every transaction or daily, such as an invoice without a purchase order, a price differing from the price list, or a payment to an unapproved supplier. It is cheaper than periodic inspection and faster to detect, but it never finds what no rule was written for.'},
 {'type':'h','t':'5) Electronic integration and reporting'},
 {'type':'p','t':'Integration covers electronic purchase orders and invoices with suppliers, sales through electronic channels, and point-of-sale links to inventory. Its key controls: verify the sender\'s identity, the integrity of the message, prevention of duplicates, and matching what arrived to what was ordered. A valid electronic message is not proof of a real transaction without those controls.'},
 {'type':'p','t':'Cloud against on-premise balances cost, flexibility and control: the cloud lowers the initial investment and moves the technical burden, but it moves part of control to the provider and makes access conditional on the network and the contract. The decision rests on data sensitivity, statutory residence requirements and the entity\'s ability to manage configuration, not on the subscription price alone.'},
]

e3 = [
 {'type':'p','t':'The effect on the statements shows in timing and accuracy: immediate posting means live balances, a faster close, and cost of sales built on actual data. Conversely, weaker control over configuration means the number itself can change without documentary trace, and here the audit log becomes the primary evidence rather than the paper document.'},
 {'type':'p','t':'On disclosure, a material change in the system or in a recognition policy tied to it matters, as does the effect of any material outage and the contractual obligations to a cloud provider. Related-party transactions that could pass through the system with insufficient control where access is broad are also disclosed.'},
 {'type':'p','t':'In management use, the value of a system is measured in numbers rather than feelings: days to close, the share of manual entries in the total, open reconciliations, the share of transactions needing correction, and the number of reports still built by hand outside the system. A system that still produces parallel reports in spreadsheets means trust in it has not yet been achieved.'},
 {'type':'p','t':'One common measure misleads: the number of modules implemented. A system with twelve modules whose integration does not really work is worse than one with five that genuinely connect, because integration is the benefit, not the count of screens.'},
]

e4 = [
 {'type':'h','t':'Example 1: the business case'},
 {'type':'p','t':'One-off cost: licence 1,200,000, implementation 800,000, training 200,000. Annual maintenance 180,000. Expected annual benefits: inventory reduction 600,000, labour saving 300,000, shrinkage reduction 120,000.'},
 {'type':'calc','title':'Investment and return','lines':[
   ['Initial investment = 1,200,000 + 800,000 + 200,000','2,200,000'],
   ['Annual benefits = 600,000 + 300,000 + 120,000','1,020,000'],
   ['Net annual benefit = 1,020,000 − 180,000','840,000'],
   ['Payback = 2,200,000 ÷ 840,000','2.6 years']]},
 {'type':'p','t':'Payback under three years looks acceptable, but the calculation must include what the table does not show: outage cost during cutover, productivity loss in the learning months, and rework after migration. These are often 20 to 30% of the stated cost, and omitting them is why many business cases fail.'},
 {'type':'h','t':'Example 2: migration reconciliation'},
 {'type':'p','t':'Before go-live the customer balances are migrated. The old ledger shows 4,500,000 across 1,200 customers, and the migrated file shows 4,480,000 across 1,213 customers.'},
 {'type':'calc','title':'Three-way reconciliation','lines':[
   ['Balance difference = 4,500,000 − 4,480,000','20,000 short'],
   ['Record difference = 1,213 − 1,200','13 records extra'],
   ['Average balance per customer','3,750 against 3,692'],
   ['Decision','No go-live until both differences are explained']]},
 {'type':'p','t':'Neither difference is a small error to be waived: 13 extra records mean duplicate customers or doubled codes that will produce duplicate invoices later, and 20,000 short means a balance that never migrated. The rule is that migration is accepted by reconciliation, not by confidence, and every difference is explained before go-live, not after.'},
 {'type':'h','t':'Example 3: the cost of customisation'},
 {'type':'p','t':'An extra customisation needs 400 development hours at 250 an hour, delays the next upgrade by a year, and adds 45,000 to annual maintenance.'},
 {'type':'calc','title':'The real cost','lines':[
   ['Development cost = 400 × 250','100,000'],
   ['Extra maintenance over five years = 45,000 × 5','225,000'],
   ['Cost of the delayed upgrade in support and manual fixes','80,000'],
   ['Five-year total','405,000']]},
 {'type':'p','t':'A customisation that looked like 100,000 becomes 405,000 over five years, before counting the risk of a blocked upgrade. Every customisation request is therefore priced over the life of the system, not by its development hours alone.'},
]

e5 = [
 {'type':'ul','items':[
  'The accounting information system has five components: people, procedures, data, software, infrastructure.',
  'Design follows transaction cycles, not a chart of accounts.',
  'A general ledger for balances and subsidiary ledgers for detail, reconciled.',
  'One database means one version of the truth and faster spread of error.',
  'Process reengineering comes before software selection.',
  'Excessive customisation distances the system from updates and raises lifetime cost.',
  'Migration is accepted by record, balance and sample matching, not by the system accepting it.',
  'Control moves to configuration, roles, approval paths and the audit log.',
  'Segregation of duties is tested on the role matrix, not the job description.',
  'The cloud moves part of control to the provider, and the decision balances sensitivity and contract.'],
 },
 {'type':'note','t':'Common mistake: buying a system to solve a procedural problem. A system does not fix a process with no owner and no clear approval limits; it executes it faster. Draw the process first, then decide what needs software and what needs a management decision.'},
 {'type':'note','t':'Another common mistake: assuming integration exists once modules are live. Integration is tested by a single transaction crossing all modules and ending in a correct entry; otherwise they are separate screens on one database.'},
]

en['summary'] = [
 {'type':'ul','items':[
  'An accounting information system is integrated components, not software alone.',
  'Transaction cycles are the design unit, and data is captured once.',
  'ERP puts modules on one database with immediate posting.',
  'The benefit is one version of the truth; the risk is faster spread of error.',
  'Implementation starts with process reengineering and ends with a tested cutover.',
  'Data migration is the riskiest stage and is accepted by three-way reconciliation.',
  'Control moves into configuration, roles, approval paths and the audit log.',
  'Customisation raises lifetime cost and delays upgrades.',
  'Cloud is a decision balancing cost, control and data sensitivity.'],
 },
 {'type':'p','t':'The conclusion: reengineer before buying, customise little, reconcile the migration, build control into configuration, and test integration with a transaction that crosses every module.'},
]

en['formulas'] = [
 {'n':'Payback period','f':'Initial investment ÷ net annual benefit','note':'Compared with the entity threshold'},
 {'n':'Net annual benefit','f':'Benefits − maintenance and running cost','note':'After all recurring costs'},
 {'n':'Total cost of ownership','f':'Licence + implementation + training + maintenance × years + customisation','note':'Over the system life'},
 {'n':'Customisation cost','f':'Development hours × rate + maintenance and delay effects','note':'Computed over five years'},
 {'n':'Migration difference','f':'Old ledger balance − migrated file balance','note':'Explained before go-live'},
 {'n':'Manual entry share','f':'Manual entries ÷ total entries','note':'Indicator of weak integration'},
 {'n':'Days to close','f':'Statement approval date − period end date','note':'System efficiency indicator'},
]

en['mcq'] = [
 {'q':'What makes an ERP fundamentally different from separate systems?','opts':['One database and one version of the truth','Screen speed','The number of reports','Use of cloud computing'],'a':0,'why':'A single database ends differing versions and gives every user the same information.'},
 {'q':'Initial investment 2,200,000 and net annual benefit 840,000. What is the payback period?','opts':['2.6 years','1.6 years','3.6 years','4 years'],'a':0,'why':'2,200,000 ÷ 840,000 = approximately 2.6 years.'},
 {'q':'Which implementation stage carries the greatest risk?','opts':['Data migration and reconciliation','Vendor selection','User training','Report configuration'],'a':0,'why':'Opening balances, duplicates and conflicting codes produce errors that persist after go-live.'},
 {'q':'Why does excessive customisation reduce the value of a system?','opts':['It distances the system from updates and raises lifetime cost','It slows the network','It blocks migration','It removes the audit log'],'a':0,'why':'Every change makes upgrading harder and costlier and adds permanent maintenance.'},
 {'q':'How is segregation of duties tested in an integrated system?','opts':['By reviewing the role and access matrix','By the employee job description','By the number of users','By the manager signing the policy'],'a':0,'why':'Actual access may be wider than the written role, so the matrix is what is tested.'},
 {'q':'What is the first step before selecting a new system?','opts':['Reengineer the process and define requirements','Sign the licence','Migrate the data','Train the users'],'a':0,'why':'A system executes the existing process; if that is poor, the bureaucracy is poured into faster software.'},
 {'q':'Old ledger balance 4,500,000 and migrated file 4,480,000. What is the right decision?','opts':['No go-live until the 20,000 difference is explained','Go live because the difference is small','Post the difference to another account','Ignore it as rounding'],'a':0,'why':'Every migration difference is explained before go-live because its effect persists in the balances.'},
 {'q':'What is the main advantage of the cloud over on-premise?','opts':['Lower initial investment and the technical burden moved','No controls are needed','Greater entity control over configuration','No training is needed'],'a':0,'why':'Cloud lowers the initial investment but moves part of control to the provider.'},
]

en['essay'] = [
 {'q':'Explain the components of an accounting information system and the role of transaction cycles in its design.','a':[
   'Five components: people, procedures, data, software and infrastructure; software without procedures, people and clean data does not work.',
   'Design follows transaction cycles: revenue, purchasing, production, payroll, and general ledger and reporting.',
   'In each cycle data is captured once and reused through later stages, reducing re-entry and eliminating differing versions.',
   'The general ledger holds summary balances and subsidiary ledgers the detail, with periodic reconciliation between them.']},
 {'q':'What are the risks of implementing an ERP system and how are they managed?','a':[
   'Scope and excessive customisation risk, which raises lifetime cost and delays upgrades.',
   'Migration risk: unmatched balances, duplicate records and conflicting codes, managed by reconciling records, balances and a sample before go-live.',
   'Cutover risk: a single date exposes all errors at once, while phasing keeps a temporary integration between two systems.',
   'Vendor dependence and lost knowledge, managed by documenting configuration, training more than one person, and a contract with service levels and the right to the data.']},
 {'q':'How does control move from paper to configuration in an integrated system, and how is it tested?','a':[
   'Limits are built into roles and approval paths: who posts an entry, changes a price, or approves a purchase order above a limit.',
   'Segregation of duties keeps the principle and is enforced in the system: the person entering a supplier cannot approve payment.',
   'An immutable audit log records every change, and continuous control checks rules such as an invoice without a purchase order.',
   'Testing covers the actual role matrix, an attempt to execute a conflicting transaction, and a sample of changes in the audit log.']},
]

data = {
 'slug':'p1-19',
 'crumb_ar':'الجزء الأول · القسم و · الموضوع ١٩',
 'crumb_en':'Part 1 · Section F · Topic 19',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p1-19.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
