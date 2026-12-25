# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'المخاطر والعائد'
ar['sub'] = 'الجزء الثاني · القسم ب — العائد المتوقع والانحراف المعياري ومعامل الاختلاف، والمخاطرة المنتظمة وغير المنتظمة والتنويع، ونموذج تسعير الأصول الرأسمالية وبيتا وخط سوق الأوراق، مع أمثلة رقمية محلولة.'

ar['tree'] = [
 {'t':'قياس المخاطرة','kids':[
   'العائد المتوقع متوسط مرجح بالاحتمالات','الانحراف المعياري تشتت حول المتوقع',
   'معامل الاختلاف للمقارنة بين استثمارين']},
 {'t':'نوعا المخاطرة','kids':[
   'منتظمة لا تُزال بالتنويع','غير منتظمة تُزال بالتنويع',
   'التنويع يخفض المخاطرة لا يلغيها']},
 {'t':'بيتا والسوق','kids':[
   'بيتا حساسية للسوق','المحفظة السوقية معيار',
   'خط سوق الأوراق يربط المخاطرة بالعائد']},
 {'t':'نموذج تسعير الأصول','kids':[
   'عائد خالٍ من المخاطرة + علاوة','بيتا مضروبة في علاوة السوق',
   'تطبيقات في تكلفة حقوق الملكية']},
 {'t':'الرفع والمخاطرة','kids':[
   'رفع تشغيلي ورفع مالي','كلاهما يضاعف النتيجة',
   'المخاطرة الكلية = تشغيلية + مالية']},
]

s1 = [
 {'type':'p','t':'المخاطرة في التمويل ليست الخطر بمعناه العام، بل احتمال أن يختلف العائد الفعلي عن العائد المتوقع. ولذلك تُقاس بالتشتت: كلما اتسع نطاق النتائج المحتملة حول المتوسط، ارتفعت المخاطرة. والعائد المتوقع وحده لا يصف استثمارًا، لأن استثمارين بعائد متوقع ١٢٪ قد يختلفان تمامًا في احتمال الخسارة.'},
 {'type':'p','t':'الفكرة التي يقوم عليها الفصل: المخاطرة التي تُكافأ هي المخاطرة المنتظمة فقط، أي التي لا يمكن إزالتها بالتنويع. المستثمر يستطيع أن يملك عشرين سهمًا في قطاعات مختلفة فيزيل المخاطرة الخاصة بكل شركة، فلا يبقى إلا المخاطرة التي تصيب السوق كله: تقلب الاقتصاد وأسعار الفائدة والتضخم. ولهذا لا يدفع السوق علاوة على مخاطرة يمكن إزالتها مجانًا.'},
 {'type':'p','t':'ومن هنا يقوم نموذج تسعير الأصول الرأسمالية: العائد المطلوب = العائد الخالي من المخاطرة + بيتا × علاوة مخاطرة السوق. وبيتا تقيس حساسية السهم لحركة السوق، فالسهم الذي يتحرك ضعف حركة السوق بيتاه ٢، ويحتاج عائدًا أعلى ليقبله المستثمر. والنموذج ليس دقيقًا لكنه اللغة المشتركة لتقدير تكلفة حقوق الملكية.'},
 {'type':'note','t':'القاعدة الحاكمة: لا تُقارن استثمارين بالعائد المتوقع وحدهما، ولا بالمخاطرة وحدها. المقارنة تكون بالعائد لكل وحدة مخاطرة، ومعامل الاختلاف هو أبسط صورة لهذه المقارنة.'},
]

