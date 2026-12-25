# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'إعادة الهيكلة والاندماج'
ar['sub'] = 'الجزء الثاني · القسم ب — دوافع الاندماج وأنواعه، وتقييم التآزر والعلاوة، وأثر الصفقة على ربحية السهم، والانفصال والتجزئة والاستحواذ بالرفع، والتعثر وإعادة التنظيم، مع أمثلة رقمية محلولة.'

ar['tree'] = [
 {'t':'الدوافع','kids':[
   'تآزر تكلفة أو إيراد','نمو خارجي أسرع من الداخلي',
   'دوافع إدارية قد تضر القيمة']},
 {'t':'أنواع الاندماج','kids':[
   'أفقي ورأسي وتكتلي','استحواذ بالأصول أو الأسهم',
   'ودّي أو عدائي']},
 {'t':'التقييم','kids':[
   'قيمة مستقلة + تآزر − علاوة','العلاوة تنتقل إلى البائع',
   'أثر على ربحية السهم لا يكفي']},
 {'t':'الانفصال','kids':[
   'بيع وحدة أو فصل أو تجزئة','الوحدة قد تساوي أكثر خارجًا',
   'توزيع الحصيلة أو إعادة استثمارها']},
 {'t':'التعثر','kids':[
   'إعادة تنظيم أو تصفية','أولوية الدائنين',
   'تكلفة التعثر المباشرة وغير المباشرة']},
]

s1 = [
 {'type':'p','t':'إعادة الهيكلة تشمل شراء شركة أو بيع وحدة أو دمج نشاطين أو إعادة تنظيم شركة متعثرة. والقرار في كل حالة واحد: هل التغيير في الشكل يخلق قيمة لم تكن موجودة، أم ينقل قيمة من طرف إلى آخر؟ والاندماج الذي يزيد الإيراد والحجم دون أن يزيد التدفق النقدي ليس خلق قيمة بل تكبير حجم.'},
 {'type':'p','t':'الفكرة التي يقوم عليها الفصل: القيمة تأتي من التآزر، والتآزر يعني إما انخفاض تكلفة أو زيادة قدرة على التسعير أو نمو أسرع مما يمكن تحقيقه منفردًا. وإن لم يوجد تآزر، فما يدفعه المشتري زيادة على القيمة المستقلة هو تحويل ثروة إلى البائع، لا خلق قيمة. ولهذا يُسأل دائمًا: من أين يأتي الرقم الإضافي، وبأي خطة، وفي أي سنة؟'},
 {'type':'p','t':'والعلاوة المدفوعة هي الفرق بين سعر الصفقة والقيمة السوقية قبل الإعلان، وهي في العادة كبيرة، ويجب أن يغطيها التآزر وإلا كانت الصفقة مدمرة للقيمة من يومها الأول. والخطأ الشائع أن تُقيّم الصفقة بأثرها على ربحية السهم، فالصفقة قد ترفع ربحية السهم وتدمر القيمة، والعكس صحيح.'},
 {'type':'note','t':'القاعدة الحاكمة: كل صفقة تُقاس بثلاثة أرقام: القيمة المستقلة للهدف، والتآزر المتوقع مع خطته الزمنية، والعلاوة المدفوعة. فإن كانت العلاوة أكبر من التآزر، فالمشتري دفع مقابل قيمة لن يحصل عليها.'},
]

