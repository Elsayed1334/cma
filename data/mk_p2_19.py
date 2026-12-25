# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'الأخلاقيات على مستوى المنظمة والاستدامة'
ar['sub'] = 'الجزء الثاني · القسم و — الثقافة الأخلاقية ونبرة القيادة، والبرامج الأخلاقية، والاستدامة والمسؤولية الاجتماعية، وإفصاح ESG، والتكاليف البيئية، وأخلاقيات البيانات والخصوصية، مع أمثلة رقمية محلولة.'

ar['tree'] = [
 {'t':'الثقافة الأخلاقية','kids':[
   'نبرة القيادة تُحدد السلوك','المكافأة تُعلّم أكثر من المدونة',
   'القناة الآمنة تكشف ما تخفيه الأرقام']},
 {'t':'البرنامج الأخلاقي','kids':[
   'مدونة وسياسات وتدريب','لجنة وقناة إبلاغ ومساءلة',
   'القياس والمتابعة تُبقيه حيًا']},
 {'t':'الاستدامة','kids':[
   'ثلاثة أبعاد: ربح ومجتمع وبيئة','تكلفة اليوم مقابل منفعة الغد',
   'المسؤولية الاجتماعية جزء من الاستراتيجية']},
 {'t':'إفصاح ESG','kids':[
   'مقاييس بيئية واجتماعية وحوكمية','أطر GRI والتقرير المتكامل',
   'خطر الغسل الأخضر']},
 {'t':'أخلاقيات البيانات','kids':[
   'خصوصية وموافقة وأمن','تحيّز الخوارزمية',
   'الشفافية والمسؤولية عن القرار الآلي']},
]

s1 = [
 {'type':'p','t':'السلوك الأخلاقي في المنشأة لا يُصنع بالمدونة وحدها بل بما يحدث كل يوم: من يُرقّى، ومن يُعاقب، وما يُغضى عنه. والموظف يتعلم القواعد من ردود الفعل لا من النصوص، فإذا كوفئ من حقق الرقم بأي طريقة تعلّم الجميع أن الرقم هو القيمة الوحيدة. وهذا ما يسمّى نبرة القيادة، وهي أقوى من أي سياسة مكتوبة.'},
 {'type':'p','t':'والفكرة التي يقوم عليها الفصل: الأخلاق على مستوى المنظمة نظام لا فضيلة فردية. النظام يشمل مدونة وسياسات وتدريبًا وقناة إبلاغ ولجنة ومساءلة وقياسًا. وإذا غاب عنصر واحد انهار الباقي: مدونة بلا قناة إبلاغ تُنتج صمتًا، وقناة بلا حماية تُنتج انتقامًا، وحماية بلا مساءلة تُنتج استهانة.'},
 {'type':'p','t':'والاستدامة امتداد لهذا المنطق في الزمن: قرار يُربح اليوم ويُخسّر غدًا ليس قرارًا جيدًا ولو كان رقمه السنوي مرتفعًا. والاستدامة لا تعني التضحية بالربح بل حساب الأثر الكامل، بما فيه الأثر البيئي والاجتماعي، في القرار نفسه. والمنشأة التي تتجاهل هذا الأثر تدفعه لاحقًا في صورة غرامات أو مقاطعة أو تكلفة رأس مال أعلى.'},
 {'type':'note','t':'القاعدة الحاكمة: البرنامج الأخلاقي يُقاس بما يحدث حين يصطدم بالأداء، لا بما هو مكتوب. والاختبار العملي: هل يمكن لموظف أن يرفض طلبًا مخالفًا ويبقى في وظيفته؟ إن كان الجواب لا فالبرنامج زينة، وإن كان نعم فهو نظام.'},
]

