# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'أساليب تحليل الاستثمار: NPV وIRR وفترة الاسترداد'
ar['sub'] = 'الجزء الثاني · القسم هـ — صافي القيمة الحالية، ومعدل العائد الداخلي، وفترة الاسترداد، ومؤشر الربحية، ومعدل العائد المحاسبي، والتناقض بين الطرق، وتحليل الحساسية، مع أمثلة رقمية محلولة خطوة بخطوة.'

ar['tree'] = [
 {'t':'الخصم','kids':[
   'نقد اليوم أغلى من نقد الغد','المعدل يعكس المخاطرة والزمن',
   'كل الطرق الجيدة تخصم']},
 {'t':'صافي القيمة الحالية','kids':[
   'القيمة المضافة بالريال','قاعدة القبول: أكبر من صفر',
   'هو الحاكم عند التعارض']},
 {'t':'معدل العائد الداخلي','kids':[
   'المعدل الذي يجعل الصافي صفرًا','قارنه بتكلفة رأس المال',
   'قد يتعدد أو يضلّل']},
 {'t':'الاسترداد والربحية','kids':[
   'سرعة استرجاع النقد','يتجاهل ما بعد الاسترداد',
   'المؤشر يقيس العائد على الاستثمار']},
 {'t':'التعارض والحساسية','kids':[
   'الحجم مقابل النسبة','الفرق التزايدي يحسم',
   'الحساسية تكشف الافتراض الحاكم']},
]

s1 = [
 {'type':'p','t':'الطرق الأربع التي تُقاس بها المشروعات ليست بدائل متساوية. صافي القيمة الحالية يقول كم ريالًا تضيفه المشروعة إلى قيمة المنشأة اليوم، ومعدل العائد الداخلي يقول بأي نسبة يعيد المشروع استثماره، وفترة الاسترداد تقول كم يبقى النقد محتجزًا قبل أن يعود، ومؤشر الربحية يقول كم يعيد كل ريال مستثمر. وكل واحد يجيب سؤالًا مختلفًا، وواحد منها فقط يحكم عند التعارض.'},
 {'type':'p','t':'والفكرة التي يقوم عليها الفصل: المال له ثمن زمني، وأي مقارنة بين مبالغ في تواريخ مختلفة بلا خصم هي مقارنة غير صحيحة. والطرق التي لا تخصم، كفترة الاسترداد ومعدل العائد المحاسبي، تُستخدم كأدوات مساعدة لا كأساس قرار، لأنها تتجاهل ما يحدث بعد نقطة القياس أو تتجاهل قيمة الزمن أصلًا.'},
 {'type':'p','t':'والخطأ الأشهر هو اعتبار معدل العائد الداخلي بديلًا مساويًا لصافي القيمة الحالية. الاثنان يتفقان في المشروعات المستقلة العادية، ويختلفان في المشروعات المتنافية أو ذات التدفقات غير العادية. وحين يختلفان فالحكم لصافي القيمة الحالية، لأنه يقيس القيمة المضافة بالريال وهي ما يهم المالك.'},
 {'type':'note','t':'القاعدة الحاكمة: صافي القيمة الحالية أكبر من صفر يعني أن المشروع يزيد قيمة المنشأة بعد تغطية تكلفة رأس المال. وكل طريقة أخرى تُقرأ على أنها إشارة مساعدة، لا على أنها حكم بديل، وحين تتعارض مع الصافي فهي التي تُخطئ لا هو.'},
]