s2 = [
 {'type':'h','t':'١) دوافع الاندماج'},
 {'type':'p','t':'الدوافع الاقتصادية ثلاثة: تآزر التكلفة، ويأتي من إزالة وظائف مكررة ودمج المصانع وشراء مواد بحجم أكبر؛ وتآزر الإيراد، ويأتي من قنوات بيع جديدة أو أسواق جغرافية أو منتجات مكملة؛ وتآزر مالي، ويأتي من انخفاض تكلفة التمويل أو استخدام خسائر ضريبية. والدافع الرابع غير الاقتصادي هو النمو بحجم أكبر أو طموح إداري، وهو أكثر ما يفسر الصفقات الفاشلة.'},
 {'type':'p','t':'والتآزر لا يتحقق تلقائيًا بالإعلان: يحتاج خطة دمج واضحة، وتكلفة تنفيذ، وزمنًا. وتكاليف الدمج تشمل مكافآت الاستقالة وإعادة الهيكلة وإغلاق المواقع وتوحيد الأنظمة، وهي غالبًا ١٠–٢٠٪ من التآزر المتوقع. والخطة التي تعلن تآزرًا بلا تكلفة تنفيذ ولا موعد ليست خطة بل شعار.'},
 {'type':'h','t':'٢) أنواع الاندماج والاستحواذ'},
 {'type':'p','t':'أفقي بين شركتين في النشاط نفسه، ويجمع حصة سوقية ويكون أكثر حساسية للجهات الرقابية؛ ورأسي بين مرحلة إنتاج وموردها أو موزعها، ويؤمّن التوريد أو القناة؛ وتكتلي بين أنشطة مختلفة، ويوزع المخاطرة لكنه يبعد الإدارة عن تخصصها. والاستحواذ يكون بالأصول أو بالأسهم، والأول أنظف في نقل الالتزامات المحتملة، والثاني أسرع لكنه يورّثها.'},
 {'type':'p','t':'والاستحواذ الودّي يوافق عليه مجلس الهدف، والعدائي يُعرض مباشرة على المساهمين. والعدائي أسرع في الإعلان وأصعب في التنفيذ، لأنه يحرم المشتري من معلومات داخلية ويخلق مقاومة إدارية ترفع تكلفة الاحتفاظ بالموظفين. والعلاوة في العدائي أعلى عادة لتجاوز رفض الإدارة.'},
 {'type':'h','t':'٣) تقييم الصفقة'},
 {'type':'p','t':'القيمة العادلة للهدف = قيمته المستقلة + القيمة الحالية للتآزر − تكلفة تنفيذ التآزر. وما يدفعه المشتري يُقارن بهذا الرقم. فإن دفع أكثر، انتقل الفرق إلى مساهمي الهدف. والقيمة المستقلة تُقدّر بخصم التدفقات النقدية أو بمضاعفات السوق، وكلاهما يحتاج افتراضات تُعلن وتُختبر.'},
 {'type':'p','t':'وأثر الصفقة على ربحية السهم يُحسب بمقارنة ربحية السهم بعد الدمج بقبلها. والصفقة تكون «مضيفة» إذا ارتفعت ربحية السهم، و«مخففة» إذا انخفضت. لكن الإضافة قد تأتي من فرق مكرر الربحية لا من خلق قيمة: شراء شركة بمكرر منخفض بأسهم بمكرر مرتفع يرفع ربحية السهم حتى لو لم يوجد أي تآزر، وهذا أثر محاسبي لا اقتصادي.'},
 {'type':'h','t':'٤) الانفصال وإعادة الهيكلة'},
 {'type':'p','t':'الانفصال ثلاثة أشكال: بيع وحدة إلى مشتر، وفصل وحدة كشركة مستقلة وتوزيع أسهمها على المساهمين، وتجزئة جزئية بطرح جزء من أسهم الوحدة للجمهور. والدافع المشترك أن الوحدة قد تساوي أكثر خارج المجموعة، إما لأنها ليست من صميم النشاط أو لأن السوق يقيّم كل نشاط بمكرره المناسب.'},
 {'type':'p','t':'وقرار الاحتفاظ أو البيع يُبنى على المساهمة بعد التكاليف المشتركة وعلى التكلفة الفرصية: وحدة تحقق ربحًا محاسبيًا قد تكون أقل قيمة من ثمن بيعها، ووحدة تحقق خسارة محاسبية قد تكون مكمّلة للنشاط. والحكم لا يُبنى على نتيجة الوحدة في القوائم وحدها.'},
 {'type':'p','t':'والاستحواذ بالرفع (بتمويل معظمه دين) والاستحواذ الإداري (بقيادة إدارة الوحدة) يعتمدان على الدين وعلى التدفق المتوقع لسداده. وينجحان حيث التدفق ثابت والأصول قابلة للرهن، ويفشلان حيث التدفق متقلب أو الاستثمار المطلوب كبير.'},
 {'type':'h','t':'٥) التعثر وإعادة التنظيم'},
 {'type':'p','t':'المتعثر يواجه خيارين: إعادة تنظيم أو تصفية. وإعادة التنظيم تعني إعادة هيكلة الدين والتمديد وخفض الفوائد وربما تحويل دين إلى ملكية، بشرط أن تكون قيمة الشركة كمنشأة عاملة أعلى من قيمة تصفيتها. والتصفية تُختار حين لا يكون النشاط قابلًا للاستمرار، وتُوزع الحصيلة بأولوية الدائنين المضمونين ثم غير المضمونين ثم المالكين.'},
 {'type':'p','t':'وتكلفة التعثر ليست الرسوم القانونية فقط: تشمل فقدان العملاء والموردين والموظفين، وارتفاع تكلفة التوريد، وتأجيل الاستثمار، وانشغال الإدارة. وهذه التكاليف غير المباشرة غالبًا أكبر من المباشرة، ولهذا يُدار التعثر مبكرًا لا عند العجز النهائي.'},
]

s3 = [
 {'type':'p','t':'أثر الصفقات على القوائم كبير ومباشر: تظهر الشهرة كفرق بين الثمن وصافي القيمة العادلة للأصول، وتُختبر سنويًا للتخفيض، وتخفيضها يُعترف في النتيجة. وتكاليف الصفقة تُصرف، وأصول الهدف تُعاد تقييمها عند الاستحواذ، فترتفع الإهلاكات بعد الصفقة وتنخفض الأرباح المستقبلية مقارنة بما كانت عليه قبلها.'},
 {'type':'p','t':'وفي الإفصاح، يهم ذكر تفاصيل الاندماج: الثمن، والقيمة العادلة للأصول والالتزامات، والشهرة، والمساهمة في الإيراد والربح منذ تاريخ الاستحواذ، والتآزر المتوقع وتكلفته، وأي معاملات مع الأطراف ذات العلاقة. وهذه التفاصيل هي ما يسمح للمستثمر بتقييم الصفقة لا الاحتفال بها.'},
 {'type':'p','t':'وفي التطبيق الإداري، تُتابع الصفقة بعد الإغلاق بثلاثة أرقام: التآزر المتحقق فعليًا مقابل المعلن، وتكلفة الدمج الفعلية، ومعدل دوران الموظفين الرئيسيين. والصفقات تفشل غالبًا في التنفيذ لا في التقييم، لأن تكامل الأنظمة والثقافات يستغرق سنوات أطول مما وُعد به.'},
]

