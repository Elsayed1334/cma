# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'معايير IMA الأخلاقية وحل المعضلات'
ar['sub'] = 'الجزء الثاني · القسم و — المبادئ الأربعة، والمعايير الأربعة، والسلوك المحظور، وخطوات حل المعضلة الأخلاقية، والاستقالة متى، مع حالات عملية محلولة.'

ar['tree'] = [
 {'t':'المبادئ الأربعة','kids':[
   'الصدق والعدالة والموضوعية والمسؤولية','مبادئ توجّه النية',
   'المعايير تفصّل السلوك']},
 {'t':'المعايير الأربعة','kids':[
   'الكفاءة والسرية والنزاهة والمصداقية',
   'السرية ليست حجبًا عن الجهة المختصة',
   'المصداقية تعني إبلاغ ما يعرفه']},
 {'t':'خطوات الحل','kids':[
   'اجمع الوقائع ثم راجع السياسة','اسأل الجهة المختصة',
   'استنفد القنوات قبل الاستقالة']},
 {'t':'السلوك المحظور','kids':[
   'تضارب مصالح غير معلن','هدايا ورشاوى ومعلومات داخلية',
   'استخدام معلومات العمل لمنفعة شخصية']},
 {'t':'الاستقالة','kids':[
   'آخر خيار لا أول رد فعل','بعد استنفاد القنوات',
   'وتوثيق الأسباب']},
]

s1 = [
 {'type':'p','t':'المحاسب الإداري لا يعمل في فراغ: قراراته تُبنى على أرقام ينتجها هو، وثقة الإدارة في هذه الأرقام هي رأس ماله المهني. ومعايير IMA الأخلاقية ليست قائمة محظورات تُحفظ للامتحان، بل هي الجواب المكتوب عن سؤال يتكرر: ماذا أفعل حين يطلب مني شخص أعلى مني رقمًا أعرف أنه غير صحيح؟'},
 {'type':'p','t':'والفكرة التي يقوم عليها الفصل: المعايير تعمل في مستويين. المبادئ أربعة تُوجّه النية: الصدق، والعدالة، والموضوعية، والمسؤولية. والمعايير أربعة تُوجّه السلوك: الكفاءة، والسرية، والنزاهة، والمصداقية. والمبادئ تشرح لماذا، والمعايير تشرح كيف، ومن يحفظ المعايير وحدها يعرف الأفعال ولا يعرف سببها.'},
 {'type':'p','t':'والخطأ الأشهر هو قراءة السرية كأنها حجب مطلق. السرية تمنع استخدام المعلومات لمنفعة شخصية وتمنع نشرها لغير المختصين، لكنها لا تمنع الإبلاغ للجهة المختصة عن مخالفة، ولا تمنع التعاون مع مراجعة قانونية. ومن يحتجب بالسرية عن مسؤول أعلى يسيء استخدام معيار بدل أن يطبقه.'},
 {'type':'note','t':'القاعدة الحاكمة: الترتيب في حل المعضلة يبدأ بالوقائع لا بالمشاعر. من يبدأ بالغضب يصل إلى الاستقالة أو الاتهام، ومن يبدأ بالوقائع يصل إلى القناة الصحيحة. والخطوات المكتوبة تحمي المهني من قرار متسرع ومن ضغط الوقت معًا.'},
]