s2 = [
 {'type':'h','t':'١) الخصم ومعنى المعدل'},
 {'type':'p','t':'الخصم هو تحويل مبلغ مستقبلي إلى قيمته اليوم بقسمته على (١ + المعدل) مرفوعًا لعدد الفترات. والمعدل المستخدم هو تكلفة رأس المال، أي أقل عائد يطلبه مقدمو المال: المقرضون بفائدة، والمالكون بعائد على حقوق الملكية. واستخدام معدل منخفض يبالغ في قبول المشروعات، واستخدام معدل مرتفع يرفض مشروعات جيدة.'},
 {'type':'p','t':'والمعدل يجب أن يعكس مخاطرة المشروع لا مخاطرة الشركة ككل، فمشروع في سوق جديد أعلى مخاطرة من توسّع في سوق قائم، ويجب أن يُخصم بمعدل أعلى. واستخدام معدل واحد لكل المشروعات يُنتج انحيازًا: تُقبل المشروعات عالية المخاطرة لأن معدلها الحقيقي أعلى، وتُرفض المنخفضة لأن معدلها الحقيقي أقل.'},
 {'type':'h','t':'٢) صافي القيمة الحالية'},
 {'type':'p','t':'صافي القيمة الحالية = مجموع التدفقات المخصومة ناقص الاستثمار الابتدائي. وقاعدة القرار: اقبل إذا كان أكبر من صفر، وارفض إذا كان أقل، وعند المفاضلة بين مشروعين متنافيين اختر الأعلى صافيًا. وهو الأسلوب الأفضل لأنه يقيس القيمة المضافة بمقياس واحد قابل للجمع، ويصلح مع أي نمط من التدفقات.'},
 {'type':'p','t':'وأهم ما يميزه أنه قابل للجمع: صافي القيمة الحالية لمشروعين معًا يساوي مجموعهما منفردين. وهذا يجعل بناء المحفظة الرأسمالية ممكنًا، بخلاف معدل العائد الداخلي الذي لا يُجمع ولا يُوزَّن بطريقة صحيحة. والجمع هو ما يسمح بالإجابة عن سؤال: أي مجموعة مشروعات تزيد القيمة أكثر تحت سقف معين.'},
 {'type':'p','t':'وقيمته تعتمد على دقة التدفقات وعلى اختيار المعدل، وهما نقطتا الضعف الحقيقيتان. ولذلك يُكمّل دائمًا بتحليل حساسية يوضح كيف يتغير الصافي مع تغير السعر أو الحجم أو التكلفة، وبأي مقدار يمكن أن تسوء الافتراضات قبل أن يصبح القرار خاطئًا.'},
 {'type':'h','t':'٣) معدل العائد الداخلي'},
 {'type':'p','t':'معدل العائد الداخلي هو المعدل الذي يجعل صافي القيمة الحالية صفرًا، أي النسبة التي يعيد بها المشروع رأس المال المستثمر. وقاعدة القرار: اقبل إذا كان أعلى من تكلفة رأس المال. وهو محبوب لأنه نسبة تُفهم بسهولة وتُقارن بتكلفة التمويل دون ذكر ريالات، وهذه ميزته الوحيدة الحقيقية.'},
 {'type':'p','t':'وحدوده ثلاثة: قد يتعدد إذا تغيرت إشارة التدفقات أكثر من مرة، فقد يوجد أكثر من معدل يجعل الصافي صفرًا. وقد يضلّل في المشروعات المتنافية لأنه يفضّل المشروع الصغير ذا النسبة العالية على الكبير ذي النسبة الأقل والقيمة الأعلى. ويفترض إعادة استثمار التدفقات الوسيطة بالمعدل نفسه، وهو افتراض غير واقعي في المعدلات المرتفعة.'},
 {'type':'p','t':'ومعدل العائد المعدّل يعالج الافتراض الأخير بإعادة استثمار التدفقات بتكلفة رأس المال وحساب معدل واحد على الاستثمار الابتدائي. وهو أقرب للواقع، لكنه لا يحل مشكلة تعدد المعدلات ولا مشكلة المفاضلة بين الأحجام، ولذلك يبقى صافي القيمة الحالية هو الحاكم.'},
 {'type':'h','t':'٤) فترة الاسترداد ومؤشر الربحية'},
 {'type':'p','t':'فترة الاسترداد هي الزمن اللازم لاسترجاع الاستثمار من التدفقات. وتُستخدم كمقياس سيولة ومخاطرة لا كمقياس ربحية، لأن المشروع الذي يعيد نقده سريعًا أقل تعرّضًا لتقلبات السوق. وعيبها أنها تتجاهل كل تدفق بعد نقطة الاسترداد، فقد تُفضّل مشروعًا يعيد رأس ماله في سنتين ثم يتوقف على مشروع يعيده في ثلاث ويضاعفه عشر مرات.'},
 {'type':'p','t':'ومؤشر الربحية = القيمة الحالية للتدفقات ÷ الاستثمار الابتدائي، أو صافي القيمة الحالية ÷ الاستثمار. وهو مفيد عند سقف رأس المال لأنه يقيس العائد على الريال المستثمر. ومعدل العائد المحاسبي = متوسط الربح المحاسبي ÷ متوسط الاستثمار، وهو الأضعف لأنه يستخدم الأرباح لا النقد ولا يخصم، ويُستخدم فقط في تقييم أداء الإدارات لا في قرار الاستثمار.'},
 {'type':'h','t':'٥) التعارض بين الطرق'},
 {'type':'p','t':'التعارض يحدث في حالتين: اختلاف الحجم، أي مشروع صغير بنسبة عالية ومشروع كبير بنسبة أقل، واختلاف التوقيت، أي مشروع يعيد نقده مبكرًا وآخر متأخرًا. وفي الحالتين يُحسم بالفرق التزايدي: تُخصم تدفقات المشروع الأكبر ناقص الأصغر وتُقيّم الزيادة وحدها، فإن كانت موجبة فالأكبر أفضل.'},
 {'type':'p','t':'والقاعدة العملية: حين يقول صافي القيمة الحالية نعم ومعدل العائد الداخلي لا، فالجواب نعم إذا كان الصافي موجبًا، لأن السؤال الحقيقي ليس نسبة العائد بل هل يزيد المشروع قيمة المنشأة. والنسبة العالية على مبلغ صغير لا تبني شركة، والقيمة الكبيرة على مبلغ كبير تفعل.'},
 {'type':'h','t':'٦) الحساسية والسيناريو'},
 {'type':'p','t':'تحليل الحساسية يغيّر افتراضًا واحدًا ويعيد الحساب ليرى أثره، ويحدد الافتراض الحاكم الذي يتحمله القرار أكثر من غيره. وتحليل السيناريو يغيّر مجموعة افتراضات معًا في حالات: متفائلة وعادية ومتشائمة. والفرق أن الأول يعزل أثر متغير، والثاني يختبر اتساق الحالة كاملة.'},
 {'type':'p','t':'ونقطة التعادل للمشروع هي القيمة التي يصبح عندها الصافي صفرًا: أدنى سعر بيع، أو أدنى حجم، أو أقصى تكلفة. وهي أنفع مخرج للمدير لأنه يقرأها كنسبة أمان: إذا كان الحجم المتوقع ١٠٬٠٠٠ وحجم التعادل ٨٬٥٠٠ فالمشروع يتحمل انخفاضًا ١٥٪ قبل أن يخسر.'},
]

s3 = [
 {'type':'p','t':'في القوائم، لا يظهر صافي القيمة الحالية كرقم، لكنه يظهر أثره في الاستثمارات التي تُعتمد، وفي الاستهلاك اللاحق، وفي العائد على الأصول. والمحلل يستنتج جودة القرارات من العائد على رأس المال المستثمر مقابل تكلفته: شركة تستثمر كثيرًا وتعجز عن تجاوز تكلفة رأس مالها تهدم قيمة ولو أعلنت أرباحًا.'},
 {'type':'p','t':'وفي الإفصاح، تُذكر الافتراضات الجوهرية في اختبارات الانخفاض: معدل الخصم، ومعدل النمو، والتدفقات المتوقعة، وتحليل الحساسية. وطريقة الخصم نفسها تُستخدم في تقييم الأصول وحقوق الملكية، فالمبدأ واحد في القرار والتقييم: نقد مستقبلي يُخصم بمعدل يعكس مخاطرته.'},
 {'type':'p','t':'وفي التطبيق الإداري، تُعرض الطرق معًا لا واحدة: الصافي للقرار، والمعدل للمقارنة بالتكلفة، والاسترداد للسيولة، والمؤشر للترتيب تحت سقف. وإخفاء طريقة واحدة من العرض يُخفي معلومة يحتاجها القرار، كأن يُعرض صافٍ مرتفع بلا ذكر أن الاسترداد بعد سبع سنوات.'},
]