s2 = [
 {'type':'h','t':'١) العائد المتوقع والانحراف المعياري'},
 {'type':'p','t':'العائد المتوقع = مجموع (العائد في كل حالة × احتمالها). والانحراف المعياري = الجذر التربيعي لمجموع (الاحتمال × مربع الفرق بين العائد في الحالة والعائد المتوقع). والأول يقيس المركز، والثاني يقيس التشتت. وكلاهما مطلوب لوصف الاستثمار.'},
 {'type':'p','t':'ومعامل الاختلاف = الانحراف المعياري ÷ العائد المتوقع، ويقيس المخاطرة لكل وحدة عائد. وقيمته أنه يسمح بمقارنة استثمارين مختلفي الحجم: استثمار بانحراف ٥٪ وعائد ١٠٪ (معامل ٠٫٥) أقل مخاطرة نسبيًا من استثمار بانحراف ٨٪ وعائد ١٢٪ (معامل ٠٫٦٧)، ولو كان الثاني أعلى عائدًا.'},
 {'type':'h','t':'٢) المخاطرة المنتظمة وغير المنتظمة'},
 {'type':'p','t':'المخاطرة غير المنتظمة (الخاصة) تخص الشركة أو القطاع: إضراب، فقدان عميل، خطأ إداري، منتج فاشل. وتُزال بالتنويع لأن هذه الأحداث لا تحدث لكل الشركات في الوقت نفسه. والمخاطرة المنتظمة (السوقية) تصيب الجميع: ركود، رفع أسعار الفائدة، تضخم، حرب. ولا تُزال بالتنويع لأنها موجودة في كل أصل.'},
 {'type':'p','t':'والتنويع يخفض المخاطرة الكلية بسرعة في البداية ثم يتوقف عند حد المخاطرة المنتظمة: محفظة من ١٥ إلى ٢٠ سهمًا في قطاعات مختلفة تزيل معظم المخاطرة الخاصة، وإضافة أسهم أكثر لا تخفض المخاطرة المنتظمة. ولهذا لا يكافئ السوق التنويع الزائد ولا يدفع مقابله.'},
 {'type':'h','t':'٣) بيتا وخط سوق الأوراق'},
 {'type':'p','t':'بيتا تقيس حساسية عائد الأصل لعائد السوق: بيتا ١ تعني تحركًا مماثلًا، وأكبر من ١ أكثر تقلبًا، وأقل من ١ أقل تقلبًا، وسالبة تتحرك عكس السوق. وبيتا المحفظة هي المتوسط المرجح لبيتا الأصول بحسب أوزانها، وهذا ما يسمح بتعديل مخاطرة المحفظة بلا بيع كل أصل.'},
 {'type':'p','t':'وخط سوق الأوراق يمثل العلاقة بين بيتا والعائد المطلوب: كلما زادت بيتا زاد العائد المطلوب خطيًا. والأوراق التي تقع فوق الخط مقومة بأقل من قيمتها (عائدها المتوقع أعلى من المطلوب لمخاطرتها)، والتي تقع تحته مقومة بأعلى من قيمتها. وهذا هو الإطار الذي يُستخدم في التقييم وفي تقدير تكلفة حقوق الملكية.'},
 {'type':'p','t':'وتُقاس المخاطرة بطريقتين عمليتين: تاريخية من عوائد سابقة، أو سينارية من احتمالات حالات مستقبلية. الأولى سهلة وتفترض أن الماضي يمثل المستقبل، والثانية أدق للمشروعات الجديدة لكنها تعتمد على تقدير الاحتمالات. والقاعدة أن يُعلن المنهج، لأن رقم الانحراف المعياري يتغير جذريًا بحسب الطريقة والفترة المختارة.'},
 {'type':'p','t':'وفرق آخر مهم: مخاطرة الأصل الواحد ليست مخاطرة المحفظة. سهم واحد قد يكون شديد التقلب وحده، ويخفض تقلب المحفظة إذا كان يتحرك عكس بقية الأسهم. ولهذا يُقاس أداء إضافة أصل بمساهمتها في مخاطرة المحفظة لا بانحرافها المنفرد، وهذا ما تترجمه بيتا إلى رقم واحد.'},
 {'type':'h','t':'٤) نموذج تسعير الأصول الرأسمالية'},
 {'type':'p','t':'العائد المطلوب = العائد الخالي من المخاطرة + بيتا × (عائد السوق − العائد الخالي من المخاطرة). والفرق بين عائد السوق والخالي من المخاطرة هو علاوة مخاطرة السوق. والنموذج يفيد في ثلاثة مواضع: تقدير تكلفة حقوق الملكية في حساب تكلفة رأس المال، وتقييم الأداء مقارنة بعائد مطلوب، وقرار قبول مشروع بمخاطرة معينة.'},
 {'type':'p','t':'وحدود النموذج عملية: العائد الخالي من المخاطرة يتغير، وعلاوة السوق تُقدّر تاريخيًا وقد لا تتكرر، وبيتا المقاسة على الماضي ليست بالضرورة بيتا المستقبل. ولهذا تُعرض النتيجة كنطاق لا كرقم واحد، ويُختبر أثر تغير المدخلات على القرار.'},
 {'type':'h','t':'٥) الرفع والمخاطرة الكلية'},
 {'type':'p','t':'المخاطرة الكلية للشركة = مخاطرة تشغيلية + مخاطرة مالية. التشغيلية تأتي من ثبات الإيراد وحجم التكاليف الثابتة، والمالية من الرفع بالدين. والرفع المالي يزيد تقلب العائد على الحقوق لأنه يضع الفوائد قبل توزيع الربح، فترتفع النتيجة في سنوات جيدة وتنخفض أو تصبح سالبة في سنوات سيئة.'},
 {'type':'p','t':'والمستثمر يرى المخاطرة الكلية في بيتا السهم، لأن السوق يسعّر أثر الرفع أيضًا. ولهذا فإن زيادة الدين لا ترفع العائد المطلوب على الدين فقط بل ترفع تكلفة حقوق الملكية كذلك، لأن حامل السهم يتحمل مخاطرة أكبر بعد الفوائد. وأي قرار تمويل يجب أن يوازن الوفر الضريبي للدين بهذه الزيادة.'},
]

