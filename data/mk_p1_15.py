# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'إدارة سلسلة التوريد'
ar['sub'] = 'الجزء الأول · القسم د — تكلفة الامتلاك الإجمالية، وكميات الطلب الاقتصادية ونقطة إعادة الطلب، والإنتاج في الوقت المحدد والكانبان، ونظرية القيود وساعات عنق الزجاجة، وقرارات الصنع أو الشراء، مع أمثلة رقمية محلولة.'

ar['tree'] = [
 {'t':'سلسلة التوريد ككلفة','kids':[
   'من المورد إلى العميل لا من المصنع فقط','سعر الشراء ليس التكلفة',
   'تكلفة الامتلاك الإجمالية هي المقارنة الصحيحة']},
 {'t':'إدارة المخزون','kids':[
   'كمية الطلب الاقتصادية توازن الإمساك بالطلب','نقطة إعادة الطلب = استهلاك مدة التوريد + مخزون الأمان',
   'تصنيف ABC يوجه الجهد إلى الأهم']},
 {'t':'الإنتاج في الوقت المحدد','kids':[
   'السحب لا الدفع','الكانبان إشارة إعادة الإنتاج',
   'تقليل الإعداد شرط للدفعات الصغيرة']},
 {'t':'نظرية القيود','kids':[
   'الإنتاجية ما يبيعه النظام لا ما ينتجه','القيد يحدد إنتاجية الكل',
   'الإنتاجية لكل ساعة قيد هي أساس الترتيب']},
 {'t':'الصنع أو الشراء','kids':[
   'التكاليف القابلة للتجنب فقط','التكلفة الفرصية للطاقة المستخدمة',
   'الجودة والمرونة والمخاطر خارج الأرقام']},
]

s1 = [
 {'type':'p','t':'سلسلة التوريد هي المسار الكامل الذي يمر به المنتج: المورد، والنقل، والمخزون، والإنتاج، والتخزين، والتوزيع، والعميل. وإدارتها هي إدارة القرارات التي تحدد تكلفة هذا المسار: كم نطلب، ومن أي مورد، وأين نحتفظ بالمخزون، وهل نصنع أم نشتري. وهي غالبًا أكبر من تكلفة الإنتاج نفسها، وأقل منها وضوحًا في التقارير.'},
 {'type':'p','t':'الفكرة التي يقوم عليها الفصل: سعر الشراء ليس التكلفة. المورد الذي يبيع بأرخص سعر قد يكون الأغلى بعد إضافة النقل والفحص والعيوب وتأخر التسليم والمخزون الذي يفرضه عليك. ولهذا تُقارن البدائل بتكلفة الامتلاك الإجمالية، أي مجموع ما تدفعه الشركة فعليًا عبر دورة حياة الشراء، لا بالفاتورة وحدها.'},
 {'type':'p','t':'وفي المقابل، لا يجوز أن يصبح خفض تكلفة الشراء هدفًا مطلقًا: تقليص المخزون إلى الصفر يعرّض الشركة لتوقف خط الإنتاج عند أول تعثر مورد، وتقليص عدد الموردين إلى واحد يبادل وفورات الحجم بمخاطرة انقطاع كاملة. القرار السليم يوازن التكلفة بالمخاطرة، ويكتب هذا التوازن صريحًا بدل تركه ضمنيًا.'},
 {'type':'note','t':'القاعدة الحاكمة: كل قرار في سلسلة التوريد يقارن بتكلفة الامتلاك الإجمالية لا بسعر الشراء، وكل وفورة تُقاس مقابل المخاطرة التي تقبلها الشركة في المقابل. الوفورة التي لا تُذكر مخاطرها ليست وفورة محسوبة.'},
]