s4 = [
 {'type':'h','t':'المثال ١: صافي القيمة الحالية'},
 {'type':'p','t':'استثمار ١٬٠٠٠٬٠٠٠، وتدفقات ٤٠٠٬٠٠٠ سنويًا لأربع سنوات، وتكلفة رأس المال ١٠٪. معاملات الخصم: ٠٫٩٠٩ و٠٫٨٢٦ و٠٫٧٥١ و٠٫٦٨٣.'},
 {'type':'calc','title':'حساب الصافي','lines':[['السنة ١','٤٠٠٬٠٠٠ × ٠٫٩٠٩ = ٣٦٣٬٦٠٠'],['السنة ٢','٤٠٠٬٠٠٠ × ٠٫٨٢٦ = ٣٣٠٬٤٠٠'],['السنة ٣','٤٠٠٬٠٠٠ × ٠٫٧٥١ = ٣٠٠٬٤٠٠'],['السنة ٤','٤٠٠٬٠٠٠ × ٠٫٦٨٣ = ٢٧٣٬٢٠٠'],['القيمة الحالية','١٬٢٦٧٬٦٠٠'],['صافي القيمة الحالية','١٬٢٦٧٬٦٠٠ − ١٬٠٠٠٬٠٠٠ = ٢٦٧٬٦٠٠']]},
 {'type':'p','t':'القراءة: المشروع يضيف ٢٦٧٬٦٠٠ إلى قيمة المنشأة اليوم بعد تغطية تكلفة رأس المال، فيُقبل. ولو كانت تكلفة رأس المال ٢٠٪ لكانت القيمة الحالية ٤٠٠٬٠٠٠ × ٢٫٥٨٩ = ١٬٠٣٥٬٦٠٠ وصافي القيمة ٣٥٬٦٠٠ فقط، أي أن المشروع يتحمل ارتفاع المعدل إلى نحو ٢٢٪ قبل أن يصبح غير مجدٍ.'},
 {'type':'h','t':'المثال ٢: معدل العائد الداخلي'},
 {'type':'p','t':'نفس المشروع، ونريد المعدل الذي يجعل الصافي صفرًا.'},
 {'type':'calc','title':'التقريب إلى المعدل الصفري','lines':[['عند ٢٠٪','القيمة الحالية ١٬٠٣٥٬٦٠٠ وصافي ٣٥٬٦٠٠'],['عند ٢٢٪','القيمة الحالية نحو ١٬٠٠٥٬٠٠٠ وصافي ٥٬٠٠٠'],['عند ٢٣٪','القيمة الحالية نحو ٩٨٧٬٠٠٠ وصافي سالب ١٣٬٠٠٠'],['معدل العائد الداخلي','نحو ٢٢٫٣٪']]},
 {'type':'p','t':'القراءة: المعدل ٢٢٫٣٪ أعلى من تكلفة رأس المال ١٠٪ بكثير، فيُقبل. لكن هذا الرقم وحده لا يقول شيئًا عن الحجم: مشروع بـ ١٬٠٠٠٬٠٠٠ يعيد ٢٢٪ يضيف قيمة أكثر من مشروع بـ ٥٠٬٠٠٠ يعيد ٤٠٪. ولذلك يُقرأ المعدل مع الصافي لا بدلًا منه.'},
 {'type':'h','t':'المثال ٣: التعارض بين الحجم والتوقيت'},
 {'type':'p','t':'مشروعان متنافيان، وتكلفة رأس المال ١٠٪.'},
 {'type':'table','title':'تدفقان متعارضان','head':['البند','المشروع أ','المشروع ب'],'rows':[
   ['الاستثمار','١٬٠٠٠٬٠٠٠','٢٠٠٬٠٠٠'],
   ['التدفق السنوي ٤ سنوات','٣٦٠٬٠٠٠','٨٥٬٠٠٠'],
   ['القيمة الحالية','١٬١٤١٬٠٠٠','٢٦٩٬٤٠٠'],
   ['صافي القيمة الحالية','١٤١٬٠٠٠','٦٩٬٤٠٠'],
   ['معدل العائد الداخلي','نحو ١٦٪','نحو ٢٥٪'],
   ['مؤشر الربحية','٠٫١٤','٠٫٣٥']]},
 {'type':'p','t':'القراءة: معدل العائد الداخلي يفضّل ب (٢٥٪ مقابل ١٦٪)، وصافي القيمة الحالية يفضّل أ (١٤١٬٠٠٠ مقابل ٦٩٬٤٠٠). والحكم لصافي القيمة الحالية لأن السؤال هو القيمة المضافة، فيُختار أ إن توفر المال. وإذا كان المال محدودًا بـ ٢٠٠٬٠٠٠ فقط فالاختيار ب وحده، ويُقاس ذلك بمؤشر الربحية لا بالمعدل.'},
 {'type':'h','t':'المثال ٤: الفترة والمؤشر'},
 {'type':'p','t':'استثمار ٣٠٠٬٠٠٠ وتدفقات: ١٢٠٬٠٠٠ و١٠٠٬٠٠٠ و٩٠٬٠٠٠ و٨٠٬٠٠٠.'},
 {'type':'calc','title':'فترة الاسترداد','lines':[['بعد السنة ١','١٢٠٬٠٠٠ والمتبقي ١٨٠٬٠٠٠'],['بعد السنة ٢','٢٢٠٬٠٠٠ والمتبقي ٨٠٬٠٠٠'],['الكسر من السنة ٣','٨٠٬٠٠٠ ÷ ٩٠٬٠٠٠ = ٠٫٨٩'],['فترة الاسترداد','سنتان و٠٫٨٩ ≈ سنتان و١١ شهرًا']]},
 {'type':'p','t':'القراءة: الاسترداد قريب من ثلاث سنوات، وهو مقياس سيولة لا ربحية، فلا يكفي للحكم. ولو توقف المشروع بعد السنة الثالثة لكان الاسترداد ٢٫٨٩ وهو أفضل من مشروع يعيد رأس ماله في سنتين ثم يضاعف الاستثمار ثلاث مرات، وهذا هو عيب المقياس في صورته الصريحة.'},
 {'type':'h','t':'المثال ٥: نقطة التعادل للحجم'},
 {'type':'p','t':'سعر البيع ٥٠، والتكلفة المتغيرة ٣٠، والتكاليف الثابتة النقدية ٤٠٠٬٠٠٠، والاستثمار ٥٠٠٬٠٠٠ يُستهلك ٥ سنوات، والضريبة ٢٥٪، وتكلفة رأس المال ١٠٪ (معامل السنوات الخمس ٣٫٧٩١).'},
 {'type':'calc','title':'الحجم الذي يجعل الصافي صفرًا','lines':[['مساهمة الوحدة','٥٠ − ٣٠ = ٢٠'],['التدفق السنوي المطلوب','٥٠٠٬٠٠٠ ÷ ٣٫٧٩١ = ١٣١٬٩٠٠'],['التدفق بعد الضريبة المطلوب قبل الاستهلاك','١٣١٬٩٠٠'],['الربح قبل الضريبة المطلوب','(١٣١٬٩٠٠ − ١٠٠٬٠٠٠) ÷ ٠٫٧٥ = ٤٢٬٥٠٠'],['الحجم','(٤٠٠٬٠٠٠ + ٤٢٬٥٠٠) ÷ ٢٠ ≈ ٢٢٬١٢٥ وحدة']]},
 {'type':'p','t':'القراءة: المشروع يحتاج ٢٢٬١٢٥ وحدة ليصل إلى الصفر. وإذا كان الحجم المتوقع ٢٦٬٠٠٠ فالهامش ١٥٪ فقط، وهو هامش أمان ضيق لمشروع رأسمالي. وهذا الرقم أنفع للمدير من صافٍ واحد، لأنه يقول له كم يمكن أن يخطئ في السوق قبل أن يخسر.'},
]