s4 = [
 {'type':'h','t':'المثال ١: قيمة التآزر والعلاوة'},
 {'type':'p','t':'القيمة المستقلة للمشتري ٤٠٠ مليون، وللهدف ١٢٠ مليون. التآزر المتوقع ٤٠ مليون بقيمة حالية، وتكلفة تنفيذه ١٠ ملايين. سعر الصفقة ١٦٥ مليونًا.'},
 {'type':'calc','title':'الحساب','lines':[
   ['القيمة بعد الصفقة = ٤٠٠ + ١٢٠ + ٤٠ − ١٠','٥٥٠'],
   ['القيمة المضافة للمشتري = ٥٥٠ − ٤٠٠','١٥٠'],
   ['العلاوة المدفوعة = ١٦٥ − ١٢٠','٤٥'],
   ['صافي القيمة للمشتري = ١٥٠ − ٤٥','١٠٥']]},
 {'type':'p','t':'الصفقة تخلق قيمة للمشتري ١٠٥ ملايين لأن التآزر ٣٠ مليونًا صافيًا أكبر من العلاوة ٤٥؟ لا، بل لأن القيمة الكلية ٥٥٠ مقابل ٤٠٠ + ١٦٥ = ٥٦٥ مدفوعة. والحساب الصحيح: المشتري دفع ١٦٥ ليحصل على أصل قيمته المستقلة ١٢٠ وتآزر صافٍ ٣٠، أي ١٥٠، فصافي الأثر ١٥٠ − ١٦٥ = −١٥. الصفقة مدمرة للقيمة بمقدار ١٥ مليونًا، والعلاوة أكلت التآزر كله وزيادة.'},
 {'type':'h','t':'المثال ٢: أثر الصفقة على ربحية السهم'},
 {'type':'p','t':'المشتري: ربح ٦٠ مليونًا و١٠٠ مليون سهم، فربحية السهم ٠٫٦٠. الهدف: ربح ١٢ مليونًا و٢٠ مليون سهم. الصفقة بتبادل سهم من المشتري لكل ٤ أسهم من الهدف، أي إصدار ٥ ملايين سهم.'},
 {'type':'calc','title':'الحساب','lines':[
   ['ربحية السهم قبل الصفقة','٠٫٦٠'],
   ['الربح بعد الدمج (بلا تآزر)','٧٢ مليونًا'],
   ['الأسهم بعد الدمج','١٠٥ ملايين'],
   ['ربحية السهم بعد الصفقة','٠٫٦٨٦'],
   ['الإضافة','٠٫٠٨٦']]},
 {'type':'p','t':'الصفقة «مضيفة» لربحية السهم رغم عدم وجود تآزر، لأن المشتري دفع بمكرر ١٫٦٧ (٧٠ مليونًا لربح ١٢) مقابل مكرر سهمه ١٦٫٧. وهذه إضافة محاسبية لا اقتصادية: لم تُخلق قيمة، بل تغيّر شكل التوزيع. ولو كان سعر الصفقة أعلى بضعفين لكانت مخففة.'},
 {'type':'h','t':'المثال ٣: بيع وحدة'},
 {'type':'p','t':'وحدة تحقق إيراد ٥ ملايين وربحًا تشغيليًا ٤٠٠٬٠٠٠ بعد توزيع تكاليف مشتركة ٣٠٠٬٠٠٠. والتكاليف المشتركة لن تُلغى إذا بيعت الوحدة. وعرض الشراء ٣ ملايين.'},
 {'type':'calc','title':'التحليل','lines':[
   ['الربح قبل التوزيع = ٤٠٠٬٠٠٠ + ٣٠٠٬٠٠٠','٧٠٠٬٠٠٠'],
   ['الربح المحاسبي بعد التوزيع','٤٠٠٬٠٠٠'],
   ['الأثر على ربح المجموعة إذا بيعت','−٧٠٠٬٠٠٠ سنويًا'],
   ['مقابل ٣ ملايين حصيلة','عائد ٢٣٪ على الثمن']]},
 {'type':'p','t':'الحصيلة ٣ ملايين تعطي عائدًا ٢٣٪ مقابل ربح ٧٠٠٬٠٠٠، وهو عائد مرتفع. لكن القرار يحتاج التكلفة الفرصية: هل يمكن استثمار ٣ ملايين في نشاط يربح أكثر؟ إن كانت الإجابة نعم فالبيع صحيح، وإن لا فالاحتفاظ أفضل. والخطأ أن يُحكم بالربح بعد التوزيع وحده.'},
 {'type':'h','t':'المثال ٤: إعادة التنظيم مقابل التصفية'},
 {'type':'p','t':'الشركة مدينة ١٠ ملايين، وقيمة أصولها في التصفية ٦ ملايين. وإعادة التنظيم تُنتج تدفقًا متوقعًا قيمته الحالية ٨ ملايين، بتكلفة إعادة هيكلة ٥٠٠٬٠٠٠.'},
 {'type':'calc','title':'المقارنة','lines':[
   ['قيمة الاستمرار = ٨٬٠٠٠٬٠٠٠ − ٥٠٠٬٠٠٠','٧٬٥٠٠٬٠٠٠'],
   ['قيمة التصفية','٦٬٠٠٠٬٠٠٠'],
   ['الفرق لصالح الاستمرار','١٬٥٠٠٬٠٠٠'],
   ['القرار','إعادة تنظيم لأن القيمة أعلى للجميع']]},
 {'type':'p','t':'الاستمرار أفضل للدائنين والمالكين معًا، لأن قيمة المنشأة عاملة أعلى من مجموع أصولها مفرقة. ولو كانت قيمة التصفية أعلى، لكانت التصفية هي القرار الصحيح، وهو ما يحدث في الأنشطة التي لا تملك ميزة مستمرة.'},
]