s2 = [
 {'type':'h','t':'١) المبادئ الأربعة'},
 {'type':'p','t':'الصدق يعني الإبلاغ الأمين عن المعلومات والتحليلات، والاعتراف بالأخطاء والقيود في العمل، وتقديم المعلومات السلبية كما تُقدَّم الإيجابية. والصدق لا يعني قول كل ما يُعرف، بل عدم تشويه ما يُبلَّغ، ولا يكتمل الصدق إذا انتقى المحاسب ما يعرض بحيث يفهم القارئ عكس الواقع.'},
 {'type':'p','t':'والعدالة تعني عدم التمييز وإعطاء كل طرف حقه، والالتزام بالإبلاغ عن تضارب المصالح. والموضوعية تعني عدم تحيّز المعلومات والتحليل لصالح نتيجة مرغوبة، وعدم التأثر بضغط أو مصلحة شخصية. والمسؤولية تعني الالتزام بالقوانين واللوائح والسلوك المهني، والاعتراف بالعواقب.'},
 {'type':'p','t':'والمبادئ تعمل معًا: الموضوعية بلا صدق تُنتج تحليلًا صحيحًا يُعرض بشكل مضلل، والصدق بلا موضوعية يُنتج أرقامًا كاملة لصالح طرف. والمسؤولية هي التي تحوّل المبادئ من نوايا إلى أفعال حين يكلف تطبيقها ثمنًا.'},
 {'type':'h','t':'٢) المعايير الأربعة'},
 {'type':'p','t':'الكفاءة تعني الحفاظ على معرفة مهنية بالمستوى المطلوب، وأداء الواجبات وفق المعايير الفنية، والاعتراف بالحدود الشخصية وطلب المساعدة عند اللزوم. ومن يقبل عملًا لا يعرفه بحجة الثقة يخالف الكفاءة قبل أن يخالف الصدق، لأن النتيجة الخطأ تُنسَب إليه.'},
 {'type':'p','t':'والسرية تعني عدم إفشاء معلومات العمل إلا بإذن أو بحكم قانوني، وعدم استخدامها لمنفعة شخصية، والحرص على حفظها لدى المرؤوسين. والاستثناءات ثلاثة: الإفصاح المطلوب قانونًا، والإفصاح المصرح به، والمراجعة المهنية التي تُظهر الجودة. والقاعدة أن السرية تحمي المعلومة من الاستخدام لا من المساءلة.'},
 {'type':'p','t':'والنزاهة تعني تجنّب تضارب المصالح الفعلي أو المحتمل، والامتناع عن أي سلوك يُضعف الثقة، والإبلاغ عن تضارب المصالح. والنزاهة لا تعني غياب المصلحة بل الإفصاح عنها والانسحاب من القرار. ومن يشارك في قرار يخص شركة يملك فيها سهمًا بلا إفصاح يخالف النزاهة ولو كان القرار صحيحًا.'},
 {'type':'p','t':'والمصداقية تعني الإبلاغ الأمين عن المعلومات، وتأخير أو منع الإبلاغ فقط عند وجود سبب مهني أو قانوني، وإبلاغ الجهات المختصة عن أي عائق يمنع الحكم المهني. وهذا المعيار هو الذي يحمي المجتمع من معلومة مضللة، وهو الذي يُستخدم في حالات ضغط الرئيس المباشر.'},
 {'type':'h','t':'٣) السلوك المحظور'},
 {'type':'p','t':'المحظور في الكفاءة: القبول بعمل خارج القدرة، وعدم متابعة التطور المهني. وفي السرية: استخدام معلومات داخلية للتداول، أو نقل معلومات لطرف خارجي، أو استخدامها بعد ترك العمل. وفي النزاهة: الهدايا المؤثرة، والرشوة، وتضارب المصالح غير المعلن، وإساءة استخدام الأصول.'},
 {'type':'p','t':'وفي المصداقية: توقيع تقرير بلا فحص كاف، أو إخفاء معلومة جوهرية، أو توجيه تحليل لنتيجة مطلوبة، أو التوقيع على عمل لم يُراجع. وأخطرها في الممارسة العملية ضغط الوقت: تقرير يُطلب في ساعات ويُوقَّع بلا تحقق، والمسؤولية تبقى على من وقّع لا على من استعجل.'},
 {'type':'p','t':'والهدية تصبح مشكلة حين تؤثر في القرار أو تبدو كذلك. والمعيار العملي ليس قيمتها وحدها بل التوقيت والجهة: هدية من مورّد في موسم تجديد عقد، أو في وقت تقييم أدائه، مختلفة عن هدية رمزية في مناسبة عامة. والغموض يُحل بالإفصاح أو بالرفض، لا بالصمت.'},
 {'type':'h','t':'٤) خطوات حل المعضلة الأخلاقية'},
 {'type':'p','t':'الخطوة الأولى: جمع الوقائع، لأن كثيرًا من المعضلات تذوب عند معرفة الحقيقة، وكثيرًا من الشكاوى تُبنى على فهم ناقص. الثانية: تحديد القضايا الأخلاقية: هل المسألة صدق؟ سرية؟ تضارب؟ ثم تحديد المبادئ والمعايير المتصلة.'},
 {'type':'p','t':'الثالثة: مراجعة السياسات والقوانين الداخلية، لأن كثيرًا من الحالات لها إجراء مكتوب. الرابعة: مناقشة مع الرئيس المباشر إن لم يكن طرفًا في المشكلة، ثم مع مستوى أعلى أو مع لجنة الأخلاقيات أو الإدارة القانونية إذا كان الرئيس طرفًا.'},
 {'type':'p','t':'والخامسة: التشاور مع مستشار محايد أو جهة مهنية عند الغموض. والسادسة: اتخاذ القرار وتوثيقه، ثم متابعة النتيجة. والتوثيق ليس بيروقراطية بل حماية: يوضح ما عُرف ومتى، ويمنع إعادة كتابة التاريخ لاحقًا.'},
 {'type':'h','t':'٥) الاستقالة متى'},
 {'type':'p','t':'الاستقالة ليست أول رد فعل ولا تهديدًا يُستخدم للضغط. وهي مناسبة بعد استنفاد القنوات الداخلية، أو حين يكون البقاء مشاركة في مخالفة جارية، أو حين تُطلب من المحاسب تصديق رقم يعرف أنه غير صحيح ويُرفض تصحيحه. وفي كل حالة تُوثَّق الأسباب قبل الخروج، ويُحفظ ما يجوز حفظه من الأدلة.'},
 {'type':'p','t':'والاستقالة الصامتة أسوأ من الاستقالة المعللة: من يترك العمل بلا إبلاغ يترك المخالفة تستمر بلا شاهد. والترتيب الصحيح: إبلاغ، ثم تصعيد، ثم استقالة مع توثيق. والاستقالة التي تُستخدم كتهديد في أول خلاف تُفقد المحاسب أثره المهني لأن التهديد المتكرر لا يُنفَّذ.'},
]