s5 = [
 {'type':'ul','t':'نقاط للحفظ','items':[
   'صافي القيمة الحالية أكبر من صفر = زيادة قيمة، وهو الحاكم.',
   'معدل العائد الداخلي = المعدل الذي يجعل الصافي صفرًا، ويُقارن بتكلفة رأس المال.',
   'قد يتعدد المعدل مع تغير إشارة التدفقات، وقد يضلّل مع اختلاف الحجم.',
   'مؤشر الربحية = القيمة الحالية ÷ الاستثمار، وأداة الترتيب تحت سقف.',
   'فترة الاسترداد مقياس سيولة لا ربحية.',
   'معدل العائد المحاسبي يستخدم الأرباح ولا يخصم، فهو الأضعف.',
   'عند التعارض يُحسم بالفرق التزايدي ولصالح الصافي.',
   'نقطة التعادل للحجم تقيس هامش الأمان.']},
 {'type':'h','t':'أخطاء شائعة'},
 {'type':'p','t':'الخطأ الأول: قبول مشروع بمعدل عائد داخلي عالٍ وحجم صغير بدل مشروع يضيف قيمة أكبر. الثاني: استخدام معدل خصم واحد لكل المشروعات بلا تعديل للمخاطرة. الثالث: مقارنة مبالغ في تواريخ مختلفة بلا خصم. الرابع: استخدام فترة الاسترداد كأساس قرار. الخامس: إغفال أن المعدل يفترض إعادة استثمار التدفقات بنفسه.'},
 {'type':'p','t':'والخطأ السادس: الخصم بمعدل بعد الضريبة على تدفقات قبل الضريبة. السابع: نسيان أن معدل العائد المحاسبي ليس نقديًا فيُقارن بتكلفة رأس المال. الثامن: إغفال التضخم في التدفقات مع خصمها بمعدل حقيقي. التاسع: الثقة في رقم واحد بلا حساسية، فيُعتمد مشروع يعتمد كله على افتراض سعر واحد.'},
]

ar['summary'] = [
 {'type':'p','t':'الطرق أربع ولكل واحدة سؤالها. صافي القيمة الحالية يقيس القيمة المضافة بالريال وهو الحاكم لأنه قابل للجمع ويصلح لكل أنماط التدفقات. ومعدل العائد الداخلي نسبة تُقارن بالتكلفة لكنه يتعدد ويضلّل مع اختلاف الحجم. وفترة الاسترداد مقياس سيولة، ومؤشر الربحية أداة ترتيب تحت سقف، ومعدل العائد المحاسبي أضعفها. وعند التعارض يُحسم بالفرق التزايدي ولصالح الصافي، ويُكمّل القرار دائمًا بحساسية ونقطة تعادل للحجم.'},
]