s2 = [
 {'type':'h','t':'١) تكلفة الامتلاك الإجمالية'},
 {'type':'p','t':'تكلفة الامتلاك الإجمالية تجمع: سعر الشراء، والنقل والرسوم، وتكلفة الجودة (الفحص والعيوب والإرجاع)، وتكلفة الطلب، وتكلفة حفظ المخزون (رأس المال والتأمين والتخزين والتقادم والتلف)، وتكلفة نفاد المخزون (توقف وبيع مفقود وعملاء غاضبون)، وتكلفة إدارة المورد، وتكلفة التخلص من البواقي في نهاية العمر. وهي أساس مقارنة عروض الموردين في المواصفة، وأساس قرار الصنع أو الشراء.'},
 {'type':'p','t':'وتكلفة حفظ المخزون تُقدّر عادة كنسبة من قيمة المخزون سنويًا، وتشمل تكلفة رأس المال المحتجز وتكلفة المخزن والتأمين والتقادم. وتكلفة الطلب تشمل إعداد أمر الشراء والاستلام والفحص والمناولة. والاثنتان تتحركان في اتجاهين متعاكسين: طلب كبير يخفض تكلفة الطلب ويرفع تكلفة الحفظ، وطلب صغير العكس، والتوازن بينهما هو ما تحسبه كمية الطلب الاقتصادية.'},
 {'type':'h','t':'٢) كمية الطلب الاقتصادية ونقطة إعادة الطلب'},
 {'type':'p','t':'كمية الطلب الاقتصادية هي الحجم الذي يجعل مجموع تكلفة الطلب وتكلفة الحفظ في أدنى مستوى، وتُشتق من الجذر التربيعي لضعف الاستهلاك السنوي مضروبًا في تكلفة الطلب مقسومًا على تكلفة حفظ الوحدة سنويًا. وافتراضاتها: استهلاك سنوي معروف وثابت، وتسليم فوري ومضمون، وسعر ثابت لا يعتمد على الكمية، ولا نفاد مخزون. وكل افتراض منها يسقط في الواقع، فتُستخدم النتيجة كنقطة بداية لا كرقم نهائي.'},
 {'type':'p','t':'ونقطة إعادة الطلب هي مستوى المخزون الذي عنده يُصدر أمر شراء جديد، وتساوي استهلاك مدة التوريد زائد مخزون الأمان. ومخزون الأمان هو الحماية ضد تقلب الاستهلاك أو تأخر التسليم، وحجمه قرار يوازن تكلفة الحفظ الإضافية بتكلفة النفاد. ويُصنّف المخزون بتصنيف ABC: أصناف قليلة عالية القيمة تستحق رقابة دقيقة وجردًا متكررًا، وأصناف كثيرة منخفضة القيمة تكفيها رقابة بسيطة.'},
 {'type':'h','t':'٣) الإنتاج في الوقت المحدد والكانبان'},
 {'type':'p','t':'الإنتاج في الوقت المحدد نظام سحب لا دفع: لا يُنتج شيء حتى يطلبه المرحلة التالية أو العميل، فينخفض المخزون بين المراحل وينكشف الخلل بسرعة. والكانبان هو الإشارة التي تحرك السحب: بطاقة أو حاوية تعود إلى المرحلة السابقة لتصرح بإنتاج دفعة صغيرة بديلة لما استُهلك. وشرطه العملي تقليل زمن إعداد الآلة، لأن دفعات صغيرة بإعداد طويل تعني وقتًا ميتًا كثيرًا.'},
 {'type':'p','t':'ومبادئ التصنيع الرشيق تتجاوز المخزون: إزالة الهدر في النقل والانتظار والحركة والتجاوز والتصحيح والإنتاج الزائد والمخزون، وتدفق منتظم، وجودة عند المصدر بدل الفحص في النهاية. والوفر الحقيقي في الرشيق ليس في شراء أرخص بل في تقصير زمن التدفق وتقليل المساحة والعيوب والمخزون العالق.'},
 {'type':'p','t':'وللنظام مخاطره: اعتماد على موردين قريبين ومنتظمين، وحساسية عالية لأي تعطل، وحاجة إلى تخطيط دقيق. لذلك يقترن الوقت المحدد في الواقع بمخزون أمان محسوب للمواد الحرجة، وبموردين بدلاء، لا بنفي المخزون كليًا.'},
 {'type':'h','t':'٤) نظرية القيود'},
 {'type':'p','t':'نظرية القيود تقول إن إنتاجية النظام يحددها أضيق حلقة فيه، وأن تحسين أي مورد غير القيد لا يزيد مخرجات النظام. والمقاييس الثلاثة: الإنتاجية وهي المبيعات ناقص المواد المباشرة، والمخزون وهو كل ما استُثمر لتحويل المواد إلى مبيعات، والمصروف التشغيلي وهو كل ما يُدفع لتشغيل النظام. والهدف زيادة الإنتاجية مع خفض المخزون والمصروف، وليس زيادة الإنتاج فحسب: الإنتاج الذي لا يُباع يزيد المخزون ولا يزيد الإنتاجية.'},
 {'type':'p','t':'وخطوات التركيز الخمس: تحديد القيد، واستغلاله بأقصى ما يمكن، وتوجيه بقية الموارد لخدمته، ورفع طاقته بالاستثمار، ثم العودة إلى الخطوة الأولى لأن القيد ينتقل. وأداة التطبيق هي الطبل والمخزن والحبل: الطبل هو جدول القيد الذي يضبط إيقاع المصنع، والمخزن هو مخزون حماية أمام القيد، والحبل هو الإشارة التي تربط الإفراج عن المواد بإيقاع القيد.'},
 {'type':'h','t':'٥) الصنع أو الشراء والتعهيد'},
 {'type':'p','t':'قرار الصنع أو الشراء يُبنى على التكاليف التي تتغير فعلًا بالقرار: التكاليف المتغيرة للوحدة، والتكاليف الثابتة القابلة للتجنب إذا توقف النشاط، والتكلفة الفرصية للطاقة أو الأصول التي ستُستخدم في بديل. والتكاليف الثابتة غير القابلة للتجنب لا تدخل المقارنة لأنها تُدفع في الحالتين. وخطأ شائع هو توزيع كل التكاليف الثابتة على الوحدة ثم مقارنة النتيجة بسعر المورد، فيظهر الشراء أرخص دائمًا وهو ليس كذلك.'},
 {'type':'p','t':'وإلى جانب الأرقام تُوزن الجودة والمرونة والسرعة والسرية والقدرة على الابتكار والمخاطرة. وقد يكون الشراء أعلى تكلفة بعشرين ألفًا لكنه يحرر طاقة لخط منتج أعلى ربحية، والتكلفة الفرصية لهذه الطاقة تُحسب صريحة.'},
 {'type':'h','t':'٦) علاقات الموردين وأثر السوط'},
 {'type':'p','t':'المورد الواحد يعطي حجمًا وسعرًا أفضل وتنسيقًا أسهل، لكنه يضاعف مخاطرة الانقطاع؛ وتعدد الموردين يوزع المخاطرة ويرفع التكلفة. والقرار يوازن أهمية المادة وحساسية الخط وتوافر البدائل. ويُقاس أداء المورد بمؤشرات: الالتزام بالمواعيد، ونسبة العيوب، وزمن التوريد، والمرونة، والسعر الإجمالي لا سعر الوحدة.'},
 {'type':'p','t':'وأثر السوط هو تضخم تقلبات الطلب كلما ابتعدنا عن العميل النهائي في اتجاه المورد: طلب عميل يتقلب قليلًا يظهر عند المصنع تقلبًا أكبر، وعند مورد المواد الخام أكبر بكثير، بسبب تكديس الطلبات وتأخير المعلومات وحجم الدفعات. والعلاج: مشاركة بيانات الطلب الفعلية، وتقصير مدة التوريد، وتقليل حجم الدفعات، وإدارة المخزون من قبل المورد حيث يرى الطلب الحقيقي.'},
]