s3 = [
 {'type':'p','t':'أثر المخاطرة والعائد على القوائم يظهر في التقديرات: القيمة العادلة للأدوات المالية تعتمد على معدل خصم يعكس المخاطرة، وتكلفة حقوق الملكية تدخل في اختبار تخفيض قيمة الشهرة وفي تقييم الأصول، وتقدير الالتزامات المحتملة يعتمد على احتمالات. وتغير معدل الخصم نقطة واحدة قد يغيّر قيمة أصل بنسبة كبيرة.'},
 {'type':'p','t':'وفي الإفصاح، يهم ذكر أساليب إدارة المخاطرة المالية، وأدواتها، وأي تعرض لمخاطرة السوق أو الائتمان أو السيولة، وأي تحوط قائم. والتحوط لا يُلغي المخاطرة بل ينقلها، والإفصاح هو ما يسمح للقارئ بمعرفة ما بقي مكشوفًا.'},
 {'type':'p','t':'وفي التطبيق الإداري، تُستخدم هذه الأدوات في ثلاثة قرارات: قبول مشروع (هل عائده أعلى من العائد المطلوب لمخاطرته)، واختيار هيكل التمويل (هل الوفر الضريبي للدين أكبر من زيادة تكلفة الحقوق)، وتقييم الأداء (هل العائد تجاوز العائد المطلوب أم لا). والثالث هو الأهم، لأن ربحًا أقل من تكلفة رأس المال هو خسارة اقتصادية ولو ظهر ربحًا محاسبيًا.'},
 {'type':'p','t':'ويُضاف إلى المخاطرة السوقية نوعان لا تظهران في الانحراف المعياري: مخاطرة السيولة، أي احتمال أن يضطر المالك إلى البيع بسعر أقل من القيمة العادلة لعدم وجود مشتر في الوقت المناسب؛ ومخاطرة التركيز، أي أن نسبة كبيرة من الثروة أو الإيراد مرتبطة بعميل أو قطاع واحد. والاثنان لا يُقاسان ببيتا، لكنهما يُظهران في الإفصاح وفي وصف السياسة المالية، ومن يتجاهلهما يظن أن المخاطرة كلها في تقلب السعر.'},
]

s4 = [
 {'type':'h','t':'المثال ١: العائد المتوقع والانحراف المعياري'},
 {'type':'p','t':'استثمار بحالتين: ازدهار باحتمال ٣٠٪ وعائد ٢٠٪، وركود باحتمال ٧٠٪ وعائد ٤٪.'},
 {'type':'calc','title':'الحساب','lines':[
   ['العائد المتوقع = (٢٠٪ × ٣٠٪) + (٤٪ × ٧٠٪)','٨٫٨٪'],
   ['الانحراف في الازدهار = ٢٠ − ٨٫٨','١١٫٢'],
   ['الانحراف في الركود = ٤ − ٨٫٨','−٤٫٨'],
   ['التباين = (١١٫٢² × ٠٫٣) + (٤٫٨² × ٠٫٧)','٥٣٫٧٦'],
   ['الانحراف المعياري = الجذر التربيعي','٧٫٣٣٪']]},
 {'type':'p','t':'الاستثمار عائده المتوقع ٨٫٨٪ بانحراف ٧٫٣٣٪، أي أن نطاق النتائج المحتملة واسع نسبة إلى العائد. وهذا هو الفرق بين وصف الاستثمار برقم واحد ووصفه برقمين.'},
 {'type':'h','t':'المثال ٢: معامل الاختلاف'},
 {'type':'p','t':'الاستثمار (أ): عائد متوقع ١٠٪ وانحراف ٥٪. والاستثمار (ب): عائد متوقع ١٢٪ وانحراف ٨٪.'},
 {'type':'calc','title':'المقارنة','lines':[
   ['معامل الاختلاف (أ) = ٥ ÷ ١٠','٠٫٥٠'],
   ['معامل الاختلاف (ب) = ٨ ÷ ١٢','٠٫٦٧'],
   ['العائد الأعلى','(ب)'],
   ['المخاطرة لكل وحدة عائد أقل','(أ)']]},
 {'type':'p','t':'لا يوجد جواب صحيح واحد: المستثمر الذي يتحمل المخاطرة يختار (ب) لأنه يقدم عائدًا أعلى بمقابل، ومن يكره المخاطرة يختار (أ). والقيمة أن الأرقام تجعل الاختيار صريحًا لا ضمنيًا.'},
 {'type':'h','t':'المثال ٣: نموذج تسعير الأصول الرأسمالية'},
 {'type':'p','t':'العائد الخالي من المخاطرة ٤٪، وعائد السوق المتوقع ١٠٪، وبيتا الشركة ١٫٢.'},
 {'type':'calc','title':'الحساب','lines':[
   ['علاوة مخاطرة السوق = ١٠٪ − ٤٪','٦٪'],
   ['العائد المطلوب = ٤٪ + (١٫٢ × ٦٪)','١١٫٢٪'],
   ['لو كانت بيتا ٠٫٨','٤٪ + ٤٫٨٪ = ٨٫٨٪'],
   ['لو ارتفع العائد الخالي إلى ٥٪ (بيتا ١٫٢)','١٢٫٢٪']]},
 {'type':'p','t':'هذا الرقم هو تكلفة حقوق الملكية التي تدخل في تكلفة رأس المال. ومشروع يعطي عائدًا ١٠٪ لا يُقبل، لأن العائد المطلوب لمخاطرته ١١٫٢٪، ولو كان العائد المحاسبي إيجابيًا.'},
 {'type':'h','t':'المثال ٤: بيتا المحفظة'},
 {'type':'p','t':'محفظة: ٤٠٪ في سهم بيتاه ١٫٥، و٦٠٪ في سهم بيتاه ٠٫٨.'},
 {'type':'calc','title':'الحساب','lines':[
   ['بيتا المحفظة = (١٫٥ × ٠٫٤) + (٠٫٨ × ٠٫٦)','١٫٠٨'],
   ['المخاطرة المنتظمة للمحفظة','قريبة من السوق'],
   ['لتخفيض بيتا إلى ٠٫٩','زيادة وزن السهم منخفض البيتا']]},
 {'type':'p','t':'بيتا المحفظة هي المتوسط المرجح، ولهذا يمكن تعديل مخاطرة المحفظة بتغيير الأوزان بلا بيع كل شيء. وهذا هو أساس إدارة المخاطرة في المحافظ وصناديق المؤشرات.'},
]

