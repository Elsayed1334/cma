# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'رقابة الأنظمة وأمن المعلومات'
ar['sub'] = 'الجزء الأول · القسم هـ — الضوابط العامة على تقنية المعلومات وضوابط التطبيقات، وإدارة الصلاحيات والتغيير والنسخ الاحتياطي، وتهديدات الأمن والاستجابة للحوادث، وخصوصية البيانات ومخاطر السحابة، مع أمثلة رقمية لزمن التعافي وجدوى الضوابط.'

ar['tree'] = [
 {'t':'لماذا رقابة الأنظمة','kids':[
   'الدفتر صار نظامًا لا ورقًا','رقابة على الإدخال والمعالجة والمخرج',
   'ضوابط عامة تحكم كل التطبيقات']},
 {'t':'الصلاحيات','kids':[
   'أقل صلاحية ممكنة','حسابات متميزة تحت رقابة خاصة',
   'مراجعة دورية وإلغاء عند ترك العمل','مصادقة متعددة العوامل']},
 {'t':'إدارة التغيير','kids':[
   'تصريح واختبار قبل الإنتاج','فصل المطوّر عن بيئة الإنتاج',
   'سجل تغييرات قابل للتدقيق']},
 {'t':'الاستمرارية والتعافي','kids':[
   'زمن التعافي المستهدف ونقطة التعافي','نسخ احتياطي منفصل وغير قابل للتعديل',
   'الاختبار هو ما يثبت وجود النسخة']},
 {'t':'الأمن والخصوصية','kids':[
   'التصيد والبرمجيات الخبيثة والابتزاز','التوعية والترقيع والتشفير والمراقبة',
   'تصنيف البيانات والإبلاغ عن الحوادث','مسؤولية مشتركة في السحابة']},
]

s1 = [
 {'type':'p','t':'الرقابة على الأنظمة هي الرقابة على المكان الذي تُسجل فيه المعاملات اليوم. لم يبق دفتر يدوي يُقارن بنسخة ثانية؛ بقي نظام واحد يحفظ القيود ويحسب الأرصدة ويصدر التقارير، فإذا كان الدخول إليه مفتوحًا أو التغيير فيه بلا تصريح، صار الدليل نفسه قابلًا للتلاعب. ولهذا لم تعد رقابة الأنظمة شأنًا تقنيًا يخص إدارة تقنية المعلومات، بل شأنًا محاسبيًا مباشرًا.'},
 {'type':'p','t':'الفكرة التي يقوم عليها الفصل: الرقابة تُقسم إلى طبقتين. ضوابط عامة تحكم البيئة كلها: من يدخل النظام، ومن يغيّره، وكيف يُحفظ ويُستعاد، وهذه إن ضعفت ضعفت كل ضوابط التطبيقات فوقها. وضوابط تطبيقية تحكم معاملة بعينها: إدخال صحيح، ومعالجة بقاعدة، ومخرج كامل. نظام بمئات الضوابط التطبيقية وبيئة صلاحيات مفتوحة ليس نظامًا مضبوطًا.'},
 {'type':'p','t':'وأمن المعلومات هو الوجه الآخر: حماية سرية البيانات وسلامتها وتوافرها. والثلاثة تُقاس: السرية بمن يستطيع الوصول، والسلامة بمن يستطيع التغيير وبأي تصريح، والتوافر بزمن التعافي الذي تتحمله العملية. والخلط الشائع أن الأمن يعني منع الاختراق فقط، والحقيقة أن أكبر الخسائر تأتي من توقف النظام لا من تسريب بياناته.'},
 {'type':'note','t':'القاعدة الحاكمة: كل ضابط على النظام يُختبر بثلاثة أسئلة: من يستطيع تغيير البيانات مباشرة؟ ومن يستطيع تغيير الإعداد أو الكود؟ وهل نستطيع استعادة البيانات إلى لحظة معلومة؟ الجواب عن الثلاثة هو حالة الرقابة الحقيقية، لا عدد الضوابط المسجلة.'},
]