s3 = [
 {'type':'p','t':'أثر سلسلة التوريد على القوائم يظهر في المخزون أولًا: قيمته، وتكوينه بين مواد وتحت التشغيل وتام، وتخفيضه إلى القيمة القابلة للتحقق عند التقادم أو هبوط الطلب. ونظام الوقت المحدد يخفض المخزون فيقل أثر هذا البند، لكنه يزيد حساسية تكلفة المبيعات لتقلبات الأسعار وأسعار الصرف لأن الشراء أقرب إلى الاستخدام.'},
 {'type':'p','t':'وفي ظل الأنظمة الرشيقة تُستخدم محاسبة التدفق المرتجع حيث لا تُسجل تكلفة تحت التشغيل، فتُحمّل التكاليف مباشرة على تكلفة المبيعات عند إتمام الإنتاج وتُسوّى الفروق دوريًا بالمخزون الفعلي. وهي ملائمة حيث المخزون ضئيل، وغير ملائمة حيث بقيت دفعات تحت التشغيل كبيرة.'},
 {'type':'p','t':'والإفصاح المطلوب عمليًا: سياسة تقييم المخزون وطريقة التكلفة، ومبلغ أي تخفيض مسجل، والمخزون المرهون كضمان، والالتزامات التعاقدية للشراء الآجل غير القابل للإلغاء، والاعتمادات على موردين رئيسيين إذا كانت جوهرية. والاعتماد على مورد واحد بنسبة عالية حقيقة يجب أن تُذكر لأنها مخاطرة لا يراها القارئ في الأرقام.'},
 {'type':'p','t':'وفي التطبيق الإداري، تُقاس سلسلة التوريد بمؤشرات قليلة معبرة: معدل دوران المخزون وأيامه، ونسبة الالتزام بالمواعيد، وزمن دورة الطلب إلى التسليم، ونسبة النفاد، وتكلفة الامتلاك الإجمالية كنسبة من المشتريات. ويُحذر من مؤشر واحد معزول: تحسين معدل الدوران وحده يخفض المخزون إلى حد يرفع النفاد ويخفض المبيعات، فيكون التحسين خسارة.'},
]

s4 = [
 {'type':'h','t':'المثال ١: كمية الطلب الاقتصادية'},
 {'type':'p','t':'استهلاك سنوي ١٨٬٠٠٠ وحدة، وتكلفة الطلب ٨٠ لكل أمر، وتكلفة حفظ الوحدة سنويًا ٢ من قيمة الوحدة.'},
 {'type':'calc','title':'الحساب','lines':[
   ['كمية الطلب الاقتصادية = الجذر التربيعي لـ (٢ × ١٨٬٠٠٠ × ٨٠ ÷ ٢)','١٬٢٠٠ وحدة'],
   ['عدد الأوامر في السنة = ١٨٬٠٠٠ ÷ ١٬٢٠٠','١٥ أمرًا'],
   ['تكلفة الطلب = ١٥ × ٨٠','١٬٢٠٠'],
   ['تكلفة الحفظ = (١٬٢٠٠ ÷ ٢) × ٢','١٬٢٠٠'],
   ['إجمالي التكلفة ذات الصلة','٢٬٤٠٠']]},
 {'type':'p','t':'لاحظ تساوي التكلفتين عند الكمية الاقتصادية؛ هذا ليس صدفة، بل شرط الحل الأمثل. ولو طلبت ٦٠٠ وحدة بدلًا من ١٬٢٠٠ لارتفعت تكلفة الطلب إلى ٢٬٤٠٠ وانخفضت تكلفة الحفظ إلى ٦٠٠، فصار الإجمالي ٣٬٠٠٠، أي ٦٠٠ أعلى.'},
 {'type':'h','t':'المثال ٢: نقطة إعادة الطلب ومخزون الأمان'},
 {'type':'p','t':'الاستهلاك اليومي ٥٠ وحدة، ومدة التوريد ٨ أيام، ومخزون الأمان ١٥٠ وحدة.'},
 {'type':'calc','title':'نقطة إعادة الطلب','lines':[
   ['استهلاك مدة التوريد = ٥٠ × ٨','٤٠٠ وحدة'],
   ['نقطة إعادة الطلب = ٤٠٠ + ١٥٠','٥٥٠ وحدة'],
   ['لو تأخر التسليم يومين: ٥٠ × ٢','١٠٠ تُغطى من مخزون الأمان']]},
 {'type':'p','t':'ومخزون الأمان يحمي من التقلب، لكنه ليس مجانيًا: ١٥٠ وحدة إضافية تُكلّف تكلفة حفظ سنوية كاملة. وإذا كان النفاد يعني توقف خط بمعدل خسارة عالية، فالحماية تستحق كلفتها؛ وإذا كان النفاد يعني تأجيل طلب يومًا، فلا.'},
 {'type':'h','t':'المثال ٣: نظرية القيود والترتيب بساعة القيد'},
 {'type':'p','t':'آلة القيد متاحة ٢٬٤٠٠ ساعة أسبوعيًا. المنتج أ يستغرق ساعتين من القيد وهامش مساهمته ٣٠. المنتج ب يستغرق نصف ساعة وهامش مساهمته ١٢.'},
 {'type':'calc','title':'الإنتاجية لكل ساعة قيد','lines':[
   ['المنتج أ: ٣٠ ÷ ٢','١٥ لكل ساعة قيد'],
   ['المنتج ب: ١٢ ÷ ٠٫٥','٢٤ لكل ساعة قيد'],
   ['كل الطاقة للمنتج ب: ٤٬٨٠٠ وحدة × ١٢','٥٧٬٦٠٠'],
   ['كل الطاقة للمنتج أ: ١٬٢٠٠ وحدة × ٣٠','٣٦٬٠٠٠'],
   ['الفرق لصالح ب','٢١٬٦٠٠']]},
 {'type':'p','t':'الهامش الأعلى للوحدة ليس هو المعيار: المنتج أ هامشه ٣٠ مقابل ١٢، ومع ذلك المنتج ب أفضل لأنه يستهلك ربع ساعة القيد. والدرس أن ترتيب المنتجات يتبع الإنتاجية لكل وحدة من المورد النادر، وهو القيد، لا الهامش لكل وحدة منتج.'},
 {'type':'h','t':'المثال ٤: الصنع أو الشراء'},
 {'type':'p','t':'تكلفة الصنع المتغيرة ١٨ للوحدة، والتكاليف الثابتة القابلة للتجنب ١٢٠٬٠٠٠، وسعر الشراء ٢٤ للوحدة.'},
 {'type':'calc','title':'عند حجم ٢٥٬٠٠٠ وحدة','lines':[
   ['الصنع: ٢٥٬٠٠٠ × ١٨ + ١٢٠٬٠٠٠','٥٧٠٬٠٠٠'],
   ['الشراء: ٢٥٬٠٠٠ × ٢٤','٦٠٠٬٠٠٠'],
   ['الصنع أفضل بمقدار','٣٠٬٠٠٠']]},
 {'type':'calc','title':'عند حجم ١٥٬٠٠٠ وحدة','lines':[
   ['الصنع: ١٥٬٠٠٠ × ١٨ + ١٢٠٬٠٠٠','٣٩٠٬٠٠٠'],
   ['الشراء: ١٥٬٠٠٠ × ٢٤','٣٦٠٬٠٠٠'],
   ['الشراء أفضل بمقدار','٣٠٬٠٠٠']]},
 {'type':'p','t':'نقطة التعادل بين البديلين هي الحجم الذي يتساوى عنده الاثنان: ٢٤ س − ١٨ س = ١٢٠٬٠٠٠، أي ٢٠٬٠٠٠ وحدة. فوق هذا الحجم تُصنّع، وتحته تُشترى. وهذا هو شكل القرار الصحيح: رقم فاصل واضح لا حكم مطلق.'},
]