s3 = [
 {'type':'p','t':'في القوائم، أثر الأخلاق يظهر في جودة التقديرات: المخصصات الكافية، والإفصاح الكامل، وعدم تأجيل الخسائر. والمنشأة التي تُدار أخلاقيًا تُنتج أرقامًا أكثر قابلية للتنبؤ، وهذا يُترجم إلى تكلفة رأس مال أقل لأن المستثمر يطلب عائدًا أقل حين تثق في الأرقام.'},
 {'type':'p','t':'وفي الإفصاح، تُعلن مدونة الأخلاقيات وسياسة تضارب المصالح، وأي استثناءات تُمنح لكبار المسؤولين، وأي مخالفات جوهرية للمعايير. والإفصاح عن الاستثناءات أهم من الإفصاح عن المدونة، لأن المدونة تقول ما يُتوقع والاستثناء يقول ما حدث فعلًا.'},
 {'type':'p','t':'وفي التطبيق الإداري، تُبنى الأخلاق في الإجراءات لا في الشعارات: قناة إبلاغ آمنة، ولجنة أخلاقيات، وسياسة هدايا واضحة، وإفصاح دوري عن تضارب المصالح، ومراجعة القرارات الكبيرة بمعيار أخلاقي مكتوب. والمنشأة التي تعاقب من يبلغ ولا تعاقب من يخالف تُعلّم الجميع الصمت.'},
]

s4 = [
 {'type':'h','t':'الحالة ١: ضغط لتحويل مصروف إلى أصل'},
 {'type':'p','t':'مدير مالي يطلب تسجيل مصروف صيانة ٢٤٠٬٠٠٠ كأصل يُستهلك ٤ سنوات لتحسين الربح السنوي، والمصروف لا يطيل عمر الأصل ولا يزيد طاقته.'},
 {'type':'calc','title':'أثر المعالجة على الربح','lines':[['المعالجة الصحيحة','مصروف كامل ٢٤٠٬٠٠٠'],['المعالجة المطلوبة','استهلاك ٦٠٬٠٠٠ سنويًا'],['فرق الربح في السنة الأولى','٢٤٠٬٠٠٠ − ٦٠٬٠٠٠ = ١٨٠٬٠٠٠'],['أثر الضريبة ٢٥٪','ضريبة مؤجلة ٤٥٬٠٠٠']]},
 {'type':'p','t':'القراءة: الطلب يخالف المصداقية والكفاءة، لأنه يخالف معيار الاعتراف بالأصل ولا يغيّر المنفعة المستقبلية. والخطوات: إبلاغ الرئيس بمعيار الاعتراف مكتوبًا، ثم التصعيد للمدير المالي العام أو لجنة المراجعة، ثم التوثيق. والاستقالة لا تُطرح في هذه المرحلة لأن القنوات لم تُستنفد بعد.'},
 {'type':'h','t':'الحالة ٢: هدية من مورّد في وقت التجديد'},
 {'type':'p','t':'مورّد في مرحلة تجديد عقد سنوي قيمته ٣٬٠٠٠٬٠٠٠ يهدي مسؤول المشتريات ساعة بقيمة ١٬٢٠٠ قبل أسبوع من التقييم.'},
 {'type':'table','title':'تقييم الموقف','head':['العنصر','الوضع','الأثر على الحكم'],'rows':[
   ['القيمة','١٬٢٠٠','متوسطة وليست رمزية'],
   ['التوقيت','قبل التقييم بأسبوع','يرفع الشك في التأثير'],
   ['العلاقة','مورّد حالي','تضارب مصالح محتمل'],
   ['السياسة','حد ٥٠٠ يجب الإفصاح فوقه','مخالفة إجرائية واضحة']]},
 {'type':'p','t':'القراءة: الهدية تخالف النزاهة لأنها تخلق تضارب مصالح محتملًا، وتخالف سياسة الشركة صراحة. والمعالجة: رد الهدية أو تسليمها للسجل مع إفصاح، وانسحاب المسؤول من التقييم إن كان القرار يخص هذا المورّد. والإفصاح وحده لا يكفي حين تتجاوز القيمة الحد لأن السياسة تحظر لا تُسجّل.'},
 {'type':'h','t':'الحالة ٣: معلومات داخلية'},
 {'type':'p','t':'محاسب يعرف قبل الإعلان أن نتائج الربع ستكون أقل من التوقعات، ويشتري بذلك لأخيه أسهمًا، ثم يبيعها بعد الإعلان بربح ٤٠٬٠٠٠.'},
 {'type':'calc','title':'أثر المخالفة','lines':[['الربح المحقق','٤٠٬٠٠٠'],['المخالفة','استخدام معلومة داخلية'],['العقوبة المحتملة','غرامات وقد تصل للمسؤولية الجنائية'],['أثر على المنشأة','تحقيق وغرامة وشك في الضوابط']]},
 {'type':'p','t':'القراءة: مخالفة صريحة للسرية والنزاهة والقانون، ولا يوجد تبرير لأن المنفعة شخصية والمعلومة غير معلنة. والمعالجة إبلاغ الإدارة القانونية فورًا، وعدم التصرف في الأسهم، والتعاون في التحقيق. والخطأ الإضافي الشائع هو محاولة إخفاء العملية لأنها تمت باسم شخص آخر.'},
 {'type':'h','t':'الحالة ٤: طلب تعديل تقدير مخصص'},
 {'type':'p','t':'الإدارة تطلب تخفيض مخصص الخسائر الائتمانية من ٤٪ إلى ٢٪ من المدينين البالغين ٢٠٬٠٠٠٬٠٠٠ لأن «التحصيل سيتحسن»، بلا تغيّر في بيانات التحصيل.'},
 {'type':'calc','title':'أثر التخفيض','lines':[['المخصص الحالي ٤٪','٨٠٠٬٠٠٠'],['المخصص المطلوب ٢٪','٤٠٠٬٠٠٠'],['فرق الربح قبل الضريبة','+٤٠٠٬٠٠٠'],['أثر الضريبة ٢٥٪','+١٠٠٬٠٠٠ صافي']]},
 {'type':'p','t':'القراءة: التخفيض يخالف المصداقية لأن التقدير يجب أن يستند إلى بيانات لا إلى توقع بلا دليل، ويخالف الموضوعية لأنه يهدف إلى نتيجة مرغوبة. والمعالجة: طلب الأدلة، ثم عرض تحليل أعمار المدينين وسجل التحصيل، ثم التصعيد للجنة المراجعة إن أُصرّ على الطلب، مع توثيق الرفض.'},
]