s2 = [
 {'type':'h','t':'١) الضوابط العامة وضوابط التطبيقات'},
 {'type':'p','t':'الضوابط العامة على تقنية المعلومات تحكم كل التطبيقات معًا، وأهمها أربعة: إدارة الصلاحيات، وإدارة التغيير، وإدارة التشغيل والنسخ الاحتياطي، وفصل المهام داخل تقنية المعلومات. وضوابط التطبيقات تحكم دورة المعاملة في تطبيق معين: ضوابط الإدخال كالتحقق من الحقول والحدود والمطابقة مع مستند، وضوابط المعالجة كقواعد الحساب والترحيل والرقابة على عدم تكرار القيد، وضوابط المخرج كالتسوية والتوزيع المحدود والتقارير الاستثنائية.'},
 {'type':'p','t':'والعلاقة بينهما أن الضابط العام شرط للضابط التطبيقي: قاعدة آلية تمنع ترحيل قيد بلا مستند تفقد قيمتها إذا كان بإمكان موظف تعطيل القاعدة أو تعديل الكود. ولهذا يبدأ اختبار الرقابة على الأنظمة من الضوابط العامة، لأنها تحدد هل يمكن الاعتماد على الضوابط الآلية أصلًا.'},
 {'type':'h','t':'٢) إدارة الصلاحيات'},
 {'type':'p','t':'المبدأ هو أقل صلاحية لازمة للعمل، وتُمنح بالأدوار لا بالأشخاص، وتُراجع دوريًا لا مرة عند التعيين. والحسابات المتميزة التي تستطيع تعديل الإعدادات أو البيانات مباشرة تُعامل معاملة خاصة: عددها محدود، واستخدامها مسجل، وتُراجع معاملاتها. وإلغاء الصلاحية عند ترك العمل أو النقل هو أكثر نقطة تفشل فيها المنشآت عمليًا، لأن الحساب يبقى مفتوحًا بعد رحيل صاحبه.'},
 {'type':'p','t':'والمصادقة متعددة العوامل صارت الحد الأدنى للوصول عن بعد وللحسابات المتميزة، لأن كلمة المرور وحدها تُسرق بالتصيد أو بإعادة استخدامها. ومن الضوابط المكملة: قفل الحساب بعد محاولات فاشلة، وسياسة كلمات مرور، وتسجيل محاولات الدخول ومراجعة الفشل المتكرر.'},
 {'type':'h','t':'٣) إدارة التغيير'},
 {'type':'p','t':'كل تغيير في النظام أو الكود أو الإعداد يمر بأربع خطوات: طلب مبرر، وتصريح من مسؤول، واختبار في بيئة منفصلة، ثم نقل إلى الإنتاج. ويُحفظ سجل تغييرات يحدد من غيّر وماذا ومتى ولماذا. والضابط الجوهري هو الفصل بين من يطوّر التغيير ومن ينقله إلى الإنتاج، لأن من يجمع الاثنين يستطيع إدخال تغيير خفي يغيّر قاعدة حساب أو يفتح صلاحية.'},
 {'type':'p','t':'وأخطر التغييرات هي التي لا تُسمى تغييرًا: تعديل إعداد في نظام الرواتب، أو جدول في قاعدة البيانات، أو ملف استيراد دوري. ولهذا تشمل الرقابة أي تعديل مباشر على البيانات، لا إصدارات البرامج فقط، وتُمنع التعديلات المباشرة على قاعدة الإنتاج إلا بتصريح موثق.'},
 {'type':'h','t':'٤) النسخ الاحتياطي والاستمرارية والتعافي'},
 {'type':'p','t':'يُحدد للمنشأة زمن تعافٍ مستهدف، أي أقصى مدة يمكن أن تتوقف فيها العملية، ونقطة تعافٍ مستهدفة، أي أقصى قدر من البيانات يمكن فقده. والاثنان قرار إداري مبني على تكلفة التوقف لا قرار تقني. والنسخة الاحتياطية تُحفظ منفصلة عن النظام الأصلي، ويُفضّل أن تكون غير قابلة للتعديل، لأن برمجيات الابتزاز تُشفّر النسخ المتصلة بالشبكة أيضًا.'},
 {'type':'p','t':'والقاعدة العملية: النسخة التي لم تُختبر استعادتها ليست نسخة موثوقة. فحص النسخ شائع، وفحص الاستعادة نادر، والفرق بينهما يظهر يوم الحادثة. ويُختبر الاستعادة دوريًا على نظام بديل، ويُسجل الزمن الفعلي للاستعادة ويُقارن بالمستهدف.'},
 {'type':'h','t':'٥) تهديدات الأمن والاستجابة للحوادث'},
 {'type':'p','t':'التهديدات العملية: التصيد الذي يسرق بيانات الدخول، والبرمجيات الخبيثة التي تُشفر الملفات وتطلب فدية، والهندسة الاجتماعية التي تقنع موظفًا بتحويل أو مشاركة، والتهديد الداخلي من موظف يملك صلاحية، ومخاطرة الطرف الثالث الذي يصل إلى بياناتك عبر تكامل. والضوابط المقابلة: توعية متكررة باختبارات تصيد، وترقيع منتظم للثغرات، وتشفير البيانات أثناء النقل والتخزين، وحماية الأجهزة، ومراقبة السجلات، وخطة استجابة للحوادث تحدد من يقود ومن يُبلغ ومتى.'},
 {'type':'p','t':'وخطة الاستجابة تُختبر بتمرين، لأن أول حادثة حقيقية ليست وقت تعلّم الأدوار. وتشمل الخطة: الاحتواء، والتقييم، والاستعادة، والإبلاغ، ودرسًا مستفادًا يُترجم إلى ضابط جديد لا إلى تقرير.'},
 {'type':'h','t':'٦) خصوصية البيانات والامتثال'},
 {'type':'p','t':'الخصوصية تبدأ بتصنيف البيانات: عامة، وداخلية، وسرية، وشخصية حساسة. ولكل صنف مكان تخزين ومدة احتفاظ وصلاحيات وطريقة إتلاف. ويُحدد الأساس الذي تُعالج به البيانات الشخصية، والحد الأدنى من البيانات اللازمة، ومدة الاحتفاظ، وآلية الاستجابة لطلب صاحب البيانات. والإبلاغ عن الاختراق له مدة محددة نظامًا في كثير من الدول، والتأخر في الإبلاغ مخالفة مستقلة عن الاختراق نفسه.'},
 {'type':'h','t':'٧) السحابة ومخاطر الطرف الثالث'},
 {'type':'p','t':'في السحابة تُقسّم المسؤولية: المزود مسؤول عن أمن البنية، والمنشأة مسؤولة عن الإعدادات والصلاحيات والبيانات. وأكثر حوادث السحابة ليست اختراقًا للمزود بل إعداد خاطئ من العميل: مساحة تخزين مفتوحة، أو صلاحية واسعة، أو نسخة بلا تشفير. ولهذا يُطلب من المزود تقرير رقابة مستقل يُقرأ بنطاقه الصحيح، وتُراجع إعداداته دوريًا، ويُوثق ما يفعله بالبيانات ومكان حفظها وحق المنشأة في استخراجها عند الانتهاء.'},
]