s2 = [
 {'type':'h','t':'١) الثقافة ونبرة القيادة'},
 {'type':'p','t':'نبرة القيادة تعني أن السلوك المتوقع من الإدارة العليا هو نفسه المطلوب من الجميع، وأن الإدارة لا تستثني نفسها. وأقوى إشارة سلبية أن يُعفى مسؤول كبير من قاعدة طُبقت على موظف صغير، لأن ذلك يقول إن القواعد للمستويات الدنيا فقط، وينهار بعدها أي التزام.'},
 {'type':'p','t':'والمكافآت هي الأداة الحقيقية: إذا كان الحافز على الحجم وحده، سيبيع الجميع بأي شرط. وإذا أُضيف إلى الحافز مؤشر على جودة الإيراد ونسبة المرتجعات والشكاوى، تعلّم الجميع أن الطريقة جزء من النتيجة. والمنشأة التي تكافئ النتيجة وتتحدث عن الطريقة تُعلّم الطريقة أولًا ثم تنساها.'},
 {'type':'p','t':'والقناة الآمنة للإبلاغ ضرورية لأن معظم المخالفات تُعرف من الداخل لا من الأرقام. ويجب أن تكون سرية ومحمية من الانتقام، وأن تُدار بجهة مستقلة عن المشتكى منه، وأن يُبلَّغ المبلّغ بالنتيجة. والقناة التي لا يعرف أحد أنها موجودة، أو التي لا يعود منها جواب، تموت بعد أول استخدام.'},
 {'type':'h','t':'٢) مكونات البرنامج الأخلاقي'},
 {'type':'p','t':'البرنامج ستة مكونات: مدونة سلوك واضحة بلغة مفهومة، وسياسات تفصيلية للهدايا وتضارب المصالح والاستخدام المقبول للأصول، وتدريب دوري لا شكلي، ولجنة أخلاقيات تنظر الحالات، وقناة إبلاغ آمنة، ومساءلة متسقة تشمل المستويات العليا.'},
 {'type':'p','t':'ويُضاف إليها القياس: عدد البلاغات، ونسبة التحقيق فيها، ومتوسط زمن الإغلاق، وحالات المخالفة المتكررة، ونتائج استبيان الثقافة. والقياس مهم لأن البرنامج بلا مؤشرات لا يُعرف هل يعمل أم أنه وثيقة على رف، ولأن الانخفاض المفاجئ في عدد البلاغات قد يعني ثقة أو يعني يأسًا.'},
 {'type':'h','t':'٣) الاستدامة والمسؤولية الاجتماعية'},
 {'type':'p','t':'الاستدامة تعني تلبية احتياجات الحاضر دون إضعاف قدرة الأجيال القادمة، وتُقاس بثلاثة أبعاد: الربح والأثر الاجتماعي والأثر البيئي. والمسؤولية الاجتماعية هي التزام المنشأة تجاه المجتمع، وتشمل العاملين وسلامتهم، والمجتمع المحلي، والبيئة، وسلوك المنتج.'},
 {'type':'p','t':'والاستدامة تصبح قرارًا ماليًا حين تُدخل في التقييم: تكلفة الطاقة والمياه، ورسوم الكربون، والتخلص من النفايات، ومخاطر السمعة، وتكلفة الالتزام المستقبلي. والمنشأة التي تحسب تكلفة اليوم وتترك تكلفة الغد خارج التحليل تُبالغ في ربحية المشروع وتُخفي التزامًا آتيًا.'},
 {'type':'p','t':'والخطر أن تتحول الاستدامة إلى حملة تسويقية بلا تغيير في العمليات، وهو ما يسمّى الغسل الأخضر. والعلامة الفارقة أن يكون للاستدامة هدف قابل للقياس وميزانية ومسؤول، وأن تُذكر فيها الأهداف غير المحققة كما تُذكر المحققة. والادعاء الذي لا يقابله رقم هو مخاطرة سمعة لا استراتيجية.'},
 {'type':'h','t':'٤) إفصاح ESG'},
 {'type':'p','t':'إفصاح ESG يغطي البيئة والمجتمع والحوكمة: الانبعاثات، واستهلاك الطاقة والمياه، والسلامة المهنية، وتنوع العاملين، واستقلال المجلس، وسياسة الفساد. والأطر الشائعة تشمل GRI للتأثير في أصحاب المصلحة، والتقرير المتكامل الذي يربط رأس المال المالي بغيره من رؤوس المال.'},
 {'type':'p','t':'وقيمة الإفصاح للمحلل أنه يكشف مخاطر لا تظهر في القوائم: التزام بيئي محتمل، أو تعرّض لرسوم كربون، أو اعتماد على سلسلة توريد غير مستقرة اجتماعيًا. والخطر أن تكون المقاييس غير موحدة، فيصعب المقارنة، وأن يكون الإفصاح انتقائيًا يعرض الجيد ويُهمل السيئ.'},
 {'type':'h','t':'٥) أخلاقيات البيانات'},
 {'type':'p','t':'البيانات أصبحت أصلًا، وأخلاقياتها ثلاثة أسئلة: ما البيانات التي يجوز جمعها؟ وكيف تُستخدم وتُحفظ؟ ومن مسؤول عن القرار المبني عليها؟ والخصوصية تعني جمع الحد اللازم بموافقة مفهومة، والاحتفاظ به للمدة اللازمة فقط، وحمايته من الوصول غير المصرح به.'},
 {'type':'p','t':'والتحيّز في الخوارزميات خطر جديد: النموذج يتعلم من بيانات تاريخية فيها تحيّز فيُعيد إنتاجه بأسلوب يبدو موضوعيًا. والقرار الآلي لا ينقل المسؤولية إلى الآلة، فمن اعتمد النموذج مسؤول عن نتيجته، ولذلك يُطلب توثيق الافتراضات واختبار النتائج على مجموعات مختلفة.'},
 {'type':'p','t':'والشفافية تعني أن يعرف العميل أن قرارًا آليًا اتُّخذ بشأنه وأن يستطيع الاعتراض عليه. والمنشأة التي تخفي ذلك تخالف المصداقية وتُعرّض نفسها للمساءلة القانونية والسمعية، وتفقد حق استخدام البيانات الذي كان يمكن أن يستمر لو أُعلن بوضوح.'},
]