s5 = [
 {'type':'ul','items':[
  'القيمة في الاندماج تأتي من التآزر لا من الحجم.',
  'التآزر يحتاج خطة وتكلفة تنفيذ وزمنًا.',
  'العلاوة تُدفع من المشتري إلى مساهمي الهدف وتُقاس بالتآزر.',
  'الاندماج الأفقي أكثر حساسية للجهات الرقابية.',
  'أثر ربحية السهم قد يكون إضافة محاسبية لا خلق قيمة.',
  'الانفصال يخلق قيمة إذا كان السوق يقيّم الوحدة بأعلى من موقعها.',
  'قرار البيع يُبنى على المساهمة قبل التوزيع وعلى التكلفة الفرصية.',
  'الاستحواذ بالرفع ينجح مع تدفق ثابت وأصول قابلة للرهن.',
  'إعادة التنظيم تُختار إذا كانت قيمة الاستمرار أعلى من التصفية.',
  'تكلفة التعثر غير المباشرة أكبر من المباشرة عادة.'].copy(),
 },
 {'type':'note','t':'خطأ شائع: تبرير الصفقة بأنها ترفع ربحية السهم. الإضافة قد تأتي من فرق المكرر لا من تآزر، والصفقة تكون مدمرة للقيمة وهي «مضيفة». الصواب: مقارنة العلاوة المدفوعة بالقيمة الحالية للتآزر الصافي.'},
 {'type':'note','t':'خطأ شائع آخر: تقدير التآزر بلا تكلفة تنفيذ. إغلاق المواقع وتوحيد الأنظمة ومكافآت الاستقالة تستهلك جزءًا كبيرًا من التآزر، وإغفالها يجعل الصفقة تبدو أفضل مما هي.'},
]

ar['summary'] = [
 {'type':'ul','items':[
  'إعادة الهيكلة تُقاس بخلق القيمة لا بتغيير الشكل.',
  'الدوافع: تآزر تكلفة وإيراد ومالي، ودوافع إدارية غير اقتصادية.',
  'التآزر يحتاج خطة وتكلفة وزمنًا، لا إعلانًا.',
  'الأنواع: أفقي ورأسي وتكتلي، بالأصول أو بالأسهم، ودّي أو عدائي.',
  'القيمة = مستقلة + تآزر صافٍ، والعلاوة هي ما يُدفع فوقها.',
  'أثر ربحية السهم لا يكفي للحكم على الصفقة.',
  'الانفصال يحرر قيمة إذا كان السوق يقيّم الوحدة أعلى.',
  'الاستحواذ بالرفع يعتمد على ثبات التدفق وقابلية الأصول للرهن.',
  'التعثر: إعادة تنظيم إذا كانت قيمة الاستمرار أعلى.',
  'الشهرة تُختبر سنويًا وتخفيضها يُعترف في النتيجة.'],
 },
 {'type':'p','t':'الخلاصة: اكتب مصدر التآزر وخطته وتكلفته، وقارن العلاوة به، ولا تحكم بالحجم أو بربحية السهم، وراجع التنفيذ بعد الإغلاق بأرقام لا بشعارات.'},
]

ar['formulas'] = [
 {'n':'القيمة بعد الصفقة','f':'قيمة المشتري + قيمة الهدف + التآزر الصافي','note':'الصافي بعد تكلفة التنفيذ'},
 {'n':'العلاوة','f':'سعر الصفقة − القيمة السوقية قبل الإعلان','note':'تحويل ثروة للبائع'},
 {'n':'صافي القيمة للمشتري','f':'(قيمة الهدف + التآزر الصافي) − الثمن المدفوع','note':'موجبة = خلق قيمة'},
 {'n':'ربحية السهم بعد الصفقة','f':'الربح المجمع ÷ الأسهم بعد الإصدار','note':'مقارنة بالقبل'},
 {'n':'مكرر الصفقة','f':'الثمن المدفوع ÷ ربح الهدف','note':'يُقارن بمكرر المشتري'},
 {'n':'المساهمة قبل التوزيع','f':'الربح بعد التوزيع + التكاليف المشتركة المخصصة','note':'أساس قرار البيع'},
 {'n':'قيمة الاستمرار','f':'القيمة الحالية للتدفقات − تكلفة إعادة الهيكلة','note':'تُقارن بالتصفية'},
 {'n':'الشهرة','f':'الثمن − صافي القيمة العادلة للأصول والالتزامات','note':'تُختبر سنويًا'},
]