s3 = [
 {'type':'p','t':'أثر رقابة الأنظمة على القوائم غير مباشر لكنه جوهري: هي ما يجعل القيود اليومية والأرصدة قابلة للاعتماد. وحين تُبنى الأرقام على نظام بصلاحيات مفتوحة أو نسخ غير مختبرة، تصبح القوائم صحيحة شكليًا وقابلة للتغيير جوهريًا، وهذا ما يُسمى خطر التلاعب في الإبلاغ المالي.'},
 {'type':'p','t':'وفي الإفصاح، تُذكر الحوادث الجوهرية وأثرها، ومخاطر الأمن السيبراني إذا كانت جوهرية، والمسؤولية عن حوكمتها على مستوى المجلس لا على مستوى إدارة تقنية المعلومات فقط. ويُفصح عن أي ضعف جوهري في ضوابط الأنظمة مع خطة معالجته، لأن المستثمر يحتاج أن يعرف هل الأرقام محمية أم لا.'},
 {'type':'p','t':'وفي التطبيق الإداري، تُقاس رقابة الأنظمة بمؤشرات قليلة: نسبة تغطية المصادقة متعددة العوامل، ونسبة الأجهزة المرقّعة في الوقت، وعدد الحسابات المتميزة، وعدد الحسابات غير المستخدمة التي أُغلقت، ونسبة اختبارات الاستعادة الناجحة، ومتوسط زمن معالجة الحادث. ومؤشر واحد لا يكفي، لأن تغطية المصادقة ١٠٠٪ لا تعني شيئًا إذا كانت الحسابات القديمة مفتوحة.'},
 {'type':'p','t':'ويُحذر من مقياس شائع مضلل: عدد الحوادث الأمنية. انخفاضه قد يعني أمنًا أفضل، أو مراقبة أضعف لا تكشف شيئًا. يُقاس الأمن بقدرة الكشف والاستجابة، لا بعدد ما لوحظ.'},
]

s4 = [
 {'type':'h','t':'المثال ١: زمن التعافي وتكلفة التوقف'},
 {'type':'p','t':'شركة إيرادها اليومي ٢٬٠٠٠٬٠٠٠، ويُقدّر أن التوقف الكامل يفقد ٤٠٪ من إيراد اليوم. النظام الحالي يستغرق ٣٦ ساعة للاستعادة، والحل المقترح يخفضها إلى ٤ ساعات بتكلفة سنوية ٣٦٠٬٠٠٠.'},
 {'type':'calc','title':'الحساب','lines':[
   ['خسارة اليوم = ٢٬٠٠٠٬٠٠٠ × ٤٠٪','٨٠٠٬٠٠٠'],
   ['خسارة التعافي الحالي = ٨٠٠٬٠٠٠ × (٣٦ ÷ ٢٤)','١٬٢٠٠٬٠٠٠'],
   ['خسارة التعافي المقترح = ٨٠٠٬٠٠٠ × (٤ ÷ ٢٤)','١٣٣٬٣٣٣'],
   ['الوفر في الحادثة الواحدة','١٬٠٦٦٬٦٦٧'],
   ['الوفر المتوقع سنويًا باحتمال حادثة ٣٠٪','٣٢٠٬٠٠٠ مقابل تكلفة ٣٦٠٬٠٠٠']]},
 {'type':'p','t':'في هذا المثال الحل غير مبرر اقتصاديًا بالاحتمال الحالي وحده، ويصبح مبررًا إذا ارتفع الاحتمال أو ارتفعت تكلفة اليوم، أو إذا أضفنا أثر فقدان الثقة والعقود. وهذا هو شكل القرار الصحيح: الرقم لا يقول نعم أو لا، بل يقول كم يجب أن يكون الاحتمال ليكون نعم.'},
 {'type':'h','t':'المثال ٢: جدوى ضوابط ضد الابتزاز'},
 {'type':'p','t':'احتمال حادثة ابتزاز سنويًا ٢٠٪، والأثر المتوقع ١٬٥٠٠٬٠٠٠. مجموعة ضوابط من نسخ غير قابلة للتعديل وتوعية ومراقبة تكلفتها ١٢٠٬٠٠٠ سنويًا، وتخفض الاحتمال إلى ٥٪.'},
 {'type':'calc','title':'الحساب','lines':[
   ['الخسارة المتوقعة قبل الضوابط = ٢٠٪ × ١٬٥٠٠٬٠٠٠','٣٠٠٬٠٠٠'],
   ['الخسارة المتوقعة بعدها = ٥٪ × ١٬٥٠٠٬٠٠٠','٧٥٬٠٠٠'],
   ['انخفاض الخسارة المتوقعة','٢٢٥٬٠٠٠'],
   ['تكلفة الضوابط','١٢٠٬٠٠٠'],
   ['المنفعة الصافية','١٠٥٬٠٠٠']]},
 {'type':'p','t':'والضوابط هنا مبررة، لكن الأهم أن الجزء الأكبر من الأثر لا يُسترد بالمال: توقف العملاء عن الثقة. ولهذا تُقاس الحوادث بأثر على الاستمرارية لا بقيمة الفدية وحدها، ولا يُدفع الفدية كخطة أساسية لأنها لا تضمن الاستعادة ولا تمنع التكرار.'},
 {'type':'h','t':'المثال ٣: مراجعة الصلاحيات'},
 {'type':'p','t':'٥٠٠ حساب في النظام، منها ٤٠ حسابًا متميزًا. كشفت المراجعة ٦ حسابات لمستخدمين غادروا، و٩ حسابات مشتركة بين أكثر من شخص، و٣ حسابات متميزة بلا مصادقة متعددة العوامل.'},
 {'type':'calc','title':'النتيجة','lines':[
   ['حسابات مهجورة مفتوحة','٦ من ٥٠٠ = ١٫٢٪'],
   ['حسابات مشتركة','٩ = ١٫٨٪'],
   ['حسابات متميزة بلا مصادقة','٣ من ٤٠ = ٧٫٥٪'],
   ['الأثر على الدليل','لا يمكن نسبة أي قيد إلى شخص محدد في الحسابات المشتركة']]},
 {'type':'p','t':'النسب تبدو صغيرة، لكن الأثر ليس نسبيًا: الحساب المهجور باب دائم، والحساب المشترك يُفقد الدليل قدرته على الإثبات، لأن كل معاملة تصبح منسوبة إلى مجهول. وفي هذه الحالة لا يُقبل سجل النظام دليلًا كافيًا على من أدخل القيد.'},
]

