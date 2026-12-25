# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'التسعير'
ar['sub'] = 'الجزء الثاني · القسم ج — أهداف التسعير، والتكلفة زائد هامش، والتكلفة المستهدفة، والتسعير على القيمة والمنافسة، والكشط والاختراق، والمرونة السعرية، والتسعير في العطاءات، مع أمثلة رقمية محلولة.'

ar['tree'] = [
 {'t':'أهداف التسعير','kids':[
   'ربح أم حصة سوقية أم مكانة','السعر يرسل رسالة عن الجودة',
   'الهدف يحدد الطريقة']},
 {'t':'طرق التكلفة','kids':[
   'التكلفة زائد هامش بسيط ومحدود','التكلفة المستهدفة تبدأ من السوق',
   'الفجوة تُغلق بتصميم لا بحساب']},
 {'t':'القيمة والمنافسة','kids':[
   'ما يدفعه العميل مقابل المنفعة','السعر المرجعي للقطاع',
   'التمييز السعري بشروط']},
 {'t':'الكشط والاختراق','kids':[
   'سعر عالٍ لمنتج جديد ومبتكر','سعر منخفض لبناء حصة',
   'كلاهما مؤقت لا استراتيجية دائمة']},
 {'t':'المرونة والعطاءات','kids':[
   'أثر تغير السعر على الإيراد','العطاء يُسعّر بالتكلفة ذات الصلة',
   'احتمال الفوز مقابل الهامش']},
]

s1 = [
 {'type':'p','t':'التسعير هو القرار الذي يحدد الإيراد والهامش معًا، وهو القرار الذي تُخطئ فيه الشركات أكثر من غيره لأنها تسعّر بتكلفتها لا بقيمة منتجها. والتكلفة تحدد الحد الأدنى، لكنها لا تحدد السعر؛ السعر يحدده ما يقبله السوق وما يدفعه العميل مقابل المنفعة، والتكلفة تحدد هل هذا السعر مربح.'},
 {'type':'p','t':'الفكرة التي يقوم عليها الفصل: التسعير قرار استراتيجي لا حسابي. والطريقة المتبعة يجب أن تكون متسقة مع الهدف: زيادة حصة سوقية تحتاج سعرًا أدنى من المنافس مع قدرة على تحمل الخسارة المؤقتة، وزيادة ربحية تحتاج سعرًا أعلى مع خدمة تبرره، والحفاظ على المكانة يحتاج سعرًا لا يقل عن مستوى القطاع. والخلط بين الأهداف يُنتج تسعيرًا مضطربًا يربك العميل.'},
 {'type':'p','t':'والخطأ الأشهر هو «التكلفة زائد هامش»: يُحسب الهامش المطلوب ويُضاف، فيخرج سعر قد يكون أعلى من السوق فيُرفض، أو أقل من قيمته فيُترك مال على الطاولة. والطريقة صحيحة حين تكون التكلفة معقولة والسوق لا يمانع، وخاطئة حين تكون التكلفة نفسها نتيجة تصميم يمكن تغييره، وهنا يأتي دور التكلفة المستهدفة.'},
 {'type':'note','t':'القاعدة الحاكمة: السعر يُحدد من السوق، والتكلفة تُحدد من التصميم، والفرق بينهما هو ما يجب أن يُغلق قبل الإنتاج لا بعده. والتسعير الذي يبدأ من التكلفة يغلق الفجوة على العميل، والتسعير الذي يبدأ من السوق يغلقها في التصميم.'},
]