ar['mcq'] = [
 {'q':'قيمة المشتري ٤٠٠ والهدف ١٢٠ وتآزر صافٍ ٣٠ والثمن ١٦٥. ما صافي القيمة للمشتري؟','opts':['−١٥','+٣٠','+٤٥','+١٥'],'a':0,'why':'(١٢٠ + ٣٠) − ١٦٥ = −١٥، فالعلاوة أكلت التآزر وزيادة.'},
 {'q':'ربح المشتري ٦٠ على ١٠٠ سهم، والهدف ١٢ على ٢٠ سهمًا، وإصدار ٥ ملايين سهم. ما ربحية السهم بعد الصفقة؟','opts':['٠٫٦٨٦','٠٫٦٠','٠٫٧٢','٠٫٥٥'],'a':0,'why':'٧٢ ÷ ١٠٥ = ٠٫٦٨٦، وهي إضافة محاسبية بلا تآزر.'},
 {'q':'متى تكون الصفقة «مضيفة» لربحية السهم بلا خلق قيمة؟','opts':['عندما يُشترى ربح بمكرر أقل من مكرر أسهم المشتري','عندما يوجد تآزر كبير','عندما تكون العلاوة صفرًا','عندما يكون الهدف خاسرًا'],'a':0,'why':'فرق المكرر يرفع ربحية السهم محاسبيًا دون أي تآزر اقتصادي.'},
 {'q':'متى تُختار التصفية على إعادة التنظيم؟','opts':['عندما تكون قيمة التصفية أعلى من قيمة الاستمرار','عندما يكون الدين كبيرًا','عندما يخسر النشاط شهرًا','عندما يطلب الدائنون ذلك دائمًا'],'a':0,'why':'القرار اقتصادي: أيهما أعلى قيمة للجميع.'},
 {'q':'ما أكبر سبب لفشل الصفقات؟','opts':['ضعف التنفيذ وتكامل الأنظمة والثقافات','ارتفاع سعر السهم','قلة عدد الموظفين','تغير اسم الشركة'],'a':0,'why':'التآزر يتحقق بالتنفيذ لا بالإعلان، والتنفيذ يستغرق وقتًا وتكلفة.'},
 {'q':'كيف يُقيّم قرار بيع وحدة؟','opts':['بمساهمتها قبل توزيع التكاليف المشتركة وبالتكلفة الفرصية','بربحها المحاسبي بعد التوزيع','بإيرادها فقط','بعدد موظفيها'],'a':0,'why':'التكاليف المشتركة تبقى بعد البيع، والحصيلة تُقارن بالعائد البديل.'},
 {'q':'أي تكلفة للتعثر تكون عادة أكبر؟','opts':['غير المباشرة كفقدان العملاء والموردين','المباشرة كالرسوم القانونية','تكلفة الطباعة','تكلفة الاجتماعات'],'a':0,'why':'فقدان الثقة والموظفين والموردين يتجاوز الرسوم القانونية عادة.'},
 {'q':'أين يظهر أثر العلاوة المدفوعة في القوائم؟','opts':['في الشهرة التي تُختبر سنويًا للتخفيض','في الإيراد','في حقوق الملكية مباشرة','في الضريبة'],'a':0,'why':'الشهرة هي فرق الثمن عن صافي القيمة العادلة، وتخفيضها يُعترف في النتيجة.'},
]

ar['essay'] = [
 {'q':'اشرح دوافع الاندماج وأنواعه، وكيف يُقيّم المشتري الصفقة.','a':[
   'الدوافع الاقتصادية: تآزر تكلفة وإيراد ومالي، والدافع غير الاقتصادي هو الحجم أو الطموح الإداري.',
   'الأنواع: أفقي ورأسي وتكتلي، بالأصول أو بالأسهم، ودّي أو عدائي.',
   'التقييم: القيمة المستقلة للهدف + القيمة الحالية للتآزر الصافي، ويُقارن المجموع بالثمن.',
   'العلاوة المدفوعة فوق القيمة السوقية تُقارن بالتآزر، فإن زادت عليه انتقلت القيمة إلى البائع.']},
 {'q':'لماذا لا يكفي أثر الصفقة على ربحية السهم للحكم عليها؟','a':[
   'الإضافة قد تأتي من فرق المكرر: شراء ربح بمكرر منخفض بأسهم بمكرر مرتفع يرفع ربحية السهم بلا تآزر.',
   'الإضافة المحاسبية لا تعني خلق قيمة اقتصادية، والقيمة تُقاس بالتدفقات لا بالربح لكل سهم.',
   'الصفقة قد تكون مخففة لربحية السهم وتخلق قيمة إذا كان التآزر أكبر من التخفيف.',
   'الحكم الصحيح: مقارنة العلاوة بالقيمة الحالية للتآزر الصافي، ومراجعة التنفيذ بعده.']},
 {'q':'متى تُخلق القيمة في الانفصال، وكيف يُقرر بيع وحدة؟','a':[
   'تُخلق القيمة إذا كان السوق يقيّم الوحدة خارج المجموعة أعلى من قيمتها داخلها، أو إذا كانت ليست من صميم النشاط.',
   'الأشكال: بيع، وفصل كشركة مستقلة وتوزيع الأسهم، وتجزئة جزئية بالطرح للجمهور.',
   'القرار يُبنى على مساهمة الوحدة قبل توزيع التكاليف المشتركة، لأن التكاليف المشتركة لا تُلغى بالبيع.',
   'تُقارن الحصيلة بالتكلفة الفرصية للاحتفاظ، لا بالربح المحاسبي بعد التوزيع.']},
]

en = {}
en['title'] = 'Corporate Restructuring'
en['sub'] = 'Part 2 · Section B — merger motives and types, valuing synergy and the premium, the effect on earnings per share, divestiture, carve-out and leveraged buyout, and distress and reorganisation, with worked numeric examples.'