s5 = [
 {'type':'ul','t':'نقاط للحفظ','items':[
   'المبادئ: الصدق، العدالة، الموضوعية، المسؤولية.',
   'المعايير: الكفاءة، السرية، النزاهة، المصداقية.',
   'السرية لا تمنع الإبلاغ للجهة المختصة.',
   'تضارب المصالح يُحل بالإفصاح والانسحاب لا بالصمت.',
   'خطوات الحل: وقائع، قضايا، سياسات، تصعيد، تشاور، قرار موثق.',
   'الاستقالة بعد استنفاد القنوات ومع توثيق الأسباب.',
   'الهدية تُحكم بقيمتها وتوقيتها وجهتها.',
   'من وقّع يتحمل المسؤولية ولو استعجل غيره.']},
 {'type':'h','t':'أخطاء شائعة'},
 {'type':'p','t':'الخطأ الأول: قراءة السرية كحجب مطلق عن الإدارة. الثاني: الظن أن الإفصاح عن تضارب المصالح يكفي مع البقاء في القرار. الثالث: الاستقالة قبل استنفاد القنوات. الرابع: التوقيع على عمل لم يُراجع. الخامس: اعتبار الهدية الرمزية بلا حد سياسة مكتوبة.'},
 {'type':'p','t':'والخطأ السادس: حفظ المعايير بلا فهم المبادئ، فيصبح الحكم شكليًا. السابع: تصعيد المشكلة إلى زميل بدل الجهة المختصة، فيتحول الإبلاغ إلى إشاعة. الثامن: الاستقالة الصامتة بلا إبلاغ فتبقى المخالفة مستمرة. التاسع: توثيق القرار بعد النزاع لا قبله، فيصبح التوثيق اتهامًا لا حماية.'},
]

ar['summary'] = [
 {'type':'p','t':'معايير IMA مبادئ أربعة توجّه النية: الصدق والعدالة والموضوعية والمسؤولية، ومعايير أربعة توجّه السلوك: الكفاءة والسرية والنزاهة والمصداقية. وحل المعضلة يبدأ بجمع الوقائع ثم تحديد القضايا ومراجعة السياسات ثم التصعيد داخل المنشأة والتشاور عند الغموض، وينتهي بقرار موثق ومتابعة. والاستقالة آخر الخيارات بعد استنفاد القنوات، ومعها توثيق الأسباب، لأن ترك العمل بلا إبلاغ يُبقي المخالفة قائمة.'},
]

ar['formulas'] = [
 {'n':'أثر إعادة تصنيف مصروف كأصل','f':'المصروف − الاستهلاك السنوي','note':'فرق الربح في سنة القرار'},
 {'n':'الضريبة المؤجلة على الفرق','f':'فرق الربح × معدل الضريبة','note':'تظهر كالتزام ضريبي مؤجل'},
 {'n':'أثر تخفيض نسبة مخصص','f':'(النسبة الحالية − المقترحة) × الوعاء','note':'يزيد الربح قبل الضريبة'},
 {'n':'حد الهدية','f':'القيمة في السياسة مقابل القيمة السوقية','note':'التوقيت والجهة يرفعان الحساسية'},
]

ar['mcq'] = [
 {'q':'ما المبادئ الأربعة في معايير IMA؟','opts':['الصدق والعدالة والموضوعية والمسؤولية','الكفاءة والسرية والنزاهة والمصداقية','الصدق والسرية والكفاءة والعدالة','النزاهة والموضوعية والكفاءة والمسؤولية'],'a':0,'why':'المبادئ توجّه النية، والمعايير الأربعة الأخرى توجّه السلوك.'},
 {'q':'هل تمنع السرية إبلاغ الجهة المختصة عن مخالفة؟','opts':['لا، السرية تمنع الاستخدام الشخصي والنشر لغير المختصين','نعم، السرية مطلقة','نعم إلا بإذن العميل','لا، بل تفرض النشر العام'],'a':0,'why':'السرية تحمي المعلومة من الاستخدام لا من المساءلة.'},
 {'q':'مسؤول مشتريات يشارك في تقييم مورّد يملك فيه أسهمًا. ما المطلوب؟','opts':['الإفصاح والانسحاب من القرار','الإفصاح فقط مع البقاء','عدم الإفصاح لأن الأسهم صغيرة','الاستقالة فورًا'],'a':0,'why':'تضارب المصالح يُحل بالإفصاح والانسحاب معًا.'},
 {'q':'ما أول خطوة في حل معضلة أخلاقية؟','opts':['جمع الوقائع','الاستقالة','إبلاغ زميل','كتابة شكوى'],'a':0,'why':'كثير من المعضلات تذوب عند معرفة الحقيقة كاملة.'},
 {'q':'متى تكون الاستقالة الخيار الصحيح؟','opts':['بعد استنفاد القنوات أو حين يكون البقاء مشاركة في مخالفة','عند أول خلاف مع الرئيس','قبل الإبلاغ','كلما طُلب تعديل تقدير'],'a':0,'why':'الاستقالة آخر الخيارات ومعها توثيق الأسباب.'},
 {'q':'أي معيار يُخالف من يوقّع تقريرًا بلا فحص كافٍ؟','opts':['المصداقية والكفاءة','السرية فقط','العدالة فقط','لا شيء إن كان الرئيس طلب ذلك'],'a':0,'why':'التوقيع يعني المسؤولية، والاستعجال لا ينقلها.'},
 {'q':'مصروف صيانة ٢٤٠٬٠٠٠ سُجّل أصلًا يُستهلك ٤ سنوات. أثر ذلك على ربح السنة الأولى؟','opts':['يزيده ١٨٠٬٠٠٠','يزيده ٢٤٠٬٠٠٠','ينقصه ٦٠٬٠٠٠','لا أثر'],'a':0,'why':'٢٤٠٬٠٠٠ − ٦٠٬٠٠٠ = ١٨٠٬٠٠٠ زيادة غير مبررة.'},
 {'q':'محاسب أفشى معلومة داخلية لأخيه ليتداول. أي معايير خالفها؟','opts':['السرية والنزاهة والمصداقية','الكفاءة فقط','العدالة فقط','لا معيار إن لم يستفد هو'],'a':0,'why':'المنفعة الشخصية غير لازمة لتحقق المخالفة.'},
]