s5 = [
 {'type':'ul','items':[
  'الضوابط العامة تحكم البيئة كلها، وضعفها يُبطل ضوابط التطبيقات.',
  'ضوابط التطبيقات ثلاثة: إدخال ومعالجة ومخرج.',
  'أقل صلاحية لازمة، وبالأدوار لا بالأشخاص، ومراجعة دورية.',
  'الحسابات المتميزة محدودة ومسجلة ومراجعة، والمصادقة متعددة العوامل حد أدنى.',
  'كل تغيير يُصرح ويُختبر ثم يُنقل، مع فصل المطوّر عن الإنتاج.',
  'زمن التعافي ونقطة التعافي قرار إداري مبني على تكلفة التوقف.',
  'النسخة الاحتياطية تُحفظ منفصلة وغير قابلة للتعديل، ولا تُعد موثوقة قبل اختبار استعادتها.',
  'التصيد والابتزاز والهندسة الاجتماعية والتهديد الداخلي والطرف الثالث هي التهديدات العملية.',
  'خطة الاستجابة تُختبر بتمرين، والإبلاغ عن الاختراق له مدة نظامية.',
  'في السحابة المسؤولية مشتركة، وأكثر الحوادث إعداد خاطئ من العميل.'],
 },
 {'type':'note','t':'خطأ شائع: الاعتماد على النسخ الاحتياطي كإجراء واحد للأمن. النسخ يحمي التوافر فقط، ولا يحمي من تسريب البيانات ولا من تعديلها، ولا يفيد إذا كان متصلًا بالشبكة فشُفّر معها. الأمن ثلاثة أبعاد لا بعد واحد.'},
 {'type':'note','t':'خطأ شائع آخر: قبول تقرير رقابة المزود كتأكيد شامل. التقرير يغطي ضوابط المزود لا إعداداتك أنت، وحدوده الزمنية ونطاقه يجب أن يُقرآ قبل الاعتماد عليه.'},
]

ar['summary'] = [
 {'type':'ul','items':[
  'رقابة الأنظمة هي رقابة على مصدر الأرقام نفسه لا على التقارير فقط.',
  'الضوابط العامة: صلاحيات، تغيير، تشغيل ونسخ، فصل مهام تقني.',
  'ضوابط التطبيقات: إدخال ومعالجة ومخرج، وشرطها سلامة الضوابط العامة.',
  'أقل صلاحية ومراجعة دورية وإلغاء فوري عند ترك العمل.',
  'إدارة التغيير تمنع التعديل الخفي على القواعد والإعدادات.',
  'الاستمرارية تُحدد بزمن تعافٍ ونقطة تعافٍ مستهدفة.',
  'النسخة تُختبر استعادتها، وإلا فهي ورق.',
  'التهديدات: تصيد وابتزاز وهندسة اجتماعية وتهديد داخلي وطرف ثالث.',
  'الخصوصية تبدأ بتصنيف البيانات وتنتهي بمدة احتفاظ وإبلاغ نظامي.'],
 },
 {'type':'p','t':'الخلاصة: ابدأ بالضوابط العامة لأنها تحمل الباقي، وامنع الجمع بين التطوير والنقل والتعديل المباشر، واختبر الاستعادة لا النسخ، وحدد أزمنة التعافي من تكلفة التوقف، وأفصح عما لا يعمل.'},
]

ar['formulas'] = [
 {'n':'زمن التعافي المستهدف','f':'أقصى مدة توقف مقبولة للعملية','note':'قرار إداري'},
 {'n':'نقطة التعافي المستهدفة','f':'أقصى قدر من البيانات يمكن فقده','note':'تُقاس بالزمن'},
 {'n':'تكلفة التوقف','f':'الإيراد اليومي × نسبة الفقد × (ساعات التوقف ÷ ٢٤)','note':'أساس قرار الاستثمار'},
 {'n':'الخسارة المتوقعة','f':'الاحتمالية × الأثر','note':'قبل الضوابط وبعدها'},
 {'n':'المنفعة الصافية للضابط','f':'انخفاض الخسارة المتوقعة − التكلفة','note':'موجبة تُبرر الضابط'},
 {'n':'التوافر','f':'(الزمن الكلي − زمن التوقف) ÷ الزمن الكلي','note':'يُقاس دوريًا'},
 {'n':'متوسط زمن الإصلاح','f':'إجمالي زمن الإصلاح ÷ عدد الحوادث','note':'مؤشر قدرة الاستجابة'},
 {'n':'نسبة تغطية المصادقة','f':'الحسابات المحمية ÷ إجمالي الحسابات','note':'تُقرأ مع عدد الحسابات القديمة'},
 {'n':'الاحتمال الذي يُبرر الضابط','f':'تكلفة الضابط ÷ الأثر','note':'فوقه يستحق الاستثمار'},
]