en['tree'] = [
 {'t':'Motives','kids':['Cost or revenue synergy','External growth faster than internal','Managerial motives that destroy value']},
 {'t':'Types','kids':['Horizontal, vertical, conglomerate','Asset or share acquisition','Friendly or hostile']},
 {'t':'Valuation','kids':['Standalone value + synergy − premium','The premium transfers to the seller','Earnings per share is not enough']},
 {'t':'Divestiture','kids':['Sale, spin-off, carve-out','A unit may be worth more outside','Distribute or reinvest the proceeds']},
 {'t':'Distress','kids':['Reorganisation or liquidation','Creditor priority','Direct and indirect distress costs']},
]

e1 = [
 {'type':'p','t':'Restructuring covers buying a company, selling a unit, merging two activities or reorganising a distressed company. The decision in each case is one: does the change in form create value that was not there, or does it move value from one party to another? A merger that raises revenue and size without raising cash flow is not value creation but bigger size.'},
 {'type':'p','t':'The idea this chapter rests on: value comes from synergy, and synergy means either a lower cost, more pricing power, or faster growth than can be achieved alone. Without synergy, whatever the buyer pays above standalone value is a transfer of wealth to the seller, not creation of value. The question is always: where does the extra number come from, by what plan, and in which year?'},
 {'type':'p','t':'The premium paid is the difference between the deal price and the market value before announcement, usually large, and it must be covered by synergy or the deal destroys value from its first day. The common error is judging a deal by its effect on earnings per share: a deal can raise earnings per share and destroy value, and the reverse.'},
 {'type':'note','t':'The governing rule: every deal is measured on three numbers: the target\'s standalone value, the expected synergy with its timeline, and the premium paid. Where the premium exceeds the synergy, the buyer has paid for value it will not receive.'},
]

e2 = [
 {'type':'h','t':'1) Merger motives'},
 {'type':'p','t':'There are three economic motives: cost synergy, from removing duplicated functions, merging plants and buying materials in larger volume; revenue synergy, from new channels, geographies or complementary products; and financial synergy, from a lower cost of funding or the use of tax losses. The fourth, non-economic motive is size or managerial ambition, and it explains most failed deals.'},
 {'type':'p','t':'Synergy does not materialise by announcement: it needs an integration plan, an implementation cost and time. Integration costs include severance, restructuring, site closures and system unification, often 10 to 20% of the expected synergy. A plan that announces synergy with no implementation cost and no date is a slogan, not a plan.'},
 {'type':'h','t':'2) Types of merger and acquisition'},
 {'type':'p','t':'Horizontal between two companies in the same activity, adding market share and attracting more regulatory attention; vertical between a stage of production and its supplier or distributor, securing supply or the channel; conglomerate between different activities, spreading risk but moving management away from its expertise. Acquisition is of assets or of shares: the first is cleaner on contingent liabilities, the second is faster but inherits them.'},
 {'type':'p','t':'A friendly acquisition is approved by the target\'s board, a hostile one is offered directly to shareholders. Hostile deals are faster to announce and harder to execute, because the buyer is denied inside information and managerial resistance raises the cost of retention. The premium in a hostile deal is usually higher to overcome board rejection.'},
 {'type':'h','t':'3) Valuing the deal'},
 {'type':'p','t':'The fair value of the target is its standalone value plus the present value of synergy less the cost of implementing it. What the buyer pays is compared with that figure. Paying more transfers the difference to the target\'s shareholders. Standalone value is estimated by discounted cash flow or by market multiples, and both need assumptions that are stated and tested.'},
 {'type':'p','t':'The effect on earnings per share is computed by comparing earnings per share after the deal with before. The deal is accretive if earnings per share rise and dilutive if they fall. But accretion may come from a multiple difference rather than value creation: buying a company at a low multiple with shares at a high multiple raises earnings per share even with no synergy, an accounting effect rather than an economic one.'},
 {'type':'h','t':'4) Divestiture and restructuring'},
 {'type':'p','t':'Divestiture takes three forms: selling a unit to a buyer, spinning it off as a separate company and distributing its shares to shareholders, and carving out part of its shares in a public offering. The common motive is that the unit may be worth more outside the group, either because it is not core or because the market values each activity at its own multiple.'},
 {'type':'p','t':'The keep-or-sell decision rests on the unit\'s contribution before shared costs and on opportunity cost: a unit with accounting profit may be worth less than its sale price, and a unit with an accounting loss may be complementary to the business. Judgement does not rest on the unit\'s reported result alone.'},
 {'type':'p','t':'A leveraged buyout, funded mostly by debt, and a management buyout, led by the unit\'s management, both depend on debt and on the cash flow expected to repay it. They succeed where cash flow is stable and assets can be pledged, and fail where cash flow is volatile or investment needs are large.'},
 {'type':'h','t':'5) Distress and reorganisation'},
 {'type':'p','t':'A distressed company faces two options: reorganisation or liquidation. Reorganisation means restructuring debt, extending maturities, reducing interest and possibly converting debt to equity, provided the value of the company as a going concern exceeds its liquidation value. Liquidation is chosen where the business cannot continue, and proceeds are distributed by creditor priority: secured, then unsecured, then owners.'},
 {'type':'p','t':'The cost of distress is not only legal fees: it includes lost customers, suppliers and employees, higher supply cost, postponed investment and management distraction. Those indirect costs usually exceed the direct ones, which is why distress is managed early rather than at the point of default.'},
]

