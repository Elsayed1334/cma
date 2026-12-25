# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'التحول التقني لوظيفة التمويل'
ar['sub'] = 'الجزء الأول · القسم و — من إدخال البيانات إلى التحليل والقرار، وأتمتة العمليات الروبوتية والذكاء الاصطناعي، ومراكز الخدمة المشتركة والإقفال المستمر، وإدارة التغيير والمهارات، مع أمثلة رقمية لجدوى الأتمتة ودقة التنبؤ.'

ar['tree'] = [
 {'t':'ما الذي يتغير','kids':[
   'من التسجيل إلى التحليل والدعم','الأتمتة تستهدف العمل المتكرر',
   'القرار يبقى بشريًا والبيانات تسرعه']},
 {'t':'الأدوات','kids':[
   'أتمتة العمليات الروبوتية للقواعد الثابتة','الذكاء الاصطناعي للتصنيف والتنبؤ',
   'السحابة والتحليلات واللوحات','التكامل بدل الإدخال المزدوج']},
 {'t':'نموذج التشغيل','kids':[
   'مركز خدمة مشتركة وتوحيد الإجراء','الإقفال المستمر بدل الشهري',
   'مركز تميز للتحليلات','حدود واضحة للملكية والصلاحية']},
 {'t':'جدوى الأتمتة','kids':[
   'الساعات المحررة ليست وفرًا حتى تُستخدم','تكلفة التطوير والصيانة والمخاطرة',
   'الاسترداد ومعدل الفشل في العمليات المعقدة']},
 {'t':'الناس والمخاطر','kids':[
   'إعادة تأهيل لا استغناء فقط','خطر الاعتماد على مورد واحد',
   'ضوابط على المخرجات الآلية','جودة البيانات شرط لكل ما سبق']},
]

s1 = [
 {'type':'p','t':'التحول التقني لوظيفة التمويل هو انتقال العمل من التسجيل اليدوي إلى الأتمتة والتحليل: بدل أن يُدخل المحاسب ألف فاتورة، تُقرأ آليًا وتُطابق وتُسجل، ويبقى له أن ينظر في الاستثناءات ويقرر. وهذا يغيّر شكل الوظيفة لا حجمها فقط، لأن قيمة المحاسب تنتقل من سرعة الإدخال إلى جودة الحكم.'},
 {'type':'p','t':'الفكرة التي يقوم عليها الفصل: الأتمتة تُقاس بالساعات المحررة التي تُستخدم فعلًا، لا بالساعات المحررة على الورق. المشروع الذي يوفر ٥٬٠٠٠ ساعة سنويًا ثم يبقى الفريق كما هو، ويعاد صرف الوقت في اجتماعات وتقارير لم تكن مطلوبة، لم يوفر شيئًا. الوفر يظهر في القوائم فقط إذا خرج من التكلفة أو دخل في عمل جديد ذي قيمة.'},
 {'type':'p','t':'والأدوات ليست متساوية: أتمتة العمليات الروبوتية تناسب العمل المتكرر ذا القواعد الثابتة، والذكاء الاصطناعي يناسب التصنيف والتنبؤ والكشف عن الشذوذ، والتحليلات تناسب الفهم والشرح. والخطأ الشائع أن يُطلب من الأداة البسيطة قرار معقد، أو من الأداة المتقدمة عمل منظم كان يكفيه إجراء موحد.'},
 {'type':'note','t':'القاعدة الحاكمة: لا أتمتة قبل توحيد الإجراء. أتمتة عملية بثلاث نسخ مختلفة في ثلاث إدارات تُنتج ثلاث نسخ آلية من الفوضى، وتصبح أصعب في التصحيح لأن العيب صار في الكود لا في الورق.'},
]