ar['formulas'] = [
 {'n':'صافي القيمة الحالية','f':'مجموع التدفقات ÷ (١+م)^ن − الاستثمار الابتدائي','note':'اقبل إذا كان أكبر من صفر'},
 {'n':'مؤشر الربحية','f':'القيمة الحالية للتدفقات ÷ الاستثمار الابتدائي','note':'أكبر من واحد يعني قبول'},
 {'n':'معدل العائد الداخلي','f':'المعدل الذي يجعل الصافي = صفر','note':'اقبل إذا كان أعلى من تكلفة رأس المال'},
 {'n':'فترة الاسترداد','f':'سنوات كاملة + (المتبقي ÷ تدفق السنة التالية)','note':'مقياس سيولة لا ربحية'},
 {'n':'معدل العائد المحاسبي','f':'متوسط الربح المحاسبي ÷ متوسط الاستثمار','note':'لا يستخدم النقد ولا يخصم'},
 {'n':'نقطة تعادل الحجم','f':'(الثابتة + الربح المطلوب) ÷ مساهمة الوحدة','note':'تعطي هامش الأمان'},
]

ar['mcq'] = [
 {'q':'أي طريقة تحكم عند التعارض بين صافي القيمة الحالية ومعدل العائد الداخلي؟','opts':['صافي القيمة الحالية','معدل العائد الداخلي','فترة الاسترداد','معدل العائد المحاسبي'],'a':0,'why':'الصافي يقيس القيمة المضافة بالريال، وهي ما يهم المالك.'},
 {'q':'مشروع استثماره ٥٠٠٬٠٠٠ والقيمة الحالية لتدفقاته ٦٢٠٬٠٠٠. مؤشر الربحية؟','opts':['١٫٢٤','٠٫٢٤','٠٫٨١','٢٤٪ فقط'],'a':0,'why':'٦٢٠٬٠٠٠ ÷ ٥٠٠٬٠٠٠ = ١٫٢٤.'},
 {'q':'متى يتعدد معدل العائد الداخلي؟','opts':['عندما تتغير إشارة التدفقات أكثر من مرة','عندما يكون الصافي موجبًا','عندما يكون العمر طويلًا','عندما تكون الضريبة صفرًا'],'a':0,'why':'تغير الإشارة يُنتج أكثر من جذر للمعادلة.'},
 {'q':'ما أهم عيب في فترة الاسترداد؟','opts':['تتجاهل التدفقات بعد نقطة الاسترداد','لا تُحسب بسهولة','تخصم بمعدل مرتفع','تعتمد على الأرباح المحاسبية'],'a':0,'why':'لذلك تُقرأ كمقياس سيولة لا ربحية.'},
 {'q':'مشروعان متنافيان: أحدهما صافيه ١٤١٬٠٠٠ ومعدله ١٦٪ والآخر صافيه ٦٩٬٤٠٠ ومعدله ٢٥٪ والمال متوفر. أي تختار؟','opts':['الأول لأن قيمته المضافة أكبر','الثاني لأن نسبته أعلى','لا فرق','الثاني لأنه أصغر'],'a':0,'why':'الحكم للصافي عند توفر التمويل.'},
 {'q':'ماذا يفعل معدل العائد المعدّل (MIRR)؟','opts':['يعيد استثمار التدفقات الوسيطة بتكلفة رأس المال','يخصم التدفقات مرتين','يحذف التدفقات السالبة','يستخدم الأرباح المحاسبية'],'a':0,'why':'يعالج افتراض إعادة الاستثمار غير الواقعي في المعدل الداخلي.'},
 {'q':'لماذا يُعد معدل العائد المحاسبي أضعف الطرق؟','opts':['لأنه يستخدم الأرباح ولا يعمل بقيمة الزمن','لأنه يحتاج حاسوبًا','لأنه يشمل الضريبة','لأنه يعتمد على النقد'],'a':0,'why':'لا يعمل بقيمة الزمن ولا بالنقد، فيصلح للأداء لا للقرار.'},
 {'q':'حجم التعادل ٢٢٬١٢٥ والحجم المتوقع ٢٦٬٠٠٠. هامش الأمان تقريبًا؟','opts':['١٥٪','٤٨٪','٨٥٪','٦٪'],'a':0,'why':'(٢٦٬٠٠٠ − ٢٢٬١٢٥) ÷ ٢٦٬٠٠٠ ≈ ١٥٪.'},
]

ar['essay'] = [
 {'q':'قارن بين صافي القيمة الحالية ومعدل العائد الداخلي، وبيّن أيهما يحكم ولماذا.','a':[
   'الصافي يقيس القيمة المضافة بالريال ويقبل إذا كان أكبر من صفر، وهو قابل للجمع.',
   'المعدل نسبة تُقارن بتكلفة رأس المال، وميزته سهولة الفهم لا دقة القرار.',
   'المعدل قد يتعدد مع تغير إشارة التدفقات، ويضلّل مع اختلاف الحجم، ويفترض إعادة استثمار التدفقات بنفسه.',
   'عند التعارض يُحسم بالفرق التزايدي، ولصالح الصافي لأن السؤال هو زيادة قيمة المنشأة.',
   'يُستكمل القرار بالحساسية ونقطة التعادل للحجم لا برقم واحد.']},
 {'q':'اشرح الطرق التي لا تعمل بقيمة الزمن ومتى تُستخدم.','a':[
   'فترة الاسترداد: زمن استرجاع الاستثمار، تُستخدم كمقياس سيولة ومخاطرة.',
   'عيبها تجاهل التدفقات بعد الاسترداد وعدم الخصم.',
   'معدل العائد المحاسبي: متوسط الربح ÷ متوسط الاستثمار، يُستخدم في تقييم أداء الإدارات.',
   'عيباه استخدام الأرباح لا النقد، وإغفال قيمة الزمن.',
   'فترة الاسترداد المخصومة تحل عيب الخصم ولا تحل عيب تجاهل ما بعد الاسترداد.']},
 {'q':'كيف تُستخدم الحساسية ونقطة التعادل في قرار الاستثمار؟','a':[
   'الحساسية تغيّر افتراضًا واحدًا وتكشف الافتراض الحاكم الذي يعتمد عليه القرار.',
   'السيناريو يغيّر مجموعة افتراضات معًا لاختبار اتساق الحالة كاملة.',
   'نقطة تعادل الحجم تعطي أدنى حجم يجعل الصافي صفرًا، ومنها هامش الأمان.',
   'الغرض أن يعرف متخذ القرار كم يمكن أن تسوء الأرقام قبل أن يصبح القرار خاطئًا.']},
]