s2 = [
 {'type':'h','t':'١) أهداف التسعير'},
 {'type':'p','t':'الأهداف أربعة: تعظيم الربح، وزيادة الحصة السوقية، والحفاظ على المكانة، والبقاء في السوق. وكل هدف يفرض سعرًا مختلفًا ومنطقًا مختلفًا: تعظيم الربح يقبل حجمًا أقل بهامش أعلى، وزيادة الحصة تقبل هامشًا أقل بحجم أكبر، والبقاء يقبل سعرًا يغطي التكلفة المتغيرة فقط لفترة محدودة. والخطر أن تعلن الشركة هدفًا وتُسعّر بهدف آخر، فيتضارب السعر مع خطة التوسع.'},
 {'type':'p','t':'والسعر نفسه إشارة جودة: سعر منخفض جدًا في خدمة احترافية يخلق شكًا في الجودة، وسعر مرتفع جدًا في منتج عادي يخلق رفضًا. والعميل لا يقارن الأسعار وحدها بل يقارنها بالقيمة المتوقعة، والمنشأة التي تسعّر أقل من قيمتها تُعلّم العميل أن يطلب خصمًا دائمًا.'},
 {'type':'h','t':'٢) التكلفة زائد هامش والتكلفة المستهدفة'},
 {'type':'p','t':'التكلفة زائد هامش = التكلفة الكاملة × (١ + نسبة الهامش)، أو التكلفة ÷ (١ − نسبة الهامش). والفرق بين الصيغتين كبير: هامش ٢٥٪ على التكلفة ليس هامش ٢٥٪ من السعر. والطريقة سهلة وتضمن تغطية التكلفة إن كان الحجم مضمونًا، لكنها تفترض أن السوق سيقبل السعر الناتج، وهذا افتراض لا يُختبر.'},
 {'type':'p','t':'والتكلفة المستهدفة تعكس المنطق: السعر يُحدد من السوق، ويُطرح منه الربح المطلوب، فينتج التكلفة المسموحة. والفجوة بين التكلفة الحالية والمسموحة تُغلق بإعادة تصميم المنتج أو العملية أو المورد، لا بتخفيض الهامش. وهي الطريقة التي تستخدمها شركات التصنيع الحديثة، لأنها تجعل التكلفة نتيجة قرار تصميم لا نتيجة قياس.'},
 {'type':'h','t':'٣) التسعير على القيمة وعلى المنافسة'},
 {'type':'p','t':'التسعير على القيمة يبدأ من منفعة العميل: كم يوفر المنتج أو كم يزيد من إيراده أو كم يخفض من تكلفته؟ والسعر يُحدد كنسبة من هذه المنفعة، لا من تكلفة المنتج. وهذا يتطلب فهم العميل ومعرفة البديل الذي يستخدمه الآن، لأن القيمة لا تُقاس إلا مقابل بديل.'},
 {'type':'p','t':'والتسعير على المنافسة يأخذ السعر السائد مرجعًا، ويُعدّل بحسب الفروق: خدمة أسرع، وضمان أطول، وتوافر أفضل. والخطر أن تُقارن منتجات غير متماثلة، فتُقارن خدمة كاملة بخدمة مختصرة، فيبدو السعر مرتفعًا وهو يغطي ما لا يغطيه المنافس.'},
 {'type':'p','t':'والتمييز السعري يبيع نفس المنتج بأسعار مختلفة لشرائح مختلفة بشروط: توقيت الشراء، وحجم الطلب، والالتزام بعقد، والقناة. وهو مشروع إذا كانت الشرائح قابلة للفصل ولم يكن هناك إعادة بيع بينها، ومخاطرة إذا اكتشف عميل أن غيره دفع أقل، لأن الإحساس بعدم العدالة يكلف أكثر من فرق السعر.'},
 {'type':'h','t':'٤) الكشط والاختراق'},
 {'type':'p','t':'الكشط يعني إطلاق المنتج بسعر مرتفع لجني هامش عالٍ من العملاء الأوائل، ثم خفضه تدريجيًا. ويناسب منتجًا مبتكرًا بمنافسة قليلة وطلب غير حساس للسعر. والاختراق يعني إطلاقه بسعر منخفض لبناء حصة سريعة وخلق حاجز أمام الداخلين، ويناسب سوقًا حساسًا للسعر ووفورات حجم قوية.'},
 {'type':'p','t':'والخطر في الاختراق أن السعر المنخفض يصعب رفعه لاحقًا، وأن الخسارة المؤقتة تحتاج تمويلًا وقد تطول. والخطر في الكشط أن السعر المرتفع يجذب منافسين بسرعة، وأن العميل الأول قد يشعر بالغبن عند خفض السعر. والطريقة الصحيحة أن يُخطط للسعر التالي قبل الإطلاق لا بعده.'},
 {'type':'h','t':'٥) المرونة السعرية والعطاءات'},
 {'type':'p','t':'المرونة السعرية تقيس استجابة الكمية لتغير السعر: مرونة أكبر من واحد تعني أن خفض السعر يزيد الإيراد، وأقل من واحد يعني أن الخفض يخفضه. والقرار لا يُبنى على المرونة وحدها بل على أثرها في المساهمة: خفض السعر يزيد الحجم لكنه يخفض مساهمة الوحدة، والنتيجة تُحسب لا تُقدّر.'},
 {'type':'p','t':'وفي العطاءات، يُسعّر العرض بالتكلفة ذات الصلة لا بالتكلفة الكاملة، لأن التكاليف الثابتة مدفوعة. ويُضاف إلى ذلك احتمال الفوز: العطاء المرتفع يربح هامشًا كبيرًا باحتمال منخفض، والمنخفض يربح هامشًا صغيرًا باحتمال مرتفع، والقيمة المتوقعة تجمع الاثنين. والعطاء الذي يُقدَّم بلا حساب احتمال الفوز ليس قرارًا بل رهانًا.'},
]

s3 = [
 {'type':'p','t':'أثر التسعير على القوائم مباشر: هو أهم محدد للإيراد والهامش، وتغيّر ١٪ في السعر أثره أكبر من تغيّر ١٪ في الحجم عادة. ويؤثر أيضًا في المخزون: سعر مرتفع يبطئ الدوران ويرفع المخزون، وسعر منخفض يسرّعه ويخفض الهامش. والقرار السعري يجب أن يُقرأ مع دوران المخزون ومع تكلفة رأس المال العامل لا مع الهامش وحده.'},
 {'type':'p','t':'وفي الإفصاح، يهم ذكر سياسة التسعير إذا كانت جوهرية، وأي خصومات أو برامج ولاء تؤثر في الإيراد، وأي التزامات بإعادة شراء أو ضمانات سعر. والمنشأة التي تبيع بأسعار ترويجية مؤقتة يجب أن توضح أثرها، لأن الإيراد المرتفع في فترة ترويج لا يعني نموًا مستدامًا.'},
 {'type':'p','t':'وفي التطبيق الإداري، يُتابع التسعير بثلاثة أرقام: متوسط سعر البيع الفعلي مقابل القائمة، ونسبة المبيعات بالخصم، وهامش المساهمة بعد الخصم. والرقم الأول هو الأصدق، لأن الفرق بين سعر القائمة والمتوسط الفعلي يكشف حجم التنازلات التي لا تُسمى خصمًا، كالشحن المجاني والخدمات الإضافية.'},
]

