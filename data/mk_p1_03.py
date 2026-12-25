# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'التخطيط الاستراتيجي'
ar['sub'] = 'الجزء الأول · القسم ب — من تحليل البيئة إلى الرسالة والأهداف، ونماذج التحليل (PESTEL وSWOT وبورتر وBCG وAnsoff)، مع مثال رقمي لمحفظة منتجات وقرار توزيع الموارد.'

ar['tree'] = [
 {'t':'لماذا التخطيط الاستراتيجي','kids':[
   'توجيه الموارد النادرة','مواءمة التكتيكات مع الأهداف طويلة الأجل','تقليل مفاجآت البيئة']},
 {'t':'تحليل البيئة الخارجية','kids':[
   'PESTEL: سياسي، اقتصادي، اجتماعي، تقني، بيئي، قانوني',
   'قوى بورتر الخمس','دورة حياة المنتج','المنافسون والبدائل']},
 {'t':'تحليل البيئة الداخلية','kids':[
   'SWOT','سلسلة القيمة','الكفاءات الجوهرية','تحليل الموارد والقدرات']},
 {'t':'الرسالة والأهداف','kids':[
   'رسالة واضحة وقابلة للقياس','أهداف ذكية (SMART)','مؤشرات أداء مرتبطة بالهدف']},
 {'t':'نماذج التخطيط','kids':[
   'مصفوفة BCG: نجمة، بقرة نقدية، علامة استفهام، كلب',
   'مصفوفة Ansoff: اختراق السوق، تطوير المنتج، تطوير السوق، التنويع',
   'الاستراتيجيات العامة: قيادة التكلفة، التمايز، التركيز']},
 {'t':'خصائص العملية الناجحة','kids':[
   'مشاركة الإدارة العليا','ربط الخطة بالموازنة','مراجعة دورية وتحديث','قياس ومتابعة']},
]

s1 = [
 {'type':'p','t':'التخطيط الاستراتيجي هو الجسر بين ما تريده المنشأة على المدى الطويل وما تفعله هذا العام. من دونه تصبح الموازنة قائمة أرقام بلا اتجاه: كل قسم يحسّن أرقامه، والمنشأة كلها تتحرك بلا وجهة. ولهذا يبدأ منهج CMA بالاستراتيجية قبل الموازنة، لأن الموازنة هي ترجمة مالية لخطة موجودة أصلًا.'},
 {'type':'p','t':'الاستراتيجية اختيار: أين ننافس، وبماذا نتفوق، وما الذي لن نفعله. الاختيار يعني التضحية ببدائل، ولذلك تُقاس جودة الاستراتيجية بقدرتها على قول «لا» بوضوح. الخطة التي تحاول أن تكون جيدة في كل شيء وفي كل سوق ليست استراتيجية بل قائمة أمنيات.'},
 {'type':'p','t':'العملية تمر بأربع مراحل متصلة: تحليل البيئة الخارجية والداخلية، ثم صياغة الرسالة والأهداف، ثم اختيار الاستراتيجية على مستوى المنشأة ووحدة الأعمال، ثم التنفيذ عبر الموازنة ومؤشرات الأداء والمراجعة. وأي انقطاع في السلسلة يُفرغ التخطيط من معناه: خطة بلا موازنة لا تُنفذ، وموازنة بلا مؤشرات لا تُقاس.'},
 {'type':'note','t':'قاعدة تحكم الفصل: كل أداة تحليل هنا تجيب عن سؤال مختلف. PESTEL يسأل عن الخارج، SWOT عن الداخل والخارج معًا، بورتر عن جاذبية الصناعة، BCG عن توزيع النقد داخل المحفظة، Ansoff عن اتجاه النمو. الخلط بينها هو أكثر ما يُخطئ فيه الدارسون.'},
]