ar['essay'] = [
 {'q':'اشرح المبادئ والمعايير الأخلاقية والفرق بينهما.','a':[
   'المبادئ: الصدق والعدالة والموضوعية والمسؤولية، وهي توجّه النية والاتجاه.',
   'المعايير: الكفاءة والسرية والنزاهة والمصداقية، وهي تفصّل السلوك المتوقع.',
   'العلاقة: المبادئ تشرح لماذا، والمعايير تشرح كيف، ولا يكفي حفظ إحداهما.',
   'التطبيق يقتضي ربط كل حالة بالمعيار والمبدأ معًا لتفسير الحكم لا لذكره فقط.']},
 {'q':'اذكر خطوات حل المعضلة الأخلاقية واشرح أهميتها.','a':[
   'جمع الوقائع وتحديد القضايا الأخلاقية والمبادئ المتصلة.',
   'مراجعة السياسات والقوانين الداخلية لأن كثيرًا من الحالات لها إجراء.',
   'التصعيد للرئيس المباشر ثم لمستوى أعلى أو لجنة الأخلاقيات إذا كان طرفًا.',
   'التشاور مع مستشار محايد عند الغموض، ثم قرار موثق ومتابعة.',
   'الأهمية: تمنع القرار المتسرع، وتحمي المهني، وتجعل الإبلاغ مؤسسيًا لا شخصيًا.']},
 {'q':'متى تُستخدم الاستقالة، وما أثرها إذا كانت أول رد فعل؟','a':[
   'تُستخدم بعد استنفاد القنوات، أو حين يكون البقاء مشاركة في مخالفة جارية.',
   'تُوثَّق الأسباب قبل الخروج، ويُبلَّغ الجهة المختصة.',
   'الاستقالة الصامتة تُبقي المخالفة مستمرة بلا شاهد.',
   'استخدامها كتهديد في أول خلاف يُفقد المحاسب أثره المهني.',
   'الترتيب الصحيح: إبلاغ ثم تصعيد ثم استقالة موثقة.']},
]

en = {}
en['title'] = 'The IMA Statement and resolving ethical issues'
en['sub'] = 'Part 2 · Section F — the four principles, the four standards, prohibited conduct, the steps for resolving an ethical issue, and when to resign, with worked cases.'

en['tree'] = [
 {'t':'The four principles','kids':[
   'Honesty, fairness, objectivity, responsibility','Principles guide intent',
   'Standards detail conduct']},
 {'t':'The four standards','kids':[
   'Competence, confidentiality, integrity, credibility',
   'Confidentiality does not block the right authority',
   'Credibility means reporting what you know']},
 {'t':'Resolution steps','kids':[
   'Facts first, then policy','Ask the right level',
   'Exhaust channels before resigning']},
 {'t':'Prohibited conduct','kids':[
   'Undisclosed conflicts of interest','Gifts, bribes, inside information',
   'Using work information for personal gain']},
 {'t':'Resignation','kids':[
   'A last resort, not a first reaction','Only after exhausting channels',
   'And documenting the reasons']},
]

e1 = [
 {'type':'p','t':'A management accountant does not work in a vacuum: decisions rest on numbers he produces, and management\'s trust in those numbers is his professional capital. The IMA ethical standards are not a list of prohibitions to memorize for an exam; they are the written answer to a question that repeats: what do I do when someone senior asks for a number I know is wrong?'},
 {'type':'p','t':'The idea behind this chapter: the standards work on two levels. Four principles guide intent: honesty, fairness, objectivity and responsibility. Four standards guide conduct: competence, confidentiality, integrity and credibility. The principles explain why, the standards explain how, and someone who memorizes only the standards knows the acts without their reasons.'},
 {'type':'p','t':'The commonest mistake is reading confidentiality as an absolute block. Confidentiality stops personal use and disclosure to unauthorized parties, but it does not stop reporting a violation to the proper authority, nor cooperating with a lawful review. Hiding behind confidentiality against a senior officer misuses a standard instead of applying it.'},
 {'type':'note','t':'The governing rule: resolving an ethical issue starts with facts, not feelings. Whoever starts with anger arrives at resignation or accusation; whoever starts with facts arrives at the right channel. Written steps protect the professional from a hasty decision and from the pressure of time at once.'},
]