s2 = [
 {'type':'h','t':'١) ما الذي يتغير في وظيفة التمويل'},
 {'type':'p','t':'العمل ينقسم ثلاث طبقات: عمل متكرر ذو قواعد (ترحيل، مطابقة، إعداد تقارير دورية)، وعمل حكمي (تقدير، سياسة، قرار استثمار)، وعمل تحليلي (شرح انحراف، تقييم أداء، دعم قرار). الأتمتة تلتقط الطبقة الأولى، وتحرر وقتًا للثانية والثالثة. والخطر أن تُستخدم الساعات المحررة في تكرار الطبقة الأولى بصيغة أخرى، فتبقى الوظيفة مسجلة للأرقام بسرعة أعلى.'},
 {'type':'h','t':'٢) الأدوات ومواضعها'},
 {'type':'table','title':'الأداة وما تناسبه','head':['الأداة','تناسب','لا تناسب'],
  'rows':[['أتمتة العمليات الروبوتية','قواعد ثابتة وحجم كبير وخطوات محددة','حالات كثيرة الاستثناء أو حكم تقديري'],
          ['التعلم الآلي','تصنيف وتنبؤ وكشف شذوذ في بيانات كثيفة','بيانات قليلة أو غير نظيفة أو قرار يجب تفسيره'],
          ['تحليلات ولوحات','متابعة مؤشرات وشرح انحراف','استبدال حكم إداري بقرار آلي'],
          ['التكامل بين الأنظمة','إلغاء الإدخال المزدوج','بيانات بلا معرّف موحد']]},
 {'type':'p','t':'والأتمتة على القواعد الثابتة تُنتج مكسبًا سريعًا ومحدودًا: سريع لأن القاعدة معروفة، ومحدود لأن العملية نفسها لا تتحسن، بل تُنفذ أسرع. أما إعادة تصميم العملية فقد تُلغي الخطوة بدل أتمتتها، وهذا مكسب أكبر بكثير. والترتيب الصحيح: احذف، ثم بسّط، ثم وحّد، ثم أتمت.'},
 {'type':'p','t':'وفي الذكاء الاصطناعي، الحدود ليست تقنية فقط: النموذج يحتاج بيانات نظيفة وتاريخًا كافيًا ومراجعة بشرية للمخرجات، وقابلية شرح للقرار إذا كان يمس عميلًا أو التزامًا نظاميًا. والنموذج الذي لا يُشرح قراره لا يصلح لقرار يجب الدفاع عنه أمام جهة رقابية، ولو كان أدق من الإنسان.'},
 {'type':'h','t':'٣) نموذج التشغيل: المركز المشترك والإقفال المستمر'},
 {'type':'p','t':'مركز الخدمة المشتركة يجمع العمل المتكرر من الوحدات في مكان واحد بإجراء موحد ومقياس خدمة محدد، فيقل التكرار وتسهل الأتمتة لأن النسخة واحدة. وشرطه أن تُحدد الخدمة ومستواها ومالكها، وإلا تحول المركز إلى طابور طلبات بلا مسؤول.'},
 {'type':'p','t':'والإقفال المستمر هو نتيجة الأتمتة والتكامل: بدل تجميع المعاملات في نهاية الشهر، تُطابق وتُرحّل يوميًا، فيبقى الإقفال الشهري إجراء تحقق لا ماراثون. وأثره أنه يكشف الخطأ في يومه لا بعد أربعة أسابيع، حين يكون قد دخل في تقارير وقرارات.'},
 {'type':'p','t':'ويُضاف مركز تميز للتحليلات: فريق صغير يملك الأدوات والمعايير ويخدم بقية الإدارات، بدل أن تبني كل إدارة تحليلها الخاص بمنطق مختلف. ووظيفته أن يمنع تعدد النسخ من الحقيقة، وهو نفس مبدأ قاعدة البيانات الواحدة في نظام تخطيط الموارد.'},
 {'type':'h','t':'٤) جدوى الأتمتة'},
 {'type':'p','t':'جدوى الأتمتة تُحسب على أربعة بنود: الساعات المحررة مضروبة في تكلفة الساعة المحملة، وتكلفة التطوير والتشغيل، وتكلفة الصيانة السنوية عند تغير الأنظمة أو القواعد، والقيمة البديلة للساعات إذا استُخدمت في عمل أعلى قيمة. وإغفال البند الثالث هو سبب فشل كثير من حالات الجدوى، لأن الروبوت يتعطل عند أول تحديث للنظام ويحتاج صيانة مستمرة.'},
 {'type':'p','t':'ويُقاس النجاح بمعدل الفشل أيضًا: نسبة المعاملات التي تحتاج تدخلًا بشريًا، وزمن معالجة الاستثناء، وعدد مرات تعطل الروبوت. والأتمتة التي تنجح في ٩٠٪ من المعاملات وتفشل في ١٠٪ معقدة قد تستهلك في الاستثناءات وقتًا أكبر من العمل اليدوي كله، لأن الاستثناء يحتاج خبرة لا توجد عند من يشغّل الروبوت.'},
 {'type':'h','t':'٥) الناس والمهارات وإدارة التغيير'},
 {'type':'p','t':'التحول يغيّر المهارات المطلوبة: أقل إدخال وأكثر تحليل وتفسير وتواصل. والاستغناء وحده يخلق مقاومة تُفشل المشروع، لأن من يخاف على وظيفته لا يتعاون في تصميم ما يستبدله. والمسار العملي إعادة تأهيل صريحة: من إدخال إلى مطابقة استثناءات، ومن مطابقة إلى تحليل انحراف، ومن تحليل إلى دعم قرار.'},
 {'type':'p','t':'وإدارة التغيير ليست جلسة تعريفية. هي تحديد من يتأثر، وما الذي يتغير في عمله اليومي، وتدريب على المهام الجديدة، ومقياس أداء جديد يُحاسب على الجديد لا القديم. وإذا بقي مقياس الأداء على عدد القيود المدخلة، فسيدخل الفريق قيودًا لا حاجة لها ليبدو منتجًا.'},
 {'type':'h','t':'٦) المخاطر والضوابط على المخرجات الآلية'},
 {'type':'p','t':'الأتمتة تنقل الخطأ من الإدخال إلى الإعداد: قاعدة خاطئة تُطبق على ألف معاملة في دقيقة. ولهذا تحتاج المخرجات الآلية ضوابط خاصة: مراجعة عينة دورية، وتقرير استثناءات يُقرأ فعلًا، وحدود على ما يستطيع الروبوت فعله بلا تصريح، وسجل لما فعله ومتى، وإمكانية إيقافه. والمسؤولية لا تنتقل إلى الأداة: من صمم القاعدة يبقى مسؤولًا عن نتيجتها.'},
 {'type':'p','t':'والاعتماد على مورد واحد في الأدوات خطر حقيقي: تغيير سياسة تسعير، أو إيقاف خدمة، أو تغيير واجهة برمجية يوقف العملية كلها. ويُدار بتوثيق المنطق في مكان مستقل عن الأداة، وبخطة بديلة يدوية معروفة، وبعقد يحدد مستوى الخدمة وحق المنشأة في بياناتها.'},
]