e3 = [
 {'type':'p','t':'The effect of deals on the statements is large and direct: goodwill appears as the difference between price and the fair value of net assets, is tested annually for impairment, and the impairment is recognised in profit. Deal costs are expensed, and the target\'s assets are revalued on acquisition, raising future depreciation and lowering future profit compared with before the deal.'},
 {'type':'p','t':'On disclosure, the deal details matter: price, fair value of assets and liabilities, goodwill, the contribution to revenue and profit since acquisition, the expected synergy and its cost, and any related-party transactions. Those details are what let an investor judge the deal rather than celebrate it.'},
 {'type':'p','t':'In management use, a deal is tracked after closing on three numbers: synergy actually achieved against the announced figure, actual integration cost, and the turnover of key employees. Deals usually fail in execution rather than valuation, because integrating systems and cultures takes longer than promised.'},
]

e4 = [
 {'type':'h','t':'Example 1: synergy value and the premium'},
 {'type':'p','t':'The buyer\'s standalone value is 400 million and the target\'s 120. Expected synergy is 40 million in present value and its implementation cost 10 million. The deal price is 165 million.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Value after the deal = 400 + 120 + 40 − 10','550'],
   ['Value added by the deal = 550 − 400','150'],
   ['Premium paid = 165 − 120','45'],
   ['Net value to the buyer = 150 − 165','−15']]},
 {'type':'p','t':'The buyer paid 165 for an asset worth 120 standalone plus 30 of net synergy, that is 150, so the net effect is −15 million. The premium consumed the whole synergy and more. Note that comparing the premium of 45 with net synergy of 30 gives the same answer: the deal destroys 15 million of value.'},
 {'type':'h','t':'Example 2: the effect on earnings per share'},
 {'type':'p','t':'Buyer: profit 60 million on 100 million shares, earnings per share 0.60. Target: profit 12 million on 20 million shares. The deal exchanges one buyer share for every four target shares, issuing 5 million shares.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Earnings per share before','0.60'],
   ['Combined profit with no synergy','72 million'],
   ['Shares after the deal','105 million'],
   ['Earnings per share after','0.686'],
   ['Accretion','0.086']]},
 {'type':'p','t':'The deal is accretive to earnings per share despite no synergy, because the buyer paid a multiple of 5.8 (70 million for 12 of profit) against its own multiple of 16.7. That is an accounting accretion, not an economic one: no value was created, only the shape of the distribution changed. Had the price been twice as high, the deal would have been dilutive.'},
 {'type':'h','t':'Example 3: selling a unit'},
 {'type':'p','t':'A unit earns revenue of 5 million and operating profit of 400,000 after allocating 300,000 of shared costs. The shared costs will not disappear if the unit is sold, and a buyer offers 3 million.'},
 {'type':'calc','title':'The analysis','lines':[
   ['Profit before allocation = 400,000 + 300,000','700,000'],
   ['Accounting profit after allocation','400,000'],
   ['Effect on group profit if sold','−700,000 a year'],
   ['Against 3 million of proceeds','a 23% return on the price']]},
 {'type':'p','t':'Proceeds of 3 million give a 23% return against 700,000 of profit, which is high. But the decision needs the opportunity cost: could 3 million be invested in a business earning more? If yes, selling is right; if not, keeping is better. The error is judging by the profit after allocation alone.'},
 {'type':'h','t':'Example 4: reorganisation against liquidation'},
 {'type':'p','t':'The company owes 10 million and its assets are worth 6 million in liquidation. Reorganisation would produce expected cash flow with a present value of 8 million, at a restructuring cost of 500,000.'},
 {'type':'calc','title':'The comparison','lines':[
   ['Going-concern value = 8,000,000 − 500,000','7,500,000'],
   ['Liquidation value','6,000,000'],
   ['Difference in favour of continuing','1,500,000'],
   ['The decision','Reorganise, because value is higher for everyone']]},
 {'type':'p','t':'Continuing is better for creditors and owners together, because the value of the business as a going concern exceeds the sum of its assets in pieces. Where liquidation value is higher, liquidation is the right decision, which happens in activities with no continuing advantage.'},
]

e5 = [
 {'type':'ul','items':[
  'Value in a merger comes from synergy, not from size.',
  'Synergy needs a plan, an implementation cost and time.',
  'The premium is paid by the buyer to the target\'s shareholders and measured against synergy.',
  'Horizontal mergers attract the most regulatory attention.',
  'Earnings per share accretion may be accounting, not value creation.',
  'Divestiture creates value where the market values the unit higher outside.',
  'The sale decision rests on contribution before allocation and on opportunity cost.',
  'A leveraged buyout works with stable cash flow and pledgeable assets.',
  'Reorganisation is chosen where going-concern value exceeds liquidation value.',
  'Indirect distress costs usually exceed the direct ones.'],
 },
 {'type':'note','t':'Common mistake: justifying a deal because it raises earnings per share. Accretion may come from a multiple difference rather than synergy, and a deal can destroy value while being "accretive". Correct: compare the premium paid with the present value of net synergy.'},
 {'type':'note','t':'Another common mistake: estimating synergy with no implementation cost. Site closures, system unification and severance consume a large part of it, and ignoring them makes the deal look better than it is.'},
]