s3 = [
 {'type':'p','t':'في القوائم، تظهر المسؤولية البيئية كالتزامات: مخصص إعادة تأهيل الموقع، والتزام إزالة التلوث، ورسوم الكربون، وخسائر الانخفاض في أصول قد تصبح غير قابلة للاستخدام. وتظهر المسؤولية الاجتماعية كتكاليف سلامة وتدريب ومزايا، وتظهر أخلاقيات البيانات كتكلفة حماية ومخاطر غرامات محتملة.'},
 {'type':'p','t':'وفي الإفصاح، تُعلن الالتزامات البيئية المحتملة إذا كانت محتملة وقابلة للتقدير، وتُذكر السياسات والمخاطر الجوهرية. ويُلاحظ أن كثيرًا من الالتزامات البيئية تُكتشف متأخرة فتظهر كخسارة مفاجئة، والمنشأة الجيدة تُفصح عنها قبل أن تصبح نزاعًا.'},
 {'type':'p','t':'وفي التطبيق الإداري، تُدار الاستدامة بمؤشرات مرتبطة بالأداء: كثافة الطاقة، ونسبة النفايات المعاد تدويرها، ومعدل الإصابات، ومعدل دوران العاملين، وعدد شكاوى الخصوصية. والمؤشر الذي لا يدخل في تقييم الأداء لا يُدار، ولو كان في التقرير السنوي.'},
]

s4 = [
 {'type':'h','t':'المثال ١: مخصص إعادة تأهيل بيئي'},
 {'type':'p','t':'منشأة تعمل في موقع يجب تأهيله بعد ٥ سنوات بتكلفة مقدّرة ٦٠٠٬٠٠٠، ومعدل الخصم ٨٪ (معامل القيمة الحالية ٠٫٦٨١).'},
 {'type':'calc','title':'قياس الالتزام','lines':[['التكلفة الاسمية','٦٠٠٬٠٠٠'],['القيمة الحالية','٦٠٠٬٠٠٠ × ٠٫٦٨١ = ٤٠٨٬٦٠٠'],['يُعترف به كالتزام وأصل','٤٠٨٬٦٠٠'],['استهلاك الأصل على ٥ سنوات','٨١٬٧٢٠ سنويًا'],['زيادة الالتزام (فائدة)','نحو ٣٢٬٧٠٠ في السنة الأولى']]},
 {'type':'p','t':'القراءة: الالتزام يُقاس بالقيمة الحالية لا بالتكلفة الاسمية، لأن الدفع بعد ٥ سنوات لا يساوي دفع اليوم. والفرق ١٩١٬٤٠٠ هو أثر الخصم، ويظهر لاحقًا كزيادة في الالتزام تُحمّل كتكلفة تمويل. وإغفال الخصم يبالغ في الالتزام وفي الأصل معًا.'},
 {'type':'h','t':'المثال ٢: قرار استثمار أخضر'},
 {'type':'p','t':'معدات جديدة تكلفتها ٩٠٠٬٠٠٠ تخفض الطاقة ١٥٠٬٠٠٠ سنويًا وتخفض رسوم الكربون ٣٠٬٠٠٠، والعمر ٦ سنوات، ومعدل الخصم ١٠٪ (معامل ٤٫٣٥٥)، والضريبة ٢٥٪.'},
 {'type':'calc','title':'صافي القيمة الحالية','lines':[['الوفورات النقدية','١٥٠٬٠٠٠ + ٣٠٬٠٠٠ = ١٨٠٬٠٠٠'],['بعد الضريبة','١٨٠٬٠٠٠ × ٠٫٧٥ = ١٣٥٬٠٠٠'],['القيمة الحالية','١٣٥٬٠٠٠ × ٤٫٣٥٥ = ٥٨٧٬٩٠٠'],['صافي القيمة','٥٨٧٬٩٠٠ − ٩٠٠٬٠٠٠ = سالب ٣١٢٬١٠٠'],['مع منفعة سمعة مقدّرة','لا تُحتسب إلا إذا كانت قابلة للقياس']]},
 {'type':'p','t':'القراءة: القرار سالب بـ ٣١٢٬١٠٠ على الأرقام المالية المباشرة، فلا يُقبل بحجة الاستدامة وحدها. والمسار الصحيح إما رفع الوفورات (طاقة أعلى أو رسوم كربون أعلى) أو خفض التكلفة، أو الاعتراف بأنها قرار امتثال إلزامي لا قرار استثمار. وتسمية القرار بما هو يمنع التبرير العام.'},
 {'type':'h','t':'المثال ٣: تكلفة حادث خصوصية بيانات'},
 {'type':'p','t':'تسرّب بيانات ٥٠٬٠٠٠ عميل، وتكلفة الإشعار والاستجابة ٤ لكل عميل، وغرامة ٢٪ من إيراد ٤٠٬٠٠٠٬٠٠٠، وفقد ٣٪ من العملاء بهامش ٦٠ لكل عميل سنويًا.'},
 {'type':'table','title':'تقدير التكلفة الكلية','head':['البند','الحساب','القيمة'],'rows':[
   ['الإشعار والاستجابة','٥٠٬٠٠٠ × ٤','٢٠٠٬٠٠٠'],
   ['الغرامة','٤٠٬٠٠٠٬٠٠٠ × ٢٪','٨٠٠٬٠٠٠'],
   ['فقد العملاء (سنة)','٥٠٬٠٠٠ × ٣٪ × ٦٠','٩٠٬٠٠٠'],
   ['الإجمالي','—','١٬٠٩٠٬٠٠٠']]},
 {'type':'p','t':'القراءة: التكلفة ١٬٠٩٠٬٠٠٠ مقابل تكلفة ضوابط حماية قد تكون ١٥٠٬٠٠٠. والقرار هنا ليس أخلاقيًا فقط بل اقتصادي: احتمال التسرّب ٥٪ يجعل الأثر المتوقع ٥٤٬٥٠٠ وهو أقل من تكلفة الضابط، لكن الأثر الكارثي والغرامة والسمعة تُرجّح الضابط. وهذا هو الجمع بين الأخلاق والتقييم.'},
 {'type':'h','t':'المثال ٤: قياس برنامج أخلاقي'},
 {'type':'p','t':'مقارنة برنامجين بمعطيات سنة واحدة.'},
 {'type':'table','title':'مؤشرات البرنامج','head':['المؤشر','البرنامج أ','البرنامج ب'],'rows':[
   ['عدد البلاغات','١٢','٤٥'],
   ['نسبة المُحقَّق فيها','٢٥٪','٨٥٪'],
   ['متوسط زمن الإغلاق','٩٠ يومًا','٣٥ يومًا'],
   ['حالات تكررت بعد إغلاقها','٦','٢'],
   ['نسبة رضا المبلّغين','٣٠٪','٧٥٪']]},
 {'type':'p','t':'القراءة: البرنامج ب أفضل رغم كثرة بلاغاته، لأن كثرة البلاغات في بيئة آمنة علامة ثقة لا علامة فساد. والبرنامج أ يبدو «أنظف» بعدد ١٢ بلاغًا، لكن نسبة التحقيق ٢٥٪ وزمن الإغلاق ٩٠ يومًا وتكرار ٦ حالات تكشف قناة ميتة. والقاعدة أن عدد البلاغات لا يُقرأ منفردًا أبدًا.'},
]

