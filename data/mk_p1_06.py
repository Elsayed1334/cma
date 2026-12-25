# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'منهجيات الموازنة'
ar['sub'] = 'الجزء الأول · القسم ب — الموازنة التزايدية والصفرية وعلى أساس الأنشطة والمستمرة والمرنة وموازنة المشروعات، ومتى تُستخدم كل واحدة، مع مثال رقمي يحسب أثر كل منهجية.'

ar['tree'] = [
 {'t':'المنهجيات','kids':[
   'تزايدية (على أساس السنة السابقة)','صفرية (ZBB) بحزم قرار',
   'على أساس الأنشطة (ABB) بمحركات التكلفة',
   'مستمرة/متجددة (Rolling)','مرنة (Flexible)','موازنة المشروعات']},
 {'t':'معايير الاختيار','kids':[
   'حجم عدم التأكد','تكلفة الإعداد','توفر بيانات الأنشطة',
   'حاجة الرقابة على التكاليف الاختيارية']},
 {'t':'الموازنة الصفرية','kids':[
   'حزم القرار: أساسية وتحسينية','ترتيب الحزم','التمويل حتى حد المتاح']},
 {'t':'الموازنة على أساس الأنشطة','kids':[
   'تحديد الأنشطة ومحركاتها','معدل التكلفة لكل محرك','موازنة = معدل × حجم متوقع']},
 {'t':'الموازنة المرنة','kids':[
   'إعادة الحساب على الحجم الفعلي','انحراف الحجم مقابل انحراف الكفاءة']},
 {'t':'الموازنة المستمرة','kids':[
   'أفق ١٢ شهرًا يُحدّث دوريًا','موازنة المتداول ربعيًا']},
]

s1 = [
 {'type':'p','t':'المنهجية هي طريقة بناء الموازنة، لا شكلها. كل المنهجيات تُنتج موازنة تشغيلية ومالية، لكنها تختلف في السؤال الذي تبدأ به: هل نبني على السنة الماضية (تزايدية)، أم نبدأ من الصفر ونبرّر كل ريال (صفرية)، أم نربط الإنفاق بالأنشطة ومحركاتها (على أساس الأنشطة)، أم نحدّث الأفق باستمرار (مستمرة)؟'},
 {'type':'p','t':'لا توجد منهجية أفضل مطلقًا. الاختيار يعتمد على طبيعة التكلفة وحجم عدم التأكد وتكلفة الإعداد نفسها. التكلفة الاختيارية (تدريب، تسويق، بحوث) تحتاج موازنة صفرية أو مراجعة صارمة لأنها تتكرر تلقائيًا بلا سؤال. والتكلفة المرتبطة بحجم نشاط واضح تناسب الموازنة على أساس الأنشطة. والبيئة سريعة التغير تناسب الموازنة المستمرة.'},
 {'type':'p','t':'الخطأ الإداري الشائع أن تُستخدم منهجية واحدة لكل شيء. الموازنة التزايدية ممتازة للأقسام المستقرة ورخيصة الإعداد، لكنها تُكرّس أي هدر قديم سنة بعد سنة. والموازنة الصفرية تكشف الهدر لكنها مكلفة جدًا في الوقت وتستهلك إدارة كاملة كل سنة. المزيج العملي: تزايدية للأقسام التشغيلية المستقرة، صفرية للتكاليف الاختيارية كل سنتين أو ثلاث، ومرنة للرقابة الشهرية.'},
 {'type':'note','t':'تذكّر الفرق: الموازنة المرنة ليست منهجية إعداد بل أداة رقابة. تُبنى الموازنة الأصلية على حجم مخطط، ثم تُعاد عند نهاية الفترة على الحجم الفعلي لتُقارن بالفعلي مقارنة عادلة.'},
]