s4 = [
 {'type':'h','t':'المثال ١: التكلفة زائد هامش'},
 {'type':'p','t':'التكلفة الكاملة للوحدة ٨٠، والهامش المطلوب ٢٥٪.'},
 {'type':'calc','title':'الحساب','lines':[
   ['هامش على التكلفة: ٨٠ × ١٫٢٥','١٠٠'],
   ['هامش من السعر: ٨٠ ÷ ٠٫٧٥','١٠٦٫٦٧'],
   ['الفرق بين الطريقتين','٦٫٦٧ للوحدة'],
   ['على ١٠٬٠٠٠ وحدة','٦٦٬٧٠٠']]},
 {'type':'p','t':'الخلط بين «هامش على التكلفة» و«هامش من السعر» خطأ يبدو صغيرًا في النسبة وكبيرًا في القيمة. والقاعدة أن يُعلن الأساس: هل النسبة من التكلفة أم من السعر؟ والسوق لا يهتم بالأساس، بل بالسعر النهائي.'},
 {'type':'h','t':'المثال ٢: التكلفة المستهدفة'},
 {'type':'p','t':'السعر المقبول في السوق ١٢٠، والربح المطلوب ٢٤ للوحدة، والتكلفة الحالية ١١٠.'},
 {'type':'calc','title':'الحساب','lines':[
   ['التكلفة المسموحة = ١٢٠ − ٢٤','٩٦'],
   ['التكلفة الحالية','١١٠'],
   ['الفجوة','١٤ للوحدة'],
   ['كنسبة من التكلفة','١٢٫٧٪ يجب تخفيضها']]},
 {'type':'p','t':'الفجوة ١٤ تُغلق بتغيير التصميم أو المادة أو العملية أو المورد. وإن لم تُغلق، فالخيار بين تخفيض الهامش أو رفع السعر أو عدم الإطلاق. والمهم أن الفجوة ظهرت قبل الإنتاج لا بعده، لأن اكتشافها بعده يعني إما خسارة أو إعادة تصميم مكلفة.'},
 {'type':'h','t':'المثال ٣: المرونة السعرية'},
 {'type':'p','t':'السعر ١٠٠ والكمية ١٠٬٠٠٠، والتكلفة المتغيرة ٦٠. خفض السعر ١٠٪ يزيد الكمية ٢٥٪.'},
 {'type':'calc','title':'الحساب','lines':[
   ['المرونة = ٢٥٪ ÷ ١٠٪','٢٫٥'],
   ['المساهمة قبل = ١٠٬٠٠٠ × ٤٠','٤٠٠٬٠٠٠'],
   ['بعد: السعر ٩٠ والكمية ١٢٬٥٠٠ والمساهمة ٣٠','٣٧٥٬٠٠٠'],
   ['النتيجة','المساهمة انخفضت ٢٥٬٠٠٠ رغم زيادة الكمية']]},
 {'type':'p','t':'المرونة ٢٫٥ تبدو عالية وتوحي بأن الخفض يزيد الإيراد، والإيراد فعلًا زاد من مليون إلى ١٫١٢٥ مليون. لكن المساهمة انخفضت، لأن كل وحدة إضافية تحمل مساهمة أقل. وهذا هو الفرق بين إدارة الإيراد وإدارة الربح.'},
 {'type':'h','t':'المثال ٤: تسعير العطاء'},
 {'type':'p','t':'عطاء بكمية ٥٬٠٠٠ وحدة، وتكلفة متغيرة ٦٠، وتكلفة إضافية للتجهيز ٢٥٬٠٠٠، وطاقة فائضة. احتمال الفوز بسعر ٨٥ هو ٤٠٪، وبسعر ٧٥ هو ٧٠٪.'},
 {'type':'calc','title':'الحساب','lines':[
   ['المساهمة عند ٨٥ = (٢٥ × ٥٬٠٠٠) − ٢٥٬٠٠٠','١٠٠٬٠٠٠'],
   ['المساهمة عند ٧٥ = (١٥ × ٥٬٠٠٠) − ٢٥٬٠٠٠','٥٠٬٠٠٠'],
   ['القيمة المتوقعة عند ٨٥ = ١٠٠٬٠٠٠ × ٤٠٪','٤٠٬٠٠٠'],
   ['القيمة المتوقعة عند ٧٥ = ٥٠٬٠٠٠ × ٧٠٪','٣٥٬٠٠٠']]},
 {'type':'p','t':'السعر الأعلى أفضل في القيمة المتوقعة هنا رغم انخفاض احتمال الفوز، لأن المساهمة تتضاعف. ولو كان احتمال الفوز عند ٨٥ هو ٢٥٪ لصارت القيمة المتوقعة ٢٥٬٠٠٠ وصار السعر ٧٥ أفضل. والقرار يعتمد على تقدير الاحتمال، وهذا التقدير يجب أن يُبنى على بيانات عطاءات سابقة لا على انطباع.'},
]