s5 = [
 {'type':'ul','items':[
  'سعر الشراء ليس التكلفة؛ المقارنة بتكلفة الامتلاك الإجمالية.',
  'كمية الطلب الاقتصادية = جذر (٢ × الاستهلاك السنوي × تكلفة الطلب ÷ تكلفة حفظ الوحدة).',
  'عند الكمية الاقتصادية تتساوى تكلفة الطلب وتكلفة الحفظ.',
  'نقطة إعادة الطلب = استهلاك مدة التوريد + مخزون الأمان.',
  'الوقت المحدد نظام سحب، والكانبان إشارته، وتقصير الإعداد شرطه.',
  'الإنتاجية في نظرية القيود هي المبيعات ناقص المواد المباشرة.',
  'الترتيب يتبع الإنتاجية لكل ساعة قيد لا الهامش لكل وحدة.',
  'الصنع أو الشراء يقارن التكاليف المتغيرة والتكاليف الثابتة القابلة للتجنب والتكلفة الفرصية.',
  'التكاليف الثابتة غير القابلة للتجنب لا تدخل قرار الصنع أو الشراء.',
  'أثر السوط: تقلب الطلب يتضخم كلما ابتعدنا عن العميل النهائي.'],
 },
 {'type':'note','t':'خطأ شائع: توزيع كل التكاليف الثابتة على الوحدة ثم مقارنة التكلفة الكاملة بسعر المورد. النتيجة أن الشراء يبدو أرخص دائمًا، وتُتخذ قرارات تتجاهل أن الثابت يُدفع في الحالتين. الصواب: التكاليف القابلة للتجنب فقط، مع التكلفة الفرصية للطاقة المحررة.'},
 {'type':'note','t':'خطأ شائع آخر: اعتبار زيادة الإنتاج زيادة في الإنتاجية. الإنتاج غير المبيع يزيد المخزون ولا يزيد الإنتاجية في نظرية القيود، وقد يخفي المشكلة بدل حلها.'},
]

ar['summary'] = [
 {'type':'ul','items':[
  'سلسلة التوريد تشمل المورد والنقل والمخزون والإنتاج والتوزيع والعميل.',
  'تكلفة الامتلاك الإجمالية تجمع السعر والنقل والجودة والحفظ والنفاد وإدارة المورد.',
  'كمية الطلب الاقتصادية توازن تكلفة الطلب وتكلفة الحفظ.',
  'نقطة إعادة الطلب تغطي مدة التوريد زائد مخزون الأمان.',
  'تصنيف ABC يوجه الرقابة إلى الأصناف عالية القيمة.',
  'الوقت المحدد والكانبان يخفضان المخزون العالق ويكشفان الخلل بسرعة.',
  'نظرية القيود: القيد يحدد إنتاجية النظام، والترتيب بساعة القيد.',
  'الصنع أو الشراء يقارن التكاليف القابلة للتجنب والتكلفة الفرصية.',
  'أثر السوط يُعالج بمشاركة الطلب الحقيقي وتقصير مدة التوريد.'],
 },
 {'type':'p','t':'الخلاصة: قارن بتكلفة الامتلاك الإجمالية، ووازن المخزون بالنفاد لا بالصفر، ورتّب المنتجات بساعة القيد، واحسب في قرار الصنع أو الشراء ما يتغير فعلًا مع القرار فقط.'},
]

ar['formulas'] = [
 {'n':'كمية الطلب الاقتصادية','f':'الجذر التربيعي لـ (٢ × الاستهلاك السنوي × تكلفة الطلب ÷ تكلفة حفظ الوحدة)','note':'تساوي التكلفتين عندها'},
 {'n':'عدد الأوامر','f':'الاستهلاك السنوي ÷ كمية الطلب','note':'تكلفة الطلب = العدد × تكلفة الأمر'},
 {'n':'متوسط المخزون','f':'كمية الطلب ÷ ٢','note':'تكلفة الحفظ = المتوسط × تكلفة الوحدة'},
 {'n':'نقطة إعادة الطلب','f':'الاستهلاك اليومي × مدة التوريد + مخزون الأمان','note':'بوحدات'},
 {'n':'مخزون الأمان','f':'استهلاك أعلى من المتوقع خلال مدة التوريد','note':'قرار يوازن الحفظ بالنفاد'},
 {'n':'معدل دوران المخزون','f':'تكلفة المبيعات ÷ متوسط المخزون','note':'الأيام = ٣٦٥ ÷ المعدل'},
 {'n':'الإنتاجية (نظرية القيود)','f':'المبيعات − المواد المباشرة','note':'لا تُحسب الإنتاج غير المبيع'},
 {'n':'الإنتاجية لكل ساعة قيد','f':'هامش المساهمة للوحدة ÷ ساعات القيد للوحدة','note':'أساس ترتيب المنتجات'},
 {'n':'نقطة التعادل صنع/شراء','f':'التكاليف الثابتة القابلة للتجنب ÷ (سعر الشراء − التكلفة المتغيرة)','note':'فوقها يُصنّع'},
 {'n':'تكلفة الامتلاك الإجمالية','f':'السعر + النقل + الجودة + الطلب + الحفظ + النفاد + إدارة المورد','note':'لكل وحدة أو للعقد'},
]