s5 = [
 {'type':'ul','t':'نقاط للحفظ','items':[
   'نبرة القيادة والمكافأة تُعلّمان أكثر من المدونة.',
   'البرنامج الأخلاقي: مدونة وسياسات وتدريب ولجنة وقناة ومساءلة وقياس.',
   'القناة الآمنة بلا حماية تُنتج انتقامًا لا بلاغات.',
   'الاستدامة ثلاثة أبعاد: ربح ومجتمع وبيئة.',
   'الغسل الأخضر ادعاء بلا رقم أو ميزانية أو مسؤول.',
   'الالتزام البيئي يُقاس بالقيمة الحالية.',
   'القرار الآلي لا ينقل المسؤولية إلى الآلة.',
   'كثرة البلاغات في بيئة آمنة علامة ثقة.']},
 {'type':'h','t':'أخطاء شائعة'},
 {'type':'p','t':'الخطأ الأول: اعتبار المدونة كافية. الثاني: إعفاء المستويات العليا من القواعد. الثالث: قناة إبلاغ بلا حماية أو بلا رد. الرابع: قبول مشروع بيئي لأنه «أخضر» ولو كان رقمه سالبًا بلا مبرر. الخامس: إفصاح ESG انتقائي يعرض الجيد فقط. السادس: الاعتماد على نموذج آلي دون اختبار تحيّز.'},
 {'type':'p','t':'والخطأ السابع: قراءة انخفاض عدد البلاغات كتحسّن. الثامن: قياس الالتزام البيئي بالتكلفة الاسمية بلا خصم. التاسع: جمع بيانات بلا حد أو مدة احتفاظ. العاشر: تسمية قرار امتثال إلزامي قرارًا استثماريًا، فيُقيَّم بمعدل عائد ويُرفض لأن معياره خاطئ.'},
]

ar['summary'] = [
 {'type':'p','t':'الأخلاق المنظمية نظام يُبنى بالمدونة والسياسات والتدريب واللجنة والقناة الآمنة والمساءلة والقياس، ويُحكم بما يحدث عند التعارض مع الأداء لا بما هو مكتوب. والاستدامة تُدخل الأثر البيئي والاجتماعي في القرار نفسه بثلاثة أبعاد، وتُقاس بمؤشرات تدخل تقييم الأداء، مع خطر الغسل الأخضر حين يصبح الادعاء بديلًا عن التغيير. وأخلاقيات البيانات تجمع الخصوصية والموافقة والأمن والتحيّز والشفافية، والمسؤولية عن القرار الآلي تبقى على من اعتمده.'},
]

ar['formulas'] = [
 {'n':'الالتزام البيئي بالقيمة الحالية','f':'التكلفة المقدّرة × معامل الخصم','note':'الفرق يُحمّل كتكلفة تمويل لاحقًا'},
 {'n':'صافي القيمة للمشروع الأخضر','f':'الوفورات بعد الضريبة × معامل السنوات − التكلفة','note':'لا تُضاف منفعة سمعة بلا قياس'},
 {'n':'الأثر المتوقع لحادث بيانات','f':'احتمال الحادث × التكلفة الكلية','note':'يُقارن بتكلفة الضوابط'},
 {'n':'نسبة التحقيق في البلاغات','f':'عدد المُحقَّق فيه ÷ عدد البلاغات','note':'مع زمن الإغلاق والتكرار'},
 {'n':'كثافة الطاقة','f':'الطاقة المستهلكة ÷ الإنتاج','note':'مؤشر استدامة قابل للمقارنة'},
]