ar['mcq'] = [
 {'q':'أي ضابط يُعد ضابطًا عامًا على تقنية المعلومات؟','opts':['إدارة التغيير والصلاحيات','التحقق من صحة حقل تاريخ في شاشة الإدخال','تسوية حساب المخزون','مراجعة تقرير المشتريات'],'a':0,'why':'إدارة التغيير والصلاحيات تحكم البيئة كلها، والباقي ضوابط تطبيقية أو محاسبية.'},
 {'q':'إيراد يومي ٢٬٠٠٠٬٠٠٠ وفقد ٤٠٪ منه عند التوقف. ما خسارة يوم توقف كامل؟','opts':['٨٠٠٬٠٠٠','٢٬٠٠٠٬٠٠٠','٤٠٠٬٠٠٠','١٬٢٠٠٬٠٠٠'],'a':0,'why':'٢٬٠٠٠٬٠٠٠ × ٤٠٪ = ٨٠٠٬٠٠٠.'},
 {'q':'احتمال حادثة ٢٠٪ وأثرها ١٬٥٠٠٬٠٠٠. ما الخسارة المتوقعة قبل الضوابط؟','opts':['٣٠٠٬٠٠٠','٧٥٬٠٠٠','١٥٠٬٠٠٠','١٬٥٠٠٬٠٠٠'],'a':0,'why':'٢٠٪ × ١٬٥٠٠٬٠٠٠ = ٣٠٠٬٠٠٠.'},
 {'q':'ما الضابط الأهم لمنع التعديل الخفي على قواعد الحساب؟','opts':['فصل من يطوّر التغيير عن من ينقله إلى الإنتاج','زيادة عدد النسخ الاحتياطية','تدريب المستخدمين','توسيع صلاحيات الدعم'],'a':0,'why':'الفصل يمنع إدخال تغيير غير مصرح به على القواعد أو الكود.'},
 {'q':'لماذا تُحفظ النسخة الاحتياطية منفصلة وغير قابلة للتعديل؟','opts':['لأن برمجيات الابتزاز تُشفّر النسخ المتصلة بالشبكة','لتقليل مساحة التخزين','لتسريع الفحص','لأن المعايير تطلب ذلك فقط'],'a':0,'why':'النسخة المتصلة تُشفّر مع النظام فتفقد قيمتها وقت الحادثة.'},
 {'q':'ما معنى نقطة التعافي المستهدفة؟','opts':['أقصى قدر من البيانات يمكن فقده','أقصى مدة توقف مقبولة','عدد النسخ الاحتياطية اليومية','سرعة الشبكة المطلوبة'],'a':0,'why':'نقطة التعافي تقاس بالزمن المفقود من البيانات، وزمن التعافي يقاس بمدة التوقف.'},
 {'q':'لماذا لا يُعد عدد الحوادث الأمنية مؤشرًا كافيًا؟','opts':['لأن انخفاضه قد يعني ضعف القدرة على الكشف','لأن الحوادث لا تُسجل','لأن المؤشر تقني فقط','لأنه يقاس سنويًا'],'a':0,'why':'يُقاس الأمن بقدرة الكشف والاستجابة لا بعدد ما لوحظ.'},
 {'q':'في السحابة، من المسؤول عن إعدادات الصلاحيات والبيانات؟','opts':['المنشأة المستخدمة للخدمة','المزود وحده','طرف ثالث مستقل','لا أحد، لأن السحابة آمنة'],'a':0,'why':'المسؤولية مشتركة: المزود للبنية، والمنشأة للإعدادات والصلاحيات والبيانات.'},
]

ar['essay'] = [
 {'q':'اشرح العلاقة بين الضوابط العامة على تقنية المعلومات وضوابط التطبيقات، وأثر ضعف الأولى على الاعتماد على الثانية.','a':[
   'الضوابط العامة تحكم البيئة كلها: الصلاحيات، وإدارة التغيير، والتشغيل والنسخ، وفصل المهام التقني.',
   'ضوابط التطبيقات تحكم دورة المعاملة: إدخال ومعالجة ومخرج.',
   'ضعف الضوابط العامة يعني إمكانية تعطيل الضابط التطبيقي أو تعديل الكود أو الإعداد، فلا يمكن الاعتماد على عمل الضابط الآلي.',
   'ولهذا يبدأ اختبار الرقابة من الضوابط العامة، وتُختبر الضوابط التطبيقية فقط بعد ثبوت سلامتها.']},
 {'q':'كيف تُحدد أزمنة التعافي وتُقيّم جدوى الاستثمار في الاستمرارية؟','a':[
   'زمن التعافي المستهدف هو أقصى مدة توقف تتحملها العملية، ونقطة التعافي أقصى قدر من البيانات يمكن فقده، وكلاهما قرار إداري مبني على تكلفة التوقف.',
   'تكلفة التوقف تُحسب من الإيراد المفقود والإيراد المؤجل والغرامات وأثر الثقة.',
   'تُقارن تكلفة الحل بالانخفاض في الخسارة المتوقعة = الاحتمال × الأثر، قبل الحل وبعده.',
   'إن لم يكن الوفر كافيًا بالاحتمال الحالي، يُحسب الاحتمال الذي عنده يصبح الاستثمار مبررًا، ويُقرر على هذا الأساس.']},
 {'q':'ما ضوابط إدارة الصلاحيات التي تمنع الوصول غير المصرح به، وكيف تُختبر؟','a':[
   'أقل صلاحية لازمة، وتُمنح بالأدوار، وتُراجع دوريًا، وتُلغى فورًا عند ترك العمل أو النقل.',
   'الحسابات المتميزة محدودة العدد، ومسجلة، وتُراجع معاملاتها، ومحمية بمصادقة متعددة العوامل.',
   'تُختبر بمراجعة قائمة الحسابات ومقارنتها بسجل العاملين، وبفحص الحسابات المشتركة والمهجورة، وباختبار محاولة وصول غير مصرح به.',
   'النتيجة تُقاس بعدد الحسابات المغلقة والصلاحيات المخفضة، لا بعدد المراجعات المنجزة.']},
]