s3 = [
 {'type':'p','t':'أثر التحول على القوائم يظهر في التكلفة والسرعة والجودة: انخفاض ساعات العمل المتكرر، وقصر زمن الإقفال، وانخفاض الأخطاء. لكن الأثر لا يظهر تلقائيًا، لأن تكلفة الأتمتة تُرسمل أو تُصرف وتظهر فورًا، والوفر يظهر فقط إذا تغيّر عدد الموظفين أو أُعيد توزيعهم على عمل لم يكن يُنجز. ومن هنا تُبنى حالات الجدوى على الوفر النقدي المتحقق لا على الساعات المحررة.'},
 {'type':'p','t':'وفي الإفصاح، يهم ذكر التغيير الجوهري في نظم المعلومات أو في الإجراءات إذا أثّر في الاعتراف أو القياس، وأي اعتماد جوهري على مزود خارجي، وأي أثر جوهري لتعطل خدمة. ويُضاف إلى ذلك الإفصاح عن استخدام أدوات آلية في إعداد القوائم إذا كان له أثر جوهري على المخاطرة أو الرقابة.'},
 {'type':'p','t':'وفي التطبيق الإداري، تُقاس نتيجة التحول بأرقام لا بشعارات: أيام الإقفال، ونسبة المعاملات الآلية، ونسبة الاستثناءات، وساعات العمل المتكرر لكل موظف، ونسبة الوقت المصروف على التحليل مقابل التسجيل. والرقم الأخير هو المؤشر الحقيقي على أن الوظيفة تغيرت، لأن بقاء الوقت كله في التسجيل يعني أن الأتمتة أضافت أداة ولم تغيّر عملًا.'},
 {'type':'p','t':'ويُحذر من مؤشر مضلل: عدد الروبوتات أو عدد اللوحات المنفذة. العدد يقيس النشاط لا القيمة؛ عشرة روبوتات لعمليات صغيرة لا تساوي روبوتًا واحدًا لعملية جوهرية، ولوحة لا يفتحها أحد ليست تحليلًا.'},
]

s4 = [
 {'type':'h','t':'المثال ١: جدوى أتمتة الفواتير'},
 {'type':'p','t':'١٬٢٠٠ فاتورة شهريًا، ومتوسط زمن المعالجة اليدوية ٦ دقائق، وتكلفة الساعة المحملة ٦٠. الأتمتة تعالج ٨٥٪ آليًا وتترك ١٥٪ للاستثناءات بمتوسط ١٢ دقيقة. تكلفة التطوير ٧٢٬٠٠٠، والصيانة السنوية ١٨٬٠٠٠.'},
 {'type':'calc','title':'الساعات والتكلفة','lines':[
   ['الوضع اليدوي: ١٬٢٠٠ × ٦ دقائق = ١٢٠ ساعة شهريًا','١٬٤٤٠ ساعة سنويًا'],
   ['تكلفة الوضع اليدوي = ١٬٤٤٠ × ٦٠','٨٦٬٤٠٠ سنويًا'],
   ['بعد الأتمتة: ١٨٠ × ١٢ دقيقة = ٣٦ ساعة شهريًا','٤٣٢ ساعة سنويًا = ٢٥٬٩٢٠'],
   ['الوفر السنوي = ٨٦٬٤٠٠ − ٢٥٬٩٢٠ − ١٨٬٠٠٠','٤٢٬٤٨٠'],
   ['الاسترداد = ٧٢٬٠٠٠ ÷ ٤٢٬٤٨٠','١٫٧ سنة']]},
 {'type':'p','t':'المشروع مقبول بالأرقام، لكن السؤال الحقيقي: هل ٤٣٢ ساعة المتبقية قابلة للتوزيع على عمل آخر؟ وهل ١٠٠٨ ساعات محررة ستُستخدم أم ستُضيع في انتظار؟ إن لم يُقرر ذلك مسبقًا، فالوفر ورقي، والتكلفة نقدية.'},
 {'type':'h','t':'المثال ٢: أثر معدل الفشل على الجدوى'},
 {'type':'p','t':'نفس العملية السابقة، لكن الأتمتة تنجح في ٦٠٪ فقط، والاستثناءات تحتاج ٢٥ دقيقة لأنها معقدة وتحتاج خبرة.'},
 {'type':'calc','title':'إعادة الحساب','lines':[
   ['المعالج آليًا ٧٢٠ فاتورة، والمتبقي ٤٨٠ استثناءً',''],
   ['ساعات الاستثناء = ٤٨٠ × ٢٥ دقيقة','٢٠٠ ساعة شهريًا = ٢٬٤٠٠ سنويًا'],
   ['تكلفة الاستثناءات = ٢٬٤٠٠ × ٦٠','١٤٤٬٠٠٠ سنويًا'],
   ['أي أعلى من الوضع اليدوي كله (٨٦٬٤٠٠)','']]},
 {'type':'p','t':'النتيجة أن أتمتة عملية كثيرة الاستثناءات قد تكون أسوأ من تركها يدوية، لأن الروبوت يعالج السهل ويترك الصعب لمن لا يملك خبرته، فترتفع تكلفة الاستثناء الواحد. ولهذا تُقاس الجدوى بمعدل النجاح وبتوزيع التعقيد، لا بحجم العمل الكلي.'},
 {'type':'h','t':'المثال ٣: دقة التنبؤ قبل التحول وبعده'},
 {'type':'p','t':'أربعة أرباع، والفعلي: ١٠٠، و١١٠، و٩٥، و١٢٠. الطريقة القديمة تنبأت بـ١٠٥، و١٠٠، و١٠٠، و١١٠، والطريقة الجديدة بـ١٠٢، و١٠٨، و٩٨، و١١٨.'},
 {'type':'calc','title':'متوسط نسبة الخطأ المطلق','lines':[
   ['القديمة: ٥٪، و٩٫١٪، و٥٫٣٪، و٨٫٣٪','المتوسط ٦٫٩٪'],
   ['الجديدة: ٢٪، و١٫٨٪، و٣٫٢٪، و١٫٧٪','المتوسط ٢٫٢٪'],
   ['التحسن في الدقة','٤٫٧ نقطة مئوية']]},
 {'type':'p','t':'والدقة ليست هدفًا في نفسها: قيمتها في القرار الذي تعتمد عليه. تنبؤ أدق بـ٤٫٧ نقطة يعني مخزون أمان أقل ومخاطرة نفاد أقل، ويُقاس ذلك بالتكلفة المحررة لا بنسبة التحسن. ولو لم يتغير القرار، فالدقة الإضافية تحسين تقني لا قيمة إدارية.'},
]