en = {}
en['title'] = 'Investment analysis: NPV, IRR and payback'
en['sub'] = 'Part 2 · Section E — net present value, internal rate of return, payback, profitability index, accounting rate of return, conflicts between methods, and sensitivity, with step-by-step examples.'

en['tree'] = [
 {'t':'Discounting','kids':[
   'Cash today beats cash tomorrow','The rate reflects risk and time',
   'Every sound method discounts']},
 {'t':'Net present value','kids':[
   'Value added in riyals','Accept above zero',
   'It governs when methods conflict']},
 {'t':'Internal rate of return','kids':[
   'The rate that makes NPV zero','Compare with cost of capital',
   'It can multiply or mislead']},
 {'t':'Payback and index','kids':[
   'Speed of cash recovery','Ignores what comes after payback',
   'The index measures return per riyal']},
 {'t':'Conflict and sensitivity','kids':[
   'Size against percentage','The incremental difference decides',
   'Sensitivity finds the governing assumption']},
]

e1 = [
 {'type':'p','t':'The four methods are not equal alternatives. NPV says how many riyals of value the project adds today, IRR says at what rate it returns the investment, payback says how long cash is tied up before it comes back, and the profitability index says how much each invested riyal returns. Each answers a different question, and only one of them governs when they disagree.'},
 {'type':'p','t':'The idea behind this chapter: money has a time price, and comparing amounts on different dates without discounting is simply wrong. Methods that do not discount, such as payback and the accounting rate of return, are aids rather than a basis for decision, because they ignore what happens after the measurement point or ignore the time value of money altogether.'},
 {'type':'p','t':'The commonest mistake is treating IRR as an equal substitute for NPV. The two agree on independent conventional projects and disagree on mutually exclusive ones or with unconventional cash flows. When they disagree, NPV governs because it measures value added in riyals, which is what the owner cares about.'},
 {'type':'note','t':'The governing rule: a positive NPV means the project adds value after covering the cost of capital. Every other method is a supporting signal, not an alternative verdict, and where it conflicts with NPV it is the one that is wrong.'},
]

e2 = [
 {'type':'h','t':'1) Discounting and what the rate means'},
 {'type':'p','t':'Discounting converts a future amount to today\'s value by dividing by (1 + rate) raised to the number of periods. The rate used is the cost of capital, the minimum return demanded by the suppliers of money: lenders at interest and owners at a return on equity. A rate set too low over-accepts projects; too high rejects good ones.'},
 {'type':'p','t':'The rate must reflect the project\'s risk, not the company\'s overall risk: a project in a new market is riskier than expansion in an existing one and should carry a higher rate. One rate for every project biases the decision, accepting high-risk projects whose true rate is higher and rejecting low-risk ones whose true rate is lower.'},
 {'type':'h','t':'2) Net present value'},
 {'type':'p','t':'NPV is the sum of discounted cash flows less the initial investment. Accept above zero, reject below, and between mutually exclusive projects choose the higher NPV. It is the best method because it measures value added in one additive measure and works with any pattern of cash flows.'},
 {'type':'p','t':'Its key property is additivity: the NPV of two projects together equals the sum of their separate NPVs. That makes building a capital portfolio possible, unlike IRR, which cannot be added or weighted correctly. Additivity is what lets us answer which set of projects adds most value under a given cap.'},
 {'type':'p','t':'Its value depends on the accuracy of the cash flows and the choice of rate, which are the real weaknesses. It is therefore always paired with sensitivity analysis showing how NPV moves with price, volume or cost, and how far the assumptions can worsen before the decision becomes wrong.'},
 {'type':'h','t':'3) Internal rate of return'},
 {'type':'p','t':'IRR is the rate at which NPV is zero, the percentage the project returns on the money invested. Accept if it exceeds the cost of capital. It is popular because a percentage is easy to grasp and to compare with financing cost without discussing riyals, which is its main real advantage.'},
 {'type':'p','t':'It has three limits: it can multiply when the cash flows change sign more than once, since more than one rate can make NPV zero. It can mislead between mutually exclusive projects by favouring a small high-percentage project over a larger one with a lower percentage and greater value. And it assumes interim cash flows are reinvested at the same rate, which is unrealistic at high rates.'},
 {'type':'p','t':'Modified IRR addresses the last assumption by reinvesting interim flows at the cost of capital and computing one rate on the initial investment. It is more realistic but solves neither multiple rates nor the size comparison, so NPV remains the governing method.'},
 {'type':'h','t':'4) Payback and the profitability index'},
 {'type':'p','t':'Payback is the time to recover the investment from cash flows. It is used as a measure of liquidity and risk, because a project that returns cash quickly is less exposed to market swings. Its flaw is ignoring every flow after the payback point, so it can prefer a project that recovers in two years and then stops over one that recovers in three and returns ten times as much.'},
 {'type':'p','t':'The profitability index is present value of flows divided by initial investment, or NPV divided by investment. It is useful under a capital cap because it measures return per riyal invested. The accounting rate of return is average accounting profit divided by average investment, the weakest of all: it uses profit rather than cash and does not discount, and belongs in performance appraisal, not investment decisions.'},
 {'type':'h','t':'5) Conflicts between methods'},
 {'type':'p','t':'Conflicts arise in two cases: differences in size, a small project with a high percentage against a large one with a lower percentage, and differences in timing, one project returning cash early and another late. Both are settled incrementally: subtract the smaller project\'s flows from the larger and evaluate the difference; if it is positive the larger is better.'},
 {'type':'p','t':'The working rule: when NPV says yes and IRR says no, the answer is yes if NPV is positive, because the real question is not the percentage but whether the project adds value. A high percentage on a small amount does not build a company; a large amount of value does.'},
 {'type':'h','t':'6) Sensitivity and scenario'},
 {'type':'p','t':'Sensitivity changes one assumption and recomputes to see its effect, identifying the governing assumption the decision leans on most. Scenario analysis changes a set of assumptions together into optimistic, base and pessimistic cases. The first isolates one variable; the second tests whether a whole case hangs together.'},
 {'type':'p','t':'A project\'s break-even point is the value at which NPV becomes zero: the minimum price, the minimum volume or the maximum cost. It is the most useful output for a manager because it reads as a margin of safety: if expected volume is 10,000 and break-even volume 8,500, the project absorbs a 15% fall before it loses money.'},
]