ar['mcq'] = [
 {'q':'استهلاك سنوي ١٨٬٠٠٠ وحدة، تكلفة الطلب ٨٠، تكلفة حفظ الوحدة ٢ سنويًا. ما كمية الطلب الاقتصادية؟','opts':['١٬٢٠٠ وحدة','٦٠٠ وحدة','١٬٨٠٠ وحدة','٢٬٤٠٠ وحدة'],'a':0,'why':'جذر (٢ × ١٨٬٠٠٠ × ٨٠ ÷ ٢) = جذر ١٬٤٤٠٬٠٠٠ = ١٬٢٠٠ وحدة.'},
 {'q':'استهلاك يومي ٥٠ وحدة، مدة التوريد ٨ أيام، مخزون الأمان ١٥٠. ما نقطة إعادة الطلب؟','opts':['٥٥٠ وحدة','٤٠٠ وحدة','٦٥٠ وحدة','٢٥٠ وحدة'],'a':0,'why':'٥٠ × ٨ = ٤٠٠، زائد ١٥٠ مخزون أمان = ٥٥٠.'},
 {'q':'منتج يستهلك ساعتين من القيد وهامش مساهمته ٣٠، وآخر يستهلك نصف ساعة وهامشه ١٢. أي المنتجين يُقدّم؟','opts':['الثاني لأن إنتاجيته لكل ساعة قيد ٢٤ مقابل ١٥','الأول لأن هامشه للوحدة أعلى','متساويان','لا يمكن التحديد'],'a':0,'why':'الترتيب يتبع الهامش لكل ساعة قيد: ٣٠ ÷ ٢ = ١٥، و١٢ ÷ ٠٫٥ = ٢٤.'},
 {'q':'في نظرية القيود، ما الإنتاجية؟','opts':['المبيعات ناقص المواد المباشرة','إجمالي الإنتاج بغض النظر عن البيع','الربح الصافي','الطاقة المتاحة'],'a':0,'why':'الإنتاجية تُقاس بما يُباع، والإنتاج غير المبيع يزيد المخزون لا الإنتاجية.'},
 {'q':'تكلفة متغيرة ١٨، ثابتة قابلة للتجنب ١٢٠٬٠٠٠، سعر الشراء ٢٤، والحجم ٢٥٬٠٠٠ وحدة. ما الأفضل؟','opts':['الصنع بفرق ٣٠٬٠٠٠','الشراء بفرق ٣٠٬٠٠٠','متساويان','الشراء بفرق ١٥٠٬٠٠٠'],'a':0,'why':'الصنع ٥٧٠٬٠٠٠ والشراء ٦٠٠٬٠٠٠، فالصنع أفضل بـ٣٠٬٠٠٠.'},
 {'q':'أي تكلفة لا تدخل في مقارنة الصنع أو الشراء؟','opts':['الثابتة غير القابلة للتجنب','المتغيرة للوحدة','التكلفة الفرصية للطاقة','الثابتة القابلة للتجنب'],'a':0,'why':'الثابتة غير القابلة للتجنب تُدفع في الحالتين فلا تتغير بالقرار.'},
 {'q':'ما شرط نجاح دفعات الإنتاج الصغيرة في نظام الوقت المحدد؟','opts':['تقصير زمن إعداد الآلة','زيادة مخزون المواد الخام','تعدد الموردين','رفع حجم الدفعة الاقتصادية'],'a':0,'why':'بدون تقصير الإعداد تصبح الدفعات الصغيرة وقتًا ميتًا كثيرًا.'},
 {'q':'ما أثر السوط؟','opts':['تضخم تقلب الطلب كلما ابتعدنا عن العميل النهائي','انخفاض التكاليف مع زيادة المخزون','ثبات الطلب عبر السلسلة','زيادة دقة التنبؤ عند المورد'],'a':0,'why':'تأخير المعلومات وتكديس الطلبات وحجم الدفعات تضخم التقلب في اتجاه المورد.'},
]

ar['essay'] = [
 {'q':'اشرح مكونات تكلفة الامتلاك الإجمالية ولماذا لا يكفي سعر الشراء في مقارنة الموردين.','a':[
   'المكونات: السعر، والنقل والرسوم، وتكلفة الجودة والفحص والعيوب، وتكلفة الطلب، وتكلفة الحفظ، وتكلفة النفاد، وتكلفة إدارة المورد، وتكلفة التخلص من البواقي.',
   'سعر الشراء يقيس الفاتورة فقط، ولا يرى ما يفرضه المورد من مخزون وفحص وتأخير وتعطل.',
   'المورد الأرخص سعرًا قد يكون الأغلى إجمالًا إذا ارتفعت عيوبه أو تأخر تسليمه فرفع مخزون الأمان وتكلفة النفاد.',
   'المقارنة السليمة تجمع التكاليف على أساس سنوي أو لكل وحدة مكافئة، وتُكتب الافتراضات صريحة.']},
 {'q':'اشرح نظرية القيود وخطوات التركيز الخمس، وكيف يُرتّب المنتجات عند وجود قيد.','a':[
   'النظام تحدده أضيق حلقة، وتحسين غير القيد لا يزيد المخرجات.',
   'المقاييس: الإنتاجية = المبيعات − المواد المباشرة، والمخزون، والمصروف التشغيلي.',
   'الخطوات: تحديد القيد، واستغلاله كاملًا، وتوجيه الباقي لخدمته، ورفع طاقته، ثم إعادة التحديد لأن القيد ينتقل.',
   'الترتيب يتبع هامش المساهمة لكل ساعة قيد لا لكل وحدة، كما في المثال: ٢٤ مقابل ١٥.']},
 {'q':'كيف يوازن قرار الصنع أو الشراء بين الأرقام والعوامل غير الرقمية؟','a':[
   'الأرقام: التكاليف المتغيرة، والثابتة القابلة للتجنب، والتكلفة الفرصية للطاقة أو الأصول، ونقطة التعادل بين البديلين.',
   'العوامل غير الرقمية: الجودة، والمرونة، وسرعة الاستجابة، والسرية، والقدرة على الابتكار، ومخاطرة الاعتماد على طرف واحد.',
   'قد يكون الشراء أعلى تكلفة ظاهرة لكنه يحرر طاقة لمنتج أعلى ربحية، فتُحسب التكلفة الفرصية صريحة في المقارنة.',
   'القرار يُراجع عند تغير الحجم أو السعر أو الطاقة، لأن نقطة التعادل تتحرك معها.']},
]

en = {}
en['title'] = 'Supply Chain Management'
en['sub'] = 'Part 1 · Section D — total cost of ownership, economic order quantity and reorder point, just-in-time and kanban, the theory of constraints and constraint hours, and make-or-buy decisions, with worked numeric examples.'