s5 = [
 {'type':'ul','items':[
  'التحول ينقل الوقت من التسجيل إلى التحليل والقرار.',
  'احذف ثم بسّط ثم وحّد ثم أتمت، وليس العكس.',
  'أتمتة العملية الروبوتية للقواعد الثابتة، والذكاء الاصطناعي للتصنيف والتنبؤ.',
  'الساعات المحررة ليست وفرًا حتى تُستخدم أو تخرج من التكلفة.',
  'تكلفة الصيانة السنوية تُدخل في الجدوى من البداية.',
  'معدل الفشل وتوزيع التعقيد يحددان جدوى الأتمتة أكثر من حجم العمل.',
  'مركز الخدمة المشتركة يشترط خدمة محددة ومقياس وملكية.',
  'الإقفال المستمر يكشف الخطأ في يومه لا بعد شهر.',
  'المسؤولية لا تنتقل إلى الأداة: من صمم القاعدة مسؤول عن نتيجتها.',
  'الاعتماد على مورد واحد خطر يُدار بتوثيق المنطق وخطة بديلة.'],
 },
 {'type':'note','t':'خطأ شائع: حساب الوفر بالساعات فقط. الساعة المحررة لا تظهر في القوائم؛ تُترجم إلى تكلفة فقط إذا انخفض عدد الموظفين أو أُعيد توزيعهم على عمل جديد بقيمة. والصحيح أن تُعرض الجدوى بحالتين: وفر نقدي، وقيمة بديلة محددة.'},
 {'type':'note','t':'خطأ شائع آخر: أتمتة عملية قبل توحيدها. ثلاث نسخ من الإجراء تُنتج ثلاث نسخ آلية، ويصبح تصحيح العيب في الكود أصعب من تصحيحه في الورق.'},
]

ar['summary'] = [
 {'type':'ul','items':[
  'التحول التقني يغيّر شكل وظيفة التمويل لا حجمها فقط.',
  'الطبقة المتكررة تُؤتمت، والطبقة الحكمية تبقى بشرية.',
  'الترتيب: احذف، بسّط، وحّد، أتمت.',
  'كل أداة لها موضع: قواعد ثابتة، تصنيف وتنبؤ، تحليل وشرح.',
  'الجدوى تُحسب بالساعات والتطوير والصيانة والقيمة البديلة.',
  'معدل الفشل وتكلفة الاستثناء قد يقلبان الجدوى.',
  'مركز مشترك ومركز تميز يمنعان تعدد النسخ من الحقيقة.',
  'المخرجات الآلية تحتاج عينة ومراجعة استثناءات وسجلًا وحدودًا.',
  'إعادة التأهيل شرط للتحول، والاستغناء وحده يُفشله.'],
 },
 {'type':'p','t':'الخلاصة: وحّد الإجراء قبل الأتمتة، واحسب الصيانة والاستثناءات، وقرر مسبقًا أين تذهب الساعات المحررة، وغيّر مقياس الأداء ليقيس الجديد لا القديم.'},
]

ar['formulas'] = [
 {'n':'الساعات الحالية','f':'عدد المعاملات × دقائق المعالجة ÷ ٦٠','note':'شهريًا أو سنويًا'},
 {'n':'الساعات بعد الأتمتة','f':'(المعاملات الآلية × ٠) + (الاستثناءات × دقائق الاستثناء) ÷ ٦٠','note':'الاستثناء هو المتغير الحاسم'},
 {'n':'الوفر السنوي','f':'تكلفة الساعات قبل − بعد − تكلفة الصيانة','note':'بالقيمة لا بالساعات'},
 {'n':'الاسترداد','f':'تكلفة التطوير ÷ الوفر السنوي','note':'يُقارن بحد المنشأة'},
 {'n':'متوسط الخطأ المطلق','f':'مجموع (|الفعلي − المتنبأ| ÷ الفعلي) ÷ عدد الفترات','note':'مقياس دقة التنبؤ'},
 {'n':'نسبة الأتمتة','f':'المعاملات الآلية ÷ إجمالي المعاملات','note':'تُقرأ مع نسبة الاستثناء'},
 {'n':'تكلفة الاستثناء','f':'عدد الاستثناءات × دقائق المعالجة × تكلفة الدقيقة','note':'قد تتجاوز وفر الأتمتة'},
 {'n':'أيام الإقفال','f':'تاريخ الاعتماد − تاريخ نهاية الفترة','note':'مؤشر أثر التحول'},
]