en = {}
en['title'] = 'IT Controls and Information Security'
en['sub'] = 'Part 1 · Section E — general IT controls and application controls, access and change management, backup and recovery, security threats and incident response, data privacy and cloud risk, with numeric examples on recovery time and control cost-effectiveness.'

en['tree'] = [
 {'t':'Why IT controls','kids':['The ledger is a system, not paper','Controls over input, processing and output','General controls govern every application']},
 {'t':'Access management','kids':['Least privilege','Privileged accounts under special control','Periodic review and removal on leaving','Multi-factor authentication']},
 {'t':'Change management','kids':['Authorise and test before production','Separate the developer from production','An auditable change log']},
 {'t':'Continuity and recovery','kids':['Recovery time and recovery point objectives','Offline and immutable backups','Only a tested restore counts']},
 {'t':'Security and privacy','kids':['Phishing, malware and ransomware','Awareness, patching, encryption, monitoring','Data classification and breach reporting','Shared responsibility in the cloud']},
]

e1 = [
 {'type':'p','t':'Controlling systems means controlling the place where transactions are now recorded. The manual ledger compared against a second copy is gone; one system holds the entries, computes the balances and produces the reports, so if access to it is open or change within it is unauthorised, the evidence itself becomes tamperable. IT control is therefore not a technical matter for the IT department, it is a direct accounting one.'},
 {'type':'p','t':'The idea this chapter rests on: controls sit in two layers. General controls govern the whole environment: who gets in, who changes it, how it is backed up and restored, and if they are weak everything above them is weak. Application controls govern a particular transaction: valid input, processing by rule, complete output. A system with hundreds of application controls inside an open access environment is not a controlled system.'},
 {'type':'p','t':'Information security is the other face: protecting confidentiality, integrity and availability. All three are measurable: confidentiality by who can reach the data, integrity by who can change it and under what authorisation, availability by the recovery time the operation can tolerate. The common confusion is that security means stopping intrusion, when the largest losses come from systems being down rather than data leaking.'},
 {'type':'note','t':'The governing rule: every system control is tested with three questions: who can change data directly? who can change settings or code? can we restore the data to a known moment? The answers are the real state of control, not the number of documented controls.'},
]

e2 = [
 {'type':'h','t':'1) General controls and application controls'},
 {'type':'p','t':'General IT controls govern all applications together, and the main four are access management, change management, operations and backup, and segregation of duties within IT. Application controls govern the transaction cycle in one application: input controls such as field validation, limits and matching to a document; processing controls such as calculation rules, posting and duplicate-entry control; and output controls such as reconciliation, restricted distribution and exception reports.'},
 {'type':'p','t':'The relationship is that the general control is a precondition for the application control: an automated rule preventing an entry without a document is worth little if an employee can disable the rule or edit the code. That is why testing starts with general controls, because they decide whether automated controls can be relied on at all.'},
 {'type':'h','t':'2) Access management'},
 {'type':'p','t':'The principle is the least privilege needed for the work, granted by role rather than by person, and reviewed periodically rather than once at hiring. Privileged accounts that can change settings or data directly are treated specially: their number is limited, their use is logged, and their transactions are reviewed. Removing access on leaving or transferring is the point where entities most often fail in practice, because the account stays open after its owner has gone.'},
 {'type':'p','t':'Multi-factor authentication is now the minimum for remote access and privileged accounts, because a password alone is stolen through phishing or reuse. Supporting controls include account lockout after failed attempts, a password policy, and logging of sign-in attempts with review of repeated failures.'},
 {'type':'h','t':'3) Change management'},
 {'type':'p','t':'Every change to a system, code or setting passes four steps: a justified request, authorisation by a responsible person, testing in a separate environment, then transfer to production. A change log records who changed what, when and why. The essential control is separating the person who develops a change from the person who moves it to production, because whoever holds both can insert a hidden change that alters a calculation rule or opens an access right.'},
 {'type':'p','t':'The most dangerous changes are those not called changes: an adjustment to a payroll setting, a table in the database, or a periodic import file. Control therefore covers any direct data modification, not only software releases, and direct changes to the production database are prohibited without documented authorisation.'},
 {'type':'h','t':'4) Backup, continuity and recovery'},
 {'type':'p','t':'The entity sets a recovery time objective, the longest an operation can be down, and a recovery point objective, the most data it can lose. Both are management decisions based on the cost of downtime, not technical ones. Backups are held separately from the source system and preferably made immutable, because ransomware encrypts the backups connected to the network too.'},
 {'type':'p','t':'The practical rule: a backup whose restore has not been tested is not a reliable backup. Checking that backups exist is common, testing a restore is rare, and the difference shows up on the day of the incident. Restores are tested periodically to an alternative system, and the actual recovery time is recorded and compared with the objective.'},
 {'type':'h','t':'5) Security threats and incident response'},
 {'type':'p','t':'The practical threats: phishing that steals credentials, malware that encrypts files and demands ransom, social engineering that persuades an employee to transfer or share, the insider threat from an employee with access, and the third-party risk of a partner reaching your data through an integration. The matching controls: repeated awareness training with phishing tests, regular patching of vulnerabilities, encryption in transit and at rest, endpoint protection, log monitoring, and an incident response plan naming who leads, who is told and when.'},
 {'type':'p','t':'The response plan is exercised in a drill, because the first real incident is no time to learn the roles. The plan covers containment, assessment, recovery, reporting and a lesson that turns into a new control rather than a report.'},
 {'type':'h','t':'6) Data privacy and compliance'},
 {'type':'p','t':'Privacy starts with data classification: public, internal, confidential, and sensitive personal data. Each class has a storage location, a retention period, access rights and a disposal method. The basis for processing personal data is defined, along with the minimum data needed, the retention period and the response to a data subject request. Breach notification has a statutory deadline in many jurisdictions, and late notification is a separate breach from the incident itself.'},
 {'type':'h','t':'7) Cloud and third-party risk'},
 {'type':'p','t':'In the cloud responsibility is split: the provider secures the infrastructure and the entity secures configuration, access rights and data. Most cloud incidents are not provider breaches but customer misconfiguration: an open storage bucket, an over-broad permission, or an unencrypted copy. The provider\'s independent control report is therefore read within its scope, configurations are reviewed periodically, and what the provider does with the data, where it is held and the entity\'s right to extract it at exit are documented.'},
]