ar['mcq'] = [
 {'q':'ما أهم إشارة على ضعف الثقافة الأخلاقية؟','opts':['إعفاء المستويات العليا من قواعد طُبقت على غيرهم','وجود مدونة مكتوبة','تدريب سنوي إلزامي','قناة إبلاغ سرية'],'a':0,'why':'الاستثناء لكبار المسؤولين يقول إن القواعد للمستويات الدنيا.'},
 {'q':'التزام بيئي ٦٠٠٬٠٠٠ بعد ٥ سنوات ومعامل الخصم ٠٫٦٨١. القيمة المعترف بها؟','opts':['٤٠٨٬٦٠٠','٦٠٠٬٠٠٠','٩١٢٬٠٠٠','٣٠٠٬٠٠٠'],'a':0,'why':'الالتزام يُقاس بالقيمة الحالية لا بالاسمية.'},
 {'q':'ما الغسل الأخضر؟','opts':['ادعاء استدامة بلا تغيير في العمليات','إفصاح كامل عن الانبعاثات','تدقيق بيئي مستقل','خفض استهلاك الطاقة'],'a':0,'why':'الادعاء الذي لا يقابله رقم وميزانية ومسؤول.'},
 {'q':'ماذا تعني كثرة البلاغات في قناة آمنة؟','opts':['علامة ثقة وفاعلية القناة','علامة فساد متزايد','فشل البرنامج الأخلاقي','ضرورة إغلاق القناة'],'a':0,'why':'تُقرأ مع نسبة التحقيق وزمن الإغلاق لا منفردة.'},
 {'q':'من المسؤول عن قرار اتُّخذ بنموذج آلي فيه تحيّز؟','opts':['من اعتمد النموذج واستخدمه','النموذج نفسه','مزوّد البيانات فقط','لا أحد لأن القرار آلي'],'a':0,'why':'القرار الآلي لا ينقل المسؤولية إلى الآلة.'},
 {'q':'مشروع أخضر صافي قيمته سالب ٣١٢٬١٠٠ بلا منفعة قابلة للقياس. ما التصنيف الصحيح؟','opts':['قرار استثماري مرفوض أو امتثال إلزامي يُقيَّم بأقل تكلفة','قرار مقبول لأن الاستدامة أولوية','قرار بلا حاجة للتقييم','قرار تشغيلي لا رأسمالي'],'a':0,'why':'تسمية القرار تحدد معياره، والتبرير العام بالاستدامة خطأ.'},
 {'q':'أي بند يظهر في القوائم بسبب المسؤولية البيئية؟','opts':['مخصص إعادة تأهيل الموقع','إيراد مؤجل','رأس مال مدفوع','شهرة'],'a':0,'why':'الالتزام البيئي يظهر كمخصص وزيادة على الالتزام.'},
 {'q':'ما الحد الأدنى لقياس فعالية برنامج أخلاقي؟','opts':['عدد البلاغات مع نسبة التحقيق وزمن الإغلاق والتكرار','عدد صفحات المدونة','عدد الاجتماعات','قيمة الميزانية فقط'],'a':0,'why':'القياس يحتاج مؤشرات نتائج لا مؤشرات نشاط.'},
]

ar['essay'] = [
 {'q':'اشرح مكونات البرنامج الأخلاقي وكيف يُقاس.','a':[
   'مدونة سلوك واضحة وسياسات تفصيلية للهدايا وتضارب المصالح واستخدام الأصول.',
   'تدريب دوري ولجنة أخلاقيات وقناة إبلاغ آمنة محمية من الانتقام.',
   'مساءلة متسقة تشمل المستويات العليا، وإبلاغ المبلّغ بالنتيجة.',
   'القياس: عدد البلاغات ونسبة التحقيق وزمن الإغلاق والتكرار ونتائج استبيان الثقافة.',
   'عدد البلاغات لا يُقرأ منفردًا لأن انخفاضه قد يعني ثقة أو يأسًا.']},
 {'q':'كيف تُدخل الاستدامة في قرار استثماري، وما خطر الغسل الأخضر؟','a':[
   'تُحسب التكاليف والوفورات البيئية نقديًا وتُخصم كأي تدفق: الطاقة والمياه والكربون والنفايات.',
   'الالتزامات البيئية تُقاس بالقيمة الحالية وتُعترف كمخصص وأصل مقابل.',
   'لا تُضاف منفعة سمعة إلا إذا كانت قابلة للقياس، وإلا فالقرار إما استثماري بأرقامه أو امتثال إلزامي بأقل تكلفة.',
   'الغسل الأخضر ادعاء بلا هدف قابل للقياس أو ميزانية أو مسؤول، ويكشفه ذكر الأهداف غير المحققة.',
   'الخطر أنه يخلق مسؤولية سمعية وقانونية أكبر من الفائدة التسويقية.']},
 {'q':'ما أخلاقيات البيانات التي تهم المحاسب الإداري؟','a':[
   'الخصوصية: جمع الحد اللازم بموافقة مفهومة ومدة احتفاظ محددة.',
   'الأمن: حماية البيانات من الوصول غير المصرح به، وتقدير تكلفة الحادث مقابل تكلفة الضوابط.',
   'التحيّز: اختبار النماذج على مجموعات مختلفة وتوثيق الافتراضات لأن البيانات التاريخية تنقل تحيّزها.',
   'الشفافية: إبلاغ العميل بالقرار الآلي وإتاحة الاعتراض عليه.',
   'المسؤولية تبقى على من اعتمد النموذج، ولا تنتقل إلى الآلة.']},
]