s2 = [
 {'type':'h','t':'١) الموازنة التزايدية'},
 {'type':'p','t':'تبدأ من موازنة السنة السابقة وتضيف أو تخصم نسبة أو مبالغ محددة. ميزتها السرعة وقلة التكلفة واستقرار التوقعات، وعيبها أن أي هدر أو بند غير ضروري يبقى ويتراكم، وأن الزيادة تُصبح حقًا مكتسبًا. تُستخدم حيث النشاط مستقر والبيئة متوقعة.'},
 {'type':'h','t':'٢) الموازنة الصفرية (ZBB)'},
 {'type':'p','t':'تبدأ من الصفر: كل نشاط يُقسّم إلى حزم قرار (Decision Packages)، كل حزمة تصف نشاطًا ومخرجاته وتكلفته وبدائل تنفيذه، ثم تُرتّب الحزم بالأهمية وتُموّل بالترتيب حتى حد الموارد المتاحة. الحزمة الأساسية تمثل الحد الأدنى لتنفيذ النشاط، والحزمة التحسينية تمثل مستوى أعلى من الخدمة.'},
 {'type':'p','t':'قيمتها أنها تكشف التكلفة الاختيارية وتعيد التساؤل عن كل بند، وتسمح بمقارنة البدائل داخل النشاط نفسه. وتكلفتها الباهظة في الوقت والجهد هي سبب عدم تطبيقها على كل الأقسام كل سنة؛ التطبيق الدوري على الأقسام الاختيارية هو الاستخدام الواقعي.'},
 {'type':'h','t':'٣) الموازنة على أساس الأنشطة (ABB)'},
 {'type':'p','t':'تعتمد على تحليل الأنشطة ومحركات التكلفة: تُحدد الأنشطة (شراء، إعداد آلات، فحص جودة، شحن)، ويُحدد محرك لكل نشاط (عدد أوامر الشراء، عدد مرات الإعداد، عدد الفحوص، عدد الشحنات)، ويُحسب معدل التكلفة لكل وحدة محرك من بيانات السنة، ثم تُضرب في الحجم المتوقع للفترة القادمة.'},
 {'type':'p','t':'ميزتها أنها تربط الموارد بالاستهلاك الفعلي للأنشطة، فتكشف الأنشطة التي تستهلك موارد أكثر مما تعطي قيمة. وعيبها حاجتها إلى بيانات تفصيلية عن الأنشطة، وتكلفة جمعها، وخطر تعقيد النموذج أكثر من اللازم.'},
 {'type':'h','t':'٤) الموازنة المستمرة (المتجددة)'},
 {'type':'p','t':'تحتفظ دائمًا بأفق ١٢ شهرًا: عند نهاية كل ربع (أو شهر) تُضاف فترة جديدة في نهاية الأفق وتُحذف الفترة المنتهية. النتيجة أن المديرين لا يخططون أبدًا لسنة مالية مكتملة في وقت واحد، بل لتوقعات محدثة دائمًا. تناسب البيئات سريعة التغير والشركات الموسمية التي تحتاج تعديل التوقعات باستمرار.'},
 {'type':'p','t':'عيبها الجهد الإداري المتكرر، وخطر فقدان الاتساق مع الخطة الاستراتيجية إذا أصبح التحديث تمرينًا آليًا. ولذلك تُربط دائمًا بأهداف الاستراتيجية وأهداف السنة المالية الحالية.'},
 {'type':'h','t':'٥) الموازنة المرنة'},
 {'type':'p','t':'تُعدّ على أكثر من مستوى نشاط، أو تُعاد عند نهاية الفترة على الحجم الفعلي: التكلفة المخططة عند الحجم الفعلي = التكلفة الثابتة + (المعدل المتغير × الحجم الفعلي). ثم تُقارن بالتكلفة الفعلية، فيظهر انحراف الكفاءة منفصلًا عن انحراف الحجم.'},
 {'type':'p','t':'أهميتها أن المقارنة بين الفعلي والموازنة الثابتة مضللة: إن كان الحجم أعلى من المخطط فارتفاع التكلفة المتغيرة طبيعي ولا يُعد سوء إدارة. الموازنة المرنة تعزل هذا الأثر.'},
 {'type':'h','t':'٦) موازنة المشروعات'},
 {'type':'p','t':'تُبنى لكل مشروع على حدة بدل السنة المالية، وتُقسم على مراحل (مرحلة التصميم، التنفيذ، التسليم) مع نقاط اعتماد بين المراحل. تناسب المشروعات الطويلة التي تتجاوز السنة المالية، وتحتاج ربطًا واضحًا بالموازنة الرأسمالية والتدفقات النقدية.'},
]

s3 = [
 {'type':'h','t':'الإفصاح والعرض'},
 {'type':'p','t':'المنهجية داخلية، لكن أثرها يظهر في الإفصاح عن الالتزامات الرأسمالية التعاقدية والالتزامات المحتملة، وفي تحليل الإدارة للأداء ومقارنته بالموازنة. وعندما تتغير منهجية الموازنة بين السنوات يجب أن يُذكر ذلك في التقرير الداخلي، لأن المقارنة بين سنة مبنية بالصفرية وأخرى بالتزايدية ليست مقارنة عادلة.'},
 {'type':'h','t':'كيف يستخدمه المحاسب الإداري'},
 {'type':'p','t':'يختار المنهجية بحسب طبيعة البند: صفرية أو مراجعة دورية للتكاليف الاختيارية، أنشطة للتكاليف المرتبطة بمحركات، مرنة للرقابة الشهرية، ومستمرة في بيئة متغيرة. ويستخدم حزم القرار في ZBB لمقارنة مستويات الخدمة لا لتبرير الاستمرار فقط. ويحذر من إغفال تكلفة الإعداد نفسها: منهجية تكشف ١٪ من الهدر وتستهلك ٥٪ من وقت الإدارة خسارة صافية.'},
 {'type':'h','t':'أخطاء في التطبيق'},
 {'type':'p','t':'تطبيق الموازنة الصفرية على كل الأقسام كل سنة ثم التخلي عنها بعد سنة، واستخدام الموازنة الثابتة للحكم على أداء قسم تغيّر حجم نشاطه، وبناء ABB على محركات غير قابلة للقياس، وتحديث الموازنة المستمرة دون ربطها بالاستراتيجية، واعتبار الموازنة المرنة بديلًا عن الموازنة السنوية.'},
]