s2 = [
 {'type':'h','t':'١) تحليل البيئة الخارجية'},
 {'type':'p','t':'PESTEL إطار لمسح العوامل الكلية: السياسة (استقرار، تنظيم، ضرائب)، الاقتصاد (نمو، تضخم، فائدة، سعر صرف)، الاجتماع (تركيبة السكان، العادات، سوق العمل)، التقنية (أتمتة، منصات، ذكاء اصطناعي)، البيئة (لوائح انبعاثات، استدامة)، والقانون (عمل، حماية بيانات، منافسة). الهدف ليس سرد العوامل بل تحديد أيها يغيّر اقتصاد الوحدة.'},
 {'type':'p','t':'قوى بورتر الخمس تحكم جاذبية الصناعة: قوة المشترين، قوة الموردين، تهديد الداخلين الجدد، تهديد البدائل، وشدة المنافسة القائمة. القاعدة التحليلية أن ربحية الصناعة تُحدد بهذه القوى لا بجودة إدارة شركة واحدة؛ وشركة ممتازة في صناعة سيئة قد تربح أقل من شركة متوسطة في صناعة جيدة.'},
 {'type':'h','t':'٢) تحليل البيئة الداخلية'},
 {'type':'p','t':'SWOT يجمع القوتين الداخليتين (القوة والضعف) والفرص والتهديدات الخارجية. الخطأ الشائع سرد قائمة طويلة بلا قرار؛ الاستخدام الصحيح أن تُقابل كل قوة بفرصة تُستغل، وكل ضعف بتهديد يُداوى، ثم يُترجم ذلك إلى مبادرة لها ميزانية ومسؤول.'},
 {'type':'p','t':'سلسلة القيمة تفكك الأنشطة إلى ما يضيف قيمة للعميل وما لا يضيف: البحث والتطوير، الشراء، الإنتاج، التخزين والتوزيع، التسويق والبيع، الخدمة بعد البيع، والأنشطة المساندة (موارد بشرية، تقنية، إدارة). التحليل يكشف أين توجد الميزة: شركة تنافس بالتكلفة يجب أن تتفوق في الإنتاج والتوزيع، وشركة تنافس بالتمايز يجب أن تتفوق في التطوير والتسويق والخدمة.'},
 {'type':'h','t':'٣) الرسالة والأهداف'},
 {'type':'p','t':'الرسالة تحدد الغرض والعميل والسوق، والأهداف تحولها إلى أرقام: حصة سوق، هامش، نمو، رضا عملاء، دوران عاملين. الهدف الجيد ذكي: محدد، قابل للقياس، قابل للتحقيق، مرتبط بمورد، ومحدد بزمن. والهدف الذي لا يظهر في الموازنة ولا في مؤشر أداء هو هدف على الورق.'},
 {'type':'h','t':'٤) مصفوفة BCG: توزيع النقد'},
 {'type':'p','t':'تُصنّف وحدات الأعمال بمحورين: نمو السوق، والحصة السوقية النسبية (حصة الوحدة ÷ حصة أكبر منافس). النتيجة أربع خلايا: النجمة (نمو مرتفع وحصة عالية) تحتاج استثمارًا كبيرًا وتولّد نقدًا كبيرًا؛ البقرة النقدية (نمو منخفض وحصة عالية) تولّد نقدًا أكثر مما تستهلك وهو مصدر تمويل الباقي؛ علامة الاستفهام (نمو مرتفع وحصة منخفضة) تستهلك نقدًا بلا ضمان وتحتاج قرارًا: استثمار أو تخارج؛ والكلب (نمو منخفض وحصة منخفضة) يستهلك موارد دون مستقبل ويُرشَّح للبيع أو الإيقاف.'},
 {'type':'p','t':'الفكرة الجوهرية أن المحفظة تُدار كنظام نقدي: البقرة النقدية تموّل النجمة، وعلامة الاستفهام تُختبر بميزانية محدودة، والكلب يُخرج من المحفظة. أما الاعتماد على منتج واحد في كل المراحل فهو خطر تركّز.'},
 {'type':'h','t':'٥) مصفوفة Ansoff والاستراتيجيات العامة'},
 {'type':'p','t':'Ansoff يجيب عن سؤال النمو: منتج حالي في سوق حالي (اختراق السوق، أقل خطرًا)، منتج جديد في سوق حالي (تطوير منتج)، منتج حالي في سوق جديد (تطوير سوق)، ومنتج جديد في سوق جديد (تنويع، أعلى خطرًا). وكل خيار يحمل مستوى خطر ومتطلبات تمويل مختلفة، وهو ما يربط التخطيط بالموازنة الرأسمالية.'},
 {'type':'p','t':'أما الاستراتيجيات العامة فثلاث: قيادة التكلفة (تقديم قيمة مقبولة بأقل تكلفة، وتحتاج حجمًا وكفاءة)، التمايز (قيمة فريدة يدفع العميل مقابلها سعرًا أعلى)، والتركيز (خدمة شريحة ضيقة بعمق). والفشل الشائع هو الوقوع في المنتصف: تكلفة أعلى من قائد التكلفة وتمايز أضعف من المتمايز، فتُفقد الميزة من الطرفين.'},
 {'type':'h','t':'٦) خصائص العملية الناجحة'},
 {'type':'p','t':'مشاركة الإدارة العليا في الصياغة لا التصديق فقط، وربط كل هدف بمبادرة وميزانية ومسؤول، ومراجعة دورية بمؤشرات محددة مسبقًا، ومرونة تسمح بتعديل الخطة عند تغير البيئة دون تغيير الهدف الاستراتيجي، وشفافية في الافتراضات حتى يمكن اختبارها لاحقًا.'},
]

s3 = [
 {'type':'h','t':'الإفصاح والعرض'},
 {'type':'p','t':'الخطة الاستراتيجية ليست قائمة مالية، لكن أثرها يظهر في الإفصاح: وصف القطاعات التشغيلية ومنتجاتها وعملائها، تركّز الإيراد على عميل أو منتج واحد، المخاطر الرئيسية وكيف تُدار، والالتزامات الرأسمالية المستقبلية. أما داخليًا فتُعرض الخطة في لوحة مؤشرات مرتبطة بالموازنة: حصة السوق، هامش المساهمة لكل منتج، دوران المخزون، رضا العميل.'},
 {'type':'h','t':'كيف يستخدمه المحاسب الإداري'},
 {'type':'p','t':'يحوّل كل هدف إلى افتراض قابل للقياس في الموازنة: هدف نمو ١٥٪ يصبح كمية مبيعات وسعرًا وتكلفة اكتساب عميل. ويستخدم BCG لتبرير توزيع الاستثمار بين الوحدات في الموازنة الرأسمالية. ويستخدم سلسلة القيمة لتحديد أين تُخفّض التكلفة دون المساس بالقيمة. ويراقب المؤشرات المتأخرة (الربح) والمتقدمة (رضا العميل، دوران العاملين) معًا، لأن المتأخرة تخبرك بما حدث والمتقدمة بما سيحدث.'},
 {'type':'h','t':'أخطاء في التطبيق'},
 {'type':'p','t':'الخلط بين الاستراتيجية والهدف الرقمي (نمو ١٠٪ ليس استراتيجية)، ووضع أهداف بلا موارد، وتصنيف منتج في BCG بحصة مطلقة بدل نسبية، وافتراض أن البقرة النقدية ستبقى كذلك للأبد دون مراقبة انخفاض السوق، واعتبار SWOT تحليلًا كاملًا دون ربطه بقرار.'},
]