en['tree'] = [
 {'t':'The chain as a cost','kids':['From supplier to customer, not just the plant','Purchase price is not the cost','Total cost of ownership is the right comparison']},
 {'t':'Inventory management','kids':['EOQ balances ordering against holding','Reorder point = lead-time demand + safety stock','ABC classification directs effort']},
 {'t':'Just-in-time','kids':['Pull, not push','Kanban signals replenishment','Setup reduction enables small lots']},
 {'t':'Theory of constraints','kids':['Throughput is what the system sells','The constraint sets total output','Throughput per constraint hour ranks products']},
 {'t':'Make or buy','kids':['Only avoidable costs count','Opportunity cost of released capacity','Quality, flexibility and risk sit outside the numbers']},
]

e1 = [
 {'type':'p','t':'A supply chain is the full path a product travels: supplier, transport, inventory, production, storage, distribution and customer. Managing it means managing the decisions that set the cost of that path: how much to order, from which supplier, where to hold inventory, and whether to make or buy. That cost is often larger than production cost itself, and less visible in the reports.'},
 {'type':'p','t':'The idea this chapter rests on: the purchase price is not the cost. The supplier with the lowest price may be the most expensive once freight, inspection, defects, late delivery and the inventory it forces on you are added. Alternatives are therefore compared on total cost of ownership, the sum the company actually pays across the life of the purchase, not on the invoice alone.'},
 {'type':'p','t':'At the same time, cutting purchase cost cannot become an absolute goal. Driving inventory to zero exposes the line to a stop at the first supplier hiccup, and cutting suppliers to one trades volume savings for a full interruption risk. A sound decision balances cost against risk and states that balance explicitly instead of leaving it implicit.'},
 {'type':'note','t':'The governing rule: every supply chain decision is compared on total cost of ownership, not purchase price, and every saving is measured against the risk accepted for it. A saving whose risk is unstated is not a calculated saving.'},
]

e2 = [
 {'type':'h','t':'1) Total cost of ownership'},
 {'type':'p','t':'Total cost of ownership adds purchase price, freight and duties, quality cost (inspection, defects, returns), ordering cost, holding cost (capital, insurance, storage, obsolescence, shrinkage), stockout cost (downtime, lost sales, lost customers), supplier management cost, and disposal cost at end of life. It is the basis for comparing supplier bids to specification and for the make-or-buy decision.'},
 {'type':'p','t':'Holding cost is usually estimated as a percentage of inventory value per year and covers capital tied up, storage, insurance and obsolescence. Ordering cost covers raising the purchase order, receiving, inspection and handling. The two move in opposite directions: a large order lowers ordering cost and raises holding cost, a small order the reverse, and the economic order quantity is the balance point.'},
 {'type':'h','t':'2) Economic order quantity and reorder point'},
 {'type':'p','t':'The economic order quantity is the order size that minimises the sum of ordering and holding cost, derived as the square root of twice annual demand times ordering cost, divided by annual holding cost per unit. Its assumptions: known and constant annual demand, immediate and certain delivery, a price independent of quantity, and no stockouts. Every assumption fails in practice, so the result is a starting point rather than a final number.'},
 {'type':'p','t':'The reorder point is the inventory level at which a new order is placed, and equals lead-time demand plus safety stock. Safety stock protects against demand swings or late delivery, and its size is a decision balancing extra holding cost against stockout cost. Inventory is classified by ABC: a few high-value items get tight control and frequent counting, while many low-value items get simple control.'},
 {'type':'h','t':'3) Just-in-time and kanban'},
 {'type':'p','t':'Just-in-time is a pull system: nothing is produced until the next stage or the customer asks for it, so work-in-process falls and problems surface quickly. Kanban is the signal that drives the pull: a card or container returns to the previous stage to authorise a small replacement lot for what was consumed. Its practical precondition is short setup time, because small lots with long setups mean large amounts of idle time.'},
 {'type':'p','t':'Lean principles go beyond inventory: remove waste in transport, waiting, motion, overprocessing, correction, overproduction and inventory; keep a steady flow; and build quality at the source instead of inspecting at the end. The real saving in lean is not cheaper buying but shorter flow time, less floor space, fewer defects and less tied-up inventory.'},
 {'type':'p','t':'The system carries risks: dependence on nearby, reliable suppliers, high sensitivity to any disruption, and a need for precise planning. In practice just-in-time is paired with calculated safety stock for critical materials and with backup suppliers, not with a blanket denial of inventory.'},
 {'type':'h','t':'4) Theory of constraints'},
 {'type':'p','t':'The theory of constraints holds that a system\'s output is set by its narrowest link, and that improving any resource other than the constraint does not raise output. Its three measures: throughput, which is sales minus direct materials; inventory, which is everything invested to turn materials into sales; and operating expense, which is everything paid to run the system. The goal is more throughput with less inventory and expense, not more production: production that is not sold raises inventory and does not raise throughput.'},
 {'type':'p','t':'The five focusing steps: identify the constraint, exploit it fully, subordinate everything else to it, elevate its capacity by investment, then start again because the constraint moves. The application tool is drum-buffer-rope: the drum is the constraint schedule that sets the plant\'s beat, the buffer protects the constraint, and the rope ties material release to the constraint\'s beat.'},
 {'type':'h','t':'5) Make or buy and outsourcing'},
 {'type':'p','t':'A make-or-buy decision rests on the costs that actually change with the decision: variable cost per unit, fixed costs avoidable if the activity stops, and the opportunity cost of capacity or assets that would be used for an alternative. Unavoidable fixed costs are excluded because they are paid either way. A common error is to allocate all fixed cost to the unit and compare the result with the supplier\'s price, which makes buying always look cheaper when it is not.'},
 {'type':'p','t':'Beyond the numbers, quality, flexibility, speed, confidentiality, innovation capability and risk are weighed. Buying may cost twenty thousand more yet free capacity for a more profitable product line, and the opportunity cost of that capacity is counted explicitly.'},
 {'type':'h','t':'6) Supplier relationships and the bullwhip effect'},
 {'type':'p','t':'A single supplier gives volume, price and easier coordination but multiplies interruption risk; multiple suppliers spread risk and raise cost. The decision balances the material\'s criticality, the line\'s sensitivity and the availability of alternatives. Supplier performance is measured on on-time delivery, defect rate, lead time, flexibility and total price rather than unit price.'},
 {'type':'p','t':'The bullwhip effect is the amplification of demand variation as we move away from the end customer toward the supplier: a small swing in customer demand appears larger at the plant and much larger at the raw material supplier, because of order batching, information delay and lot sizing. The remedies: share actual demand data, shorten lead time, reduce lot size, and let the supplier manage inventory where it can see real demand.'},
]