e3 = [
 {'type':'p','t':'The effect of IT control on the statements is indirect but fundamental: it is what makes journal entries and balances dependable. Where numbers rest on a system with open access or untested backups, the statements are formally correct and substantively alterable, which is the risk of manipulation in financial reporting.'},
 {'type':'p','t':'On disclosure, material incidents and their effect are reported, cyber risk is described where material, and accountability for its governance sits with the board rather than with the IT department alone. Any material weakness in IT controls is disclosed with a remediation plan, because the investor needs to know whether the numbers are protected.'},
 {'type':'p','t':'In management use, IT control is measured with a few indicators: multi-factor authentication coverage, the share of devices patched on time, the number of privileged accounts, the number of dormant accounts closed, the share of successful restore tests, and average incident handling time. One indicator is not enough, because 100% authentication coverage means nothing if old accounts remain open.'},
 {'type':'p','t':'One common measure misleads: the number of security incidents. A fall may mean better security or weaker monitoring that detects nothing. Security is measured by the ability to detect and respond, not by what was noticed.'},
]

e4 = [
 {'type':'h','t':'Example 1: recovery time and the cost of downtime'},
 {'type':'p','t':'Daily revenue is 2,000,000 and a full outage is estimated to lose 40% of a day\'s revenue. The current system takes 36 hours to restore, and the proposed solution cuts that to 4 hours at an annual cost of 360,000.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Loss per day = 2,000,000 × 40%','800,000'],
   ['Current recovery loss = 800,000 × (36 ÷ 24)','1,200,000'],
   ['Proposed recovery loss = 800,000 × (4 ÷ 24)','133,333'],
   ['Saving per incident','1,066,667'],
   ['Expected annual saving at 30% incident probability','320,000 against a cost of 360,000']]},
 {'type':'p','t':'On this example the solution is not economically justified at the current probability, and becomes justified if the probability rises, the daily cost rises, or the effect of lost confidence and contracts is added. That is the shape of the right decision: the number does not say yes or no, it says how high the probability must be for the answer to be yes.'},
 {'type':'h','t':'Example 2: whether ransomware controls pay'},
 {'type':'p','t':'Annual probability of a ransomware incident is 20% and the expected impact 1,500,000. A set of controls covering immutable backups, awareness and monitoring costs 120,000 a year and cuts the probability to 5%.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Expected loss before = 20% × 1,500,000','300,000'],
   ['Expected loss after = 5% × 1,500,000','75,000'],
   ['Reduction in expected loss','225,000'],
   ['Control cost','120,000'],
   ['Net benefit','105,000']]},
 {'type':'p','t':'The controls are justified, but the larger part of the impact cannot be recovered with money: customers stop trusting. Incidents are therefore measured by their effect on continuity, not by the ransom amount, and paying a ransom is not a base-case plan because it guarantees neither recovery nor an end to repetition.'},
 {'type':'h','t':'Example 3: an access review'},
 {'type':'p','t':'A system has 500 accounts, 40 of them privileged. The review finds 6 accounts of users who have left, 9 accounts shared between several people, and 3 privileged accounts without multi-factor authentication.'},
 {'type':'calc','title':'The result','lines':[
   ['Dormant open accounts','6 of 500 = 1.2%'],
   ['Shared accounts','9 = 1.8%'],
   ['Privileged accounts without MFA','3 of 40 = 7.5%'],
   ['Effect on evidence','No entry can be attributed to a person where accounts are shared']]},
 {'type':'p','t':'The percentages look small, but the effect is not proportional: a dormant account is a permanent door, and a shared account destroys the evidential value of the log, because every transaction belongs to an unknown person. In that state the system log is not sufficient evidence of who entered the entry.'},
]

e5 = [
 {'type':'ul','items':[
  'General controls govern the environment, and their weakness defeats application controls.',
  'Application controls are input, processing and output.',
  'Least privilege, granted by role, reviewed periodically.',
  'Privileged accounts are limited, logged and reviewed; multi-factor is the minimum.',
  'Every change is authorised, tested and then transferred, with the developer separated from production.',
  'Recovery time and recovery point objectives are management decisions based on downtime cost.',
  'Backups are separate and immutable, and worthless until a restore is tested.',
  'Phishing, ransomware, social engineering, insiders and third parties are the practical threats.',
  'The response plan is drilled, and breach reporting has a statutory deadline.',
  'Cloud responsibility is shared, and most incidents are customer misconfiguration.'],
 },
 {'type':'note','t':'Common mistake: treating backup as the whole security programme. Backup protects availability only; it does not stop data being leaked or altered, and it is useless if it sits on the network and is encrypted along with everything else. Security is three dimensions, not one.'},
 {'type':'note','t':'Another common mistake: accepting a provider\'s control report as blanket assurance. The report covers the provider\'s controls, not your configuration, and its scope and period are read before relying on it.'},
]