s4 = [
 {'type':'h','t':'المثال ١ — الموازنة الصفرية مقابل التزايدية'},
 {'type':'p','t':'قسم التسويق: موازنة السنة السابقة ٧٥٬٠٠٠، والسياسة التزايدية المعتادة زيادة ٥٪ فتصبح ٧٨٬٧٥٠. وعند تطبيق ZBB قُدّمت حزمتان: أساسية ٨٠٬٠٠٠ (الحد الأدنى لتنفيذ الأنشطة الحالية) وتحسينية ٣٠٬٠٠٠ (حملة إضافية متوقعة بعائد). الموارد المتاحة للقسم ٩٥٬٠٠٠.'},
 {'type':'table','title':'ترتيب حزم القرار','head':['الحزمة','المبلغ','الأولوية','التمويل'],'rows':[
   ['أساسية: الأنشطة الحالية','٨٠٬٠٠٠','١','تُموّل بالكامل'],
   ['تحسينية: حملة إضافية','٣٠٬٠٠٠','٢','يُموّل منها ١٥٬٠٠٠ فقط'],
   ['الإجمالي','١١٠٬٠٠٠','—','٩٥٬٠٠٠']]},
 {'type':'calc','title':'مقارنة النتيجتين','lines':[
   ['التزايدية: ٧٥٬٠٠٠ × ١٫٠٥','٧٨٬٧٥٠'],
   ['الصفرية مع التمويل الجزئي','٩٥٬٠٠٠'],
   ['الفرق الذي كشفته ZBB','+١٦٬٢٥٠']]},
 {'type':'note','t':'ZBB لم تخفض الإنفاق هنا بل كشفته: الأنشطة الحالية تحتاج ٨٠٬٠٠٠ لا ٧٥٬٠٠٠، والحملة الإضافية تحتاج قرارًا. القيمة ليست في الخفض دائمًا، بل في معرفة ما يُشترى بالمال.'},
 {'type':'h','t':'المثال ٢ — الموازنة على أساس الأنشطة'},
 {'type':'p','t':'نشاط الشراء كلّف ١٢٠٬٠٠٠ سنويًا مقابل ٤٠٠ أمر شراء، فمعدل التكلفة ٣٠٠ لكل أمر. الحجم المتوقع للفترة القادمة ٤٥٠ أمرًا. وعدد مرات إعداد الآلات ٦٠٠ مرة بتكلفة ٩٠٬٠٠٠ أي ١٥٠ لكل إعداد، والمتوقع ٥٥٠ إعدادًا.'},
 {'type':'calc','title':'الموازنة على أساس الأنشطة','lines':[
   ['الشراء: ٣٠٠ × ٤٥٠ أمرًا','١٣٥٬٠٠٠'],
   ['إعداد الآلات: ١٥٠ × ٥٥٠','٨٢٬٥٠٠'],
   ['إجمالي الموازنة','٢١٧٬٥٠٠']]},
 {'type':'h','t':'المثال ٣ — الموازنة المرنة'},
 {'type':'p','t':'الموازنة الثابتة أُعدّت على ١٠٬٠٠٠ وحدة: تكلفة ثابتة ٤٠٬٠٠٠ ومتغيرة ٦ للوحدة، فالإجمالي ١٠٠٬٠٠٠. الفعلي: ١١٬٠٠٠ وحدة وبتكلفة ١٠٦٬٠٠٠.'},
 {'type':'calc','title':'الفصل بين الحجم والكفاءة','lines':[
   ['الموازنة المرنة = ٤٠٬٠٠٠ + (٦ × ١١٬٠٠٠)','١٠٦٬٠٠٠'],
   ['التكلفة الفعلية','١٠٦٬٠٠٠'],
   ['انحراف الكفاءة','صفر'],
   ['انحراف الحجم = ١٠٦٬٠٠٠ − ١٠٠٬٠٠٠','٦٬٠٠٠ غير مؤاتٍ ومبرَّر بزيادة الحجم']]},
 {'type':'p','t':'لو قورن الفعلي بالموازنة الثابتة لظهر انحراف ٦٬٠٠٠ غير مؤاتٍ، وكان سيُقرأ كسوء إدارة مع أن السبب زيادة النشاط ١٠٪. الموازنة المرنة تُنظّف الصورة.'},
 {'type':'h','t':'المثال ٤ — الموازنة المستمرة'},
 {'type':'p','t':'في نهاية الربع الأول، تُحذف الأشهر ١–٣ وتُضاف الأشهر ١٣–١٥، فيبقى الأفق ١٢ شهرًا دائمًا. الأثر العملي أن خطة الشهر الثاني عشر تُعدّ قبل تنفيذها بـ١١ شهرًا لا بـ١٢، فتكون أدق. والعيب أن كل ربع يستهلك دورة إعداد كاملة، فتُخصص له موارد ثابتة في تقويم الإدارة.'},
]