s5 = [
 {'type':'ul','items':[
  'السعر يحدده السوق والتكلفة تحدد الربح لا السعر.',
  'الهدف التسعيري يحدد الطريقة، والخلط بينهما يربك العميل.',
  'هامش على التكلفة ليس هامشًا من السعر.',
  'التكلفة المستهدفة تبدأ من السعر وتنتهي بتصميم.',
  'القيمة تُقاس مقابل البديل الذي يستخدمه العميل.',
  'التمييز السعري يحتاج فصلاً بين الشرائح ومنع إعادة البيع.',
  'الكشط يناسب الابتكار، والاختراق يناسب الحساسية السعرية.',
  'المرونة تحدد أثر السعر على الإيراد لا على الربح.',
  'العطاء يُسعّر بالتكلفة ذات الصلة مع احتمال الفوز.',
  'متوسط السعر الفعلي أصدق من سعر القائمة.'].copy(),
 },
 {'type':'note','t':'خطأ شائع: تسعير كل منتج بهامش موحد. الهامش الموحد يترك المنتجات عالية القيمة بأقل من قيمتها ويسعّر المنخفضة أعلى من قيمتها. الصواب: هامش بحسب القيمة والمنافسة لا بحسب التكلفة فقط.'},
 {'type':'note','t':'خطأ شائع آخر: خفض السعر لزيادة الإيراد بلا حساب أثر المساهمة. الإيراد قد يزيد والربح ينخفض، والقرار يجب أن يُقاس بالمساهمة.'},
]

ar['summary'] = [
 {'type':'ul','items':[
  'التسعير قرار استراتيجي لا حسابي.',
  'التكلفة تحدد الحد الأدنى والسوق يحدد السعر.',
  'التكلفة زائد هامش سهلة ومحدودة، والتكلفة المستهدفة تعكس السوق.',
  'القيمة تُقاس مقابل البديل لا مقابل التكلفة.',
  'التمييز السعري مشروع بشروط ويفشل إذا شعر العميل بالغبن.',
  'الكشط والاختراق مؤقتان ويحتاجان خطة سعر لاحقة.',
  'المرونة تحدد أثر السعر على الإيراد، والمساهمة تحدد أثره على الربح.',
  'العطاء يُسعّر بالتكلفة ذات الصلة مع احتمال الفوز.',
  'الهامش الموحد يخطئ في المنتجات عالية القيمة.',
  'متوسط السعر الفعلي يكشف التنازلات غير المسماة.'].copy(),
 },
 {'type':'p','t':'الخلاصة: ابدأ من الهدف والسوق، واحسب التكلفة المستهدفة، وأعلن أساس الهامش، واختبر أثر أي تغيير سعري على المساهمة لا على الإيراد.'},
]

ar['formulas'] = [
 {'n':'هامش على التكلفة','f':'التكلفة × (١ + نسبة الهامش)','note':'ليس هامشًا من السعر'},
 {'n':'هامش من السعر','f':'التكلفة ÷ (١ − نسبة الهامش)','note':'الفرق مهم'},
 {'n':'التكلفة المستهدفة','f':'السعر − الربح المطلوب','note':'الفجوة تُغلق بالتصميم'},
 {'n':'الفجوة التكلفية','f':'(التكلفة الحالية − المسموحة) ÷ المسموحة','note':'نسبة التخفيض المطلوبة'},
 {'n':'المرونة السعرية','f':'نسبة تغير الكمية ÷ نسبة تغير السعر','note':'أكبر من واحد = مرن'},
 {'n':'أثر التغير على المساهمة','f':'(المساهمة الجديدة × الكمية الجديدة) − (القديمة × القديمة)','note':'المقياس الصحيح'},
 {'n':'القيمة المتوقعة للعطاء','f':'المساهمة عند السعر × احتمال الفوز','note':'يُقارن بين الأسعار'},
 {'n':'متوسط السعر الفعلي','f':'صافي الإيراد ÷ الكمية المباعة','note':'مقابل سعر القائمة'},
]

