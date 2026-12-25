# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'جمع رأس المال'
ar['sub'] = 'الجزء الثاني · القسم ب — الطرح العام والإصدار الإضافي وحقوق الأولوية والإصدار الخاص، وإصدار الدين والسندات وتصنيفها، وتكلفة الإصدار والتخفيف، ونقطة تعادل التمويل بين الدين والحقوق، مع أمثلة رقمية محلولة.'

ar['tree'] = [
 {'t':'مصادر الملكية','kids':[
   'طرح عام أولي وإصدار إضافي','حقوق أولوية تحمي المساهم',
   'إصدار خاص ورأس مال مخاطر']},
 {'t':'مصادر الدين','kids':[
   'قرض بنكي وسندات','خصائص السند: قسيمة واستحقاق وضمانات',
   'تصنيف ائتماني يحدد التكلفة']},
 {'t':'التكلفة والتخفيف','kids':[
   'مصاريف الإصدار ترفع التكلفة','التخفيف في الملكية والأرباح',
   'نقطة تعادل EBIT بين الدين والحقوق']},
 {'t':'التوقيت والسوق','kids':[
   'ظروف السوق تحدد النجاح','الإشارة التي يبعثها نوع الإصدار',
   'المرونة مقابل الالتزام']},
 {'t':'القيود','kids':[
   'اتفاقيات تحمي الدائن','موافقات المساهمين',
   'الإفصاح والشفافية']},
]

s1 = [
 {'type':'p','t':'جمع رأس المال هو قرار الحصول على الأموال من الخارج: إصدار أسهم أو بيع سندات أو اقتراض أو مزيج. والقرار ليس حسابيًا فقط، لأنه يغيّر ملكية الشركة وتوزيع الأرباح ومخاطرها ومرونتها المستقبلية. والشركة التي تجمع مالًا رخيصًا اليوم قد تجد نفسها مقيدة باتفاقيات أو بملكية مخففة غدًا.'},
 {'type':'p','t':'الفكرة التي يقوم عليها الفصل: لكل مصدر تكلفة ظاهرة وتكلفة خفية. الظاهرة هي مصاريف الإصدار والفوائد أو التوزيعات، والخفية هي التخفيف في الملكية، وفقدان المرونة، والإشارة التي يبعثها الاختيار إلى السوق. وطرح أسهم في وقت ضعف السعر يبعث إشارة سلبية، وإصدار دين كبير يبعث إشارة ثقة لكنه يقيّد.'},
 {'type':'p','t':'والقاعدة العملية أن يُختار المصدر بحسب الغرض: أصول طويلة الأجل بمخاطرة تشغيلية عالية تُموّل بحقوق لأن الدين يضيف التزامًا ثابتًا فوق مخاطرة قائمة، وأصول ثابتة بتدفق منتظم تُموّل بدين لأن التدفق يغطي الفوائد والوفر الضريبي يخفض التكلفة. والخلط بين الغرض والمصدر يخلق تعثرًا في أول انكماش.'},
 {'type':'note','t':'القاعدة الحاكمة: لا يُختار مصدر التمويل بالتكلفة الاسمية وحدها. المقارنة تكون بالأثر على العائد على الحقوق وعلى المخاطرة، وبما يفرضه المصدر من قيود ومواعيد.'},
]