s5 = [
 {'type':'ul','items':[
  'المخاطرة هي احتمال اختلاف العائد الفعلي عن المتوقع.',
  'العائد المتوقع = مجموع (العائد × الاحتمال) لكل حالة.',
  'الانحراف المعياري يقيس التشتت حول العائد المتوقع.',
  'معامل الاختلاف = الانحراف ÷ العائد المتوقع، ويُقارن بين الأحجام.',
  'المخاطرة غير المنتظمة تُزال بالتنويع، والمنتظمة لا تُزال.',
  'بيتا تقيس الحساسية للسوق، وبيتا المحفظة متوسط مرجح.',
  'العائد المطلوب = خالٍ من المخاطرة + بيتا × علاوة السوق.',
  'الأوراق فوق خط سوق الأوراق مقومة بأقل من قيمتها.',
  'المخاطرة الكلية = تشغيلية + مالية.',
  'زيادة الدين ترفع تكلفة حقوق الملكية أيضًا لا تكلفة الدين فقط.'],
 },
 {'type':'note','t':'خطأ شائع: مقارنة استثمارين بالعائد المتوقع وحده. العائد الأعلى مع تشتت أكبر ليس أفضل بالضرورة. الصواب: معامل الاختلاف أو العائد لكل وحدة مخاطرة.'},
 {'type':'note','t':'خطأ شائع آخر: الاعتقاد أن التنويع يلغي المخاطرة. التنويع يزيل المخاطرة الخاصة فقط، وتبقى المخاطرة المنتظمة التي يدفع السوق علاوتها.'},
]

ar['summary'] = [
 {'type':'ul','items':[
  'المخاطرة تُقاس بالتشتت لا بالانطباع.',
  'العائد المتوقع والانحراف المعياري يوصفان الاستثمار معًا.',
  'معامل الاختلاف يسمح بمقارنة استثمارات مختلفة الحجم.',
  'التنويع يزيل المخاطرة الخاصة ويترك المنتظمة.',
  'بيتا تقيس المخاطرة المنتظمة وهي أساس العائد المطلوب.',
  'نموذج تسعير الأصول الرأسمالية يربط بيتا بالعائد المطلوب.',
  'خط سوق الأوراق يكشف المقوم بأقل أو بأعلى من قيمته.',
  'الرفع المالي يزيد تقلب العائد على الحقوق.',
  'الوفر الضريبي للدين يُوازن بزيادة تكلفة الحقوق.'],
 },
 {'type':'p','t':'الخلاصة: قِس المخاطرة مع العائد، وقارن بمعامل الاختلاف، واستخدم بيتا لتقدير العائد المطلوب، وتذكر أن التنويع يزيل المخاطرة الخاصة فقط.'},
]

ar['formulas'] = [
 {'n':'العائد المتوقع','f':'مجموع (العائد × الاحتمال)','note':'لكل حالة'},
 {'n':'التباين','f':'مجموع [الاحتمال × (العائد − المتوقع)²]','note':'أساس الانحراف'},
 {'n':'الانحراف المعياري','f':'الجذر التربيعي للتباين','note':'يقيس التشتت'},
 {'n':'معامل الاختلاف','f':'الانحراف المعياري ÷ العائد المتوقع','note':'مخاطرة لكل وحدة عائد'},
 {'n':'بيتا المحفظة','f':'مجموع (وزن الأصل × بيتاه)','note':'متوسط مرجح'},
 {'n':'نموذج تسعير الأصول','f':'الخالي من المخاطرة + بيتا × (عائد السوق − الخالي)','note':'تكلفة حقوق الملكية'},
 {'n':'علاوة مخاطرة السوق','f':'عائد السوق − العائد الخالي من المخاطرة','note':'مدخل النموذج'},
 {'n':'العائد الزائد','f':'العائد الفعلي − العائد المطلوب','note':'موجب يعني أداءً أفضل'},
]