en['summary'] = [
 {'type':'ul','items':[
  'Restructuring is judged by value created, not by the change in form.',
  'Motives: cost, revenue and financial synergy, plus non-economic managerial motives.',
  'Synergy needs a plan, a cost and time, not an announcement.',
  'Types: horizontal, vertical, conglomerate; assets or shares; friendly or hostile.',
  'Value = standalone + net synergy, and the premium is what is paid above it.',
  'The effect on earnings per share is not enough to judge a deal.',
  'Divestiture releases value where the market values the unit higher.',
  'A leveraged buyout depends on stable cash flow and pledgeable assets.',
  'Distress: reorganise where going-concern value is higher.',
  'Goodwill is tested annually and its impairment is recognised in profit.'],
 },
 {'type':'p','t':'The conclusion: write the source of synergy, its plan and its cost, compare the premium with it, do not judge by size or earnings per share, and review execution after closing with numbers rather than slogans.'},
]

en['formulas'] = [
 {'n':'Value after the deal','f':'Buyer value + target value + net synergy','note':'Net of implementation cost'},
 {'n':'Premium','f':'Deal price − market value before announcement','note':'A transfer to the seller'},
 {'n':'Net value to the buyer','f':'(Target value + net synergy) − price paid','note':'Positive means value created'},
 {'n':'Earnings per share after','f':'Combined profit ÷ shares after the issue','note':'Compared with before'},
 {'n':'Deal multiple','f':'Price paid ÷ target profit','note':'Compared with the buyer multiple'},
 {'n':'Contribution before allocation','f':'Profit after allocation + allocated shared costs','note':'Basis of the sale decision'},
 {'n':'Going-concern value','f':'Present value of cash flows − restructuring cost','note':'Compared with liquidation'},
 {'n':'Goodwill','f':'Price − fair value of net assets and liabilities','note':'Tested annually'},
]

en['mcq'] = [
 {'q':'Buyer value 400, target 120, net synergy 30, price 165. What is the net value to the buyer?','opts':['−15','+30','+45','+15'],'a':0,'why':'(120 + 30) − 165 = −15, so the premium consumed the synergy and more.'},
 {'q':'Buyer profit 60 on 100 shares, target 12 on 20 shares, 5 million shares issued. What is earnings per share after?','opts':['0.686','0.60','0.72','0.55'],'a':0,'why':'72 ÷ 105 = 0.686, an accounting accretion with no synergy.'},
 {'q':'When is a deal accretive to earnings per share without creating value?','opts':['When profit is bought at a multiple below the buyer\'s share multiple','When synergy is large','When the premium is zero','When the target is loss-making'],'a':0,'why':'The multiple difference raises earnings per share arithmetically with no economic synergy.'},
 {'q':'When is liquidation chosen over reorganisation?','opts':['When liquidation value exceeds going-concern value','When debt is large','When the business loses money for a month','When creditors ask'],'a':0,'why':'The decision is economic: whichever is worth more to everyone.'},
 {'q':'What is the biggest reason deals fail?','opts':['Weak execution and integrating systems and cultures','A rising share price','Too few employees','A change of name'],'a':0,'why':'Synergy is achieved in execution, which takes time and cost.'},
 {'q':'How is a decision to sell a unit assessed?','opts':['By its contribution before shared costs and by opportunity cost','By its accounting profit after allocation','By its revenue alone','By its headcount'],'a':0,'why':'Shared costs remain after the sale, and proceeds are compared with the alternative return.'},
 {'q':'Which distress cost is usually larger?','opts':['Indirect costs such as losing customers and suppliers','Direct costs such as legal fees','Printing cost','Meeting cost'],'a':0,'why':'Loss of confidence, employees and suppliers exceeds legal fees usually.'},
 {'q':'Where does the premium paid appear in the statements?','opts':['In goodwill, tested annually for impairment','In revenue','Directly in equity','In tax'],'a':0,'why':'Goodwill is the excess of price over fair value of net assets, and its impairment hits profit.'},
]

en['essay'] = [
 {'q':'Explain merger motives and types, and how a buyer values a deal.','a':[
   'Economic motives: cost, revenue and financial synergy; the non-economic motive is size or managerial ambition.',
   'Types: horizontal, vertical, conglomerate; asset or share acquisition; friendly or hostile.',
   'Valuation: the target\'s standalone value plus the present value of net synergy, compared with the price.',
   'The premium above market value is compared with synergy, and where it exceeds it value transfers to the seller.']},
 {'q':'Why is the effect on earnings per share not enough to judge a deal?','a':[
   'Accretion may come from a multiple difference: buying profit at a low multiple with high-multiple shares raises earnings per share with no synergy.',
   'Accounting accretion is not economic value creation, and value is measured by cash flows rather than earnings per share.',
   'A deal can be dilutive to earnings per share and create value where synergy exceeds the dilution.',
   'The right judgement compares the premium with the present value of net synergy, and reviews execution afterwards.']},
 {'q':'When does divestiture create value, and how is a sale decision made?','a':[
   'Value is created where the market values the unit higher outside the group, or where it is not core.',
   'Forms: sale, spin-off with shares distributed, and a partial carve-out offering.',
   'The decision rests on the unit\'s contribution before shared costs, because shared costs do not disappear on sale.',
   'Proceeds are compared with the opportunity cost of keeping, not with the accounting profit after allocation.']},
]

data = {
 'slug':'p2-09',
 'crumb_ar':'الجزء الثاني · القسم ب · الموضوع ٩',
 'crumb_en':'Part 2 · Section B · Topic 9',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p2-09.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