s2 = [
 {'type':'h','t':'١) إصدارات حقوق الملكية'},
 {'type':'p','t':'الطرح العام الأولي يحوّل الشركة من ملكية خاصة إلى مساهمة عامة، ويوفّر رأس مال وسوقًا لتداول الأسهم وشفافية، لكنه يحمّل الشركة تكاليف إصدار وإفصاح دوري وضغطًا ربعيًا. والإصدار الإضافي يبيع أسهمًا جديدة لجمهور المستثمرين، وهو أسرع من حقوق الأولوية لكنه يخفف ملكية المساهمين الحاليين.'},
 {'type':'p','t':'وحقوق الأولوية تمنح المساهم الحالي حق شراء أسهم جديدة قبل غيرهم بنسبة ما يملك، بسعر أقل من السوق عادة. وهي تحمي المساهم من التخفيف لأنه يستطيع الحفاظ على نسبته، وتُسعّر الحقوق بسعر يُحسب نظريًا بعد الإصدار. والإصدار الخاص يبيع لعدد محدود من المستثمرين بسرعة وتكلفة أقل، لكنه يخفف بلا سعر سوقي عادل وقد يمنح نفوذًا لطرف واحد.'},
 {'type':'p','t':'ورأس المال المخاطر يموّل الشركات الناشئة بأسهم مقابل حصة، ويقبل مخاطرة عالية مقابل عائد مرتفع، وغالبًا يفرض شروطًا على الإدارة وحقوق خروج. وهو ليس تمويلًا رخيصًا: تكلفته أعلى من كل المصادر الأخرى لأن مخاطرته أعلى، وكثير من المؤسسين يدفعون ثمنه بحصة كبيرة من شركاتهم.'},
 {'type':'h','t':'٢) إصدارات الدين'},
 {'type':'p','t':'الدين يأتي من قرض بنكي أو سندات أو إصدار خاص. والقرض البنكي أسرع وأقل تكلفة إصدار وأكثر مرونة في الشروط، لكنه غالبًا قصير الأجل ويُجدَّد بتجديد لا يُضمن. والسندات تتيح مبالغ أكبر ومددًا أطول وجمهورًا أوسع، لكنها تحتاج تصنيفًا ائتمانيًا وإفصاحًا وتكلفة إصدار.'},
 {'type':'p','t':'وخصائص السند تحدد تكلفته: القسيمة، وتاريخ الاستحقاق، والضمانات، وأولوية المطالبة، وخيار الاستدعاء أو التحويل. وكلما زادت الحماية للدائن انخفض العائد المطلوب، وكلما زادت المرونة للمقترض ارتفع. والتصنيف الائتماني يلخص هذه الخصائص في درجة، وتغيّره يغيّر التكلفة فورًا في السوق الثانوي وعند التجديد.'},
 {'type':'h','t':'٣) تكلفة الإصدار والتخفيف'},
 {'type':'p','t':'مصاريف الإصدار تشمل رسوم البنك المستثمر والاستشارات والتوثيق والتسويق، وتُخصم من الحصيلة فترفع التكلفة الفعلية. فسند بقسيمة ٦٪ يُطرح بخصم ٢٪ لا يعطي حصيلة كاملة، وتكلفته الفعلية أعلى من ٦٪. والقاعدة أن تُحسب التكلفة على صافي الحصيلة لا على القيمة الاسمية.'},
 {'type':'p','t':'والتخفيف نوعان: تخفيف في الملكية، أي انخفاض نسبة المساهم الحالي عند إصدار أسهم جديدة، وتخفيف في ربحية السهم، أي انخفاض الربح لكل سهم إذا لم يزد الربح بنسبة كافية. والثاني هو ما يهم المساهم عمليًا، ولهذا تُقارن بدائل التمويل بأثرها على ربحية السهم عند مستويات مختلفة من الأرباح قبل الفوائد والضريبة.'},
 {'type':'h','t':'٤) التوقيت وإشارة السوق'},
 {'type':'p','t':'توقيت الإصدار لا يقل أهمية عن نوعه: إصدار الأسهم بعد ارتفاع السعر يجمع مالًا أكثر بتخفيف أقل، والإصدار بعد انخفاض السعر يبعث إشارة سلبية ويُفسَّر بأن الإدارة ترى السهم مبالغًا في قيمته. والسوق يقرأ الإصدار بحسب نوعه: إصدار دين يُقرأ كثقة في التدفق، وإصدار أسهم يُقرأ أحيانًا كضعف في الميزانية، ولهذا تعلن الشركات سبب الإصدار ووجهته.'},
 {'type':'p','t':'والتصنيف الائتماني ليس شهادة دائمة: تخفيضه يرفع تكلفة الدين القائم عند التجديد وقد يفعّل اتفاقيات تمويل تُلزم بسداد مبكر. ولهذا تُقرأ اتفاقيات الدين كجزء من قرار جمع رأس المال لا كتفصيل قانوني.'},
]

s3 = [
 {'type':'p','t':'أثر جمع رأس المال على القوائم مباشر: إصدار الأسهم يزيد حقوق الملكية ويخفض الرفع، وإصدار الدين يزيد الالتزامات والفوائد، ومصاريف الإصدار تُخصم من حقوق الملكية في إصدارات الأسهم وتُرسمل أو تُستهلك في الدين بحسب المعيار. والأثر على النسب يظهر فورًا: الرفع ينخفض بإصدار الأسهم ويرتفع بالدين، والسيولة تتحسن في الحالتين.'},
 {'type':'p','t':'وفي الإفصاح، يهم ذكر تفاصيل الإصدار: عدد الأسهم وقيمتها الاسمية وعلاوة الإصدار، ومصاريف الإصدار، وشروط السندات وتواريخ الاستحقاق والضمانات والاتفاقيات، وأي أسهم مخصصة لبرامج المكافآت. وهذه التفاصيل هي ما يسمح للمستثمر بتقدير التخفيف المستقبلي والتزامات السداد.'},
 {'type':'p','t':'وفي التطبيق الإداري، يُقاس نجاح الإصدار بثلاثة أرقام: صافي الحصيلة مقابل التكلفة الكلية، وأثره على ربحية السهم، وأثره على المرونة المستقبلية. والرقم الثالث لا يظهر في أي قائمة، لكنه يُقاس بقدرة الشركة على الاقتراض بعد الإصدار وبعدد الاتفاقيات التي التزمت بها.'},
 {'type':'p','t':'وفي الحالات العملية، يُنظر إلى جدول استحقاق الدين كاملًا قبل أي إصدار جديد: إذا كانت هناك دفعات كبيرة تستحق في السنة التالية، فالإصدار الجديد يُقاس بقدرته على تغطية تلك الدفعات لا بقدرته على خفض التكلفة فقط. والشركة التي تُحسّن متوسط التكلفة بإصدار طويل وتترك دفعات قصيرة الأجل مكشوفة تكون قد حسّنت رقمًا وأضعفت قدرتها على السداد. ولهذا يُقرأ الإصدار مع جدول الاستحقاق ومع التدفق الحر المتوقع، لا مع التكلفة وحدها.'},
]