s4 = [
 {'type':'p','t':'شركة «الأفق» لديها أربعة منتجات. البيانات (بالمليون ريال): المنتج أ مبيعاته ٤٠ ونمو سوقه ١٢٪ وحصته النسبية ١٫٨ وهامش مساهمته ٣٥٪؛ المنتج ب مبيعاته ٢٥ ونمو سوقه ٢٪ وحصته النسبية ٢٫٥ وهامش مساهمته ٤٠٪؛ المنتج ج مبيعاته ١٥ ونمو سوقه ١٥٪ وحصته النسبية ٠٫٤ وهامش مساهمته ٢٠٪؛ المنتج د مبيعاته ١٠ ونمو سوقه −٣٪ وحصته النسبية ٠٫٦ وهامش مساهمته ١٥٪. حد الفصل بين النمو المرتفع والمنخفض ١٠٪، وبين الحصة العالية والمنخفضة ١٫٠.'},
 {'type':'h','t':'الخطوة ١ — التصنيف'},
 {'type':'table','title':'تصنيف المحفظة','head':['المنتج','النمو','الحصة النسبية','الخلية','الدور النقدي'],'rows':[
   ['أ','١٢٪','١٫٨','نجمة','يستهلك ويولّد نقدًا كبيرًا'],
   ['ب','٢٪','٢٫٥','بقرة نقدية','مصدر التمويل الأساسي'],
   ['ج','١٥٪','٠٫٤','علامة استفهام','يستهلك نقدًا بلا ضمان'],
   ['د','−٣٪','٠٫٦','كلب','يُرشَّح للتخارج']]},
 {'type':'h','t':'الخطوة ٢ — هامش المساهمة'},
 {'type':'calc','title':'هامش المساهمة = المبيعات × نسبة الهامش','lines':[
   ['أ: ٤٠ × ٣٥٪','١٤٫٠'],
   ['ب: ٢٥ × ٤٠٪','١٠٫٠'],
   ['ج: ١٥ × ٢٠٪','٣٫٠'],
   ['د: ١٠ × ١٥٪','١٫٥'],
   ['الإجمالي','٢٨٫٥']]},
 {'type':'h','t':'الخطوة ٣ — قرار توزيع الموارد'},
 {'type':'table','title':'توزيع الاستثمار المقترح من هامش المساهمة','head':['المنتج','هامش المساهمة','حصة التمويل','القرار'],'rows':[
   ['أ (نجمة)','١٤٫٠','٤٥٪','استثمار للحفاظ على الحصة'],
   ['ب (بقرة)','١٠٫٠','٢٠٪','صيانة فقط وتوجيه النقد للنجمة'],
   ['ج (استفهام)','٣٫٠','٣٠٪','اختبار بميزانية محدودة وسقف زمني'],
   ['د (كلب)','١٫٥','٥٪','تخفيض تدريجي أو بيع']]},
 {'type':'p','t':'المنطق: ٤٥٪ من التمويل للنجمة لأن خسارة حصتها في سوق سريع النمو مكلفة، و٣٠٪ لعلامة الاستفهام لأنها تحتاج اختبارًا حقيقيًا قبل قرار الاستمرار أو التخارج، و٢٠٪ للبقرة النقدية صيانةً فقط، و٥٪ للكلب حتى إتمام التخارج. لاحظ أن البقرة النقدية هي التي تولّد النقد، لكنها لا تحصل على أكبر تمويل، وهذا هو جوهر إدارة المحفظة.'},
 {'type':'h','t':'الخطوة ٤ — تحليل سلسلة القيمة'},
 {'type':'table','title':'توزيع التكلفة على الأنشطة','head':['النشاط','النسبة','الأثر التنافسي'],'rows':[
   ['البحث والتطوير','٨٪','أساس التمايز في المنتجات أ وج'],
   ['الإنتاج','٤٥٪','أكبر بند، وفرص التكلفة فيه أعلى'],
   ['التخزين والتوزيع','١٢٪','خدمة العميل وسرعة التسليم'],
   ['التسويق والبيع','٢٠٪','بناء العلامة واكتساب العميل'],
   ['الخدمة بعد البيع','١٥٪','الاحتفاظ بالعميل']]},
 {'type':'note','t':'القرار المتكامل: تخفيض تكلفة الإنتاج ٣٪ يعطي وفرًا أكبر من خفض ٢٠٪ في التطوير، لكنه قد يضر بالتمايز. لذلك تُقرأ سلسلة القيمة مع الاستراتيجية المختارة، لا بمعزل عنها.'},
]