en['summary'] = [
 {'type':'ul','items':[
  'IT control governs the source of the numbers, not only the reports.',
  'General controls: access, change, operations and backup, IT segregation of duties.',
  'Application controls: input, processing, output, conditional on sound general controls.',
  'Least privilege, periodic review, and immediate removal on leaving.',
  'Change management blocks hidden modification of rules and settings.',
  'Continuity is defined by a recovery time and a recovery point objective.',
  'A backup is tested for restore, or it is paper.',
  'Threats: phishing, ransomware, social engineering, insiders, third parties.',
  'Privacy runs from data classification to retention and statutory breach reporting.'],
 },
 {'type':'p','t':'The conclusion: start with general controls because they carry the rest, prevent the combination of development, transfer and direct modification, test the restore rather than the backup, set recovery times from the cost of downtime, and disclose what does not work.'},
]

en['formulas'] = [
 {'n':'Recovery time objective','f':'Longest acceptable downtime for the operation','note':'A management decision'},
 {'n':'Recovery point objective','f':'Most data that can be lost','note':'Measured in time'},
 {'n':'Cost of downtime','f':'Daily revenue × loss rate × (hours down ÷ 24)','note':'Basis for the investment decision'},
 {'n':'Expected loss','f':'Probability × impact','note':'Before and after controls'},
 {'n':'Net benefit of a control','f':'Reduction in expected loss − cost','note':'Positive justifies the control'},
 {'n':'Availability','f':'(Total time − downtime) ÷ total time','note':'Measured periodically'},
 {'n':'Mean time to repair','f':'Total repair time ÷ number of incidents','note':'Response capability indicator'},
 {'n':'Authentication coverage','f':'Protected accounts ÷ total accounts','note':'Read with dormant account count'},
 {'n':'Probability that justifies a control','f':'Control cost ÷ impact','note':'Above it, invest'},
]

en['mcq'] = [
 {'q':'Which is a general IT control?','opts':['Change management and access management','Validation of a date field on an input screen','Inventory account reconciliation','Review of the purchasing report'],'a':0,'why':'Change and access management govern the whole environment; the others are application or accounting controls.'},
 {'q':'Daily revenue 2,000,000 with 40% lost in an outage. What is the loss for a full day down?','opts':['800,000','2,000,000','400,000','1,200,000'],'a':0,'why':'2,000,000 × 40% = 800,000.'},
 {'q':'Incident probability 20% and impact 1,500,000. What is the expected loss before controls?','opts':['300,000','75,000','150,000','1,500,000'],'a':0,'why':'20% × 1,500,000 = 300,000.'},
 {'q':'Which control best prevents a hidden change to calculation rules?','opts':['Separating the developer of a change from the person who moves it to production','More frequent backups','User training','Wider support access'],'a':0,'why':'Separation prevents an unauthorised change reaching the rules or code.'},
 {'q':'Why are backups held separately and made immutable?','opts':['Because ransomware encrypts backups connected to the network','To save storage','To speed up checks','Only because standards require it'],'a':0,'why':'A connected backup is encrypted with the system and loses its value at the incident.'},
 {'q':'What does the recovery point objective mean?','opts':['The most data that can be lost','The longest acceptable downtime','The number of daily backups','The required network speed'],'a':0,'why':'The recovery point is measured in lost data time, the recovery time in downtime.'},
 {'q':'Why is the number of security incidents not a sufficient indicator?','opts':['Because a fall may mean weaker detection','Because incidents are not logged','Because it is purely technical','Because it is annual'],'a':0,'why':'Security is measured by detection and response, not by what was noticed.'},
 {'q':'In the cloud, who is responsible for access rights and data configuration?','opts':['The entity using the service','The provider alone','An independent third party','Nobody, because the cloud is secure'],'a':0,'why':'Responsibility is shared: the provider for infrastructure, the entity for configuration, access and data.'},
]

en['essay'] = [
 {'q':'Explain the relationship between general IT controls and application controls, and the effect of weak general controls on reliance on the latter.','a':[
   'General controls govern the environment: access, change management, operations and backup, and IT segregation of duties.',
   'Application controls govern the transaction cycle: input, processing and output.',
   'Weak general controls allow the application control to be disabled, the code to be edited or settings to be changed, so the automated control cannot be relied on.',
   'Testing therefore starts with general controls, and application controls are tested only once those are sound.']},
 {'q':'How are recovery objectives set and how is investment in continuity justified?','a':[
   'The recovery time objective is the longest tolerable downtime and the recovery point objective the most data that can be lost; both are management decisions based on the cost of downtime.',
   'Downtime cost is computed from lost revenue, deferred revenue, penalties and the effect on trust.',
   'The cost of the solution is compared with the reduction in expected loss, probability × impact, before and after.',
   'If the saving is insufficient at the current probability, compute the probability at which the investment becomes justified and decide on that basis.']},
 {'q':'Which access management controls prevent unauthorised access, and how are they tested?','a':[
   'Least privilege, granted by role, reviewed periodically, and removed immediately on leaving or transfer.',
   'Privileged accounts are limited in number, logged, their transactions reviewed, and protected by multi-factor authentication.',
   'They are tested by comparing the account list with the employee register, examining shared and dormant accounts, and attempting unauthorised access.',
   'The result is measured by accounts closed and rights reduced, not by reviews completed.']},
]

data = {
 'slug':'p1-18',
 'crumb_ar':'الجزء الأول · القسم هـ · الموضوع ١٨',
 'crumb_en':'Part 1 · Section E · Topic 18',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p1-18.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