s4 = [
 {'type':'h','t':'المثال ١: إصدار حقوق أولوية'},
 {'type':'p','t':'شركة لديها ٤ ملايين سهم بسعر سوقي ١٢. تطرح إصدار حقوق بنسبة سهم جديد لكل ٤ أسهم قائمة بسعر ٩.'},
 {'type':'calc','title':'الحساب','lines':[
   ['عدد الأسهم الجديدة = ٤٬٠٠٠٬٠٠٠ ÷ ٤','١٬٠٠٠٬٠٠٠ سهم'],
   ['القيمة السوقية قبل الإصدار = ٤٬٠٠٠٬٠٠٠ × ١٢','٤٨٬٠٠٠٬٠٠٠'],
   ['الحصيلة = ١٬٠٠٠٬٠٠٠ × ٩','٩٬٠٠٠٬٠٠٠'],
   ['القيمة بعد الإصدار = ٥٧٬٠٠٠٬٠٠٠ ÷ ٥٬٠٠٠٬٠٠٠ سهم','١١٫٤٠ للسهم'],
   ['قيمة الحق = ١١٫٤٠ − ٩','٢٫٤٠ للسهم']]},
 {'type':'p','t':'السعر النظري بعد الإصدار ١١٫٤٠ أقل من ١٢، وهذا تخفيف سعري يحدث لكل إصدار بخصم. لكن المساهم لم يخسر إن مارس حقه: حصل على سهم بـ٩ قيمته ١١٫٤٠. والخسارة الحقيقية تقع على من لم يمارس ولم يبع الحق، لأن نسبته انخفضت وقيمة سهمه انخفضت.'},
 {'type':'h','t':'المثال ٢: تكلفة الدين بعد مصاريف الإصدار'},
 {'type':'p','t':'سند بقيمة اسمية ١٬٠٠٠ وقسيمة ٦٪ تُطرح بـ٩٨٠، ومعدل الضريبة ٢٥٪.'},
 {'type':'calc','title':'الحساب','lines':[
   ['القسيمة السنوية','٦٠'],
   ['صافي الحصيلة','٩٨٠'],
   ['العائد قبل الضريبة = ٦٠ ÷ ٩٨٠','٦٫١٢٪'],
   ['التكلفة بعد الضريبة = ٦٫١٢٪ × ٧٥٪','٤٫٥٩٪'],
   ['مقابل ٤٫٥٠٪ بلا مصاريف إصدار','']]},
 {'type':'p','t':'الفرق يبدو صغيرًا في هذه الحالة، لكنه يتسع مع ارتفاع مصاريف الإصدار، وهو يتراكم على مبالغ كبيرة. والقاعدة أن تُحسب التكلفة على صافي الحصيلة، وأن تُقارن بمصادر أخرى بنفس الطريقة.'},
 {'type':'h','t':'المثال ٣: نقطة تعادل التمويل بين الدين والحقوق'},
 {'type':'p','t':'الشركة تحتاج ٥ ملايين. البديل الأول: دين بـ٨٪ (فوائد ٤٠٠٬٠٠٠). البديل الثاني: إصدار ٥٠٠٬٠٠٠ سهم بسعر ١٠. عدد الأسهم الحالي ١٬٠٠٠٬٠٠٠، والضريبة ٢٥٪.'},
 {'type':'calc','title':'الحساب','lines':[
   ['عدد الأسهم بعد إصدار الحقوق','١٬٥٠٠٬٠٠٠'],
   ['ربحية السهم بالدين عند EBIT ١٬٢٠٠٬٠٠٠','(١٬٢٠٠ − ٤٠٠) × ٧٥٪ ÷ ١٬٠٠٠ = ٠٫٦٠'],
   ['ربحية السهم بالحقوق عند نفس EBIT','١٬٢٠٠ × ٧٥٪ ÷ ١٬٥٠٠ = ٠٫٦٠'],
   ['إذن نقطة التعادل عند EBIT = ١٬٢٠٠٬٠٠٠','']]},
 {'type':'p','t':'عند أرباح أعلى من ١٫٢ مليون يكون الدين أفضل لربحية السهم لأن الفائدة ثابتة، وعند أرباح أقل تكون الحقوق أفضل لأن الفائدة تُثقل النتيجة. والقرار لا يُبنى على ربحية السهم وحدها، لأن الدين يرفع المخاطرة، لكن حساب النقطة يجعل المقايضة صريحة.'},
 {'type':'h','t':'المثال ٤: التخفيف في الملكية'},
 {'type':'p','t':'مؤسس يملك ٦٠٠٬٠٠٠ سهم من مليون، ثم تُطرح ٥٠٠٬٠٠٠ سهم جديدة.'},
 {'type':'calc','title':'الحساب','lines':[
   ['نسبة المؤسس قبل الإصدار','٦٠٪'],
   ['النسبة بعد الإصدار = ٦٠٠٬٠٠٠ ÷ ١٬٥٠٠٬٠٠٠','٤٠٪'],
   ['التخفيف','٢٠ نقطة مئوية'],
   ['الأثر','انخفاض السيطرة على قرارات الأغلبية']]},
 {'type':'p','t':'التخفيف لا يقتصر على النسبة: قد ينتقل التصويت على قرارات جوهرية إلى مساهمين جدد. ولهذا تُقرأ اتفاقيات المساهمين وحقوق التصويت مع عدد الأسهم، لا عدد الأسهم وحده.'},
]