e3 = [
 {'type':'p','t':'The supply chain reaches the statements first through inventory: its value, its split between materials, work in process and finished goods, and any write-down to net realisable value on obsolescence or falling demand. Just-in-time lowers inventory and so lowers this line\'s sensitivity, but it makes cost of sales more sensitive to price and currency movements because purchase sits closer to use.'},
 {'type':'p','t':'Under lean systems, backflush costing is used where little work in process is recorded: costs go straight to cost of sales as production completes, and differences are reconciled to physical inventory periodically. It suits a plant where work in process is immaterial and does not suit one where large lots remain in process.'},
 {'type':'p','t':'The disclosure expected in practice: the inventory valuation policy and cost formula, the amount of any write-down, inventory pledged as security, non-cancellable purchase commitments, and dependence on major suppliers where material. Dependence on a single supplier at a high share is a fact that must be stated, because the reader cannot see that risk in the numbers.'},
 {'type':'p','t':'In management use, the chain is measured with a few telling indicators: inventory turnover and days, on-time delivery rate, order-to-delivery cycle time, stockout rate, and total cost of ownership as a share of spend. One indicator alone misleads: raising turnover alone can cut inventory to the point of raising stockouts and losing sales, so the improvement becomes a loss.'},
]

e4 = [
 {'type':'h','t':'Example 1: economic order quantity'},
 {'type':'p','t':'Annual demand is 18,000 units, ordering cost 80 per order, and annual holding cost 2 per unit.'},
 {'type':'calc','title':'The calculation','lines':[
   ['EOQ = square root of (2 × 18,000 × 80 ÷ 2)','1,200 units'],
   ['Orders per year = 18,000 ÷ 1,200','15 orders'],
   ['Ordering cost = 15 × 80','1,200'],
   ['Holding cost = (1,200 ÷ 2) × 2','1,200'],
   ['Total relevant cost','2,400']]},
 {'type':'p','t':'The two costs are equal at the economic quantity. That is not a coincidence but the condition of the optimum. Ordering 600 instead would raise ordering cost to 2,400 and lower holding cost to 600, for a total of 3,000, which is 600 worse.'},
 {'type':'h','t':'Example 2: reorder point and safety stock'},
 {'type':'p','t':'Daily demand is 50 units, lead time 8 days, and safety stock 150 units.'},
 {'type':'calc','title':'Reorder point','lines':[
   ['Lead-time demand = 50 × 8','400 units'],
   ['Reorder point = 400 + 150','550 units'],
   ['If delivery is two days late: 50 × 2','100 covered from safety stock']]},
 {'type':'p','t':'Safety stock protects against variation but is not free: 150 extra units carry a full year of holding cost. If a stockout means stopping a line at a high loss rate, the protection earns its cost; if it means delaying an order by a day, it does not.'},
 {'type':'h','t':'Example 3: theory of constraints and constraint-hour ranking'},
 {'type':'p','t':'The constraint machine has 2,400 hours a week. Product A takes two constraint hours and has a contribution margin of 30. Product B takes half an hour and has a margin of 12.'},
 {'type':'calc','title':'Throughput per constraint hour','lines':[
   ['Product A: 30 ÷ 2','15 per constraint hour'],
   ['Product B: 12 ÷ 0.5','24 per constraint hour'],
   ['All capacity to B: 4,800 units × 12','57,600'],
   ['All capacity to A: 1,200 units × 30','36,000'],
   ['Difference in favour of B','21,600']]},
 {'type':'p','t':'The higher unit margin is not the criterion: A has 30 against 12, yet B is better because it uses a quarter of a constraint hour. The lesson is that product ranking follows throughput per unit of the scarce resource, the constraint, not margin per unit.'},
 {'type':'h','t':'Example 4: make or buy'},
 {'type':'p','t':'Variable make cost is 18 per unit, avoidable fixed cost 120,000, and the buy price 24 per unit.'},
 {'type':'calc','title':'At 25,000 units','lines':[
   ['Make: 25,000 × 18 + 120,000','570,000'],
   ['Buy: 25,000 × 24','600,000'],
   ['Make is better by','30,000']]},
 {'type':'calc','title':'At 15,000 units','lines':[
   ['Make: 15,000 × 18 + 120,000','390,000'],
   ['Buy: 15,000 × 24','360,000'],
   ['Buy is better by','30,000']]},
 {'type':'p','t':'The indifference point is the volume where the two are equal: 24x − 18x = 120,000, so x = 20,000 units. Above it, make; below it, buy. That is the shape of the right decision: a clear cut-off number, not an absolute judgement.'},
]

e5 = [
 {'type':'ul','items':[
  'Purchase price is not cost; compare on total cost of ownership.',
  'EOQ = square root of (2 × annual demand × ordering cost ÷ holding cost per unit).',
  'At the economic quantity, ordering cost equals holding cost.',
  'Reorder point = lead-time demand + safety stock.',
  'Just-in-time is a pull system, kanban is its signal, setup reduction is its precondition.',
  'Throughput under the theory of constraints is sales minus direct materials.',
  'Rank products by throughput per constraint hour, not by unit margin.',
  'Make or buy compares variable cost, avoidable fixed cost and opportunity cost.',
  'Unavoidable fixed cost is excluded from the make-or-buy comparison.',
  'Bullwhip effect: demand variation amplifies as we move away from the end customer.'],
 },
 {'type':'note','t':'Common mistake: allocating all fixed cost to the unit and comparing full cost with the supplier\'s price. Buying then always looks cheaper, and decisions ignore that the fixed cost is paid either way. Correct: only avoidable cost, plus the opportunity cost of released capacity.'},
 {'type':'note','t':'Another common mistake: treating higher production as higher throughput. Output that is not sold raises inventory and does not raise throughput under the theory of constraints, and it can hide the problem instead of solving it.'},
]