s5 = [
 {'type':'h','t':'نقاط للحفظ'},
 {'type':'ul','items':[
   'الاستراتيجية اختيار وليست قائمة أهداف.',
   'PESTEL للبيئة الكلية، بورتر لجاذبية الصناعة، SWOT للداخل والخارج معًا.',
   'سلسلة القيمة تكشف مصدر الميزة التنافسية.',
   'BCG: نجمة، بقرة نقدية، علامة استفهام، كلب — والمحور الثاني حصة نسبية لا مطلقة.',
   'البقرة النقدية تموّل النجمة، وعلامة الاستفهام تُختبر بميزانية محدودة.',
   'Ansoff: اختراق السوق أقل خطرًا، والتنويع أعلاها.',
   'الوقوع في المنتصف بين قيادة التكلفة والتمايز يفقد الميزتين.',
   'الهدف بلا ميزانية ومؤشر يبقى على الورق.']},
 {'type':'h','t':'أخطاء شائعة'},
 {'type':'ul','items':[
   'اعتبار رقم النمو استراتيجية.',
   'استخدام الحصة السوقية المطلقة في BCG.',
   'سرد SWOT دون ربطه بقرار أو مبادرة.',
   'تجاهل قوى بورتر عند تقييم ربحية الصناعة.',
   'افتراض أن سوق البقرة النقدية لن ينخفض.',
   'وضع مؤشرات متأخرة فقط دون مؤشرات متقدمة.',
   'فصل الخطة عن الموازنة السنوية.',
   'تطبيق Ansoff بتنويع كامل دون تقييم المخاطر والتمويل.']},
]

s6 = [
 {'type':'h','t':'أسئلة اختيار من متعدد'},
 {'type':'p','t':'اختر إجابة واحدة. الإجابة والتفسير يظهران عند فتح السؤال.'},
]

ar['mcq'] = [
 {'q':'منتج نمو سوقه ١٢٪ وحصته النسبية ١٫٨. كيف يُصنّف في BCG؟',
  'opts':['بقرة نقدية','نجمة','علامة استفهام','كلب'],'a':1,
  'why':'نمو مرتفع (أعلى من ١٠٪) وحصة نسبية عالية (أعلى من ١٫٠) = نجمة. النجمة تولّد نقدًا كثيرًا وتستهلك نقدًا كثيرًا في الوقت نفسه.'},
 {'q':'منتج نمو سوقه ٢٪ وحصته النسبية ٢٫٥. ما دوره في المحفظة؟',
  'opts':['مصدر التمويل الأساسي','يُرشَّح للتخارج','يحتاج استثمارًا كبيرًا','أعلى خطرًا في المحفظة'],'a':0,
  'why':'نمو منخفض وحصة عالية = بقرة نقدية، تولّد نقدًا أكثر مما تستهلك وتُستخدم لتمويل النجمة وعلامة الاستفهام.'},
 {'q':'أي أداة تُحلل جاذبية الصناعة نفسها لا أداء الشركة داخلها؟',
  'opts':['SWOT','سلسلة القيمة','قوى بورتر الخمس','مصفوفة Ansoff'],'a':2,
  'why':'قوى بورتر الخمس تحدد ربحية الصناعة: المشترون، الموردون، الداخلون الجدد، البدائل، والمنافسة القائمة.'},
 {'q':'شركة تبيع منتجًا حاليًا في سوق جديد. أي خيار في Ansoff؟',
  'opts':['اختراق السوق','تطوير المنتج','تطوير السوق','التنويع'],'a':2,
  'why':'منتج حالي + سوق جديد = تطوير السوق. تطوير المنتج منتج جديد في سوق حالي، والتنويع منتج جديد في سوق جديد.'},
 {'q':'أي مما يلي يميّز استراتيجية قيادة التكلفة؟',
  'opts':['سعر أعلى مقابل قيمة فريدة','أقل تكلفة مع قيمة مقبولة للعميل','خدمة شريحة ضيقة بعمق','تجاهل المنافسين'],'a':1,
  'why':'قيادة التكلفة تعني تقديم قيمة مقبولة بأقل تكلفة في السوق كله، وتحتاج حجمًا وكفاءة تشغيلية، لا مجرد خفض سعر.'},
 {'q':'ما الخطأ في تحليل SWOT الذي يُعد قائمة طويلة دون قرار؟',
  'opts':['لا خطأ فيه','يُفقد التحليل قيمته لأن الهدف ربط العوامل بمبادرات وميزانيات','يجب أن يكون داخليًا فقط','يجب أن يُجرى مرة واحدة للأبد'],'a':1,
  'why':'قيمة SWOT في ربط كل قوة بفرصة وكل ضعف بتهديد ثم ترجمتها إلى مبادرة لها مسؤول وميزانية؛ القائمة وحدها وصف لا تحليل.'},
 {'q':'منتج نمو سوقه −٣٪ وحصته النسبية ٠٫٦. القرار المناسب عادةً:',
  'opts':['ضخ استثمار كبير','الحفاظ عليه كبقرة نقدية','تخفيض تدريجي أو تخارج','تحويله إلى نجمة بزيادة السعر'],'a':2,
  'why':'نمو منخفض وحصة منخفضة = كلب يستهلك موارد دون مستقبل، فيُرشَّح للتخارج أو الإيقاف التدريجي.'},
 {'q':'أي مؤشر يُعد متقدمًا (leading) لا متأخرًا؟',
  'opts':['صافي الربح السنوي','رضا العملاء ودوران العاملين','هامش الربح الإجمالي','التدفق النقدي'],'a':1,
  'why':'المؤشرات المتأخرة تخبرك بما حدث (ربح، هامش، نقد)، والمتقدمة مثل رضا العميل ودوران العاملين تتنبأ بالنتيجة قبل ظهورها.'},
]