s5 = [
 {'type':'h','t':'نقاط للحفظ'},
 {'type':'ul','items':[
   'التزايدية سريعة ورخيصة لكنها تُكرّس الهدر.',
   'الصفرية تبدأ من الصفر بحزم قرار وتُموّل بالأولوية حتى حد الموارد.',
   'الحزمة الأساسية = الحد الأدنى، والتحسينية = مستوى خدمة أعلى.',
   'ABB تربط التكلفة بمحرك النشاط: معدل × حجم متوقع.',
   'الموازنة المستمرة تحتفظ بأفق ١٢ شهرًا وتُحدّثه دوريًا.',
   'الموازنة المرنة تُعاد على الحجم الفعلي وتفصل الكفاءة عن الحجم.',
   'الموازنة الثابتة مضللة عند تغير الحجم.',
   'موازنة المشروعات تُبنى على مراحل لا على سنة مالية.']},
 {'type':'h','t':'أخطاء شائعة'},
 {'type':'ul','items':[
   'الحكم على أداء قسم بالموازنة الثابتة بعد تغير حجم نشاطه.',
   'تطبيق ZBB على كل الأقسام سنويًا ثم التخلي عنها.',
   'الخلط بين الحزمة الأساسية والتحسينية.',
   'استخدام محرك تكلفة لا يمكن قياسه.',
   'تحديث الموازنة المستمرة دون ربط بالاستراتيجية.',
   'إغفال تكلفة إعداد الموازنة نفسها.',
   'مقارنة سنة مبنية بمنهجية بأخرى مبنية بمنهجية مختلفة.',
   'اعتبار الموازنة المرنة بديلًا عن الموازنة السنوية.']},
]

s6 = [
 {'type':'h','t':'أسئلة اختيار من متعدد'},
 {'type':'p','t':'اختر إجابة واحدة. الإجابة والتفسير يظهران عند فتح السؤال.'},
]

ar['mcq'] = [
 {'q':'أي منهجية تبدأ من الصفر وتُموّل حزم القرار بالأولوية؟',
  'opts':['التزايدية','الصفرية','على أساس الأنشطة','المستمرة'],'a':1,
  'why':'الموازنة الصفرية تقسم النشاط إلى حزم قرار أساسية وتحسينية، تُرتّب بالأهمية وتُموّل بالترتيب حتى حد الموارد المتاحة.'},
 {'q':'تكلفة نشاط الشراء ١٢٠٬٠٠٠ على ٤٠٠ أمر، والمتوقع ٤٥٠ أمرًا. ما موازنة النشاط؟',
  'opts':['١٢٠٬٠٠٠','١٣٥٬٠٠٠','١٥٠٬٠٠٠','١٠٨٬٠٠٠'],'a':1,
  'why':'المعدل ١٢٠٬٠٠٠ ÷ ٤٠٠ = ٣٠٠ لكل أمر، والموازنة ٣٠٠ × ٤٥٠ = ١٣٥٬٠٠٠.'},
 {'q':'الموازنة المرنة عند ١١٬٠٠٠ وحدة مع تكلفة ثابتة ٤٠٬٠٠٠ ومتغيرة ٦ للوحدة تساوي:',
  'opts':['١٠٠٬٠٠٠','١٠٦٬٠٠٠','١١٢٬٠٠٠','٩٤٬٠٠٠'],'a':1,
  'why':'٤٠٬٠٠٠ + (٦ × ١١٬٠٠٠) = ١٠٦٬٠٠٠. المقارنة بالموازنة الثابتة (١٠٠٬٠٠٠) تُظهر انحرافًا مضللًا قدره ٦٬٠٠٠ سببه زيادة الحجم.'},
 {'q':'ما الفرق بين انحراف الحجم وانحراف الكفاءة؟',
  'opts':['لا فرق','الحجم ناتج عن اختلاف النشاط الفعلي عن المخطط، والكفاءة عن استهلاك الوحدة مقارنة بالمعدل','الكفاءة تخص الثابتة فقط','الحجم يخص الإيراد فقط'],'a':1,
  'why':'الموازنة المرنة تعزل أثر تغير الحجم؛ ما يتبقى بعدها هو فرق الاستهلاك الفعلي لكل وحدة عن المعدل المخطط، أي الكفاءة.'},
 {'q':'الموازنة المستمرة تعني:',
  'opts':['موازنة تُعدّ مرة كل خمس سنوات','الاحتفاظ بأفق ١٢ شهرًا وتحديثه دوريًا','إلغاء الموازنة السنوية','موازنة المشروعات فقط'],'a':1,
  'why':'تُحدّث الموازنة المستمرة بإضافة فترة جديدة في نهاية الأفق وحذف المنتهية، فيبقى الأفق ١٢ شهرًا دائمًا.'},
 {'q':'أي التكاليف تناسبها الموازنة الصفرية أكثر؟',
  'opts':['المواد المباشرة','التكاليف الاختيارية كالتدريب والتسويق','الإهلاك','تكلفة المبيعات'],'a':1,
  'why':'التكاليف الاختيارية تتكرر تلقائيًا بلا سؤال، فتستفيد أكثر من إعادة التبرير من الصفر. المواد والإهلاك مرتبطة بحجم نشاط أو بسياسة واضحة.'},
 {'q':'في ZBB، الحزمة الأساسية تمثل:',
  'opts':['أعلى مستوى خدمة','الحد الأدنى لتنفيذ النشاط','الحزمة المرفوضة','تكلفة السنة السابقة'],'a':1,
  'why':'الحزمة الأساسية هي الحد الأدنى اللازم لتنفيذ النشاط، والحزمة التحسينية تمثل مستوى خدمة أعلى يُموّل إن توفرت الموارد.'},
 {'q':'ما العيب الرئيسي للموازنة التزايدية؟',
  'opts':['بطيئة جدًا في الإعداد','تُكرّس الهدر والبند غير الضروري سنة بعد سنة','لا تُظهر انحرافات','تحتاج بيانات أنشطة'],'a':1,
  'why':'لأنها تبدأ من السنة السابقة بإضافة نسبة، فتبقى البنود غير الضرورية وتتحول الزيادة إلى حق مكتسب. ميزتها أنها سريعة ورخيصة.'},
]