en = {}
en['title'] = 'Organizational ethics, sustainability and data ethics'
en['sub'] = 'Part 2 · Section F — ethical culture and tone at the top, ethics programmes, sustainability and social responsibility, ESG disclosure, environmental costs and data ethics, with worked examples.'

en['tree'] = [
 {'t':'Ethical culture','kids':[
   'Tone at the top sets conduct','Rewards teach more than a code',
   'A safe channel reveals what numbers hide']},
 {'t':'The ethics programme','kids':[
   'Code, policies, training','Committee, hotline, accountability',
   'Measurement keeps it alive']},
 {'t':'Sustainability','kids':[
   'Profit, society and environment','Cost today against benefit tomorrow',
   'Social responsibility is strategy']},
 {'t':'ESG disclosure','kids':[
   'Environmental, social, governance metrics','GRI and integrated reporting',
   'The greenwashing risk']},
 {'t':'Data ethics','kids':[
   'Privacy, consent, security','Algorithmic bias',
   'Transparency and accountability']},
]

e1 = [
 {'type':'p','t':'Ethical conduct in a company is not made by a code but by what happens daily: who is promoted, who is punished, what is ignored. Employees learn the rules from reactions, not documents, so if whoever hits the number by any means is rewarded, everyone learns the number is the only value. That is tone at the top, and it is stronger than any written policy.'},
 {'type':'p','t':'The idea behind this chapter: ethics at the organizational level is a system, not an individual virtue. The system includes a code, policies, training, a reporting channel, a committee, accountability and measurement. Remove one element and the rest collapse: a code with no channel produces silence, a channel with no protection produces retaliation, and protection with no accountability produces indifference.'},
 {'type':'p','t':'Sustainability extends the same logic over time: a decision that earns today and loses tomorrow is not a good decision even with a high annual number. Sustainability does not mean sacrificing profit but counting the full effect, environmental and social, in the decision itself. A company that ignores it pays later as fines, boycotts or a higher cost of capital.'},
 {'type':'note','t':'The governing rule: an ethics programme is measured by what happens when it collides with performance, not by what is written. The practical test: can an employee refuse a non-compliant request and keep the job? If not, the programme is decoration; if yes, it is a system.'},
]

e2 = [
 {'type':'h','t':'1) Culture and tone at the top'},
 {'type':'p','t':'Tone at the top means the conduct expected of senior management is the same demanded of everyone, and management does not exempt itself. The strongest negative signal is a senior officer excused from a rule applied to a junior employee, because that says the rules are for lower levels, and every commitment collapses after it.'},
 {'type':'p','t':'Rewards are the real tool: if the incentive is volume alone, everyone will sell on any terms. Add a measure of revenue quality, returns and complaints, and everyone learns that method is part of the result. A company that rewards the result and talks about the method teaches the method first and then forgets it.'},
 {'type':'p','t':'A safe reporting channel matters because most violations are known from inside, not from the numbers. It must be confidential, protected from retaliation, run by a party independent of the accused, and it must tell the reporter the outcome. A channel nobody knows about, or one that never answers, dies after its first use.'},
 {'type':'h','t':'2) Components of an ethics programme'},
 {'type':'p','t':'Six components: a clear code in plain language, detailed policies on gifts, conflicts of interest and acceptable use of assets, periodic training that is not a formality, an ethics committee that hears cases, a safe reporting channel, and consistent accountability that reaches senior levels.'},
 {'type':'p','t':'Add measurement: number of reports, share investigated, average time to close, repeat violations, and culture survey results. Measurement matters because a programme without indicators cannot be shown to work, and a sudden fall in reports may mean trust or may mean despair.'},
 {'type':'h','t':'3) Sustainability and social responsibility'},
 {'type':'p','t':'Sustainability means meeting present needs without weakening future generations\' ability to meet theirs, measured on three dimensions: profit, social effect and environmental effect. Social responsibility is the company\'s commitment to society: employees and their safety, the local community, the environment and product conduct.'},
 {'type':'p','t':'Sustainability becomes a financial decision when it enters the evaluation: energy and water cost, carbon charges, waste disposal, reputation risk, and the cost of future compliance. A company that counts today\'s cost and leaves tomorrow\'s out of the analysis overstates the project\'s return and hides a coming obligation.'},
 {'type':'p','t':'The risk is sustainability becoming a marketing campaign with no change in operations, which is greenwashing. The test is whether sustainability has a measurable target, a budget and an owner, and whether missed targets are reported as readily as met ones. A claim with no number behind it is a reputation risk, not a strategy.'},
 {'type':'h','t':'4) ESG disclosure'},
 {'type':'p','t':'ESG disclosure covers environment, society and governance: emissions, energy and water use, occupational safety, workforce diversity, board independence and anti-corruption policy. Common frameworks include GRI for stakeholder impact and integrated reporting, which links financial capital to the other capitals.'},
 {'type':'p','t':'Its value to the analyst is revealing risks absent from the statements: a potential environmental obligation, exposure to carbon charges, or dependence on a socially unstable supply chain. The risk is that measures are not standardized, so comparison is hard, and that disclosure is selective, showing the good and omitting the bad.'},
 {'type':'h','t':'5) Data ethics'},
 {'type':'p','t':'Data has become an asset, and its ethics turns on three questions: what data may be collected, how is it used and stored, and who is accountable for decisions built on it? Privacy means collecting the minimum needed with meaningful consent, keeping it only as long as needed, and protecting it from unauthorized access.'},
 {'type':'p','t':'Algorithmic bias is a newer risk: a model learns from historical data containing bias and reproduces it in a way that looks objective. An automated decision does not move responsibility to the machine, so whoever approved the model owns its outcome, which is why assumptions are documented and results tested across groups.'},
 {'type':'p','t':'Transparency means the customer knows an automated decision was made about them and can object to it. A company that hides this breaks credibility, exposes itself to legal and reputational challenge, and loses the right to use data that could have continued if it had been disclosed clearly.'},
]