ar['essay'] = [
 {'q':'اشرح كيف تُستخدم مصفوفة BCG في توزيع الموارد بين وحدات الأعمال، ولماذا لا تحصل البقرة النقدية على أكبر تمويل.',
  'a':['تُصنّف الوحدات بمحوري نمو السوق والحصة النسبية، فتُنتج نجمة وبقرة نقدية وعلامة استفهام وكلبًا.',
      'النجمة تحتاج تمويلًا للحفاظ على الحصة في سوق سريع النمو، وعلامة الاستفهام تحتاج اختبارًا بميزانية محدودة قبل قرار الاستمرار، والبقرة النقدية تحتاج صيانة فقط لأن نمو سوقها منخفض، والكلب يُرشَّح للتخارج.',
      'لذلك لا تحصل البقرة النقدية على أكبر تمويل: دورها تمويلي لا استثماري. والحكمة أن يُوجَّه نقدها إلى النجمة وعلامة الاستفهام، لأن استثمارها في سوق منخفض النمو يعطي عائدًا أقل من تكلفة رأس المال.']},
 {'q':'باستخدام بيانات الأفق، صنّف المنتجات الأربعة واحسب هامش المساهمة الإجمالي، ثم اقترح توزيعًا للاستثمار مع التبرير.',
  'a':['أ نجمة (نمو ١٢٪ وحصة ١٫٨)، ب بقرة نقدية (٢٪ و٢٫٥)، ج علامة استفهام (١٥٪ و٠٫٤)، د كلب (−٣٪ و٠٫٦).',
      'هامش المساهمة: ١٤ + ١٠ + ٣ + ١٫٥ = ٢٨٫٥ مليون.',
      'التوزيع المقترح: ٤٥٪ للنجمة للحفاظ على الحصة، ٣٠٪ لعلامة الاستفهام كاختبار بسقف زمني، ٢٠٪ للبقرة النقدية صيانة، ٥٪ للكلب حتى التخارج. التبرير أن التمويل يتبع الفرصة لا حجم الهامش الحالي.']},
 {'q':'قارن بين قيادة التكلفة والتمايز، وبيّن كيف تحدّد سلسلة القيمة أي الأنشطة تستحق الاستثمار في كل استراتيجية.',
  'a':['قيادة التكلفة تنافس بأقل تكلفة مع قيمة مقبولة، وتحتاج حجمًا وكفاءة وسيطرة على الإنتاج والتوزيع. التمايز ينافس بقيمة فريدة يدفع العميل مقابلها سعرًا أعلى، ويحتاج تطويرًا وتسويقًا وخدمة متميزة.',
      'سلسلة القيمة تُظهر أين تتركّز التكلفة وأين تُصنع القيمة: في قيادة التكلفة يُستثمر في أتمتة الإنتاج وشراء المواد وكفاءة التوزيع، وفي التمايز يُستثمر في البحث والتطوير والعلامة وخدمة ما بعد البيع.',
      'الوقوع في المنتصف — تكلفة أعلى من قائد التكلفة وتمايز أضعف من المتمايز — هو الفشل الاستراتيجي الأشهر، لأنه يجمع عيوب الاستراتيجيتين دون ميزة أي منهما.']},
]

ar['summary'] = [
 {'type':'ul','items':[
   'التخطيط الاستراتيجي يوجّه الموارد ويوائم التكتيكات مع أهداف طويلة الأجل.',
   'PESTEL للبيئة الكلية، وبورتر لجاذبية الصناعة، وSWOT يجمع الداخل بالخارج.',
   'سلسلة القيمة تفكك الأنشطة لكشف مصدر الميزة وأين تُخفّض التكلفة.',
   'الرسالة تحدد الغرض، والأهداف تحوّلها إلى أرقام ذكية مرتبطة بمؤشرات.',
   'BCG تُدار كمحفظة نقدية: البقرة تموّل النجمة، وعلامة الاستفهام تُختبر، والكلب يخرج.',
   'Ansoff يحدد اتجاه النمو ومستوى الخطر، والتنويع أعلاها.',
   'الاستراتيجيات العامة ثلاث، والوقوع في المنتصف يفقد الميزتين.',
   'العملية الناجحة تربط الخطة بالموازنة والمسؤول والمؤشر والمراجعة.']},
]