s5 = [
 {'type':'ul','items':[
  'لكل مصدر تكلفة ظاهرة (فوائد ومصاريف) وتكلفة خفية (تخفيف وقيود وإشارة).',
  'الأصول طويلة الأجل عالية المخاطرة تُموّل بحقوق، والثابتة بتدفق منتظم بالدين.',
  'حقوق الأولوية تحمي المساهم من التخفيف إن مارس حقه.',
  'الإصدار الخاص أسرع وأرخص لكنه قد يمنح نفوذًا لطرف واحد.',
  'تكلفة الإصدار تُحسب على صافي الحصيلة لا القيمة الاسمية.',
  'التخفيف نوعان: في الملكية وفي ربحية السهم.',
  'نقطة تعادل EBIT تحدد أيهما أفضل للربحية عند مستوى ربح معين.',
  'توقيت الإصدار يغيّر الحصيلة والإشارة.',
  'تخفيض التصنيف يرفع تكلفة الدين وقد يفعّل اتفاقيات.',
  'اتفاقيات الدين جزء من قرار التمويل لا تفصيل قانوني.'],
 },
 {'type':'note','t':'خطأ شائع: اختيار الإصدار بأقل تكلفة اسمية. إصدار الأسهم قد يبدو «مجانيًا» لأنه بلا فوائد، لكن تكلفته هي التخفيف وتكلفة الحقوق. الصواب: المقارنة بالأثر على العائد على الحقوق والمخاطرة والمرونة.'},
 {'type':'note','t':'خطأ شائع آخر: إغفال مصاريف الإصدار. سند بقسيمة ٦٪ يُطرح بخصم يعطي تكلفة فعلية أعلى، وإغفالها يجعل الدين يبدو أرخص مما هو.'},
]

ar['summary'] = [
 {'type':'ul','items':[
  'جمع رأس المال يغيّر الملكية والمخاطرة والمرونة لا التمويل فقط.',
  'حقوق الملكية: طرح عام، إصدار إضافي، حقوق أولوية، إصدار خاص، رأس مال مخاطر.',
  'الدين: قرض بنكي أو سندات، والخصائص تحدد التكلفة.',
  'مصاريف الإصدار ترفع التكلفة الفعلية وتُحسب على صافي الحصيلة.',
  'التخفيف في الملكية وفي ربحية السهم، والثاني يهم المساهم.',
  'نقطة تعادل EBIT تجعل المقايضة بين الدين والحقوق صريحة.',
  'التوقيت يحدد الحصيلة والإشارة إلى السوق.',
  'التصنيف الائتماني يؤثر في التكلفة وعند التجديد.',
  'الاتفاقيات تقيد المرونة المستقبلية وتُقرأ مع قرار التمويل.'],
 },
 {'type':'p','t':'الخلاصة: اختر المصدر بحسب الغرض والمخاطرة، واحسب التكلفة على صافي الحصيلة، وقِس التخفيف وأثره على ربحية السهم، واذكر الإشارة التي يبعثها الاختيار.'},
]

ar['formulas'] = [
 {'n':'السعر النظري بعد الإصدار','f':'(القيمة السوقية قبل + الحصيلة) ÷ عدد الأسهم بعد','note':'أساس قيمة الحق'},
 {'n':'قيمة الحق','f':'السعر النظري بعد الإصدار − سعر الاكتتاب','note':'لكل سهم جديد'},
 {'n':'نسبة التخفيف','f':'الأسهم الجديدة ÷ الأسهم بعد الإصدار','note':'تخفيف الملكية'},
 {'n':'ربحية السهم','f':'(EBIT − الفوائد) × (١ − الضريبة) ÷ عدد الأسهم','note':'لمقارنة البدائل'},
 {'n':'نقطة تعادل EBIT','f':'المستوى الذي تتساوى عنده ربحية السهم في البديلين','note':'تجعل المقايضة صريحة'},
 {'n':'تكلفة الدين بعد الإصدار','f':'(القسيمة ÷ صافي الحصيلة) × (١ − الضريبة)','note':'على صافي الحصيلة'},
 {'n':'صافي الحصيلة','f':'القيمة الاسمية − مصاريف الإصدار','note':'أساس الحساب'},
 {'n':'العائد على حقوق الملكية بعد الإصدار','f':'صافي الربح ÷ حقوق الملكية بعد الإصدار','note':'يُقارن قبل وبعد'},
]