ar['mcq'] = [
 {'q':'ما الترتيب الصحيح قبل أتمتة عملية؟','opts':['احذف ثم بسّط ثم وحّد ثم أتمت','أتمت ثم بسّط ثم وحّد','وحّد ثم احذف بعد الأتمتة','أتمت كل نسخة كما هي'],'a':0,'why':'أتمتة عملية غير موحدة تُنتج نسخًا آلية من الفوضى.'},
 {'q':'١٬٢٠٠ فاتورة × ٦ دقائق شهريًا. كم ساعة سنويًا؟','opts':['١٬٤٤٠ ساعة','١٢٠ ساعة','٢٬٤٠٠ ساعة','٧٢٠ ساعة'],'a':0,'why':'١٢٠ ساعة شهريًا × ١٢ = ١٬٤٤٠ ساعة.'},
 {'q':'متى تكون الأتمتة غير مجدية رغم انخفاض الساعات؟','opts':['عندما تكون الاستثناءات كثيرة ومعقدة وتستهلك وقتًا أكبر','عندما تكون تكلفة الساعة منخفضة','عندما يكون الحجم كبيرًا','عندما تكون القواعد ثابتة'],'a':0,'why':'الروبوت يعالج السهل ويترك الصعب، فترتفع تكلفة الاستثناء الواحد.'},
 {'q':'لماذا لا تُعد الساعات المحررة وفرًا بحد ذاتها؟','opts':['لأنها لا تظهر في القوائم حتى تُستخدم أو تخرج من التكلفة','لأنها تُحسب بالدقائق','لأنها لا تُقاس','لأنها تُرسمل'],'a':0,'why':'الوفر النقدي يتحقق بانخفاض عدد الموظفين أو إعادة توزيعهم على عمل جديد.'},
 {'q':'ما الأداة الأنسب لتصنيف كميات كبيرة من المستندات؟','opts':['التعلم الآلي','أتمتة القواعد الثابتة وحدها','جدول بيانات يدوي','لوحة مؤشرات'],'a':0,'why':'التصنيف يحتاج نموذجًا يتعلم من بيانات سابقة، لا قاعدة ثابتة.'},
 {'q':'لماذا تُدخل تكلفة الصيانة السنوية في جدوى الأتمتة؟','opts':['لأن الروبوت يتعطل عند تحديث الأنظمة ويحتاج صيانة مستمرة','لأنها تكلفة تُرسمل','لأنها لا تتغير','لأنها تُحسب مرة واحدة'],'a':0,'why':'إغفال الصيانة هو سبب فشل كثير من حالات الجدوى.'},
 {'q':'ما ميزة مركز الخدمة المشتركة في التحول؟','opts':['توحيد الإجراء وتسهيل الأتمتة','إلغاء الحاجة إلى الضوابط','زيادة عدد النسخ','إلغاء مقاييس الخدمة'],'a':0,'why':'النسخة الواحدة تُقلل التكرار وتجعل الأتمتة ممكنة، بشرط خدمة ومقياس ومالك محدد.'},
 {'q':'من المسؤول عن نتيجة قاعدة آلية خاطئة طُبقت على ألف معاملة؟','opts':['من صمم القاعدة واعتمدها','الأداة نفسها','مزود البرنامج وحده','لا أحد، لأن الخطأ آلي'],'a':0,'why':'المسؤولية لا تنتقل إلى الأداة؛ من صمم القاعدة يبقى مسؤولًا عن نتيجتها.'},
]

ar['essay'] = [
 {'q':'اشرح كيف يغيّر التحول التقني وظيفة التمويل، وما الطبقات التي تُؤتمت والتي لا تُؤتمت.','a':[
   'العمل ثلاث طبقات: متكرر ذو قواعد، وحكمي، وتحليلي؛ الأتمتة تلتقط الأولى وتحرر وقتًا للثانية والثالثة.',
   'الترتيب الصحيح: احذف الخطوة إن أمكن، ثم بسّط، ثم وحّد، ثم أتمت.',
   'الأدوات تختلف: قواعد ثابتة لأتمتة العمليات الروبوتية، وتعلم آلي للتصنيف والتنبؤ، وتحليلات للفهم والشرح.',
   'الخطر أن تُستخدم الساعات المحررة في تكرار العمل نفسه، فتبقى الوظيفة مسجلة للأرقام بسرعة أعلى.']},
 {'q':'كيف تُقاس جدوى مشروع أتمتة، وما البنود التي يغفلها كثير من الحالات؟','a':[
   'الساعات المحررة × تكلفة الساعة المحملة، مطروحًا منها تكلفة التطوير والتشغيل والصيانة السنوية.',
   'القيمة البديلة للساعات إذا استُخدمت في عمل أعلى قيمة، أو الوفر النقدي إذا خرجت من التكلفة.',
   'البنود المهملة: الصيانة عند تغير الأنظمة، وتكلفة الاستثناءات المعقدة، وانخفاض الإنتاجية في فترة التعلم.',
   'تُعرض الجدوى بحالتين: وفر نقدي متحقق، وقيمة بديلة محددة، مع معدل الفشل وعدد الاستثناءات.']},
 {'q':'ما ضوابط المخرجات الآلية ومخاطر الاعتماد على الأدوات؟','a':[
   'مراجعة عينة دورية، وتقرير استثناءات يُقرأ فعلًا، وحدود لما يستطيع الروبوت فعله بلا تصريح.',
   'سجل لما فعله ومتى، وإمكانية إيقافه، ومسؤولية واضحة لمن صمم القاعدة واعتمدها.',
   'مخاطر الاعتماد على مورد واحد: تغيير التسعير أو إيقاف الخدمة أو تغيير الواجهة يوقف العملية.',
   'تُدار بتوثيق المنطق خارج الأداة، وخطة بديلة يدوية معروفة، وعقد يحدد مستوى الخدمة وحق المنشأة في بياناتها.']},
]

en = {}
en['title'] = 'Technology-Enabled Finance Transformation'
en['sub'] = 'Part 1 · Section F — moving from data entry to analysis and decision support, robotic process automation and artificial intelligence, shared service centres and continuous close, change management and skills, with numeric examples on automation payback and forecast accuracy.'