e3 = [
 {'type':'p','t':'NPV does not appear in the statements as a figure, but its effect shows in the investments approved, the depreciation that follows, and the return on assets. The analyst infers decision quality from return on invested capital against its cost: a company that invests heavily and fails to beat its cost of capital destroys value even while reporting profit.'},
 {'type':'p','t':'Disclosure covers the key assumptions in impairment tests: discount rate, growth rate, expected cash flows and sensitivity. The same discounting is used in valuing assets and equity, so the principle is identical in decision and valuation: future cash discounted at a rate reflecting its risk.'},
 {'type':'p','t':'In management use, the methods are presented together: NPV for the decision, IRR for comparison with the cost of capital, payback for liquidity, and the index for ranking under a cap. Withholding one hides information the decision needs, such as a high NPV with no mention of a seven-year payback.'},
]

e4 = [
 {'type':'h','t':'Example 1: net present value'},
 {'type':'p','t':'Investment of 1,000,000, cash flows of 400,000 a year for four years, cost of capital 10%. Discount factors: 0.909, 0.826, 0.751, 0.683.'},
 {'type':'calc','title':'Computing NPV','lines':[['Year 1','400,000 × 0.909 = 363,600'],['Year 2','400,000 × 0.826 = 330,400'],['Year 3','400,000 × 0.751 = 300,400'],['Year 4','400,000 × 0.683 = 273,200'],['Present value','1,267,600'],['NPV','1,267,600 − 1,000,000 = 267,600']]},
 {'type':'p','t':'Reading: the project adds 267,600 to the value of the company today after covering its cost of capital, so accept. At a 20% cost of capital the present value would be 400,000 × 2.589 = 1,035,600 and NPV only 35,600, so the project absorbs a rise in the rate to about 22% before it fails.'},
 {'type':'h','t':'Example 2: internal rate of return'},
 {'type':'p','t':'The same project, and we want the rate at which NPV is zero.'},
 {'type':'calc','title':'Interpolating to zero','lines':[['At 20%','present value 1,035,600, NPV 35,600'],['At 22%','present value about 1,005,000, NPV 5,000'],['At 23%','present value about 987,000, NPV negative 13,000'],['IRR','about 22.3%']]},
 {'type':'p','t':'Reading: 22.3% is well above the 10% cost of capital, so accept. The figure alone says nothing about size: a 1,000,000 project returning 22% adds more value than a 50,000 project returning 40%. That is why IRR is read alongside NPV, not instead of it.'},
 {'type':'h','t':'Example 3: conflict of size and timing'},
 {'type':'p','t':'Two mutually exclusive projects with a 10% cost of capital.'},
 {'type':'table','title':'Two conflicting flows','head':['Item','Project A','Project B'],'rows':[
   ['Investment','1,000,000','200,000'],
   ['Annual flow for 4 years','360,000','85,000'],
   ['Present value','1,141,000','269,400'],
   ['NPV','141,000','69,400'],
   ['IRR','about 16%','about 25%'],
   ['Profitability index','0.14','0.35']]},
 {'type':'p','t':'Reading: IRR prefers B at 25% against 16%, and NPV prefers A at 141,000 against 69,400. NPV governs because the question is value added, so A is chosen if money is available. If capital is limited to 200,000 then B alone is the choice, and that is measured by the profitability index, not by IRR.'},
 {'type':'h','t':'Example 4: payback'},
 {'type':'p','t':'Investment of 300,000 with flows of 120,000, 100,000, 90,000 and 80,000.'},
 {'type':'calc','title':'Payback period','lines':[['After year 1','120,000, remaining 180,000'],['After year 2','220,000, remaining 80,000'],['Fraction of year 3','80,000 ÷ 90,000 = 0.89'],['Payback','2.89 years, about two years and eleven months']]},
 {'type':'p','t':'Reading: payback near three years is a liquidity measure, not a profitability one, so it cannot decide alone. A project that stops after year three would look better on payback than one that recovers in two years and then triples the investment, which shows the flaw plainly.'},
 {'type':'h','t':'Example 5: break-even volume'},
 {'type':'p','t':'Price 50, variable cost 30, cash fixed costs 400,000, investment 500,000 depreciated over five years, tax 25%, cost of capital 10% (five-year annuity factor 3.791).'},
 {'type':'calc','title':'Volume that makes NPV zero','lines':[['Unit contribution','50 − 30 = 20'],['Required annual cash flow','500,000 ÷ 3.791 = 131,900'],['Required pre-tax profit','(131,900 − 100,000) ÷ 0.75 = 42,500'],['Volume','(400,000 + 42,500) ÷ 20 ≈ 22,125 units']]},
 {'type':'p','t':'Reading: the project needs 22,125 units to break even. At an expected 26,000 the margin of safety is only 15%, thin for a capital project. That number is more useful to a manager than a single NPV, because it says how far the market can miss before the project loses money.'},
]