ar['essay'] = [
 {'q':'قارن بين الموازنة التزايدية والموازنة الصفرية، وبيّن متى تختار كل واحدة.',
  'a':['التزايدية تبدأ من موازنة السنة السابقة بإضافة أو خصم نسبة، فهي سريعة ورخيصة وتناسب الأقسام المستقرة ذات النشاط المتوقع.',
      'الصفرية تبدأ من الصفر بحزم قرار مرتبة بالأولوية، فتكشف الهدر والتكلفة الاختيارية وتسمح بمقارنة مستويات الخدمة، لكنها مكلفة في الوقت وتستهلك الإدارة.',
      'الاختيار العملي: تزايدية للتشغيل المستقر، وصفرية أو مراجعة دورية للتكاليف الاختيارية، مع إعادة تطبيقها كل سنتين أو ثلاث لا كل سنة.']},
 {'q':'باستخدام مثال قسم التسويق، احسب أثر ZBB مقارنة بالتزايدية، وفسّر لماذا زاد الإنفاق.',
  'a':['التزايدية: ٧٥٬٠٠٠ × ١٫٠٥ = ٧٨٬٧٥٠.',
      'الصفرية: الحزمة الأساسية ٨٠٬٠٠٠ تُموّل بالكامل، والحزمة التحسينية ٣٠٬٠٠٠ يُموّل منها ١٥٬٠٠٠، فالإجمالي ٩٥٬٠٠٠.',
      'الزيادة ١٦٬٢٥٠ لا تعني تسيبًا: ZBB كشفت أن الأنشطة الحالية تحتاج ٨٠٬٠٠٠ لا ٧٥٬٠٠٠، وأن هناك حملة إضافية تستحق قرارًا. قيمة المنهجية في معرفة ما يُشترى بالمال لا في الخفض دائمًا.']},
 {'q':'اشرح كيف تفصل الموازنة المرنة بين انحراف الحجم وانحراف الكفاءة، مستخدمًا أرقام المثال.',
  'a':['الموازنة الثابتة ١٠٠٬٠٠٠ أُعدّت على ١٠٬٠٠٠ وحدة، والفعلي ١١٬٠٠٠ وحدة بـ١٠٦٬٠٠٠.',
      'الموازنة المرنة = ٤٠٬٠٠٠ + (٦ × ١١٬٠٠٠) = ١٠٦٬٠٠٠، وهي تساوي الفعلي، فانحراف الكفاءة صفر.',
      'الفرق ٦٬٠٠٠ عن الموازنة الثابتة هو انحراف حجم مبرَّر بزيادة النشاط ١٠٪، ولو قورن الفعلي بالموازنة الثابتة لظهر كسوء إدارة وهو ليس كذلك.']},
]

ar['summary'] = [
 {'type':'ul','items':[
   'المنهجية تحدد نقطة البداية: السنة السابقة أم الصفر أم الأنشطة أم الأفق المتجدد.',
   'التزايدية سريعة ورخيصة وتُكرّس الهدر.',
   'الصفرية تكشف التكلفة الاختيارية بحزم قرار مرتبة بالأولوية.',
   'ABB تربط الموازنة بمحركات التكلفة: معدل × حجم متوقع.',
   'المستمرة تحتفظ بأفق ١٢ شهرًا وتُحدّث دوريًا.',
   'المرنة تفصل أثر الحجم عن أثر الكفاءة وهي أداة رقابة لا إعداد.',
   'موازنة المشروعات تُبنى على مراحل وتتجاوز السنة المالية.',
   'لا توجد منهجية واحدة صحيحة؛ المزيج بحسب طبيعة التكلفة وعدم التأكد.']},
]

ar['formulas'] = [
 {'n':'الموازنة التزايدية','f':'موازنة السنة السابقة × (١ + نسبة الزيادة)','note':'أو بإضافة مبالغ محددة'},
 {'n':'معدل محرك التكلفة','f':'إجمالي تكلفة النشاط ÷ عدد وحدات المحرك','note':'أساس ABB'},
 {'n':'موازنة النشاط','f':'معدل المحرك × الحجم المتوقع للمحرك','note':'تُجمع لكل الأنشطة'},
 {'n':'الموازنة المرنة','f':'التكلفة الثابتة + (المعدل المتغير × الحجم الفعلي)','note':'تُقارن بالفعلي'},
 {'n':'انحراف الكفاءة','f':'الفعلي − الموازنة المرنة','note':'بعد استبعاد أثر الحجم'},
 {'n':'انحراف الحجم','f':'الموازنة المرنة − الموازنة الثابتة','note':'مبرَّر بتغير النشاط'},
 {'n':'أفق الموازنة المستمرة','f':'١٢ شهرًا دائمًا مع إضافة فترة وحذف المنتهية','note':'تحديث ربعي أو شهري'},
]