en['tree'] = [
 {'t':'What changes','kids':['From recording to analysis and support','Automation targets repetitive work','The decision stays human, the data speeds it']},
 {'t':'The tools','kids':['RPA for fixed rules','AI for classification and prediction','Cloud, analytics and dashboards','Integration instead of double entry']},
 {'t':'Operating model','kids':['A shared service centre with one procedure','Continuous close instead of monthly','A centre of excellence for analytics','Clear ownership and authority']},
 {'t':'Automation economics','kids':['Released hours are not savings until used','Development, maintenance and risk cost','Payback and the failure rate in complex work']},
 {'t':'People and risk','kids':['Redeployment, not only replacement','Single-vendor dependence','Controls over automated output','Data quality is the precondition']},
]

e1 = [
 {'type':'p','t':'Technology-enabled finance transformation is the shift of work from manual recording to automation and analysis: instead of an accountant keying a thousand invoices, they are read, matched and recorded automatically, and the accountant looks at exceptions and decides. That changes the shape of the function, not only its size, because the accountant\'s value moves from entry speed to the quality of judgement.'},
 {'type':'p','t':'The idea this chapter rests on: automation is measured by released hours that are actually used, not by released hours on paper. A project that saves 5,000 hours a year and leaves the team unchanged, with the time re-spent on meetings and reports nobody asked for, has saved nothing. The saving reaches the statements only if it leaves the cost base or enters new work of value.'},
 {'type':'p','t':'The tools are not equal: robotic process automation suits repetitive work with fixed rules, artificial intelligence suits classification, prediction and anomaly detection, and analytics suits understanding and explanation. The common error is asking a simple tool for a complex decision, or a sophisticated tool for routine work that a unified procedure would have solved.'},
 {'type':'note','t':'The governing rule: no automation before the procedure is unified. Automating a process that exists in three versions in three departments produces three automated versions of the chaos, and it becomes harder to correct because the defect is now in code rather than on paper.'},
]

e2 = [
 {'type':'h','t':'1) What changes in the finance function'},
 {'type':'p','t':'Work divides into three layers: repetitive rule-based work (posting, reconciliation, periodic reporting), judgement work (estimation, policy, investment decisions), and analytical work (explaining variance, assessing performance, supporting decisions). Automation takes the first layer and frees time for the second and third. The risk is that the freed time is spent repeating the first layer in another form, leaving the function a faster recorder of numbers.'},
 {'type':'h','t':'2) The tools and where they fit'},
 {'type':'table','title':'Tool and fit','head':['Tool','Suits','Does not suit'],
  'rows':[['Robotic process automation','Fixed rules, high volume, defined steps','Cases with many exceptions or judgement'],
          ['Machine learning','Classification, prediction, anomaly detection in dense data','Thin, unclean data or decisions that must be explained'],
          ['Analytics and dashboards','Monitoring indicators and explaining variance','Replacing management judgement with an automatic decision'],
          ['System integration','Removing double entry','Data without a unified identifier']]},
 {'type':'p','t':'Automation on fixed rules produces a fast and limited gain: fast because the rule is known, limited because the process itself does not improve, it is simply executed faster. Process redesign may remove the step instead of automating it, which is a far larger gain. The right order is eliminate, simplify, standardise, then automate.'},
 {'type':'p','t':'In artificial intelligence the limits are not only technical: the model needs clean data, enough history and human review of output, and explainability where the decision affects a customer or a statutory obligation. A model whose decision cannot be explained is unfit for a decision that must be defended before a regulator, even when it is more accurate than a person.'},
 {'type':'h','t':'3) The operating model: shared centre and continuous close'},
 {'type':'p','t':'A shared service centre gathers repetitive work from the units into one place with a unified procedure and a defined service measure, so duplication falls and automation becomes easier because there is one version. Its precondition is a defined service, a service level and an owner, otherwise the centre becomes a queue of requests with nobody accountable.'},
 {'type':'p','t':'Continuous close is the result of automation and integration: instead of accumulating transactions to month end, they are matched and posted daily, and the monthly close becomes a verification step rather than a marathon. Its effect is that an error surfaces on its day rather than four weeks later, by which time it has entered reports and decisions.'},
 {'type':'p','t':'An analytics centre of excellence is added: a small team owning the tools and standards and serving the other departments, instead of each department building its own analysis on a different logic. Its function is to prevent multiple versions of the truth, the same principle as a single database in an ERP.'},
 {'type':'h','t':'4) The economics of automation'},
 {'type':'p','t':'The case rests on four lines: released hours multiplied by the loaded hourly cost, the cost of development and operation, the annual maintenance cost when systems or rules change, and the alternative value of the hours if used for higher-value work. Omitting the third line is why many business cases fail, because the robot breaks at the first system update and needs continuous maintenance.'},
 {'type':'p','t':'Success is also measured by failure rate: the share of transactions needing human intervention, the handling time of exceptions, and the number of robot breakdowns. Automation that succeeds on 90% of transactions and fails on a complex 10% can consume more time in exceptions than the whole manual process, because an exception needs expertise the robot operator does not have.'},
 {'type':'h','t':'5) People, skills and change management'},
 {'type':'p','t':'Transformation changes the skills required: less entry and more analysis, interpretation and communication. Replacement alone creates resistance that fails the project, because whoever fears for their job will not cooperate in designing what replaces them. The practical route is explicit redeployment: from entry to exception handling, from matching to variance analysis, from analysis to decision support.'},
 {'type':'p','t':'Change management is not an introductory session. It identifies who is affected, what changes in their daily work, trains on the new tasks, and sets a new performance measure that rewards the new work. If the measure stays on the number of entries keyed, the team will create entries it does not need in order to look productive.'},
 {'type':'h','t':'6) Risk and controls over automated output'},
 {'type':'p','t':'Automation moves error from entry to configuration: a wrong rule applied to a thousand transactions in a minute. Automated output therefore needs its own controls: periodic sample review, an exception report that is actually read, limits on what the robot may do without approval, a log of what it did and when, and the ability to stop it. Responsibility does not transfer to the tool: whoever designed the rule remains accountable for its result.'},
 {'type':'p','t':'Single-vendor dependence in the tools is a real risk: a pricing change, a service withdrawal or an interface change stops the whole process. It is managed by documenting the logic independently of the tool, keeping a known manual fallback, and a contract that sets service levels and the entity\'s right to its data.'},
]