ar['mcq'] = [
 {'q':'ازدهار باحتمال ٣٠٪ وعائد ٢٠٪، وركود باحتمال ٧٠٪ وعائد ٤٪. ما العائد المتوقع؟','opts':['٨٫٨٪','١٢٪','١٠٪','٦٪'],'a':0,'why':'(٢٠ × ٠٫٣) + (٤ × ٠٫٧) = ٨٫٨٪.'},
 {'q':'عائد متوقع ١٠٪ وانحراف ٥٪. ما معامل الاختلاف؟','opts':['٠٫٥','٢','٥','٠٫٠٥'],'a':0,'why':'٥ ÷ ١٠ = ٠٫٥.'},
 {'q':'عائد خالٍ من المخاطرة ٤٪ وعائد السوق ١٠٪ وبيتا ١٫٢. ما العائد المطلوب؟','opts':['١١٫٢٪','١٢٪','١٠٪','٨٫٨٪'],'a':0,'why':'٤٪ + ١٫٢ × ٦٪ = ١١٫٢٪.'},
 {'q':'أي مخاطرة لا تُزال بالتنويع؟','opts':['المخاطرة المنتظمة','المخاطرة الخاصة','مخاطرة الشركة','مخاطرة القطاع'],'a':0,'why':'المخاطرة المنتظمة تصيب كل الأصول فلا يزيلها التنويع.'},
 {'q':'محفظة ٤٠٪ بيتا ١٫٥ و٦٠٪ بيتا ٠٫٨. ما بيتا المحفظة؟','opts':['١٫٠٨','١٫١٥','٠٫٩٢','١٫٣٠'],'a':0,'why':'(١٫٥ × ٠٫٤) + (٠٫٨ × ٠٫٦) = ١٫٠٨.'},
 {'q':'سهم يقع فوق خط سوق الأوراق يعني أنه','opts':['مقوم بأقل من قيمته','مقوم بأعلى من قيمته','بلا مخاطرة','بيتا سالبة'],'a':0,'why':'عائده المتوقع أعلى من المطلوب لمخاطرته، فهو مقوم بأقل من قيمته.'},
 {'q':'مشروع يعطي عائدًا ١٠٪ والعائد المطلوب لمخاطرته ١١٫٢٪. ما القرار؟','opts':['رفض المشروع لأنه لا يغطي تكلفة رأس المال','قبوله لأن العائد موجب','قبوله لأن العائد أعلى من الخالي من المخاطرة','قبوله لأن الفرق صغير'],'a':0,'why':'العائد أقل من المطلوب يعني خسارة اقتصادية ولو ظهر ربحًا محاسبيًا.'},
 {'q':'لماذا ترفع زيادة الدين تكلفة حقوق الملكية؟','opts':['لأن حامل السهم يتحمل مخاطرة أكبر بعد الفوائد','لأن الفوائد تُدفع قبل الضريبة','لأن الدين أرخص','لأن عدد الأسهم يزيد'],'a':0,'why':'المخاطرة المالية تنتقل إلى حامل السهم، فيطلب عائدًا أعلى.'},
]

ar['essay'] = [
 {'q':'اشرح كيف تُقاس المخاطرة والعائد، ولماذا لا يكفي العائد المتوقع وحده.','a':[
   'العائد المتوقع = مجموع (العائد × الاحتمال) لكل حالة، ويصف المركز لا التشتت.',
   'الانحراف المعياري = الجذر التربيعي للتباين، ويصف نطاق النتائج المحتملة.',
   'معامل الاختلاف = الانحراف ÷ العائد المتوقع، ويسمح بمقارنة استثمارات مختلفة الحجم.',
   'استثماران بعائد واحد قد يختلفان في احتمال الخسارة، فالمقارنة تحتاج الرقمين معًا.']},
 {'q':'اشرح المخاطرة المنتظمة وغير المنتظمة، ودور التنويع، وموقع بيتا.','a':[
   'غير المنتظمة تخص الشركة أو القطاع وتُزال بالتنويع لأن أحداثها لا تصيب الجميع في وقت واحد.',
   'المنتظمة تصيب السوق كله ولا تُزال بالتنويع، وهي التي يدفع السوق علاوتها.',
   'التنويع يخفض المخاطرة الكلية بسرعة حتى حد المخاطرة المنتظمة، وإضافة أسهم أكثر لا تخفضه.',
   'بيتا تقيس المخاطرة المنتظمة، وبيتا المحفظة متوسط مرجح لبيتا الأصول.']},
 {'q':'اشرح نموذج تسعير الأصول الرأسمالية وحدوده واستخداماته.','a':[
   'العائد المطلوب = العائد الخالي من المخاطرة + بيتا × علاوة مخاطرة السوق.',
   'يُستخدم في تقدير تكلفة حقوق الملكية، وتقييم الأداء مقابل عائد مطلوب، وقبول المشروعات.',
   'الحدود: العائد الخالي يتغير، والعلاوة تُقدّر تاريخيًا، وبيتا الماضية ليست بالضرورة المستقبلية.',
   'تُعرض النتيجة كنطاق ويُختبر أثر تغير المدخلات على القرار.']},
]