# ---------- English ----------
en = {}
en['title'] = 'Budgeting Methodologies'
en['sub'] = 'Part 1 · Section B — incremental, zero-based, activity-based, rolling, flexible and project budgeting, when each fits, with a numeric example of the effect of each method.'
en['tree'] = [
 {'t':'The methodologies','kids':['Incremental (prior year base)','Zero-based (ZBB) with decision packages','Activity-based (ABB) with cost drivers','Rolling/continuous','Flexible','Project budgeting']},
 {'t':'How to choose','kids':['Degree of uncertainty','Cost of preparation','Availability of activity data','Need to control discretionary costs']},
 {'t':'Zero-based budgeting','kids':['Decision packages: base and enhancement','Ranking packages','Funding up to the available limit']},
 {'t':'Activity-based budgeting','kids':['Identify activities and drivers','Cost rate per driver','Budget = rate × expected volume']},
 {'t':'Flexible budgeting','kids':['Restate at actual volume','Volume versus efficiency variance']},
 {'t':'Rolling budgets','kids':['A 12-month horizon updated periodically','Quarterly roll-forward']},
]
e1 = [
 {'type':'p','t':'A methodology is how a budget is built, not what it looks like. Every method produces operating and financial budgets, but they start from a different question: do we build on last year (incremental), justify every pound from zero (zero-based), tie spending to activities and their drivers (activity-based), or keep moving the horizon (rolling)?'},
 {'type':'p','t':'No method is universally better. The choice depends on the nature of the cost, the degree of uncertainty and the cost of preparation itself. Discretionary costs such as training, marketing and research need zero-based treatment or strict review because they renew automatically without question. Costs with a clear activity driver suit activity-based budgeting. Fast-changing environments suit rolling budgets.'},
 {'type':'p','t':'The common management error is applying one method to everything. Incremental budgeting is excellent for stable departments and cheap to prepare, but it perpetuates any existing waste. Zero-based budgeting exposes waste but is expensive in time and consumes a management cycle every year. The practical mix: incremental for stable operations, zero-based for discretionary areas every two or three years, and flexible budgets for monthly control.'},
 {'type':'note','t':'Remember the distinction: a flexible budget is not a preparation method but a control tool. The original budget is set at planned volume, then restated at actual volume so the comparison with actual cost is fair.'},
]
e2 = [
 {'type':'h','t':'1) Incremental budgeting'},
 {'type':'p','t':'Starts from last year’s budget and adds or removes a percentage or specific amounts. It is fast, cheap and stable, but any waste or unnecessary line survives and accumulates, and the increment becomes an entitlement. It fits stable activity and predictable environments.'},
 {'type':'h','t':'2) Zero-based budgeting'},
 {'type':'p','t':'Starts from zero: each activity is split into decision packages, each describing the activity, its outputs, its cost and alternatives, then packages are ranked and funded in order until resources run out. The base package is the minimum to run the activity; the enhancement package is a higher service level.'},
 {'type':'p','t':'Its value is exposing discretionary cost and forcing every line to be justified, and it allows comparison of service levels within the same activity. Its heavy cost in time and effort is why it is not applied to every department every year; periodic application to discretionary areas is the realistic use.'},
 {'type':'h','t':'3) Activity-based budgeting'},
 {'type':'p','t':'Built on activity analysis and cost drivers: activities are identified (purchasing, machine set-up, quality inspection, shipping), a driver is chosen for each (purchase orders, set-ups, inspections, shipments), a rate per driver unit is calculated from prior data, and multiplied by the expected volume for the coming period.'},
 {'type':'p','t':'It ties resources to actual consumption of activities and exposes activities that consume more than they return. It needs detailed activity data, costs money to collect, and risks over-complicating the model.'},
 {'type':'h','t':'4) Rolling budgets'},
 {'type':'p','t':'A rolling budget always keeps a twelve-month horizon: at the end of each quarter or month a new period is added at the end and the expired one is dropped. Managers never plan a whole financial year in one sitting but work with constantly updated forecasts, which suits fast-moving and seasonal businesses.'},
 {'type':'p','t':'The downside is repeated administrative effort and the risk of losing alignment with strategy if the update becomes mechanical. That is why it stays tied to the strategic plan and the current year’s targets.'},
 {'type':'h','t':'5) Flexible budgets'},
 {'type':'p','t':'Prepared at more than one activity level, or restated at actual volume: planned cost at actual volume = fixed cost + (variable rate × actual volume). Compared with actual cost, this separates efficiency from volume.'},
 {'type':'p','t':'Its importance is that comparing actual with a fixed budget misleads: if volume is above plan, higher variable cost is expected and is not mismanagement. The flexible budget removes that effect.'},
 {'type':'h','t':'6) Project budgeting'},
 {'type':'p','t':'Built for a project rather than a financial year, divided into stages (design, execution, handover) with approval gates between them. It suits long projects that cross the year end and must link to capital budgeting and cash flow forecasts.'},
]
e3 = [
 {'type':'h','t':'Disclosure and presentation'},
 {'type':'p','t':'The methodology is internal, but its effects appear in disclosure of contractual capital commitments, contingent liabilities and management’s performance commentary. When the method changes between years the internal report must say so, because a year built with ZBB is not comparable with one built incrementally.'},
 {'type':'h','t':'How a management accountant uses it'},
 {'type':'p','t':'Choose the method by cost type: zero-based or periodic review for discretionary costs, activity-based where drivers are measurable, flexible for monthly control, rolling in volatile conditions. Use decision packages to compare service levels, not only to defend the status quo. And watch the cost of budgeting itself: a method that finds 1% of waste while consuming 5% of management time is a net loss.'},
 {'type':'h','t':'Application errors'},
 {'type':'p','t':'Applying ZBB to every department every year and then abandoning it, judging a department with a fixed budget after its volume changed, building ABB on drivers that cannot be measured, rolling the budget forward without strategy, and treating a flexible budget as a replacement for the annual budget.'},
]
e4 = [
 {'type':'h','t':'Example 1 — ZBB against incremental'},
 {'type':'p','t':'Marketing had a 75,000 budget last year and the usual policy is a 5% increase, giving 78,750. Under ZBB two packages were submitted: a base package of 80,000 (the minimum to run current activities) and an enhancement package of 30,000 (an additional campaign with an expected return). The department is allocated 95,000.'},
 {'type':'table','title':'Ranking decision packages','head':['Package','Amount','Priority','Funding'],'rows':[
   ['Base: current activities','80,000','1','Fully funded'],
   ['Enhancement: extra campaign','30,000','2','Only 15,000 funded'],
   ['Total','110,000','—','95,000']]},
 {'type':'calc','title':'Comparing the two outcomes','lines':[
   ['Incremental: 75,000 × 1.05','78,750'],['ZBB with partial funding','95,000'],
   ['The gap ZBB exposed','+16,250']]},
 {'type':'note','t':'ZBB did not cut spending here, it exposed it: current activities need 80,000 rather than 75,000, and the extra campaign is a decision. The value is knowing what the money buys, not always spending less.'},
 {'type':'h','t':'Example 2 — Activity-based budgeting'},
 {'type':'p','t':'Purchasing cost 120,000 a year for 400 purchase orders, a rate of 300 per order, with 450 orders expected next period. Machine set-ups were 600 at a cost of 90,000, a rate of 150 each, with 550 expected.'},
 {'type':'calc','title':'Activity-based budget','lines':[
   ['Purchasing: 300 × 450 orders','135,000'],['Set-ups: 150 × 550','82,500'],['Total budget','217,500']]},
 {'type':'h','t':'Example 3 — Flexible budget'},
 {'type':'p','t':'The fixed budget was set at 10,000 units: fixed cost 40,000 and variable 6 per unit, so 100,000. Actual was 11,000 units at a cost of 106,000.'},
 {'type':'calc','title':'Separating volume from efficiency','lines':[
   ['Flexed budget = 40,000 + (6 × 11,000)','106,000'],['Actual cost','106,000'],
   ['Efficiency variance','nil'],
   ['Volume variance = 106,000 − 100,000','6,000 adverse, explained by volume']]},
 {'type':'p','t':'Against the fixed budget an adverse variance of 6,000 would appear and read as poor control, when the cause is a 10% rise in activity. The flexible budget clears the picture.'},
 {'type':'h','t':'Example 4 — Rolling budget'},
 {'type':'p','t':'At the end of the first quarter months 1–3 are dropped and months 13–15 added, so the horizon stays at twelve months. In practice month 12 is planned eleven months ahead rather than twelve, which improves accuracy, while every quarter consumes a full preparation cycle.'},
]
e5 = [
 {'type':'h','t':'Memory points'},
 {'type':'ul','items':['Incremental is fast and cheap but perpetuates waste.','ZBB starts at zero with decision packages funded by priority.','The base package is the minimum; the enhancement is a higher service level.','ABB ties cost to a driver: rate × expected volume.','A rolling budget keeps a twelve-month horizon.','A flexible budget is restated at actual volume and separates efficiency from volume.','A fixed budget misleads when volume changes.','Project budgets are built by stage, not by financial year.']},
 {'type':'h','t':'Common mistakes'},
 {'type':'ul','items':['Judging a department on a fixed budget after volume changed.','Applying ZBB to everything annually and then dropping it.','Confusing base and enhancement packages.','Using a driver that cannot be measured.','Rolling forward without strategy.','Ignoring the cost of preparing the budget.','Comparing years built with different methods.','Treating a flexible budget as the annual budget.']},
]
en['summary'] = [
 {'type':'ul','items':[
   'The method sets the starting point: last year, zero, activities or a rolling horizon.',
   'Incremental is fast and cheap and perpetuates waste.',
   'ZBB exposes discretionary cost through ranked decision packages.',
   'ABB links the budget to cost drivers: rate × expected volume.',
   'A rolling budget keeps a twelve-month horizon updated periodically.',
   'A flexible budget separates volume from efficiency and is a control tool.',
   'Project budgets are staged and cross the financial year.',
   'No single method fits all; the mix follows cost type and uncertainty.']},
]
en['mcq'] = [
 {'q':'Which method starts from zero and funds ranked decision packages?',
  'opts':['Incremental','Zero-based','Activity-based','Rolling'],'a':1,
  'why':'ZBB splits activity into base and enhancement packages, ranks them and funds in order until resources are exhausted.'},
 {'q':'Purchasing costs 120,000 for 400 orders and 450 are expected. The activity budget is:',
  'opts':['120,000','135,000','150,000','108,000'],'a':1,
  'why':'The rate is 120,000 ÷ 400 = 300 per order, so 300 × 450 = 135,000.'},
 {'q':'A flexible budget at 11,000 units with fixed cost 40,000 and variable 6 per unit is:',
  'opts':['100,000','106,000','112,000','94,000'],'a':1,
  'why':'40,000 + (6 × 11,000) = 106,000. Comparing with the fixed budget of 100,000 would show a misleading 6,000 variance caused by volume.'},
 {'q':'The difference between a volume and an efficiency variance is:',
  'opts':['None','Volume comes from activity differing from plan, efficiency from unit consumption versus the planned rate','Efficiency applies to fixed cost only','Volume relates to revenue only'],'a':1,
  'why':'The flexible budget removes the volume effect; what remains is the difference between actual consumption per unit and the planned rate, which is efficiency.'},
 {'q':'A rolling budget means:',
  'opts':['A budget prepared every five years','Keeping a twelve-month horizon and updating it periodically','Abolishing the annual budget','Project budgeting only'],'a':1,
  'why':'A new period is added at the end as the expired one is dropped, so the horizon is always twelve months.'},
 {'q':'Which costs suit zero-based budgeting most?',
  'opts':['Direct materials','Discretionary costs such as training and marketing','Depreciation','Cost of sales'],'a':1,
  'why':'Discretionary costs renew automatically without question, so re-justifying them from zero adds most value.'},
 {'q':'In ZBB, the base package represents:',
  'opts':['The highest service level','The minimum to run the activity','A rejected package','Last year’s cost'],'a':1,
  'why':'The base package is the minimum needed to run the activity; the enhancement package is a higher service level funded if resources allow.'},
 {'q':'The main weakness of incremental budgeting is:',
  'opts':['It is very slow to prepare','It perpetuates waste and unnecessary lines year after year','It shows no variances','It needs activity data'],'a':1,
  'why':'Starting from last year with a percentage keeps unnecessary lines and turns increments into entitlements; its strength is speed and low cost.'},
]
en['essay'] = [
 {'q':'Compare incremental and zero-based budgeting and explain when each is appropriate.',
  'a':['Incremental starts from last year plus or minus a percentage: fast, cheap and suited to stable departments with predictable activity.',
      'ZBB starts from zero with ranked decision packages: it exposes waste and discretionary cost and allows comparison of service levels, but is expensive in time and management effort.',
      'The practical answer is a mix: incremental for stable operations, ZBB or periodic review for discretionary areas every two or three years rather than every year.']},
 {'q':'Using the marketing example, compute the effect of ZBB against incremental and explain why spending rose.',
  'a':['Incremental: 75,000 × 1.05 = 78,750.',
      'ZBB: the 80,000 base package is fully funded and 15,000 of the 30,000 enhancement, totalling 95,000.',
      'The 16,250 increase is not looseness: ZBB showed that current activities need 80,000 rather than 75,000 and that an extra campaign deserves a decision. The value is knowing what the money buys.']},
 {'q':'Explain how a flexible budget separates volume from efficiency, using the numbers in the example.',
  'a':['The fixed budget of 100,000 was set at 10,000 units; actual was 11,000 units at 106,000.',
      'The flexed budget is 40,000 + (6 × 11,000) = 106,000, equal to actual, so the efficiency variance is nil.',
      'The 6,000 difference from the fixed budget is a volume variance explained by 10% higher activity, not poor control.']},
]
en['formulas'] = [
 {'n':'Incremental budget','f':'Prior year budget × (1 + increase %)','note':'Or specific additions'},
 {'n':'Activity driver rate','f':'Total activity cost ÷ driver units','note':'ABB basis'},
 {'n':'Activity budget','f':'Driver rate × expected driver volume','note':'Summed across activities'},
 {'n':'Flexible budget','f':'Fixed cost + (variable rate × actual volume)','note':'Compared with actual'},
 {'n':'Efficiency variance','f':'Actual − flexed budget','note':'After removing volume'},
 {'n':'Volume variance','f':'Flexed budget − fixed budget','note':'Explained by activity change'},
 {'n':'Rolling horizon','f':'Twelve months, adding a period and dropping the expired one','note':'Quarterly or monthly update'},
]

data = {
 'slug':'p1-06',
 'crumb_ar':'الجزء الأول · القسم ب · الموضوع ٦',
 'crumb_en':'Part 1 · Section B · Topic 6',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p1-06.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