ar['mcq'] = [
 {'q':'٤ ملايين سهم بسعر ١٢، وإصدار حقوق سهم لكل ٤ بسعر ٩. ما السعر النظري بعد الإصدار؟','opts':['١١٫٤٠','١٢','١١','١٠٫٨٠'],'a':0,'why':'(٤٨٬٠٠٠٬٠٠٠ + ٩٬٠٠٠٬٠٠٠) ÷ ٥٬٠٠٠٬٠٠٠ = ١١٫٤٠.'},
 {'q':'ما قيمة الحق في المثال السابق؟','opts':['٢٫٤٠','٣','١٫٤٠','٤'],'a':0,'why':'١١٫٤٠ − ٩ = ٢٫٤٠.'},
 {'q':'سند بقسيمة ٦٪ يُطرح بـ٩٨٠ وضريبة ٢٥٪. ما التكلفة بعد الضريبة تقريبًا؟','opts':['٤٫٥٩٪','٦٪','٤٫٥٠٪','٥٫١٠٪'],'a':0,'why':'(٦٠ ÷ ٩٨٠) × ٧٥٪ ≈ ٤٫٥٩٪.'},
 {'q':'مؤسس يملك ٦٠٠٬٠٠٠ من مليون سهم ثم تُصدر ٥٠٠٬٠٠٠. ما نسبته بعد الإصدار؟','opts':['٤٠٪','٦٠٪','٥٠٪','٣٠٪'],'a':0,'why':'٦٠٠٬٠٠٠ ÷ ١٬٥٠٠٬٠٠٠ = ٤٠٪.'},
 {'q':'ماذا تعني نقطة تعادل التمويل؟','opts':['مستوى EBIT الذي تتساوى عنده ربحية السهم بين الدين والحقوق','سعر الفائدة الذي يتساوى عنده البديلان','نسبة الدين المثلى','حجم الإصدار الأدنى'],'a':0,'why':'عندها يتساوى أثر البديلين على ربحية السهم، فيُقرر بعدها على أساس المخاطرة.'},
 {'q':'لماذا تُحسب تكلفة الدين على صافي الحصيلة؟','opts':['لأن مصاريف الإصدار تخفض المبلغ المتاح فعليًا','لأن القيمة الاسمية غير معروفة','لأن الضريبة تُحسب على الحصيلة','لأن السند يُستدعى'],'a':0,'why':'المصاريف ترفع التكلفة الفعلية، والحساب على الاسمية يخفيها.'},
 {'q':'ما ميزة حقوق الأولوية على الإصدار الإضافي؟','opts':['تحمي المساهم الحالي من التخفيف إن مارس حقه','تجمع مالًا أكثر دائمًا','لا تحتاج موافقات','تخفض عدد الأسهم'],'a':0,'why':'المساهم يستطيع الحفاظ على نسبته بشراء نصيبه بسعر أقل من السوق.'},
 {'q':'لماذا يُقرأ إصدار الأسهم أحيانًا كإشارة سلبية؟','opts':['لأن السوق يفسره أحيانًا بضعف في الميزانية أو سعر مبالغ فيه','لأنه يخفض عدد الأسهم','لأنه يزيد الفوائد','لأنه يلغي التوزيعات'],'a':0,'why':'الإشارة تعتمد على السياق، ولهذا تعلن الشركة سبب الإصدار ووجهته.'},
]

ar['essay'] = [
 {'q':'قارن بين مصادر حقوق الملكية لجمع رأس المال، ومزايا كل منها وحدوده.','a':[
   'الطرح العام الأولي: رأس مال وسوق تداول وشفافية، مقابل تكاليف إصدار وإفصاح وضغط ربعي.',
   'الإصدار الإضافي: سريع وواسع، لكنه يخفف المساهمين الحاليين.',
   'حقوق الأولوية: تحمي المساهم من التخفيف إن مارس حقه، وتُسعّر بسعر أقل من السوق.',
   'الإصدار الخاص ورأس المال المخاطر: أسرع وأقل تكلفة إصدار، لكن قد يمنح نفوذًا ويخفف الحصة بلا سعر سوقي عادل.']},
 {'q':'اشرح تكلفة الإصدار والتخفيف، وكيف يُقارن الدين بالحقوق.','a':[
   'مصاريف الإصدار تُخصم من الحصيلة، فترفع التكلفة الفعلية، وتُحسب على صافي الحصيلة لا القيمة الاسمية.',
   'التخفيف في الملكية يخفض نسبة المساهم، وفي ربحية السهم يخفض الربح لكل سهم إذا لم يزد الربح بما يكفي.',
   'تُقارن البدائل بحساب ربحية السهم عند مستويات مختلفة من EBIT ونقطة التعادل بينهما.',
   'القرار النهائي يوازن ربحية السهم بالمخاطرة والمرونة والقيود، لا بالرقم وحده.']},
 {'q':'ما العوامل التي تحدد نجاح إصدار في السوق؟','a':[
   'ظروف السوق وسعر الإصدار مقارنة بالقيمة العادلة، فالإصدار بعد ارتفاع السعر يجمع أكثر بتخفيف أقل.',
   'التصنيف الائتماني للدين وخصائصه: القسيمة والاستحقاق والضمانات والخيارات.',
   'الإشارة التي يبعثها نوع الإصدار، ولهذا تعلن الشركة السبب والوجهة.',
   'الشفافية والإفصاح ووجود مستثمرين مستعدين للاكتتاب، والاتفاقيات التي قد تخيف المستثمر.']},
]

en = {}
en['title'] = 'Raising Capital'
en['sub'] = 'Part 2 · Section B — the initial public offering, secondary issue, rights issue and private placement, debt and bond issuance and ratings, issue costs and dilution, and the EBIT indifference point between debt and equity, with worked numeric examples.'