ar['mcq'] = [
 {'q':'تكلفة ٨٠ وهامش مطلوب ٢٥٪ من السعر. ما السعر؟','opts':['١٠٦٫٦٧','١٠٠','١٠٤','١١٠'],'a':0,'why':'٨٠ ÷ ٠٫٧٥ = ١٠٦٫٦٧، وليس ١٠٠ الذي هو هامش على التكلفة.'},
 {'q':'سعر مقبول ١٢٠ وربح مطلوب ٢٤ وتكلفة حالية ١١٠. ما التكلفة المسموحة؟','opts':['٩٦','١١٠','١٢٠','٨٦'],'a':0,'why':'١٢٠ − ٢٤ = ٩٦، والفجوة ١٤ تُغلق بالتصميم.'},
 {'q':'خفض السعر ١٠٪ زاد الكمية ٢٥٪ والمساهمة للوحدة انخفضت من ٤٠ إلى ٣٠. ماذا حدث للمساهمة الكلية؟','opts':['انخفضت من ٤٠٠٬٠٠٠ إلى ٣٧٥٬٠٠٠','ارتفعت','لم تتغير','انخفضت إلى ٢٥٠٬٠٠٠'],'a':0,'why':'١٢٬٥٠٠ × ٣٠ = ٣٧٥٬٠٠٠، فالإيراد زاد والربح انخفض.'},
 {'q':'ما الفرق الجوهري بين التكلفة زائد هامش والتكلفة المستهدفة؟','opts':['الثانية تبدأ من سعر السوق وتُغلق الفجوة بالتصميم','الثانية أدق حسابيًا','الأولى لا تحتاج تكلفة','الثانية لا تحتاج ربحًا'],'a':0,'why':'التكلفة المستهدفة تجعل التكلفة نتيجة تصميم لا نتيجة قياس.'},
 {'q':'متى يناسب سعر الاختراق؟','opts':['في سوق حساس للسعر مع وفورات حجم','في منتج مبتكر بمنافسة قليلة','عندما تكون التكلفة عالية','عندما يكون الطلب غير مرن'],'a':0,'why':'الاختراق يبني حصة سريعة حيث يكون السعر عامل اختيار رئيسيًا.'},
 {'q':'ما شرط مشروعية التمييز السعري؟','opts':['فصل الشرائح ومنع إعادة البيع بينها','أن يكون السعر واحدًا للجميع','أن يكون الهامش متساويًا','أن يكون الخصم معلنًا للجميع'],'a':0,'why':'بدون الفصل يصبح التمييز إحساسًا بالغبن وإعادة بيع.'},
 {'q':'عطاء بمساهمة ١٠٠٬٠٠٠ واحتمال فوز ٤٠٪ مقابل ٥٠٬٠٠٠ باحتمال ٧٠٪. أيهما أفضل بالقيمة المتوقعة؟','opts':['الأول بـ٤٠٬٠٠٠ مقابل ٣٥٬٠٠٠','الثاني بـ٥٠٬٠٠٠','متساويان','لا يمكن الحساب'],'a':0,'why':'١٠٠٬٠٠٠ × ٠٫٤ = ٤٠٬٠٠٠، و٥٠٬٠٠٠ × ٠٫٧ = ٣٥٬٠٠٠.'},
 {'q':'لماذا يكون الهامش الموحد خطأً في منتجات مختلفة القيمة؟','opts':['لأنه يسعّر عالية القيمة بأقل من قيمتها والمنخفضة أعلى','لأنه يحتاج حاسبة','لأنه يُحسب سنويًا','لأنه يشمل الضريبة'],'a':0,'why':'القيمة والمنافسة تختلفان، والهامش الموحد يتجاهل الاثنين.'},
]

ar['essay'] = [
 {'q':'اشرح طرق التسعير الرئيسية وحدود كل منها.','a':[
   'التكلفة زائد هامش: سهلة وتضمن تغطية التكلفة، لكنها تفترض قبول السوق للسعر الناتج.',
   'التكلفة المستهدفة: تبدأ من سعر السوق وتُغلق الفجوة بالتصميم، وتناسب التصنيع الحديث.',
   'التسعير على القيمة: يبدأ من منفعة العميل مقابل بديله، ويحتاج فهمًا عميقًا للعميل.',
   'التسعير على المنافسة: يأخذ السعر السائد مرجعًا ويُعدّل بالفروق، وخطره مقارنة غير متماثلة.']},
 {'q':'قارن بين الكشط والاختراق ومتى يصلح كل منهما.','a':[
   'الكشط: سعر مرتفع عند الإطلاق لجني هامش من العملاء الأوائل، ثم خفض تدريجي.',
   'يناسب منتجًا مبتكرًا بمنافسة قليلة وطلب غير حساس للسعر.',
   'الاختراق: سعر منخفض لبناء حصة سريعة وحاجز أمام الداخلين، ويناسب سوقًا حساسًا للسعر ووفورات حجم.',
   'كلا الأسلوبين مؤقت، ويجب التخطيط للسعر اللاحق قبل الإطلاق لأن رفع السعر المنخفض صعب.']},
 {'q':'كيف تُسعّر عطاءً، ولماذا لا تُستخدم التكلفة الكاملة؟','a':[
   'يُستخدم هامش المساهمة على التكلفة المتغيرة الإضافية، لأن التكاليف الثابتة مدفوعة.',
   'يُحسب احتمال الفوز لكل سعر، وتُقارن القيم المتوقعة = المساهمة × الاحتمال.',
   'العطاء الأعلى قد يكون أفضل بقيمة متوقعة أعلى رغم احتمال فوز أقل.',
   'تقدير الاحتمال يُبنى على بيانات عطاءات سابقة لا على انطباع، والتكلفة الكاملة تُستخدم فقط في القرارات الطويلة التي تضيف طاقة.']},
]