e3 = [
 {'type':'p','t':'In the statements, environmental responsibility shows as obligations: a site restoration provision, a contamination clean-up liability, carbon charges, and impairment of assets that may become unusable. Social responsibility shows as safety, training and benefit costs, and data ethics as protection cost and potential fines.'},
 {'type':'p','t':'Disclosure states environmental obligations where probable and estimable, and describes policies and material risks. Many environmental obligations are discovered late and appear as a sudden loss, and a well-run company discloses before they become a dispute.'},
 {'type':'p','t':'In management use, sustainability is run on indicators tied to performance: energy intensity, share of waste recycled, injury rate, staff turnover, and the number of privacy complaints. An indicator outside performance appraisal is not managed, however prominent in the annual report.'},
]

e4 = [
 {'type':'h','t':'Example 1: an environmental restoration provision'},
 {'type':'p','t':'A company operates a site that must be restored in five years at an estimated cost of 600,000, with an 8% discount rate (present value factor 0.681).'},
 {'type':'calc','title':'Measuring the obligation','lines':[['Nominal cost','600,000'],['Present value','600,000 × 0.681 = 408,600'],['Recognized as liability and asset','408,600'],['Depreciation over five years','81,720 a year'],['Unwinding of the liability','about 32,700 in year one']]},
 {'type':'p','t':'Reading: the obligation is measured at present value, not nominal cost, because paying in five years is not paying today. The 191,400 difference is the discount effect, later appearing as an increase in the liability charged as a financing cost. Ignoring discounting overstates both the liability and the asset.'},
 {'type':'h','t':'Example 2: a green investment decision'},
 {'type':'p','t':'New equipment costs 900,000, saves 150,000 of energy a year and 30,000 of carbon charges, has a six-year life, a 10% discount rate (factor 4.355) and 25% tax.'},
 {'type':'calc','title':'Net present value','lines':[['Cash savings','150,000 + 30,000 = 180,000'],['After tax','180,000 × 0.75 = 135,000'],['Present value','135,000 × 4.355 = 587,900'],['Net present value','587,900 − 900,000 = negative 312,100'],['With a reputation benefit','counted only if measurable']]},
 {'type':'p','t':'Reading: the decision is negative by 312,100 on direct financial numbers and cannot be approved on sustainability grounds alone. The right path is to raise the savings (more energy or higher carbon charges), cut the cost, or recognize it as a mandatory compliance decision rather than an investment. Naming the decision correctly prevents general justification.'},
 {'type':'h','t':'Example 3: the cost of a data privacy incident'},
 {'type':'p','t':'A breach of 50,000 customer records, notification and response cost of 4 per customer, a fine of 2% of revenue of 40,000,000, and loss of 3% of customers at a margin of 60 per customer a year.'},
 {'type':'table','title':'Total cost estimate','head':['Item','Computation','Amount'],'rows':[
   ['Notification and response','50,000 × 4','200,000'],
   ['Fine','40,000,000 × 2%','800,000'],
   ['Customer loss (one year)','50,000 × 3% × 60','90,000'],
   ['Total','—','1,090,000']]},
 {'type':'p','t':'Reading: 1,090,000 against a protection control that may cost 150,000. The decision is economic as well as ethical: a 5% breach probability gives an expected effect of 54,500, below the control cost, yet the catastrophic outcome, fine and reputation favour the control. That is ethics and evaluation together.'},
 {'type':'h','t':'Example 4: measuring an ethics programme'},
 {'type':'p','t':'Two programmes compared on one year of data.'},
 {'type':'table','title':'Programme indicators','head':['Indicator','Programme A','Programme B'],'rows':[
   ['Reports received','12','45'],
   ['Share investigated','25%','85%'],
   ['Average time to close','90 days','35 days'],
   ['Cases recurring after closure','6','2'],
   ['Reporter satisfaction','30%','75%']]},
 {'type':'p','t':'Reading: B is better despite more reports, because many reports in a safe environment signal trust, not corruption. A looks cleaner with 12 reports, but a 25% investigation rate, 90-day closure and six recurrences reveal a dead channel. The number of reports is never read alone.'},
]

e5 = [
 {'type':'ul','t':'Memory points','items':[
   'Tone at the top and rewards teach more than a code.',
   'Programme: code, policies, training, committee, channel, accountability, measurement.',
   'A channel without protection produces retaliation, not reports.',
   'Sustainability has three dimensions: profit, society, environment.',
   'Greenwashing is a claim with no number, budget or owner.',
   'An environmental obligation is measured at present value.',
   'An automated decision does not move responsibility to the machine.',
   'Many reports in a safe environment signal trust.']},
 {'type':'h','t':'Common mistakes'},
 {'type':'p','t':'Treating the code as sufficient. Exempting senior levels from the rules. A channel with no protection and no reply. Approving a green project because it is green even with a negative number and no justification. Selective ESG disclosure showing only the good. Relying on a model without testing for bias.'},
 {'type':'p','t':'Also: reading a fall in reports as improvement. Measuring an environmental obligation at nominal cost. Collecting data with no limit or retention period. Calling a mandatory compliance decision an investment, so it is judged on a return measure and rejected on the wrong criterion.'},
]