en['tree'] = [
 {'t':'Equity sources','kids':['IPO and secondary issue','Rights issues protect the shareholder','Private placement and venture capital']},
 {'t':'Debt sources','kids':['Bank loans and bonds','Bond features: coupon, maturity, security','A credit rating sets the cost']},
 {'t':'Cost and dilution','kids':['Issue costs raise the cost','Dilution of ownership and of earnings','The EBIT indifference point']},
 {'t':'Timing and market','kids':['Market conditions decide success','The signal the issue sends','Flexibility against obligation']},
 {'t':'Restrictions','kids':['Covenants protect the creditor','Shareholder approvals','Disclosure and transparency']},
]

e1 = [
 {'type':'p','t':'Raising capital is the decision to obtain money externally: issuing shares, selling bonds, borrowing or a mix. The decision is not only arithmetic, because it changes ownership, the distribution of profit, the company\'s risk and its future flexibility. A company that raises cheap money today may find itself bound by covenants or by diluted ownership tomorrow.'},
 {'type':'p','t':'The idea this chapter rests on: every source has a visible cost and a hidden one. Visible is issue cost and interest or distributions; hidden is dilution of ownership, loss of flexibility, and the signal the choice sends to the market. Issuing shares when the price is weak sends a negative signal, and issuing a large amount of debt sends confidence but restricts.'},
 {'type':'p','t':'The practical rule is to match the source to the purpose: long-term assets with high operating risk are funded by equity, because debt adds a fixed obligation on top of existing risk, and fixed assets with steady cash flow are funded by debt, because the flow covers interest and the tax shield lowers the cost. Mixing purpose and source creates distress at the first downturn.'},
 {'type':'note','t':'The governing rule: no source is chosen on its nominal cost alone. The comparison is on the effect on return on equity and on risk, and on the restrictions and maturities the source imposes.'},
]

e2 = [
 {'type':'h','t':'1) Equity issues'},
 {'type':'p','t':'An initial public offering turns a private company into a listed one, providing capital, a market for the shares and transparency, but it loads the company with issue costs, periodic disclosure and quarterly pressure. A secondary issue sells new shares to public investors, which is faster than a rights issue but dilutes existing shareholders.'},
 {'type':'p','t':'A rights issue gives the existing shareholder the right to buy new shares before others, in proportion to what they own, usually below the market price. It protects the shareholder from dilution because they can keep their proportion, and the right is priced theoretically after the issue. A private placement sells to a limited number of investors quickly and at lower cost, but dilutes without a fair market price and may give one party influence.'},
 {'type':'p','t':'Venture capital funds start-ups with equity for a stake, accepting high risk for a high return, and usually imposes management terms and exit rights. It is not cheap finance: its cost is higher than any other source because its risk is higher, and many founders pay for it with a large share of their company.'},
 {'type':'h','t':'2) Debt issues'},
 {'type':'p','t':'Debt comes from a bank loan, bonds, or a private placement. A bank loan is faster, has lower issue cost and more flexible terms, but is usually short term and renewed at the bank\'s discretion rather than guaranteed. Bonds allow larger amounts, longer maturities and a wider investor base, but need a credit rating, disclosure and issue cost.'},
 {'type':'p','t':'Bond features set its cost: coupon, maturity, security, claim priority, and call or conversion options. The more protection for the creditor, the lower the required return, and the more flexibility for the borrower, the higher. The credit rating summarises those features in a grade, and a change in it changes the cost immediately in the secondary market and at refinancing.'},
 {'type':'h','t':'3) Issue cost and dilution'},
 {'type':'p','t':'Issue costs include the underwriter\'s fee, advisory, documentation and marketing, and are deducted from proceeds so they raise the effective cost. A bond with a 6% coupon issued at a 2% discount does not give full proceeds, and its effective cost is above 6%. The rule is to compute the cost on net proceeds, not on nominal value.'},
 {'type':'p','t':'Dilution is of two kinds: dilution of ownership, the fall in an existing shareholder\'s percentage when new shares are issued, and dilution of earnings per share, the fall in profit per share if profit does not rise enough. The second is what matters to the shareholder in practice, which is why financing alternatives are compared on their effect on earnings per share at different levels of earnings before interest and tax.'},
 {'type':'h','t':'4) Timing and the market signal'},
 {'type':'p','t':'The timing of an issue matters as much as its type: issuing shares after a price rise raises more money with less dilution, while issuing after a fall sends a negative signal and is read as management believing the share is overvalued. The market reads the issue by its type: a debt issue is read as confidence in cash flow, an equity issue is sometimes read as a weak balance sheet, which is why companies announce the reason and the use of proceeds.'},
 {'type':'p','t':'A credit rating is not a permanent certificate: a downgrade raises the cost of existing debt at refinancing and may trigger covenants requiring early repayment. Covenants are therefore read as part of the financing decision, not as a legal detail.'},
]