en = {}
en['title'] = 'Risk and Return'
en['sub'] = 'Part 2 · Section B — expected return, standard deviation and coefficient of variation, systematic and unsystematic risk and diversification, the capital asset pricing model, beta and the security market line, with worked numeric examples.'

en['tree'] = [
 {'t':'Measuring risk','kids':['Expected return is a probability-weighted mean','Standard deviation is dispersion around it','Coefficient of variation compares investments']},
 {'t':'Two kinds of risk','kids':['Systematic risk cannot be diversified away','Unsystematic risk can','Diversification reduces but does not eliminate']},
 {'t':'Beta and the market','kids':['Beta measures sensitivity to the market','The market portfolio is the benchmark','The security market line links risk to return']},
 {'t':'Asset pricing','kids':['Risk-free rate plus a premium','Beta times the market premium','Applied to the cost of equity']},
 {'t':'Leverage and risk','kids':['Operating and financial leverage','Each magnifies the result','Total risk = operating + financial']},
]

e1 = [
 {'type':'p','t':'Risk in finance is not danger in the ordinary sense but the chance that the actual return differs from the expected return. It is therefore measured by dispersion: the wider the range of possible outcomes around the mean, the higher the risk. Expected return alone does not describe an investment, because two investments with a 12% expected return may differ entirely in their chance of loss.'},
 {'type':'p','t':'The idea this chapter rests on: the risk that is rewarded is systematic risk only, the part that cannot be removed by diversification. An investor can hold twenty shares across sectors and remove the risk specific to each company, leaving only the risk that hits the whole market: economic swings, interest rates and inflation. The market therefore pays no premium for risk that can be removed for free.'},
 {'type':'p','t':'That is where the capital asset pricing model comes from: required return = risk-free rate + beta × market risk premium. Beta measures a share\'s sensitivity to the market, so a share moving twice as much as the market has a beta of 2 and needs a higher return for an investor to accept it. The model is not precise, but it is the shared language for estimating the cost of equity.'},
 {'type':'note','t':'The governing rule: never compare two investments on expected return alone, nor on risk alone. The comparison is return per unit of risk, and the coefficient of variation is its simplest form.'},
]

e2 = [
 {'type':'h','t':'1) Expected return and standard deviation'},
 {'type':'p','t':'Expected return is the sum of (return in each state × its probability). Standard deviation is the square root of the sum of (probability × the squared difference between the state return and the expected return). The first measures the centre, the second the dispersion, and both are needed to describe an investment.'},
 {'type':'p','t':'The coefficient of variation is standard deviation divided by expected return, measuring risk per unit of return. Its value is that it compares investments of different scale: an investment with 5% deviation and 10% return (0.5) is relatively less risky than one with 8% deviation and 12% return (0.67), even though the second has the higher return.'},
 {'type':'h','t':'2) Systematic and unsystematic risk'},
 {'type':'p','t':'Unsystematic (specific) risk belongs to the company or sector: a strike, the loss of a customer, a management error, a failed product. It is removed by diversification because those events do not hit every company at once. Systematic (market) risk hits everyone: recession, rate rises, inflation, war. It is not removed by diversification because it is present in every asset.'},
 {'type':'p','t':'Diversification lowers total risk quickly and then stops at the level of systematic risk: a portfolio of 15 to 20 shares across sectors removes most specific risk, and adding more shares does not lower systematic risk. That is why the market neither rewards nor pays for excessive diversification.'},
 {'type':'h','t':'3) Beta and the security market line'},
 {'type':'p','t':'Beta measures the sensitivity of an asset\'s return to the market return: a beta of 1 moves with the market, above 1 is more volatile, below 1 less volatile, and a negative beta moves against it. Portfolio beta is the weighted average of the betas of its assets, which allows portfolio risk to be adjusted without selling every holding.'},
 {'type':'p','t':'The security market line represents the relationship between beta and required return: the higher the beta, the higher the required return, linearly. Securities above the line are undervalued, since their expected return exceeds what their risk requires, and those below are overvalued. This is the framework used in valuation and in estimating the cost of equity.'},
 {'type':'h','t':'4) The capital asset pricing model'},
 {'type':'p','t':'Required return = risk-free rate + beta × (market return − risk-free rate), where the difference between the market return and the risk-free rate is the market risk premium. The model serves three purposes: estimating the cost of equity inside the cost of capital, evaluating performance against a required return, and accepting a project with a given risk.'},
 {'type':'p','t':'Its limits are practical: the risk-free rate changes, the market premium is estimated from history and may not repeat, and a beta measured on the past is not necessarily the future beta. The result is therefore presented as a range rather than a single number, and the effect of changing inputs on the decision is tested.'},
 {'type':'h','t':'5) Leverage and total risk'},
 {'type':'p','t':'A company\'s total risk is operating risk plus financial risk. Operating risk comes from the stability of revenue and the size of fixed costs, and financial risk from debt leverage. Financial leverage raises the volatility of return on equity because interest comes before profit distribution, so the result rises in good years and falls or turns negative in bad ones.'},
 {'type':'p','t':'The investor sees total risk in the share\'s beta, because the market prices the effect of leverage too. Adding debt therefore raises not only the required return on debt but the cost of equity, because the shareholder carries more risk after interest. Any financing decision must weigh the tax saving of debt against that increase.'},
]