e2 = [
 {'type':'h','t':'1) The four principles'},
 {'type':'p','t':'Honesty means fair reporting of information and analysis, admitting errors and limits in the work, and presenting negative information as readily as positive. It does not mean saying everything known, it means not distorting what is reported, and it is incomplete if the accountant selects what to show so the reader understands the opposite of reality.'},
 {'type':'p','t':'Fairness means no discrimination, giving each party its due, and disclosing conflicts of interest. Objectivity means information and analysis free of bias toward a desired outcome and unaffected by pressure or personal interest. Responsibility means compliance with laws and regulations, professional conduct, and owning the consequences.'},
 {'type':'p','t':'The principles work together: objectivity without honesty produces correct analysis presented misleadingly, and honesty without objectivity produces complete numbers serving one side. Responsibility is what turns principles from intentions into acts when applying them costs something.'},
 {'type':'h','t':'2) The four standards'},
 {'type':'p','t':'Competence means maintaining professional knowledge at the required level, performing duties to technical standards, and recognizing personal limits and asking for help. Accepting work one does not know out of confidence breaks competence before honesty, because the wrong result is attributed to the accountant.'},
 {'type':'p','t':'Confidentiality means not disclosing work information without authority or legal obligation, not using it for personal advantage, and ensuring subordinates do the same. There are three exceptions: legally required disclosure, authorized disclosure, and professional review that demonstrates quality. The rule protects information from misuse, not from accountability.'},
 {'type':'p','t':'Integrity means avoiding actual or apparent conflicts of interest, refraining from conduct that damages trust, and disclosing conflicts. Integrity does not mean having no interests, it means disclosing them and stepping out of the decision. Someone who sits on a decision about a company he owns shares in, without disclosure, breaks integrity even if the decision is right.'},
 {'type':'p','t':'Credibility means fair reporting of information, delaying or withholding it only for a professional or legal reason, and telling the right authority about anything that blocks professional judgement. This standard is what protects the public from misleading information, and it is the one at stake when a direct manager applies pressure.'},
 {'type':'h','t':'3) Prohibited conduct'},
 {'type':'p','t':'Prohibited under competence: taking work beyond one\'s ability, and failing to keep up professionally. Under confidentiality: trading on inside information, passing information outside, or using it after leaving the job. Under integrity: influential gifts, bribery, undisclosed conflicts of interest, and misuse of assets.'},
 {'type':'p','t':'Under credibility: signing a report without adequate checking, hiding material information, steering analysis to a required result, or signing work not reviewed. The most common in practice is time pressure: a report demanded within hours and signed without verification, and responsibility stays with the signer, not with whoever hurried him.'},
 {'type':'p','t':'A gift becomes a problem when it influences a decision or appears to. The practical test is not value alone but timing and source: a supplier\'s gift in contract renewal season, or at performance review time, differs from a token gift on a public occasion. Ambiguity is resolved by disclosure or refusal, not by silence.'},
 {'type':'h','t':'4) Steps for resolving an ethical issue'},
 {'type':'p','t':'First, gather the facts, because many dilemmas dissolve once the facts are known and many complaints rest on partial understanding. Second, identify the ethical issues: is it honesty, confidentiality, a conflict? Then identify the related principles and standards.'},
 {'type':'p','t':'Third, review internal policy and law, because many cases have a written procedure. Fourth, discuss with the direct supervisor if that person is not a party, then with a higher level, the ethics committee or legal if the supervisor is a party.'},
 {'type':'p','t':'Fifth, consult an impartial adviser or professional body where the matter is unclear. Sixth, decide and document, then follow up on the outcome. Documentation is not bureaucracy but protection: it records what was known and when, and stops history being rewritten later.'},
 {'type':'h','t':'5) When to resign'},
 {'type':'p','t':'Resignation is neither a first reaction nor a threat used for leverage. It fits after internal channels are exhausted, or where staying means participating in an ongoing violation, or where the accountant is asked to certify a number he knows is wrong and correction is refused. In each case the reasons are documented before leaving, and evidence that may lawfully be kept is kept.'},
 {'type':'p','t':'Silent resignation is worse than a stated one: whoever leaves without reporting leaves the violation running with no witness. The right order is report, escalate, then resign with documentation. Resignation used as a threat in a first disagreement costs the accountant professional influence, because a repeated threat is never carried out.'},
]

e3 = [
 {'type':'p','t':'In the statements, the effect of ethics shows in the quality of estimates: adequate allowances, full disclosure, no deferral of losses. An ethically run company produces more predictable numbers, and that translates into a lower cost of capital because investors demand less when they trust the numbers.'},
 {'type':'p','t':'Disclosure covers the code of ethics, the conflict of interest policy, any waivers granted to senior officers, and any material departures from the standards. Disclosing waivers matters more than disclosing the code, because the code says what is expected and the waiver says what actually happened.'},
 {'type':'p','t':'In management use, ethics is built into procedures, not slogans: a safe reporting channel, an ethics committee, a clear gift policy, periodic conflict of interest disclosure, and review of large decisions against a written ethical test. A company that punishes the reporter and tolerates the violator teaches everyone silence.'},
]