e5 = [
 {'type':'ul','t':'Memory points','items':[
   'Positive NPV means value added, and it governs.',
   'IRR is the rate making NPV zero, compared with the cost of capital.',
   'IRR can multiply with sign changes and mislead on size.',
   'Profitability index is present value ÷ investment, used for ranking.',
   'Payback is a liquidity measure, not a profitability one.',
   'The accounting rate of return uses profit and does not discount.',
   'Conflicts are settled incrementally and in favour of NPV.',
   'Break-even volume measures the margin of safety.']},
 {'type':'h','t':'Common mistakes'},
 {'type':'p','t':'Choosing a high IRR on a small amount over a project adding more value. Using one discount rate for all projects with no risk adjustment. Comparing amounts on different dates without discounting. Using payback as the decision basis. Forgetting that IRR assumes reinvestment at its own rate.'},
 {'type':'p','t':'Also: discounting pre-tax cash flows at an after-tax rate. Treating the accounting rate of return as comparable to the cost of capital. Ignoring inflation in the flows while discounting at a real rate. Trusting one number with no sensitivity, so a project that rests on a single price assumption gets approved.'},
]

en['summary'] = [
 {'type':'p','t':'Each method answers its own question. NPV measures value added in riyals and governs because it is additive and works with any cash flow pattern. IRR is a percentage compared with the cost of capital but can multiply and mislead on size. Payback measures liquidity, the index ranks under a cap, and the accounting rate of return is the weakest. Conflicts are settled incrementally and in favour of NPV, and every decision is completed with sensitivity and break-even volume.'},
]

en['formulas'] = [
 {'n':'Net present value','f':'Sum of flows ÷ (1+r)^n − initial investment','note':'Accept above zero'},
 {'n':'Profitability index','f':'Present value of flows ÷ initial investment','note':'Above one means accept'},
 {'n':'Internal rate of return','f':'The rate at which NPV = 0','note':'Accept above the cost of capital'},
 {'n':'Payback period','f':'Full years + (unrecovered ÷ next year flow)','note':'A liquidity measure, not profitability'},
 {'n':'Accounting rate of return','f':'Average accounting profit ÷ average investment','note':'No cash, no discounting'},
 {'n':'Break-even volume','f':'(Fixed costs + required profit) ÷ unit contribution','note':'Gives the margin of safety'},
]

en['mcq'] = [
 {'q':'Which method governs when NPV and IRR conflict?','opts':['Net present value','Internal rate of return','Payback','Accounting rate of return'],'a':0,'why':'NPV measures value added in riyals, which is what the owner cares about.'},
 {'q':'A project invests 500,000 and the present value of its flows is 620,000. Profitability index?','opts':['1.24','0.24','0.81','24% only'],'a':0,'why':'620,000 ÷ 500,000 = 1.24.'},
 {'q':'When does IRR multiply?','opts':['When cash flows change sign more than once','When NPV is positive','When the life is long','When tax is zero'],'a':0,'why':'Sign changes produce more than one root.'},
 {'q':'What is the main flaw of payback?','opts':['It ignores flows after the payback point','It is hard to compute','It discounts at a high rate','It uses accounting profit'],'a':0,'why':'That is why it is read as liquidity, not profitability.'},
 {'q':'Two mutually exclusive projects: one NPV 141,000 at 16%, the other NPV 69,400 at 25%, and money is available. Which?','opts':['The first, because its value added is larger','The second, because its percentage is higher','Either one','The second, because it is smaller'],'a':0,'why':'NPV governs when financing is available.'},
 {'q':'What does modified IRR do?','opts':['Reinvests interim flows at the cost of capital','Discounts twice','Removes negative flows','Uses accounting profit'],'a':0,'why':'It fixes the unrealistic reinvestment assumption of IRR.'},
 {'q':'Why is the accounting rate of return the weakest?','opts':['It uses profit and ignores the time value of money','It needs a computer','It includes tax','It is based on cash'],'a':0,'why':'No time value and no cash, so it fits appraisal not decisions.'},
 {'q':'Break-even volume is 22,125 and expected volume 26,000. Margin of safety?','opts':['About 15%','About 48%','About 85%','About 6%'],'a':0,'why':'(26,000 − 22,125) ÷ 26,000 ≈ 15%.'},
]

en['essay'] = [
 {'q':'Compare NPV and IRR and say which governs and why.','a':[
   'NPV measures value added in riyals and accepts above zero; it is additive.',
   'IRR is a percentage compared with the cost of capital; its advantage is ease of understanding, not decision accuracy.',
   'IRR can multiply with sign changes, mislead on size, and assumes reinvestment at its own rate.',
   'Conflicts are settled incrementally, and in favour of NPV because the question is whether the firm\'s value rises.',
   'The decision is completed with sensitivity and break-even volume rather than one number.']},
 {'q':'Explain the methods that ignore the time value of money and when they are used.','a':[
   'Payback: time to recover the investment, used as a liquidity and risk measure.',
   'Its flaws: ignoring flows after payback and no discounting.',
   'Accounting rate of return: average profit ÷ average investment, used in performance appraisal.',
   'Its flaws: profit instead of cash, and no time value.',
   'Discounted payback fixes the discounting flaw but still ignores flows after payback.']},
 {'q':'How are sensitivity and break-even used in an investment decision?','a':[
   'Sensitivity changes one assumption to reveal the governing one the decision leans on.',
   'Scenario analysis changes a set of assumptions to test whether a case hangs together.',
   'Break-even volume gives the minimum volume at which NPV is zero, and from it the margin of safety.',
   'The purpose is to know how far the numbers can worsen before the decision becomes wrong.']},
]

data = {
 'slug':'p2-16',
 'crumb_ar':'الجزء الثاني · القسم هـ · الموضوع ١٦',
 'crumb_en':'Part 2 · Section E · Topic 16',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p2-16.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