e3 = [
 {'type':'p','t':'The effect of risk and return on the statements appears in estimates: the fair value of financial instruments depends on a discount rate reflecting risk, the cost of equity enters the impairment test for goodwill and asset valuation, and provisions rest on probabilities. A one-point change in the discount rate can change an asset\'s value materially.'},
 {'type':'p','t':'On disclosure, the methods of managing financial risk matter, as do the instruments used, any exposure to market, credit or liquidity risk, and any hedging in place. Hedging does not remove risk but transfers it, and disclosure is what lets the reader see what remains exposed.'},
 {'type':'p','t':'In management use, these tools serve three decisions: accepting a project (is its return above the required return for its risk), choosing a financing structure (is the tax saving of debt larger than the rise in the cost of equity), and evaluating performance (did the return exceed the required return). The third matters most, because a profit below the cost of capital is an economic loss even when it appears as an accounting profit.'},
]

e4 = [
 {'type':'h','t':'Example 1: expected return and standard deviation'},
 {'type':'p','t':'An investment with two states: boom at 30% probability and 20% return, and recession at 70% probability and 4% return.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Expected return = (20% × 30%) + (4% × 70%)','8.8%'],
   ['Deviation in boom = 20 − 8.8','11.2'],
   ['Deviation in recession = 4 − 8.8','−4.8'],
   ['Variance = (11.2² × 0.3) + (4.8² × 0.7)','53.76'],
   ['Standard deviation = square root','7.33%']]},
 {'type':'p','t':'The investment has an 8.8% expected return with a 7.33% deviation, meaning the range of outcomes is wide relative to the return. That is the difference between describing an investment with one number and describing it with two.'},
 {'type':'h','t':'Example 2: coefficient of variation'},
 {'type':'p','t':'Investment A: expected return 10% and deviation 5%. Investment B: expected return 12% and deviation 8%.'},
 {'type':'calc','title':'The comparison','lines':[
   ['Coefficient of variation, A = 5 ÷ 10','0.50'],
   ['Coefficient of variation, B = 8 ÷ 12','0.67'],
   ['Higher return','B'],
   ['Lower risk per unit of return','A']]},
 {'type':'p','t':'There is no single right answer: an investor who can bear risk chooses B for the higher return, and one who dislikes risk chooses A. The value is that the numbers make the choice explicit rather than implicit.'},
 {'type':'h','t':'Example 3: the capital asset pricing model'},
 {'type':'p','t':'Risk-free rate 4%, expected market return 10%, and company beta 1.2.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Market risk premium = 10% − 4%','6%'],
   ['Required return = 4% + (1.2 × 6%)','11.2%'],
   ['With a beta of 0.8','4% + 4.8% = 8.8%'],
   ['With a 5% risk-free rate and beta 1.2','12.2%']]},
 {'type':'p','t':'That figure is the cost of equity used in the cost of capital. A project yielding 10% is not accepted, because the required return for its risk is 11.2%, even if the accounting return is positive.'},
 {'type':'h','t':'Example 4: portfolio beta'},
 {'type':'p','t':'A portfolio: 40% in a share with beta 1.5 and 60% in a share with beta 0.8.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Portfolio beta = (1.5 × 0.4) + (0.8 × 0.6)','1.08'],
   ['Systematic risk of the portfolio','Close to the market'],
   ['To lower beta to 0.9','Increase the weight of the low-beta share']]},
 {'type':'p','t':'Portfolio beta is the weighted average, which is why portfolio risk can be adjusted by changing weights without selling everything. That is the basis of risk management in portfolios and index funds.'},
]

e5 = [
 {'type':'ul','items':[
  'Risk is the chance that the actual return differs from the expected one.',
  'Expected return = sum of (return × probability) across states.',
  'Standard deviation measures dispersion around the expected return.',
  'Coefficient of variation = deviation ÷ expected return, comparable across scales.',
  'Unsystematic risk is diversified away; systematic risk is not.',
  'Beta measures sensitivity to the market, and portfolio beta is a weighted average.',
  'Required return = risk-free rate + beta × market premium.',
  'Securities above the security market line are undervalued.',
  'Total risk = operating risk + financial risk.',
  'Adding debt raises the cost of equity as well as the cost of debt.'],
 },
 {'type':'note','t':'Common mistake: comparing investments on expected return alone. A higher return with wider dispersion is not necessarily better. Correct: use the coefficient of variation, or return per unit of risk.'},
 {'type':'note','t':'Another common mistake: believing diversification eliminates risk. It removes specific risk only, and systematic risk remains, which is the part the market pays a premium for.'},
]