e3 = [
 {'type':'p','t':'The effect of raising capital on the statements is direct: an equity issue raises equity and lowers leverage, a debt issue raises liabilities and interest, and issue costs are deducted from equity in a share issue and capitalised or amortised in debt depending on the standard. The effect on the ratios is immediate: leverage falls with equity and rises with debt, and liquidity improves in both cases.'},
 {'type':'p','t':'On disclosure, the details of the issue matter: number of shares, nominal value and share premium, issue costs, bond terms with maturities, security and covenants, and any shares reserved for reward programmes. Those details are what let an investor estimate future dilution and repayment obligations.'},
 {'type':'p','t':'In management use, the success of an issue is measured on three numbers: net proceeds against total cost, its effect on earnings per share, and its effect on future flexibility. The third appears in no statement, but is measured by the company\'s remaining borrowing capacity and the number of covenants it has accepted.'},
]

e4 = [
 {'type':'h','t':'Example 1: a rights issue'},
 {'type':'p','t':'A company has four million shares at a market price of 12. It makes a rights issue of one new share for every four held, at 9.'},
 {'type':'calc','title':'The calculation','lines':[
   ['New shares = 4,000,000 ÷ 4','1,000,000 shares'],
   ['Market value before = 4,000,000 × 12','48,000,000'],
   ['Proceeds = 1,000,000 × 9','9,000,000'],
   ['Value after = 57,000,000 ÷ 5,000,000 shares','11.40 per share'],
   ['Value of the right = 11.40 − 9','2.40 per share']]},
 {'type':'p','t':'The theoretical price after the issue, 11.40, is below 12, a price dilution that occurs in any discounted issue. But the shareholder who exercises has not lost: they received a share at 9 worth 11.40. The real loss falls on whoever neither exercised nor sold the right, because their proportion fell and the value of their shares fell.'},
 {'type':'h','t':'Example 2: the cost of debt after issue costs'},
 {'type':'p','t':'A bond with a nominal value of 1,000 and a 6% coupon is issued at 980, with a 25% tax rate.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Annual coupon','60'],
   ['Net proceeds','980'],
   ['Pre-tax return = 60 ÷ 980','6.12%'],
   ['After-tax cost = 6.12% × 75%','4.59%'],
   ['Against 4.50% with no issue cost','']]},
 {'type':'p','t':'The difference looks small here, but it widens with higher issue costs and accumulates on large amounts. The rule is to compute the cost on net proceeds and to compare other sources on the same basis.'},
 {'type':'h','t':'Example 3: the EBIT indifference point between debt and equity'},
 {'type':'p','t':'The company needs five million. Option one: debt at 8% (interest 400,000). Option two: issue 500,000 shares at 10. Current shares are 1,000,000 and the tax rate is 25%.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Shares after the equity issue','1,500,000'],
   ['EPS with debt at EBIT of 1,200,000','(1,200 − 400) × 75% ÷ 1,000 = 0.60'],
   ['EPS with equity at the same EBIT','1,200 × 75% ÷ 1,500 = 0.60'],
   ['So the indifference point is EBIT of 1,200,000','']]},
 {'type':'p','t':'Above 1.2 million, debt gives the better earnings per share because interest is fixed, and below it equity is better because interest weighs on the result. The decision is not made on earnings per share alone, because debt raises risk, but computing the point makes the trade-off explicit.'},
 {'type':'h','t':'Example 4: dilution of ownership'},
 {'type':'p','t':'A founder holds 600,000 of one million shares, and 500,000 new shares are then issued.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Founder before the issue','60%'],
   ['After = 600,000 ÷ 1,500,000','40%'],
   ['Dilution','20 percentage points'],
   ['The effect','Loss of control over majority decisions']]},
 {'type':'p','t':'Dilution is not only a percentage: voting on fundamental decisions may pass to new shareholders. Shareholder agreements and voting rights are therefore read alongside the share count, not instead of it.'},
]

e5 = [
 {'type':'ul','items':[
  'Every source has a visible cost (interest, issue costs) and a hidden one (dilution, covenants, signal).',
  'Long-term high-risk assets are funded by equity; stable fixed assets by debt.',
  'A rights issue protects the shareholder from dilution if the right is exercised.',
  'A private placement is faster and cheaper but may give one party influence.',
  'Issue cost is computed on net proceeds, not nominal value.',
  'Dilution is of ownership and of earnings per share.',
  'The EBIT indifference point shows which is better at a given profit level.',
  'Timing changes both the proceeds and the signal.',
  'A rating downgrade raises the cost and may trigger covenants.',
  'Covenants are part of the financing decision, not a legal detail.'],
 },
 {'type':'note','t':'Common mistake: choosing the issue with the lowest nominal cost. An equity issue looks "free" because it has no interest, but its cost is dilution and the cost of equity. Correct: compare on the effect on return on equity, risk and flexibility.'},
 {'type':'note','t':'Another common mistake: ignoring issue costs. A 6% coupon bond issued at a discount carries a higher effective cost, and ignoring it makes debt look cheaper than it is.'},
]