e3 = [
 {'type':'p','t':'The effect on the statements shows in cost, speed and quality: fewer hours of repetitive work, a shorter close, fewer errors. But the effect does not appear automatically, because automation cost is capitalised or expensed and appears at once, while the saving appears only if headcount changes or people are redeployed to work that was not being done. Business cases are therefore built on realised cash saving, not on released hours.'},
 {'type':'p','t':'On disclosure, a material change in information systems or procedures matters where it affects recognition or measurement, as does material dependence on an external provider and the material effect of a service outage. Disclosure also covers the use of automated tools in preparing the statements where it materially affects risk or control.'},
 {'type':'p','t':'In management use, the outcome is measured in numbers rather than slogans: days to close, the share of automated transactions, the exception rate, repetitive hours per employee, and the share of time spent on analysis rather than recording. The last is the real indicator that the function has changed, because time still spent entirely on recording means automation added a tool without changing work.'},
 {'type':'p','t':'One measure misleads: the number of robots or dashboards delivered. The count measures activity, not value; ten robots for small processes are not worth one for a material process, and a dashboard nobody opens is not analysis.'},
]

e4 = [
 {'type':'h','t':'Example 1: the invoice automation case'},
 {'type':'p','t':'1,200 invoices a month, average manual handling 6 minutes, loaded hourly cost 60. Automation handles 85% automatically and leaves 15% as exceptions at an average of 12 minutes. Development costs 72,000 and annual maintenance 18,000.'},
 {'type':'calc','title':'Hours and cost','lines':[
   ['Manual: 1,200 × 6 minutes = 120 hours a month','1,440 hours a year'],
   ['Manual cost = 1,440 × 60','86,400 a year'],
   ['After: 180 × 12 minutes = 36 hours a month','432 hours = 25,920'],
   ['Annual saving = 86,400 − 25,920 − 18,000','42,480'],
   ['Payback = 72,000 ÷ 42,480','1.7 years']]},
 {'type':'p','t':'The project passes on the numbers, but the real question is whether the remaining 432 hours can be redeployed and whether the 1,008 released hours will be used or lost in waiting. If that is not decided in advance, the saving is on paper and the cost is cash.'},
 {'type':'h','t':'Example 2: the effect of failure rate on the case'},
 {'type':'p','t':'The same process, but automation succeeds on only 60%, and exceptions take 25 minutes because they are complex and need expertise.'},
 {'type':'calc','title':'Recomputing','lines':[
   ['Automated 720 invoices, leaving 480 exceptions',''],
   ['Exception hours = 480 × 25 minutes','200 hours a month = 2,400 a year'],
   ['Exception cost = 2,400 × 60','144,000 a year'],
   ['Higher than the entire manual process (86,400)','']]},
 {'type':'p','t':'The result is that automating a process full of exceptions can be worse than leaving it manual, because the robot takes the easy cases and leaves the hard ones to people without the expertise, so the cost per exception rises. The case is therefore built on success rate and the distribution of complexity, not on total volume.'},
 {'type':'h','t':'Example 3: forecast accuracy before and after'},
 {'type':'p','t':'Four quarters, actual: 100, 110, 95, 120. The old method forecast 105, 100, 100, 110, and the new one 102, 108, 98, 118.'},
 {'type':'calc','title':'Mean absolute percentage error','lines':[
   ['Old: 5%, 9.1%, 5.3%, 8.3%','Average 6.9%'],
   ['New: 2%, 1.8%, 3.2%, 1.7%','Average 2.2%'],
   ['Accuracy improvement','4.7 percentage points']]},
 {'type':'p','t':'Accuracy is not a goal in itself: its value lies in the decision that depends on it. A forecast 4.7 points more accurate means lower safety stock and lower stockout risk, and that is measured in the cost released rather than in the percentage improvement. If the decision does not change, the extra accuracy is a technical improvement with no management value.'},
]

e5 = [
 {'type':'ul','items':[
  'Transformation moves time from recording to analysis and decisions.',
  'Eliminate, simplify, standardise, then automate, in that order.',
  'RPA for fixed rules, AI for classification and prediction.',
  'Released hours are not savings until used or removed from cost.',
  'Annual maintenance is in the case from the start.',
  'Failure rate and complexity distribution decide viability more than volume.',
  'A shared service centre needs a defined service, measure and owner.',
  'Continuous close surfaces an error on its day, not after a month.',
  'Responsibility does not move to the tool: the rule designer owns the result.',
  'Single-vendor dependence is managed by documented logic and a fallback.'],
 },
 {'type':'note','t':'Common mistake: computing the saving in hours only. A released hour does not appear in the statements; it becomes a cost saving only if headcount falls or people move to new work of value. The case should show both: realised cash saving and a defined alternative value.'},
 {'type':'note','t':'Another common mistake: automating a process before unifying it. Three versions of a procedure produce three automated versions, and fixing the defect in code is harder than fixing it on paper.'},
]