e4 = [
 {'type':'h','t':'Case 1: pressure to capitalize an expense'},
 {'type':'p','t':'A finance manager asks that maintenance cost of 240,000 be recorded as an asset depreciated over four years to improve the annual profit, though the cost neither extends the asset\'s life nor raises its capacity.'},
 {'type':'calc','title':'Effect of the treatment on profit','lines':[['Correct treatment','full expense 240,000'],['Requested treatment','depreciation 60,000 a year'],['First-year profit difference','240,000 − 60,000 = 180,000'],['Tax effect at 25%','deferred tax 45,000']]},
 {'type':'p','t':'Reading: the request breaks credibility and competence because it breaches the recognition criteria and changes no future benefit. The steps: tell the supervisor in writing what the criteria require, escalate to the controller or audit committee, and document. Resignation is not yet in play because channels are not exhausted.'},
 {'type':'h','t':'Case 2: a supplier gift at renewal'},
 {'type':'p','t':'A supplier in the middle of renewing a 3,000,000 annual contract gives the purchasing officer a 1,200 watch a week before the evaluation.'},
 {'type':'table','title':'Assessing the position','head':['Element','Position','Effect on judgement'],'rows':[
   ['Value','1,200','Moderate, not token'],
   ['Timing','A week before evaluation','Raises doubt about influence'],
   ['Relationship','Current supplier','Potential conflict of interest'],
   ['Policy','Disclosure required above 500','A clear procedural breach']]},
 {'type':'p','t':'Reading: the gift breaks integrity because it creates a potential conflict, and it plainly breaks company policy. The response: return it or hand it to the register with disclosure, and withdraw the officer from the evaluation where the decision concerns that supplier. Disclosure alone is not enough when the value exceeds the threshold, because the policy prohibits rather than records.'},
 {'type':'h','t':'Case 3: inside information'},
 {'type':'p','t':'An accountant knows before the announcement that quarterly results will fall short of expectations, buys shares for his brother on that basis, and sells after the announcement for a 40,000 profit.'},
 {'type':'calc','title':'Effect of the breach','lines':[['Profit made','40,000'],['Breach','use of inside information'],['Likely penalty','fines and possibly criminal liability'],['Effect on the company','investigation, fine and doubt about controls']]},
 {'type':'p','t':'Reading: a plain breach of confidentiality, integrity and law, with no justification because the benefit is personal and the information unpublished. The response is to tell legal immediately, not to trade the shares, and to cooperate with the investigation. The common additional error is hiding the trade because it was made in another person\'s name.'},
 {'type':'h','t':'Case 4: a request to cut an allowance'},
 {'type':'p','t':'Management asks that the allowance for credit losses fall from 4% to 2% of 20,000,000 of receivables because "collection will improve", with no change in collection data.'},
 {'type':'calc','title':'Effect of the reduction','lines':[['Current allowance at 4%','800,000'],['Requested allowance at 2%','400,000'],['Pre-tax profit difference','+400,000'],['After tax at 25%','+100,000']]},
 {'type':'p','t':'Reading: the cut breaks credibility because an estimate must rest on data rather than expectation without evidence, and breaks objectivity because its aim is a desired result. The response: ask for the evidence, present the receivables ageing and collection history, then escalate to the audit committee if the request persists, documenting the refusal.'},
]

e5 = [
 {'type':'ul','t':'Memory points','items':[
   'Principles: honesty, fairness, objectivity, responsibility.',
   'Standards: competence, confidentiality, integrity, credibility.',
   'Confidentiality does not prevent reporting to the right authority.',
   'Conflicts are resolved by disclosure and withdrawal, not silence.',
   'Steps: facts, issues, policy, escalation, consultation, documented decision.',
   'Resign only after exhausting channels, with documented reasons.',
   'A gift is judged by value, timing and source.',
   'Whoever signs carries responsibility, however hurried.']},
 {'type':'h','t':'Common mistakes'},
 {'type':'p','t':'Reading confidentiality as an absolute block even against management. Believing disclosure alone cures a conflict while staying in the decision. Resigning before exhausting channels. Signing work not reviewed. Treating a token gift as outside any written policy.'},
 {'type':'p','t':'Also: memorizing standards without the principles, so judgement becomes formal. Escalating to a colleague instead of the named authority, turning a report into a rumour. Silent resignation that leaves the violation running. Documenting after the dispute rather than before, so the record reads as accusation instead of protection.'},
]

en['summary'] = [
 {'type':'p','t':'The IMA standards set four principles that guide intent, honesty, fairness, objectivity and responsibility, and four that guide conduct: competence, confidentiality, integrity and credibility. Resolving an ethical issue starts with facts, identifies the issues, reviews policy, escalates within the company, consults where unclear, and ends with a documented decision and follow-up. Resignation is the last option, after channels are exhausted and with reasons documented, because leaving without reporting leaves the violation in place.'},
]

en['formulas'] = [
 {'n':'Effect of capitalizing an expense','f':'Expense − annual depreciation','note':'The profit difference in the decision year'},
 {'n':'Deferred tax on the difference','f':'Profit difference × tax rate','note':'Shown as a deferred tax liability'},
 {'n':'Effect of cutting an allowance rate','f':'(Current rate − proposed rate) × base','note':'Raises pre-tax profit'},
 {'n':'Gift threshold','f':'Policy value against market value','note':'Timing and source raise sensitivity'},
]