en['summary'] = [
 {'type':'ul','items':[
  'Raising capital changes ownership, risk and flexibility, not only funding.',
  'Equity: IPO, secondary issue, rights issue, private placement, venture capital.',
  'Debt: bank loan or bonds, with features that set the cost.',
  'Issue costs raise the effective cost and are computed on net proceeds.',
  'Dilution is of ownership and of earnings per share, the second mattering to shareholders.',
  'The EBIT indifference point makes the debt-equity trade-off explicit.',
  'Timing sets both proceeds and the signal to the market.',
  'The credit rating affects cost and refinancing.',
  'Covenants restrict future flexibility and are read with the decision.'],
 },
 {'type':'p','t':'The conclusion: choose the source by purpose and risk, compute the cost on net proceeds, measure dilution and its effect on earnings per share, and state the signal the choice sends.'},
]

en['formulas'] = [
 {'n':'Theoretical ex-rights price','f':'(Market value before + proceeds) ÷ shares after','note':'Basis of the right value'},
 {'n':'Value of the right','f':'Theoretical ex-rights price − subscription price','note':'Per new share'},
 {'n':'Dilution percentage','f':'New shares ÷ shares after the issue','note':'Ownership dilution'},
 {'n':'Earnings per share','f':'(EBIT − interest) × (1 − tax) ÷ shares','note':'For comparing alternatives'},
 {'n':'EBIT indifference point','f':'The level where EPS is equal under both options','note':'Makes the trade-off explicit'},
 {'n':'Cost of debt after issue','f':'(Coupon ÷ net proceeds) × (1 − tax)','note':'On net proceeds'},
 {'n':'Net proceeds','f':'Nominal value − issue costs','note':'Basis of the calculation'},
 {'n':'Return on equity after the issue','f':'Net profit ÷ equity after the issue','note':'Compare before and after'},
]

en['mcq'] = [
 {'q':'Four million shares at 12, with a one-for-four rights issue at 9. What is the theoretical ex-rights price?','opts':['11.40','12','11','10.80'],'a':0,'why':'(48,000,000 + 9,000,000) ÷ 5,000,000 = 11.40.'},
 {'q':'What is the value of the right in the same example?','opts':['2.40','3','1.40','4'],'a':0,'why':'11.40 − 9 = 2.40.'},
 {'q':'A 6% coupon bond issued at 980 with a 25% tax rate. What is the after-tax cost approximately?','opts':['4.59%','6%','4.50%','5.10%'],'a':0,'why':'(60 ÷ 980) × 75% ≈ 4.59%.'},
 {'q':'A founder holds 600,000 of one million shares and 500,000 new shares are issued. What is the founder\'s share after?','opts':['40%','60%','50%','30%'],'a':0,'why':'600,000 ÷ 1,500,000 = 40%.'},
 {'q':'What does the EBIT indifference point mean?','opts':['The EBIT level where earnings per share is equal under debt and equity','The interest rate where the options are equal','The optimal debt ratio','The minimum issue size'],'a':0,'why':'At that level the two options give the same EPS, and the decision then rests on risk.'},
 {'q':'Why is the cost of debt computed on net proceeds?','opts':['Because issue costs reduce the money actually available','Because nominal value is unknown','Because tax is computed on proceeds','Because the bond is callable'],'a':0,'why':'Issue costs raise the effective cost, and computing on nominal value hides it.'},
 {'q':'What is the advantage of a rights issue over a secondary issue?','opts':['It protects existing shareholders from dilution if they exercise','It always raises more money','It needs no approvals','It reduces the number of shares'],'a':0,'why':'The shareholder can keep their proportion by buying their allocation below market price.'},
 {'q':'Why is an equity issue sometimes read as a negative signal?','opts':['Because the market may read it as a weak balance sheet or an overvalued price','Because it reduces the share count','Because it raises interest','Because it cancels distributions'],'a':0,'why':'The signal depends on context, which is why the company states the reason and use of proceeds.'},
]

en['essay'] = [
 {'q':'Compare the equity sources of capital and the advantages and limits of each.','a':[
   'IPO: capital, a trading market and transparency, against issue costs, disclosure and quarterly pressure.',
   'Secondary issue: fast and broad, but dilutes existing shareholders.',
   'Rights issue: protects shareholders from dilution if exercised, priced below the market.',
   'Private placement and venture capital: faster and lower issue cost, but may give influence and dilute without a fair market price.']},
 {'q':'Explain issue cost and dilution, and how debt is compared with equity.','a':[
   'Issue costs are deducted from proceeds, raising the effective cost, and are computed on net proceeds.',
   'Dilution of ownership lowers a shareholder\'s percentage, and dilution of earnings lowers profit per share if profit does not rise enough.',
   'Alternatives are compared by computing earnings per share at different EBIT levels and the indifference point between them.',
   'The final decision balances earnings per share against risk, flexibility and covenants, not the number alone.']},
 {'q':'What determines whether an issue succeeds in the market?','a':[
   'Market conditions and the issue price against fair value: issuing after a price rise raises more with less dilution.',
   'The credit rating for debt and its features: coupon, maturity, security and options.',
   'The signal the type of issue sends, which is why the company announces the reason and use of proceeds.',
   'Transparency, disclosure, investor appetite, and covenants that may deter investors.']},
]

data = {
 'slug':'p2-07',
 'crumb_ar':'الجزء الثاني · القسم ب · الموضوع ٧',
 'crumb_en':'Part 2 · Section B · Topic 7',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p2-07.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