ar['formulas'] = [
 {'n':'الحصة السوقية النسبية','f':'حصة الوحدة ÷ حصة أكبر منافس','note':'أساس محور BCG الأفقي'},
 {'n':'هامش المساهمة','f':'المبيعات − التكاليف المتغيرة','note':'يُستخدم لتوزيع الموارد بين الوحدات'},
 {'n':'نسبة هامش المساهمة','f':'هامش المساهمة ÷ المبيعات','note':'مقارنة ربحية الوحدات'},
 {'n':'هدف ذكي','f':'محدد + قابل للقياس + قابل للتحقيق + مرتبط بمورد + محدد بزمن','note':'يُترجم إلى بند في الموازنة'},
 {'n':'حصة السوق','f':'مبيعات المنشأة ÷ إجمالي مبيعات السوق','note':'تُقاس بالكمية أو بالقيمة'},
 {'n':'نمو السوق','f':'(مبيعات السنة − مبيعات السنة السابقة) ÷ مبيعات السنة السابقة','note':'أساس محور BCG الرأسي'},
 {'n':'مؤشر الالتزام بالخطة','f':'المتحقق ÷ المستهدف','note':'يُراجع دوريًا لا سنويًا'},
]

# ---------- English ----------
en = {}
en['title'] = 'Strategic Planning'
en['sub'] = 'Part 1 · Section B — from environmental analysis to mission and objectives, with the analysis models (PESTEL, SWOT, Porter, BCG, Ansoff) and a numeric portfolio example for resource allocation.'
en['tree'] = [
 {'t':'Why strategic planning','kids':['Directs scarce resources','Aligns tactics with long-term goals','Reduces environmental surprises']},
 {'t':'External analysis','kids':['PESTEL: political, economic, social, technological, environmental, legal','Porter five forces','Product life cycle','Competitors and substitutes']},
 {'t':'Internal analysis','kids':['SWOT','Value chain','Core competencies','Resources and capabilities']},
 {'t':'Mission and objectives','kids':['A clear mission','SMART objectives','KPIs linked to objectives']},
 {'t':'Planning models','kids':['BCG matrix: star, cash cow, question mark, dog','Ansoff matrix: penetration, product, market, diversification','Generic strategies: cost leadership, differentiation, focus']},
 {'t':'A successful process','kids':['Senior management involvement','Link to the budget','Periodic review','Measurement and follow-up']},
]
e1 = [
 {'type':'p','t':'Strategic planning is the bridge between where the organisation wants to be and what it does this year. Without it a budget is a list of numbers with no direction: every department improves its own figures while the organisation moves nowhere in particular. That is why the CMA outline starts Part 1’s planning section with strategy, because the budget is a financial translation of a plan that already exists.'},
 {'type':'p','t':'Strategy is a choice: where to compete, what to be better at, and what not to do. Choice means giving up alternatives, so the quality of a strategy is measured by how clearly it can say no. A plan that tries to be good at everything in every market is not a strategy, it is a wish list.'},
 {'type':'p','t':'The process has four connected stages: analyse the external and internal environment, set the mission and objectives, choose the strategy at corporate and business-unit level, then execute through budgets, KPIs and review. Any break in the chain empties the plan of meaning: a plan without a budget is not executed, and a budget without KPIs is not measured.'},
 {'type':'note','t':'A rule for the chapter: each tool answers a different question. PESTEL asks about the outside, SWOT about inside and outside together, Porter about industry attractiveness, BCG about cash allocation inside the portfolio, Ansoff about the direction of growth. Mixing them up is the most common candidate error.'},
]
e2 = [
 {'type':'h','t':'1) External analysis'},
 {'type':'p','t':'PESTEL scans the macro environment: political stability and regulation, economic growth, inflation, interest and exchange rates, social and demographic shifts, technology, environmental rules and law. The point is not to list factors but to identify which ones change the unit’s economics.'},
 {'type':'p','t':'Porter’s five forces set industry attractiveness: buyer power, supplier power, threat of new entrants, threat of substitutes and rivalry. Industry profitability is set by these forces, not by how well one company is managed; a strong company in a poor industry can earn less than an average company in a good one.'},
 {'type':'h','t':'2) Internal analysis'},
 {'type':'p','t':'SWOT pairs internal strengths and weaknesses with external opportunities and threats. The common error is a long list with no decision; the right use is to match each strength to an opportunity and each weakness to a threat, then translate that into an initiative with a budget and an owner.'},
 {'type':'p','t':'The value chain splits activities into what adds value for the customer and what does not: R&D, procurement, production, logistics, marketing and sales, service, plus support activities. It shows where the advantage sits: a cost leader must excel in production and distribution, a differentiator in development, brand and service.'},
 {'type':'h','t':'3) Mission and objectives'},
 {'type':'p','t':'The mission states purpose, customer and market; objectives turn it into numbers: market share, margin, growth, customer satisfaction, staff turnover. A good objective is specific, measurable, achievable, resourced and time-bound. An objective that appears in neither the budget nor a KPI is an objective on paper.'},
 {'type':'h','t':'4) The BCG matrix: allocating cash'},
 {'type':'p','t':'Business units are positioned on market growth and relative market share (the unit’s share divided by the largest competitor’s). Stars (high growth, high share) need heavy investment and generate heavy cash; cash cows (low growth, high share) generate more cash than they consume and fund the rest; question marks (high growth, low share) consume cash with no guarantee and need a decision to invest or exit; dogs (low growth, low share) consume resources with no future and are candidates for disposal.'},
 {'type':'p','t':'The insight is that a portfolio is managed as a cash system: the cash cow funds the star, the question mark is tested on a capped budget, and the dog leaves. Concentration in a single product across all stages is the risk to avoid.'},
 {'type':'h','t':'5) Ansoff and generic strategies'},
 {'type':'p','t':'Ansoff answers the growth question: existing product in an existing market (penetration, lowest risk), new product in an existing market (product development), existing product in a new market (market development), and new product in a new market (diversification, highest risk). Each carries a different risk and funding requirement, which links planning to capital budgeting.'},
 {'type':'p','t':'There are three generic strategies: cost leadership (acceptable value at the lowest cost, needing volume and efficiency), differentiation (unique value the customer pays more for) and focus (serving a narrow segment deeply). The classic failure is being stuck in the middle: higher cost than the cost leader and weaker differentiation than the differentiator.'},
 {'type':'h','t':'6) A process that works'},
 {'type':'p','t':'Senior management shapes rather than approves, every objective has an initiative, a budget and an owner, review happens periodically against pre-agreed KPIs, the plan flexes when the environment changes without moving the strategic goal, and assumptions are written down so they can be tested later.'},
]
e3 = [
 {'type':'h','t':'Disclosure and presentation'},
 {'type':'p','t':'The strategic plan is not a financial statement, but its effects show up in disclosure: operating segments and their products and customers, revenue concentration, principal risks and how they are managed, and future capital commitments. Internally the plan appears in a KPI dashboard tied to the budget: market share, contribution per product, inventory turns, customer satisfaction.'},
 {'type':'h','t':'How a management accountant uses it'},
 {'type':'p','t':'Turn each objective into a measurable budget assumption: 15% growth becomes volume, price and cost of acquisition. Use BCG to justify capital allocation between units. Use the value chain to decide where cost can fall without damaging value. Track lagging and leading indicators together: profit tells you what happened, satisfaction and turnover tell you what is coming.'},
 {'type':'h','t':'Application errors'},
 {'type':'p','t':'Confusing strategy with a numeric target (10% growth is not a strategy), setting objectives with no resources, positioning a product in BCG using absolute rather than relative share, assuming a cash cow stays one as its market declines, and treating SWOT as the whole analysis without a decision.'},
]
e4 = [
 {'type':'p','t':'Al-Ufuq has four products (millions of riyals): A has sales of 40, market growth 12%, relative share 1.8 and a 35% contribution margin; B has 25, 2%, 2.5 and 40%; C has 15, 15%, 0.4 and 20%; D has 10, −3%, 0.6 and 15%. The cut-off between high and low growth is 10%, and between high and low share is 1.0.'},
 {'type':'h','t':'Step 1 — Classify'},
 {'type':'table','title':'Portfolio classification','head':['Product','Growth','Relative share','Cell','Cash role'],'rows':[
   ['A','12%','1.8','Star','Consumes and generates large cash'],
   ['B','2%','2.5','Cash cow','Main funding source'],
   ['C','15%','0.4','Question mark','Consumes cash with no guarantee'],
   ['D','−3%','0.6','Dog','Candidate for disposal']]},
 {'type':'h','t':'Step 2 — Contribution margin'},
 {'type':'calc','title':'Contribution = sales × margin %','lines':[
   ['A: 40 × 35%','14.0'],['B: 25 × 40%','10.0'],['C: 15 × 20%','3.0'],['D: 10 × 15%','1.5'],['Total','28.5']]},
 {'type':'h','t':'Step 3 — Resource allocation'},
 {'type':'table','title':'Investment allocation from contribution','head':['Product','Contribution','Funding share','Decision'],'rows':[
   ['A (star)','14.0','45%','Invest to hold share'],
   ['B (cash cow)','10.0','20%','Maintain only, redirect cash'],
   ['C (question mark)','3.0','30%','Capped test with a deadline'],
   ['D (dog)','1.5','5%','Phase out or sell']]},
 {'type':'p','t':'The logic: 45% to the star because losing share in a fast-growing market is expensive, 30% to the question mark because it needs a real test before a keep-or-exit decision, 20% to the cash cow for maintenance only, and 5% to the dog until disposal completes. The cash cow generates the cash but does not receive the largest investment — that is portfolio management.'},
 {'type':'h','t':'Step 4 — Value chain'},
 {'type':'table','title':'Cost by activity','head':['Activity','Share','Competitive effect'],'rows':[
   ['Research and development','8%','Basis of differentiation for A and C'],
   ['Production','45%','Largest item, biggest cost opportunity'],
   ['Warehousing and distribution','12%','Service and delivery speed'],
   ['Marketing and sales','20%','Brand and customer acquisition'],
   ['After-sales service','15%','Customer retention']]},
 {'type':'note','t':'The integrated decision: cutting production cost by 3% saves more than cutting development by 20%, but may damage differentiation. The value chain is read with the chosen strategy, never on its own.'},
]
e5 = [
 {'type':'h','t':'Memory points'},
 {'type':'ul','items':['Strategy is a choice, not a list of targets.','PESTEL is macro, Porter is industry attractiveness, SWOT combines both sides.','The value chain shows where the advantage comes from.','BCG cells are star, cash cow, question mark and dog, on relative share.','The cash cow funds the star and the question mark is tested on a capped budget.','In Ansoff, penetration is the lowest risk and diversification the highest.','Being stuck in the middle loses both advantages.','An objective without a budget and a KPI stays on paper.']},
 {'type':'h','t':'Common mistakes'},
 {'type':'ul','items':['Treating a growth number as a strategy.','Using absolute market share in BCG.','Listing SWOT without a decision.','Ignoring the five forces when judging profitability.','Assuming the cash cow’s market will never decline.','Tracking only lagging indicators.','Separating the plan from the annual budget.','Diversifying without weighing risk and funding.']},
]
en['summary'] = [
 {'type':'ul','items':[
   'Strategic planning directs resources and aligns tactics with long-term goals.',
   'PESTEL covers the macro environment, Porter the industry, SWOT both sides.',
   'The value chain shows where advantage sits and where cost can fall.',
   'The mission sets purpose and objectives turn it into measured numbers.',
   'BCG is a cash system: the cow funds the star, the question mark is tested, the dog exits.',
   'Ansoff sets the direction of growth and its risk, with diversification highest.',
   'There are three generic strategies, and the middle destroys both advantages.',
   'A successful process links plan, budget, owner, KPI and review.']},
]
en['mcq'] = [
 {'q':'A product has 12% market growth and a relative share of 1.8. How is it classified in BCG?',
  'opts':['Cash cow','Star','Question mark','Dog'],'a':1,
  'why':'High growth above 10% with relative share above 1.0 is a star, which both generates and consumes large amounts of cash.'},
 {'q':'A product has 2% growth and a relative share of 2.5. Its role in the portfolio is:',
  'opts':['Main funding source','Candidate for disposal','Needs heavy investment','Highest risk in the portfolio'],'a':0,
  'why':'Low growth with high share is a cash cow, generating more cash than it consumes and funding the star and question mark.'},
 {'q':'Which tool analyses industry attractiveness rather than a company’s own performance?',
  'opts':['SWOT','Value chain','Porter’s five forces','Ansoff matrix'],'a':2,
  'why':'The five forces set industry profitability through buyers, suppliers, entrants, substitutes and rivalry.'},
 {'q':'A company sells an existing product in a new market. Which Ansoff option is that?',
  'opts':['Market penetration','Product development','Market development','Diversification'],'a':2,
  'why':'Existing product in a new market is market development; product development is a new product in an existing market.'},
 {'q':'What distinguishes cost leadership?',
  'opts':['A higher price for unique value','The lowest cost with acceptable value','Serving a narrow segment deeply','Ignoring competitors'],'a':1,
  'why':'Cost leadership delivers acceptable value at the lowest cost across the market, which requires volume and operating efficiency.'},
 {'q':'What is wrong with a SWOT that is only a long list?',
  'opts':['Nothing','It loses value because the point is to match factors to initiatives and budgets','It should be internal only','It should be done once and never revisited'],'a':1,
  'why':'SWOT creates value when each strength is matched to an opportunity and each weakness to a threat, then turned into an owned, funded initiative.'},
 {'q':'A product has −3% growth and a relative share of 0.6. The usual decision is:',
  'opts':['Heavy investment','Keep as a cash cow','Phase out or divest','Raise price to make it a star'],'a':2,
  'why':'Low growth with low share is a dog, consuming resources with no future, so it is a candidate for disposal.'},
 {'q':'Which is a leading rather than lagging indicator?',
  'opts':['Annual net income','Customer satisfaction and staff turnover','Gross margin','Cash flow'],'a':1,
  'why':'Lagging indicators report what happened; leading indicators such as satisfaction and turnover anticipate the result.'},
]
en['essay'] = [
 {'q':'Explain how the BCG matrix is used to allocate resources, and why the cash cow does not receive the largest investment.',
  'a':['Units are positioned on market growth and relative share, producing stars, cash cows, question marks and dogs.',
      'The star needs funding to hold share in a fast-growing market, the question mark needs a capped test before a keep-or-exit decision, the cash cow needs maintenance only, and the dog is a disposal candidate.',
      'So the cash cow funds rather than consumes: its cash goes to the star and question mark, because investing in a low-growth market earns less than the cost of capital.']},
 {'q':'Using the Al-Ufuq data, classify the four products, compute total contribution and propose an allocation with reasons.',
  'a':['A is a star (12% and 1.8), B a cash cow (2% and 2.5), C a question mark (15% and 0.4) and D a dog (−3% and 0.6).',
      'Contribution is 14 + 10 + 3 + 1.5 = 28.5 million.',
      'Allocate 45% to the star, 30% to the question mark as a capped test, 20% to the cash cow for maintenance and 5% to the dog until disposal: funding follows opportunity, not current margin.']},
]
en['formulas'] = [
 {'n':'Relative market share','f':'Unit share ÷ largest competitor share','note':'BCG horizontal axis'},
 {'n':'Contribution margin','f':'Sales − variable costs','note':'Used to allocate resources'},
 {'n':'Contribution margin ratio','f':'Contribution ÷ sales','note':'Compares unit profitability'},
 {'n':'Market share','f':'Entity sales ÷ total market sales','note':'By volume or value'},
 {'n':'Market growth','f':'(This year − last year) ÷ last year','note':'BCG vertical axis'},
 {'n':'Plan attainment','f':'Actual ÷ target','note':'Reviewed periodically'},
]

data = {
 'slug':'p1-03',
 'crumb_ar':'الجزء الأول · القسم ب · الموضوع ٣',
 'crumb_en':'Part 1 · Section B · Topic 3',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p1-03.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