en['mcq'] = [
 {'q':'What are the four IMA principles?','opts':['Honesty, fairness, objectivity and responsibility','Competence, confidentiality, integrity and credibility','Honesty, confidentiality, competence and fairness','Integrity, objectivity, competence and responsibility'],'a':0,'why':'The principles guide intent; the other four standards guide conduct.'},
 {'q':'Does confidentiality prevent reporting a violation to the right authority?','opts':['No, it prevents personal use and disclosure to unauthorized parties','Yes, confidentiality is absolute','Yes, unless the client agrees','No, it requires public disclosure'],'a':0,'why':'It protects information from misuse, not from accountability.'},
 {'q':'A purchasing officer sits on the evaluation of a supplier whose shares he owns. What is required?','opts':['Disclose and withdraw from the decision','Disclose and stay','No disclosure because the holding is small','Resign immediately'],'a':0,'why':'A conflict is resolved by disclosure and withdrawal together.'},
 {'q':'What is the first step in resolving an ethical issue?','opts':['Gather the facts','Resign','Tell a colleague','Write a complaint'],'a':0,'why':'Many dilemmas dissolve once the facts are complete.'},
 {'q':'When is resignation the right choice?','opts':['After exhausting channels, or where staying means joining a violation','At the first disagreement with a manager','Before reporting anything','Whenever an estimate is challenged'],'a':0,'why':'It is a last option, with reasons documented.'},
 {'q':'Which standards does signing an unchecked report breach?','opts':['Credibility and competence','Confidentiality only','Fairness only','None if a manager asked for it'],'a':0,'why':'Signing means responsibility, and haste does not transfer it.'},
 {'q':'Maintenance of 240,000 capitalized and depreciated over four years. Effect on first-year profit?','opts':['Increases it by 180,000','Increases it by 240,000','Reduces it by 60,000','No effect'],'a':0,'why':'240,000 − 60,000 = 180,000 of unjustified increase.'},
 {'q':'An accountant passes inside information to his brother to trade. Which standards are broken?','opts':['Confidentiality, integrity and credibility','Competence only','Fairness only','None, if he did not benefit himself'],'a':0,'why':'Personal benefit is not required for the breach to occur.'},
]

en['essay'] = [
 {'q':'Explain the ethical principles and standards and the difference between them.','a':[
   'Principles: honesty, fairness, objectivity and responsibility, guiding intent and direction.',
   'Standards: competence, confidentiality, integrity and credibility, detailing expected conduct.',
   'Relationship: principles explain why, standards explain how, and one without the other is incomplete.',
   'Application requires linking each case to both a standard and a principle to justify the judgement.']},
 {'q':'State the steps for resolving an ethical issue and explain why they matter.','a':[
   'Gather facts and identify the ethical issues and related principles.',
   'Review internal policy and law, since many cases have a written procedure.',
   'Escalate to the supervisor, then higher level, ethics committee or legal if the supervisor is a party.',
   'Consult an impartial adviser where unclear, then decide, document and follow up.',
   'They matter because they prevent hasty decisions, protect the professional, and make reporting institutional rather than personal.']},
 {'q':'When is resignation appropriate, and what happens if it is the first reaction?','a':[
   'After exhausting channels, or where staying means participating in an ongoing violation.',
   'Reasons are documented before leaving and the right authority is informed.',
   'Silent resignation leaves the violation running with no witness.',
   'Using it as a threat in a first disagreement costs professional influence.',
   'The right order is report, escalate, then resign with documentation.']},
]

data = {
 'slug':'p2-18',
 'crumb_ar':'الجزء الثاني · القسم و · الموضوع ١٨',
 'crumb_en':'Part 2 · Section F · Topic 18',
 'chips':[('الفكرة ببساطة','The idea'),('التفاصيل','Detail'),('الإفصاح والتطبيق','Disclosure'),('مثال رقمي','Worked example'),('حفظ وأخطاء','Memory'),('ملخص','Summary'),('المعادلات','Formulas'),('أسئلة','Questions')],
 'sections':[
  {'h_ar':'١) الفكرة ببساطة','h_en':'1) The idea in plain words','ar':s1,'en':e1},
  {'h_ar':'٢) التفاصيل بند بند','h_en':'2) Detail by detail','ar':s2,'en':e2},
  {'h_ar':'٣) الإفصاح والعرض والتطبيق الإداري','h_en':'3) Disclosure, presentation and management use','ar':s3,'en':e3},
  {'h_ar':'٤) حالات عملية محلولة','h_en':'4) Worked cases','ar':s4,'en':e4},
  {'h_ar':'٥) نقاط للحفظ وأخطاء شائعة','h_en':'5) Memory points and common mistakes','ar':s5,'en':e5},
  {'h_ar':'٦) ملخص الفصل','h_en':'6) Chapter summary','ar':ar['summary'],'en':en['summary']},
  {'h_ar':'٧) المعادلات والقوانين','h_en':'7) Formulas and rules','ar':[{'type':'table','head':['القانون','الصيغة','ملاحظة'],'rows':[[f['n'],f['f'],f['note']] for f in ar['formulas']]}],
   'en':[{'type':'table','head':['Formula','Expression','Note'],'rows':[[f['n'],f['f'],f['note']] for f in en['formulas']]}]},
 ],
 'ar':{'title':ar['title'],'sub':ar['sub'],'tree':ar['tree'],'mcq':ar['mcq'],'essay':ar['essay']},
 'en':{'title':en['title'],'sub':en['sub'],'tree':en['tree'],'mcq':en['mcq'],'essay':en['essay']},
}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p2-18.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