en = {}
en['title'] = 'Pricing'
en['sub'] = 'Part 2 · Section C — pricing objectives, cost-plus and target costing, value and competitive pricing, skimming and penetration, price elasticity, and bid pricing, with worked numeric examples.'

en['tree'] = [
 {'t':'Pricing objectives','kids':['Profit, market share or position','Price signals quality','The objective sets the method']},
 {'t':'Cost-based methods','kids':['Cost-plus is simple and limited','Target costing starts from the market','The gap is closed by design, not arithmetic']},
 {'t':'Value and competition','kids':['What the customer pays for the benefit','The sector reference price','Price discrimination under conditions']},
 {'t':'Skimming and penetration','kids':['A high price for a new, innovative product','A low price to build share','Both are temporary, not permanent strategy']},
 {'t':'Elasticity and bids','kids':['The effect of price on revenue','A bid is priced on relevant cost','Probability of winning against margin']},
]

e1 = [
 {'type':'p','t':'Pricing sets revenue and margin together, and it is the decision companies get wrong more than any other because they price from their cost rather than their value. Cost sets the floor, not the price; the market sets the price and the customer sets what the benefit is worth, while cost only decides whether that price is profitable.'},
 {'type':'p','t':'The idea this chapter rests on: pricing is a strategic decision, not an arithmetic one. The method must match the objective: gaining share needs a price below the competitor with the ability to bear a temporary loss, improving profitability needs a higher price justified by service, and protecting position needs a price not below the sector. Mixing objectives produces erratic pricing that confuses the customer.'},
 {'type':'p','t':'The best-known error is cost-plus: compute the required margin and add it, producing a price that may be above the market and rejected, or below the value and leaving money on the table. The method is right where cost is reasonable and the market accepts it, and wrong where the cost itself is the result of a design that could change, which is where target costing comes in.'},
 {'type':'note','t':'The governing rule: the price is set by the market, the cost is set by design, and the gap between them is closed before production, not after. Cost-based pricing closes the gap on the customer; market-based pricing closes it in the design.'},
]

e2 = [
 {'type':'h','t':'1) Pricing objectives'},
 {'type':'p','t':'There are four objectives: maximising profit, growing market share, protecting position, and survival. Each imposes a different price and a different logic: profit maximisation accepts lower volume at a higher margin, share growth accepts a lower margin at higher volume, and survival accepts a price covering variable cost only for a limited period. The danger is announcing one objective and pricing for another, so the price conflicts with the expansion plan.'},
 {'type':'p','t':'Price itself signals quality: a very low price in a professional service creates doubt about quality, and a very high price on an ordinary product creates rejection. Customers compare prices to expected value rather than to each other alone, and a company that prices below its value teaches the customer to demand a discount permanently.'},
 {'type':'h','t':'2) Cost-plus and target costing'},
 {'type':'p','t':'Cost-plus is full cost × (1 + markup percentage), or cost ÷ (1 − margin percentage). The difference between the two is large: a 25% markup on cost is not a 25% margin on price. The method is easy and guarantees cost recovery if volume is assured, but it assumes the market will accept the resulting price, an assumption never tested.'},
 {'type':'p','t':'Target costing reverses the logic: the price is set by the market, the required profit is deducted, and the allowable cost is what remains. The gap between current and allowable cost is closed by redesigning the product, the process or the supplier, not by cutting the margin. It is the method modern manufacturers use, because it makes cost the result of a design decision rather than of a measurement.'},
 {'type':'h','t':'3) Value-based and competitive pricing'},
 {'type':'p','t':'Value-based pricing starts from the customer\'s benefit: how much does the product save, or add to revenue, or reduce in cost? The price is set as a share of that benefit, not of the product cost. It requires understanding the customer and the alternative they use now, because value can only be measured against an alternative.'},
 {'type':'p','t':'Competitive pricing takes the prevailing price as a reference and adjusts for differences: faster service, a longer warranty, better availability. The risk is comparing dissimilar products, as when a full service is compared with a stripped one, making the price look high when it covers what the competitor does not.'},
 {'type':'p','t':'Price discrimination sells the same product at different prices to different segments under conditions: timing of purchase, order size, contractual commitment, channel. It is legitimate where segments can be separated and resale between them prevented, and risky where a customer discovers another paid less, because the sense of unfairness costs more than the price difference.'},
 {'type':'h','t':'4) Skimming and penetration'},
 {'type':'p','t':'Skimming launches at a high price to earn a high margin from early customers, then reduces gradually. It suits an innovative product with little competition and demand insensitive to price. Penetration launches low to build share quickly and create a barrier to entrants, and suits a price-sensitive market with strong scale economies.'},
 {'type':'p','t':'The risk in penetration is that a low price is hard to raise later and that the temporary loss needs funding and may last longer than planned. The risk in skimming is that a high price attracts competitors quickly and that early customers feel cheated when the price falls. The right approach plans the next price before launch, not after.'},
 {'type':'h','t':'5) Price elasticity and bids'},
 {'type':'p','t':'Price elasticity measures the response of quantity to a price change: elasticity above one means a price cut raises revenue, below one means it lowers it. The decision does not rest on elasticity alone but on its effect on contribution: a price cut raises volume but lowers unit contribution, and the result is computed rather than estimated.'},
 {'type':'p','t':'In bidding, the offer is priced on relevant cost rather than full cost, because fixed costs are already paid. The probability of winning is added: a high bid wins a large margin with low probability, a low bid wins a small margin with high probability, and expected value combines the two. A bid submitted without a probability estimate is a gamble, not a decision.'},
]