en['summary'] = [
 {'type':'ul','items':[
  'Risk is measured by dispersion, not by impression.',
  'Expected return and standard deviation describe an investment together.',
  'The coefficient of variation compares investments of different scale.',
  'Diversification removes specific risk and leaves systematic risk.',
  'Beta measures systematic risk and is the basis of the required return.',
  'The capital asset pricing model links beta to required return.',
  'The security market line reveals undervaluation and overvaluation.',
  'Financial leverage raises the volatility of return on equity.',
  'The tax saving of debt is weighed against the higher cost of equity.'],
 },
 {'type':'p','t':'The conclusion: measure risk with return, compare on the coefficient of variation, use beta to estimate the required return, and remember that diversification removes only specific risk.'},
]

en['formulas'] = [
 {'n':'Expected return','f':'Sum of (return × probability)','note':'For each state'},
 {'n':'Variance','f':'Sum of [probability × (return − expected)²]','note':'Basis of the deviation'},
 {'n':'Standard deviation','f':'Square root of the variance','note':'Measures dispersion'},
 {'n':'Coefficient of variation','f':'Standard deviation ÷ expected return','note':'Risk per unit of return'},
 {'n':'Portfolio beta','f':'Sum of (asset weight × its beta)','note':'Weighted average'},
 {'n':'Capital asset pricing model','f':'Risk-free rate + beta × (market return − risk-free)','note':'Cost of equity'},
 {'n':'Market risk premium','f':'Market return − risk-free rate','note':'Model input'},
 {'n':'Excess return','f':'Actual return − required return','note':'Positive means outperformance'},
]

en['mcq'] = [
 {'q':'Boom at 30% probability with 20% return, recession at 70% with 4%. What is the expected return?','opts':['8.8%','12%','10%','6%'],'a':0,'why':'(20 × 0.3) + (4 × 0.7) = 8.8%.'},
 {'q':'Expected return 10% and deviation 5%. What is the coefficient of variation?','opts':['0.5','2','5','0.05'],'a':0,'why':'5 ÷ 10 = 0.5.'},
 {'q':'Risk-free 4%, market return 10%, beta 1.2. What is the required return?','opts':['11.2%','12%','10%','8.8%'],'a':0,'why':'4% + 1.2 × 6% = 11.2%.'},
 {'q':'Which risk cannot be diversified away?','opts':['Systematic risk','Specific risk','Company risk','Sector risk'],'a':0,'why':'Systematic risk affects all assets, so diversification does not remove it.'},
 {'q':'Portfolio: 40% with beta 1.5 and 60% with beta 0.8. What is portfolio beta?','opts':['1.08','1.15','0.92','1.30'],'a':0,'why':'(1.5 × 0.4) + (0.8 × 0.6) = 1.08.'},
 {'q':'A share above the security market line is','opts':['undervalued','overvalued','risk-free','of negative beta'],'a':0,'why':'Its expected return exceeds what its risk requires, so it is undervalued.'},
 {'q':'A project returns 10% and its required return for its risk is 11.2%. What is the decision?','opts':['Reject it, because it does not cover the cost of capital','Accept it because the return is positive','Accept it because it beats the risk-free rate','Accept it because the gap is small'],'a':0,'why':'A return below the required return is an economic loss even with accounting profit.'},
 {'q':'Why does adding debt raise the cost of equity?','opts':['Because the shareholder carries more risk after interest','Because interest is paid before tax','Because debt is cheaper','Because the share count rises'],'a':0,'why':'Financial risk passes to the shareholder, who then demands a higher return.'},
]

en['essay'] = [
 {'q':'Explain how risk and return are measured, and why expected return alone is not enough.','a':[
   'Expected return = sum of (return × probability) across states, describing the centre rather than dispersion.',
   'Standard deviation = square root of the variance, describing the range of possible outcomes.',
   'Coefficient of variation = deviation ÷ expected return, allowing comparison across different scales.',
   'Two investments with the same return may differ in the chance of loss, so the comparison needs both numbers.']},
 {'q':'Explain systematic and unsystematic risk, the role of diversification, and where beta fits.','a':[
   'Unsystematic risk belongs to the company or sector and is removed by diversification because its events do not hit everyone at once.',
   'Systematic risk hits the whole market and cannot be diversified away, and it is the risk the market pays a premium for.',
   'Diversification lowers total risk quickly to the level of systematic risk, and adding more shares does not lower that.',
   'Beta measures systematic risk, and portfolio beta is the weighted average of asset betas.']},
 {'q':'Explain the capital asset pricing model, its limits and its uses.','a':[
   'Required return = risk-free rate + beta × market risk premium.',
   'It is used to estimate the cost of equity, to evaluate performance against a required return, and to accept projects.',
   'Limits: the risk-free rate moves, the premium is estimated from history, and past beta is not necessarily future beta.',
   'The result is presented as a range, and the effect of changing inputs on the decision is tested.']},
]

data = {
 'slug':'p2-05',
 'crumb_ar':'الجزء الثاني · القسم ب · الموضوع ٥',
 'crumb_en':'Part 2 · Section B · Topic 5',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p2-05.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