en['summary'] = [
 {'type':'ul','items':[
  'A supply chain covers supplier, transport, inventory, production, distribution and customer.',
  'Total cost of ownership adds price, freight, quality, holding, stockout and supplier management.',
  'EOQ balances ordering cost against holding cost.',
  'The reorder point covers lead-time demand plus safety stock.',
  'ABC classification directs control effort to high-value items.',
  'Just-in-time and kanban cut tied-up inventory and expose problems quickly.',
  'Theory of constraints: the constraint sets output, and ranking follows constraint hours.',
  'Make or buy compares avoidable costs and opportunity cost.',
  'The bullwhip effect is treated by sharing real demand and shortening lead time.'],
 },
 {'type':'p','t':'The conclusion: compare on total cost of ownership, balance inventory against stockout rather than against zero, rank products by constraint hour, and count in a make-or-buy decision only what changes with it.'},
]

en['formulas'] = [
 {'n':'Economic order quantity','f':'Square root of (2 × annual demand × ordering cost ÷ holding cost per unit)','note':'Costs are equal there'},
 {'n':'Number of orders','f':'Annual demand ÷ order quantity','note':'Ordering cost = orders × cost per order'},
 {'n':'Average inventory','f':'Order quantity ÷ 2','note':'Holding cost = average × cost per unit'},
 {'n':'Reorder point','f':'Daily demand × lead time + safety stock','note':'In units'},
 {'n':'Safety stock','f':'Demand above expectation over the lead time','note':'Balances holding against stockout'},
 {'n':'Inventory turnover','f':'Cost of sales ÷ average inventory','note':'Days = 365 ÷ turnover'},
 {'n':'Throughput (TOC)','f':'Sales − direct materials','note':'Unsold output is not throughput'},
 {'n':'Throughput per constraint hour','f':'Contribution per unit ÷ constraint hours per unit','note':'Ranking basis'},
 {'n':'Make-or-buy indifference point','f':'Avoidable fixed cost ÷ (buy price − variable make cost)','note':'Above it, make'},
 {'n':'Total cost of ownership','f':'Price + freight + quality + ordering + holding + stockout + supplier management','note':'Per unit or per contract'},
]

en['mcq'] = [
 {'q':'Annual demand 18,000 units, ordering cost 80, holding cost 2 per unit per year. What is the economic order quantity?','opts':['1,200 units','600 units','1,800 units','2,400 units'],'a':0,'why':'Square root of (2 × 18,000 × 80 ÷ 2) = square root of 1,440,000 = 1,200 units.'},
 {'q':'Daily demand 50 units, lead time 8 days, safety stock 150 units. What is the reorder point?','opts':['550 units','400 units','650 units','250 units'],'a':0,'why':'50 × 8 = 400, plus 150 safety stock = 550.'},
 {'q':'One product uses two constraint hours with a contribution of 30; another uses half an hour with a contribution of 12. Which is preferred?','opts':['The second, at 24 per constraint hour against 15','The first, because its unit margin is higher','They are equal','It cannot be determined'],'a':0,'why':'Rank by margin per constraint hour: 30 ÷ 2 = 15 and 12 ÷ 0.5 = 24.'},
 {'q':'Under the theory of constraints, what is throughput?','opts':['Sales minus direct materials','Total output regardless of sale','Net profit','Available capacity'],'a':0,'why':'Throughput is measured by what is sold; unsold output raises inventory, not throughput.'},
 {'q':'Variable cost 18, avoidable fixed cost 120,000, buy price 24, volume 25,000 units. Which is better?','opts':['Make, by 30,000','Buy, by 30,000','Equal','Buy, by 150,000'],'a':0,'why':'Make is 570,000 and buy is 600,000, so make is better by 30,000.'},
 {'q':'Which cost is excluded from a make-or-buy comparison?','opts':['Unavoidable fixed cost','Variable cost per unit','Opportunity cost of capacity','Avoidable fixed cost'],'a':0,'why':'Unavoidable fixed cost is paid either way, so it does not change with the decision.'},
 {'q':'What is the precondition for small production lots under just-in-time?','opts':['Short machine setup time','Higher raw material inventory','More suppliers','A larger economic lot size'],'a':0,'why':'Without setup reduction, small lots produce large amounts of idle time.'},
 {'q':'What is the bullwhip effect?','opts':['Amplification of demand variation as we move away from the end customer','Lower costs as inventory rises','Stable demand across the chain','Better forecast accuracy at the supplier'],'a':0,'why':'Information delay, order batching and lot sizing amplify variation upstream.'},
]

en['essay'] = [
 {'q':'Explain the components of total cost of ownership and why purchase price alone cannot compare suppliers.','a':[
   'Components: price, freight and duties, quality and inspection and defects, ordering cost, holding cost, stockout cost, supplier management cost, disposal cost.',
   'Purchase price measures the invoice only and does not see the inventory, inspection, delay and disruption a supplier imposes.',
   'The lowest-price supplier may be the most expensive overall if defects or late delivery raise safety stock and stockout cost.',
   'A sound comparison accumulates costs annually or per equivalent unit and states its assumptions explicitly.']},
 {'q':'Explain the theory of constraints and its five focusing steps, and how products are ranked when a constraint exists.','a':[
   'A system is limited by its narrowest link, and improving a non-constraint does not raise output.',
   'Measures: throughput = sales − direct materials, inventory, and operating expense.',
   'Steps: identify the constraint, exploit it, subordinate everything else, elevate it, then repeat because the constraint moves.',
   'Ranking follows contribution per constraint hour, not per unit: 24 against 15 in the example.']},
 {'q':'How does a make-or-buy decision balance the numbers with non-financial factors?','a':[
   'Numbers: variable cost, avoidable fixed cost, opportunity cost of capacity or assets, and the indifference volume.',
   'Non-financial factors: quality, flexibility, speed of response, confidentiality, innovation capability, and single-source risk.',
   'Buying may cost more on paper yet release capacity for a more profitable line, so opportunity cost is counted explicitly.',
   'The decision is revisited when volume, price or capacity changes, because the indifference point moves with them.']},
]

data = {
 'slug':'p1-15',
 'crumb_ar':'الجزء الأول · القسم د · الموضوع ١٥',
 'crumb_en':'Part 1 · Section D · Topic 15',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p1-15.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