en['summary'] = [
 {'type':'ul','items':[
  'Transformation changes the shape of the finance function, not only its size.',
  'The repetitive layer is automated; the judgement layer stays human.',
  'The order is eliminate, simplify, standardise, automate.',
  'Each tool has a place: fixed rules, classification and prediction, analysis and explanation.',
  'The case covers hours, development, maintenance and alternative value.',
  'Failure rate and exception cost can reverse the case.',
  'A shared centre and a centre of excellence prevent multiple versions of the truth.',
  'Automated output needs samples, exception review, a log and limits.',
  'Redeployment is a condition of transformation; replacement alone fails it.'],
 },
 {'type':'p','t':'The conclusion: unify the procedure before automating, count maintenance and exceptions, decide in advance where the released hours go, and change the performance measure to the new work rather than the old.'},
]

en['formulas'] = [
 {'n':'Current hours','f':'Transactions × handling minutes ÷ 60','note':'Monthly or annual'},
 {'n':'Hours after automation','f':'(Automated transactions × 0) + (exceptions × exception minutes) ÷ 60','note':'Exceptions are the decisive variable'},
 {'n':'Annual saving','f':'Cost of hours before − after − maintenance cost','note':'In value, not hours'},
 {'n':'Payback','f':'Development cost ÷ annual saving','note':'Compared with the entity threshold'},
 {'n':'Mean absolute percentage error','f':'Sum of (|actual − forecast| ÷ actual) ÷ periods','note':'Forecast accuracy measure'},
 {'n':'Automation rate','f':'Automated transactions ÷ total transactions','note':'Read with the exception rate'},
 {'n':'Exception cost','f':'Exceptions × handling minutes × cost per minute','note':'Can exceed the automation saving'},
 {'n':'Days to close','f':'Approval date − period end date','note':'Transformation effect indicator'},
]

en['mcq'] = [
 {'q':'What is the correct order before automating a process?','opts':['Eliminate, simplify, standardise, automate','Automate, simplify, standardise','Standardise after automating','Automate each version as it is'],'a':0,'why':'Automating an unstandardised process produces automated versions of chaos.'},
 {'q':'1,200 invoices at 6 minutes each per month. How many hours a year?','opts':['1,440 hours','120 hours','2,400 hours','720 hours'],'a':0,'why':'120 hours a month × 12 = 1,440 hours.'},
 {'q':'When is automation not worthwhile despite lower hours?','opts':['When exceptions are many and complex and consume more time','When the hourly cost is low','When volume is high','When the rules are fixed'],'a':0,'why':'The robot takes easy cases and leaves hard ones, raising the cost per exception.'},
 {'q':'Why are released hours not a saving in themselves?','opts':['Because they do not appear in the statements until used or removed from cost','Because they are measured in minutes','Because they are not measurable','Because they are capitalised'],'a':0,'why':'A cash saving needs headcount reduction or redeployment to new work of value.'},
 {'q':'Which tool best suits classifying large volumes of documents?','opts':['Machine learning','Fixed-rule automation alone','A manual spreadsheet','A dashboard'],'a':0,'why':'Classification needs a model learning from prior data, not a fixed rule.'},
 {'q':'Why is annual maintenance included in the automation case?','opts':['Because the robot breaks at system updates and needs continuous maintenance','Because it is capitalised','Because it never changes','Because it is charged once'],'a':0,'why':'Omitting maintenance is a common cause of failed business cases.'},
 {'q':'What is the benefit of a shared service centre in transformation?','opts':['One procedure, which makes automation possible','No controls are needed','More versions of the process','No service measures'],'a':0,'why':'One version reduces duplication and enables automation, given a defined service, measure and owner.'},
 {'q':'Who is accountable for the result of a wrong automated rule applied to a thousand transactions?','opts':['Whoever designed and approved the rule','The tool itself','The software vendor alone','Nobody, because the error is automated'],'a':0,'why':'Responsibility does not move to the tool; the rule designer owns the result.'},
]

en['essay'] = [
 {'q':'Explain how transformation changes the finance function and which layers are automated and which are not.','a':[
   'Work has three layers: repetitive rule-based, judgement, and analytical; automation takes the first and frees time for the second and third.',
   'The right order is to eliminate the step where possible, then simplify, standardise and automate.',
   'Tools differ: fixed rules for RPA, machine learning for classification and prediction, analytics for understanding and explanation.',
   'The risk is that freed time is spent repeating the same work, leaving the function a faster recorder of numbers.']},
 {'q':'How is an automation case measured, and what do most cases omit?','a':[
   'Released hours × loaded hourly cost, less development and operation cost and annual maintenance.',
   'The alternative value of the hours if used for higher-value work, or the cash saving if they leave the cost base.',
   'Omitted items: maintenance when systems change, the cost of complex exceptions, and productivity loss during learning.',
   'The case is presented in two states: realised cash saving and a defined alternative value, with the failure rate and exception count.']},
 {'q':'What controls cover automated output and what are the risks of tool dependence?','a':[
   'Periodic sample review, an exception report that is actually read, and limits on what the robot may do without approval.',
   'A log of what it did and when, the ability to stop it, and clear accountability for whoever designed and approved the rule.',
   'Single-vendor risk: a pricing change, service withdrawal or interface change stops the process.',
   'Managed by documenting the logic outside the tool, a known manual fallback, and a contract with service levels and the right to the data.']},
]

data = {
 'slug':'p1-21',
 'crumb_ar':'الجزء الأول · القسم و · الموضوع ٢١',
 'crumb_en':'Part 1 · Section F · Topic 21',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p1-21.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