e3 = [
 {'type':'p','t':'The effect of pricing on the statements is direct: it is the main determinant of revenue and margin, and a 1% change in price has a larger effect than a 1% change in volume usually. It also affects inventory: a high price slows turnover and raises inventory, and a low price speeds it and lowers the margin. The pricing decision is read with inventory turnover and the cost of working capital, not with the margin alone.'},
 {'type':'p','t':'On disclosure, the pricing policy matters where material, as do any discounts or loyalty programmes affecting revenue, and any price protection or buy-back obligations. A company selling at temporary promotional prices should explain their effect, because high revenue in a promotion period is not sustainable growth.'},
 {'type':'p','t':'In management use, pricing is monitored on three numbers: average realised price against list price, the share of sales sold at a discount, and contribution margin after discount. The first is the most honest, because the gap between list and realised price reveals the size of concessions that are not called discounts, such as free freight and extra services.'},
]

e4 = [
 {'type':'h','t':'Example 1: cost-plus'},
 {'type':'p','t':'Full unit cost is 80 and the required margin is 25%.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Markup on cost: 80 × 1.25','100'],
   ['Margin on price: 80 ÷ 0.75','106.67'],
   ['Difference between the methods','6.67 per unit'],
   ['On 10,000 units','66,700']]},
 {'type':'p','t':'Confusing a markup on cost with a margin on price is an error that looks small in percentage and large in value. The rule is to state the basis: is the percentage of cost or of price? The market does not care about the basis, only about the final price.'},
 {'type':'h','t':'Example 2: target costing'},
 {'type':'p','t':'The market accepts a price of 120, the required profit is 24 a unit, and the current cost is 110.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Allowable cost = 120 − 24','96'],
   ['Current cost','110'],
   ['The gap','14 per unit'],
   ['As a share of cost','12.7% must be removed']]},
 {'type':'p','t':'The 14 gap is closed by changing the design, material, process or supplier. Where it cannot be closed, the choice is between cutting the margin, raising the price or not launching. What matters is that the gap appeared before production, because finding it afterwards means either a loss or a costly redesign.'},
 {'type':'h','t':'Example 3: price elasticity'},
 {'type':'p','t':'Price 100 and quantity 10,000, with a variable cost of 60. A 10% price cut raises quantity by 25%.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Elasticity = 25% ÷ 10%','2.5'],
   ['Contribution before = 10,000 × 40','400,000'],
   ['After: price 90, quantity 12,500, contribution 30','375,000'],
   ['The result','contribution fell 25,000 despite higher volume']]},
 {'type':'p','t':'Elasticity of 2.5 looks high and suggests the cut raises revenue, and revenue did rise from one million to 1.125 million. But contribution fell, because each extra unit carries a lower contribution. That is the difference between managing revenue and managing profit.'},
 {'type':'h','t':'Example 4: bid pricing'},
 {'type':'p','t':'A bid for 5,000 units, variable cost 60, incremental setup 25,000, and spare capacity. The probability of winning at 85 is 40% and at 75 is 70%.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Contribution at 85 = (25 × 5,000) − 25,000','100,000'],
   ['Contribution at 75 = (15 × 5,000) − 25,000','50,000'],
   ['Expected value at 85 = 100,000 × 40%','40,000'],
   ['Expected value at 75 = 50,000 × 70%','35,000']]},
 {'type':'p','t':'The higher price is better on expected value here despite the lower win probability, because contribution doubles. Had the win probability at 85 been 25%, the expected value would be 25,000 and the 75 price would be better. The decision depends on the probability estimate, which should rest on past bid data rather than on impression.'},
]

e5 = [
 {'type':'ul','items':[
  'The market sets the price and cost decides the profit, not the price.',
  'The pricing objective sets the method, and mixing them confuses the customer.',
  'A markup on cost is not a margin on price.',
  'Target costing starts from the price and ends in design.',
  'Value is measured against the customer\'s alternative.',
  'Price discrimination needs separation and prevention of resale.',
  'Skimming suits innovation, penetration suits price sensitivity.',
  'Elasticity sets the effect on revenue, contribution sets the effect on profit.',
  'A bid is priced on relevant cost with the probability of winning.',
  'Average realised price is more honest than list price.'],
 },
 {'type':'note','t':'Common mistake: pricing every product at the same markup. A uniform margin leaves high-value products underpriced and prices low-value ones above their worth. Correct: a margin based on value and competition, not on cost alone.'},
 {'type':'note','t':'Another common mistake: cutting price to raise revenue without computing the effect on contribution. Revenue can rise while profit falls, and the decision is measured on contribution.'},
]