en['summary'] = [
 {'type':'p','t':'Organizational ethics is a system built from a code, policies, training, a committee, a safe channel, accountability and measurement, and judged by what happens when it collides with performance rather than by what is written. Sustainability brings environmental and social effect into the decision on three dimensions, measured by indicators that enter performance appraisal, with greenwashing the risk when a claim replaces change. Data ethics joins privacy, consent, security, bias and transparency, and responsibility for an automated decision stays with whoever approved it.'},
]

en['formulas'] = [
 {'n':'Environmental obligation at present value','f':'Estimated cost × discount factor','note':'The difference is charged later as financing cost'},
 {'n':'NPV of a green project','f':'After-tax savings × annuity factor − cost','note':'No reputation benefit without measurement'},
 {'n':'Expected effect of a data incident','f':'Incident probability × total cost','note':'Compared with control cost'},
 {'n':'Report investigation rate','f':'Cases investigated ÷ reports received','note':'Read with closure time and recurrence'},
 {'n':'Energy intensity','f':'Energy consumed ÷ output','note':'A comparable sustainability indicator'},
]

en['mcq'] = [
 {'q':'What is the strongest sign of a weak ethical culture?','opts':['Senior levels exempt from rules applied to others','Having a written code','Mandatory annual training','A confidential reporting channel'],'a':0,'why':'Exempting senior officers says the rules are for lower levels.'},
 {'q':'An environmental obligation of 600,000 in five years with a factor of 0.681. Amount recognized?','opts':['408,600','600,000','912,000','300,000'],'a':0,'why':'The obligation is measured at present value, not nominal cost.'},
 {'q':'What is greenwashing?','opts':['A sustainability claim with no change in operations','Full disclosure of emissions','An independent environmental audit','Reducing energy use'],'a':0,'why':'A claim with no number, budget or owner behind it.'},
 {'q':'What does a high number of reports to a safe channel mean?','opts':['Trust and an effective channel','Growing corruption','A failed ethics programme','The channel should close'],'a':0,'why':'It is read with investigation rate and closure time, never alone.'},
 {'q':'Who is accountable for a biased automated decision?','opts':['Whoever approved and used the model','The model itself','Only the data provider','No one, because it is automated'],'a':0,'why':'An automated decision does not move responsibility to the machine.'},
 {'q':'A green project has an NPV of negative 312,100 with no measurable benefit. What is the right classification?','opts':['A rejected investment, or a mandatory compliance decision judged at least cost','Acceptable because sustainability comes first','Needing no evaluation','An operating not a capital decision'],'a':0,'why':'Naming the decision sets its criterion, and general justification is a mistake.'},
 {'q':'Which item appears in the statements because of environmental responsibility?','opts':['A site restoration provision','Deferred revenue','Paid-in capital','Goodwill'],'a':0,'why':'An environmental obligation appears as a provision and its unwinding.'},
 {'q':'What is the minimum to measure ethics programme effectiveness?','opts':['Reports with investigation rate, closure time and recurrence','Number of code pages','Number of meetings','Budget size alone'],'a':0,'why':'Measurement needs outcome indicators, not activity indicators.'},
]

en['essay'] = [
 {'q':'Explain the components of an ethics programme and how it is measured.','a':[
   'A clear code and detailed policies on gifts, conflicts of interest and asset use.',
   'Periodic training, an ethics committee, and a safe channel protected from retaliation.',
   'Consistent accountability reaching senior levels, and telling the reporter the outcome.',
   'Measurement: reports, investigation rate, closure time, recurrence, culture survey.',
   'The number of reports is never read alone, since a fall may mean trust or despair.']},
 {'q':'How is sustainability brought into an investment decision, and what is the greenwashing risk?','a':[
   'Environmental costs and savings are quantified in cash and discounted like any flow: energy, water, carbon, waste.',
   'Environmental obligations are measured at present value and recognized as a provision and matching asset.',
   'A reputation benefit is counted only if measurable; otherwise the decision is either investment on its numbers or compliance at least cost.',
   'Greenwashing is a claim without a measurable target, budget or owner, exposed by reporting missed targets.',
   'Its risk is reputational and legal exposure larger than any marketing gain.']},
 {'q':'What data ethics matter to a management accountant?','a':[
   'Privacy: collecting the minimum with meaningful consent and a defined retention period.',
   'Security: protecting data from unauthorized access and weighing incident cost against control cost.',
   'Bias: testing models across groups and documenting assumptions, since historical data carries its bias.',
   'Transparency: telling the customer an automated decision was made and allowing objection.',
   'Accountability stays with whoever approved the model and does not transfer to the machine.']},
]

data = {
 'slug':'p2-19',
 'crumb_ar':'الجزء الثاني · القسم و · الموضوع ١٩',
 'crumb_en':'Part 2 · Section F · Topic 19',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p2-19.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