en['summary'] = [
 {'type':'ul','items':[
  'Pricing is a strategic decision, not an arithmetic one.',
  'Cost sets the floor and the market sets the price.',
  'Cost-plus is easy and limited; target costing reflects the market.',
  'Value is measured against the alternative, not against cost.',
  'Price discrimination is legitimate under conditions and fails if the customer feels cheated.',
  'Skimming and penetration are temporary and need a later price plan.',
  'Elasticity sets the revenue effect and contribution sets the profit effect.',
  'A bid is priced on relevant cost with a probability of winning.',
  'A uniform margin misprices high-value products.',
  'Average realised price reveals unnamed concessions.'],
 },
 {'type':'p','t':'The conclusion: start from the objective and the market, compute the target cost, state the basis of the margin, and test any price change on contribution rather than revenue.'},
]

en['formulas'] = [
 {'n':'Markup on cost','f':'Cost × (1 + markup percentage)','note':'Not a margin on price'},
 {'n':'Margin on price','f':'Cost ÷ (1 − margin percentage)','note':'The difference matters'},
 {'n':'Target cost','f':'Price − required profit','note':'The gap is closed by design'},
 {'n':'Cost gap','f':'(Current cost − allowable) ÷ allowable','note':'Required reduction'},
 {'n':'Price elasticity','f':'Percentage change in quantity ÷ percentage change in price','note':'Above one is elastic'},
 {'n':'Effect on contribution','f':'(New contribution × new quantity) − (old × old)','note':'The right measure'},
 {'n':'Bid expected value','f':'Contribution at that price × probability of winning','note':'Compared across prices'},
 {'n':'Average realised price','f':'Net revenue ÷ quantity sold','note':'Against list price'},
]

en['mcq'] = [
 {'q':'Cost 80 and a 25% margin on price. What is the price?','opts':['106.67','100','104','110'],'a':0,'why':'80 ÷ 0.75 = 106.67, not 100 which is a markup on cost.'},
 {'q':'A market price of 120, required profit 24 and current cost 110. What is the allowable cost?','opts':['96','110','120','86'],'a':0,'why':'120 − 24 = 96, and the 14 gap is closed by design.'},
 {'q':'A 10% price cut raised quantity 25% and unit contribution fell from 40 to 30. What happened to total contribution?','opts':['It fell from 400,000 to 375,000','It rose','It was unchanged','It fell to 250,000'],'a':0,'why':'12,500 × 30 = 375,000, so revenue rose and profit fell.'},
 {'q':'What is the essential difference between cost-plus and target costing?','opts':['Target costing starts from the market price and closes the gap by design','Target costing is arithmetically more exact','Cost-plus needs no cost data','Target costing needs no profit'],'a':0,'why':'Target costing makes cost the result of design rather than of measurement.'},
 {'q':'When does penetration pricing suit?','opts':['In a price-sensitive market with scale economies','For an innovative product with little competition','When costs are high','When demand is inelastic'],'a':0,'why':'Penetration builds share quickly where price is a main choice factor.'},
 {'q':'What is the condition for legitimate price discrimination?','opts':['Separating segments and preventing resale between them','One price for everyone','An equal margin for all','Publishing the discount to all'],'a':0,'why':'Without separation it becomes a sense of unfairness and resale.'},
 {'q':'A bid with contribution 100,000 at 40% probability against 50,000 at 70%. Which is better on expected value?','opts':['The first at 40,000 against 35,000','The second at 50,000','They are equal','It cannot be computed'],'a':0,'why':'100,000 × 0.4 = 40,000 and 50,000 × 0.7 = 35,000.'},
 {'q':'Why is a uniform markup wrong across products of different value?','opts':['Because it underprices high-value products and overprices low-value ones','Because it needs a calculator','Because it is annual','Because it includes tax'],'a':0,'why':'Value and competition differ, and a uniform margin ignores both.'},
]

en['essay'] = [
 {'q':'Explain the main pricing methods and the limits of each.','a':[
   'Cost-plus: easy and guarantees cost recovery, but assumes the market accepts the resulting price.',
   'Target costing: starts from the market price and closes the gap by design, suited to modern manufacturing.',
   'Value-based: starts from the customer benefit against their alternative, and needs deep customer understanding.',
   'Competitive: takes the prevailing price as reference and adjusts for differences, with the risk of comparing dissimilar offers.']},
 {'q':'Compare skimming and penetration and when each fits.','a':[
   'Skimming: a high launch price to earn margin from early customers, then gradual reduction.',
   'It suits an innovative product with little competition and inelastic demand.',
   'Penetration: a low price to build share quickly and create a barrier, suiting price-sensitive markets with scale economies.',
   'Both are temporary, and the later price must be planned before launch because raising a low price is hard.']},
 {'q':'How is a bid priced, and why is full cost not used?','a':[
   'Use contribution on incremental variable cost, because fixed costs are already paid.',
   'Estimate the probability of winning at each price and compare expected values, contribution × probability.',
   'A higher bid can be better on expected value despite a lower win probability.',
   'Probability is estimated from past bid data rather than impression, and full cost is used only for long-term decisions that add capacity.']},
]

data = {
 'slug':'p2-13',
 'crumb_ar':'الجزء الثاني · القسم ج · الموضوع ١٣',
 'crumb_en':'Part 2 · Section C · Topic 13',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p2-13.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
