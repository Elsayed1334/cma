# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'التمويل الدولي'
ar['sub'] = 'الجزء الثاني · القسم ب — أنواع التعرض للعملة، والأدوات: الآجل والخيارات والمبادلة، وتعادل القوة الشرائية وتعادل أسعار الفائدة، والتحوط وأثره على النتيجة، ومخاطر الدولة والموازنة الرأسمالية الدولية، مع أمثلة رقمية محلولة.'

ar['tree'] = [
 {'t':'أنواع التعرض','kids':[
   'تعرض المعاملة لالتزام قائم','تعرض الترجمة لقوائم فرع',
   'تعرض اقتصادي لتنافسية مستقبلية']},
 {'t':'الأدوات','kids':[
   'عقد آجل يثبت السعر','خيار يدفع علاوة ويحفظ المرونة',
   'مبادلة عملات لتبادل التدفقات','عقود مستقبلية موحدة']},
 {'t':'العلاقات السعرية','kids':[
   'تعادل القوة الشرائية يربط التضخم بالسعر',
   'تعادل أسعار الفائدة يربط الفرق بالآجل',
   'انحراف التعادل فرصة أو مخاطرة']},
 {'t':'قرار التحوط','kids':[
   'التحوط يقلل التقلب لا يرفع العائد المتوقع',
   'تكلفة العلاوة مقابل اليقين',
   'التحوط الجزئي حسب الشهية']},
 {'t':'البيئة الدولية','kids':[
   'مخاطر الدولة والسياسة والتحويل','الموازنة بمعدل يعكس مخاطرة البلد',
   'العملة الوظيفية وعملة التقارير']},
]

s1 = [
 {'type':'p','t':'التمويل الدولي يعالج ما يحدث عندما تعبر المعاملات الحدود: تصدير، واستيراد، واستثمار في بلد آخر، واقتراض بعملة غير عملتك. والسؤال العملي ليس ما سيفعله سعر الصرف، لأنه لا يُعرف، بل ما التعرض القائم، وكيف يُدار بأداة تحدد التكلفة مقدمًا أو تحدد الحد الأقصى للخسارة.'},
 {'type':'p','t':'الفكرة التي يقوم عليها الفصل: التعرض للعملة ثلاثة أنواع، ولكل نوع أداة وإدارة مختلفة. تعرض المعاملة التزام قائم بعملة أجنبية يُترجم عند السداد؛ وتعرض الترجمة قوائم فرع أجنبي تُترجم إلى عملة الأم؛ والتعرض الاقتصادي أثر تغير السعر على تنافسية الشركة في المستقبل، وهو الأخطر والأصعب في القياس لأنه لا يظهر في أي قيد.'},
 {'type':'p','t':'والتحوط لا يزيد العائد المتوقع، بل يخفض تقلب النتيجة. والشركة التي تتحوط تدفع تكلفة صغيرة (علاوة أو فرق آجل) مقابل يقين في التدفق، وهذا مبرر لأن التقلب نفسه له تكلفة: تكلفة تعثر، وتكلفة إعادة تمويل، وتكلفة عدم القدرة على التخطيط. والتحوط الذي يُباع كوسيلة لتحقيق ربح من حركة العملة ليس تحوطًا بل مضاربة.'},
 {'type':'note','t':'القاعدة الحاكمة: لا تُتخذ قرارات التحوط بعد رؤية السعر أو توقع اتجاهه، بل تُبنى على التعرض القائم وعلى سياسة مكتوبة تحدد النسبة والأدوات والحدود. التحوط بقرار متأخر يتحول إلى مضاربة بغطاء محاسبي.'},
]

s2 = [
 {'type':'h','t':'١) أنواع التعرض'},
 {'type':'p','t':'تعرض المعاملة محدد ومقاس: فاتورة تصدير أو قرض بعملة أجنبية بتاريخ معروف. ويعالج بأدوات مالية أو بمطابقة (إيراد بعملة مقابل مصروف بالعملة نفسها) أو بشرط فواتير بالعملة المحلية. وتعرض الترجمة لا يؤثر في النقد بل في حقوق الملكية، ويُدار بمطابقة هيكل الأصول والالتزامات بالعملة، أو بالاقتراض بالعملة نفسها.'},
 {'type':'p','t':'والتعرض الاقتصادي هو أثر تغير السعر على قدرة الشركة على المنافسة: مصدّر ترتفع عملته تصبح بضاعته أغلى في الأسواق، فيفقد حصة سوقية بلا أن يتغير أي قيد. وقياسه طويل الأجل وإدارته استراتيجية: تنويع أسواق، ومرونة في مصادر التوريد، وتسعير بالعملة المناسبة، وتحوط على مدى سنوات.'},
 {'type':'h','t':'٢) أدوات التحوط'},
 {'type':'table','title':'الأدوات وما تقدمه','head':['الأداة','ما تفعله','التكلفة والمرونة'],
  'rows':[['عقد آجل','تثبيت سعر الصرف لتاريخ محدد','بلا علاوة، لكنه يلزمك بالسعر'],
          ['عقد مستقبلي','مثل الآجل لكن موحد ومتداول','هامش يومي وسيولة أعلى'],
          ['خيار','حق لا التزام بالشراء أو البيع','علاوة مسبقة، وتحفظ الاتجاه المواتي'],
          ['مبادلة عملات','تبادل أصل والتزام بعملتين','تحوط طويل الأجل، وتكلفة ضمنية'],
          ['مطابقة طبيعية','إيراد ومصروف بالعملة نفسها','بلا تكلفة، وتحتاج هيكلًا مناسبًا']]},
 {'type':'p','t':'والاختيار بين الآجل والخيار قرار بين اليقين والمرونة: الآجل يثبت السعر بلا علاوة لكنه يمنع الاستفادة من حركة مواتية، والخيار يدفع علاوة ويحفظ الحق في الاستفادة. والشركة التي تحتاج يقينًا في التدفق لسداد التزام تختار الآجل، والتي تحتاج مرونة في مبلغ غير مؤكد تختار الخيار على جزء من التعرض.'},
 {'type':'h','t':'٣) تعادل القوة الشرائية وتعادل أسعار الفائدة'},
 {'type':'p','t':'تعادل القوة الشرائية يقول إن سعر الصرف المستقبلي يتحدد بالفرق في التضخم بين البلدين: العملة ذات التضخم الأعلى تنخفض بمرور الوقت. ويُستخدم للتنبؤ الاتجاهي وللتحليل طويل الأجل، لكنه لا يعمل على المدى القصير لأن أسعار الصرف تتحرك بعوامل تدفقات رأس المال والثقة والسياسة.'},
 {'type':'p','t':'وتعادل أسعار الفائدة يقول إن الفرق في أسعار الفائدة بين عملتين ينعكس في فرق السعر الآجل، فالعملة ذات الفائدة الأعلى تُتداول بخصم آجل. ووجوده يمنع المراجحة: لو كان الفرق في الآجل أكبر من فرق الفائدة، لأمكن الاقتراض بعملة وإيداع الأخرى والتحوط آجلًا بلا مخاطرة. وانحراف التعادل في الواقع يحدث بسبب تكاليف المعاملات والقيود الرأسمالية وسيولة السوق.'},
 {'type':'h','t':'٤) قرار التحوط'},
 {'type':'p','t':'التحوط يُقاس بأثرين: تخفيض تقلب النتيجة، وتكلفته. والتكلفة قد تكون علاوة خيار أو فرقًا آجلًا أو تكلفة إدارة. والقرار يُبنى على التعرض الصافي (بعد المطابقة الطبيعية) وعلى نسبة تُحدد مسبقًا، ثم تُترك الباقي مكشوفًا إن كانت الشهية تسمح.'},
 {'type':'p','t':'والخطأ الشائع هو التحوط بنسبة ١٠٠٪ دائمًا: التحوط الكامل يمنع الاستفادة من حركة مواتية ويحوّل التقلب إلى تكلفة ثابتة، وقد يكون مكلفًا إذا كان الفرق الآجل كبيرًا. والتحوط الجزئي (٦٠–٨٠٪ من التعرض المؤكد) يوازن بين اليقين والمرونة، وهو الشائع عمليًا.'},
 {'type':'h','t':'٥) مخاطر الدولة والموازنة الدولية'},
 {'type':'p','t':'مخاطر الدولة تشمل مخاطر السياسة والتشريع والتحويل (منع تحويل الأرباح) والتأميم واضطراب العملة. وتُدار بالتنويع الجغرافي، والتمويل المحلي في البلد نفسه، والتأمين، والهيكل التعاقدي الذي يسمح بالخروج. وفي الموازنة الرأسمالية الدولية، يُضاف علاوة مخاطرة البلد إلى معدل الخصم، أو تُعدّل التدفقات المتوقعة لتشمل احتمال القيود.'},
 {'type':'p','t':'وتُضاف إلى ذلك مسألة العملة الوظيفية وعملة التقارير: أي عملة تُقاس بها العمليات، وأي عملة تُعد بها القوائم، وكيف تُترجم. والفرق بينهما يحدد أين يظهر فرق العملة: في النتيجة أم في حقوق الملكية. وهو تفصيل محاسبي له أثر في الربح الموزع وفي نسب الرفع.'},
]

s3 = [
 {'type':'p','t':'أثر التمويل الدولي على القوائم يظهر في بنود متعددة: فروق العملة في النتيجة، وأدوات التحوط بقيمتها العادلة، وفروق الترجمة في حقوق الملكية، وأي التزام بعملة أجنبية بقيمته المترجمة. والقارئ يحتاج أن يعرف أي هذه البنود تحقق وأيها لم يتحقق بعد، لأن الأول يؤثر في الربح النقدي والثاني لا.'},
 {'type':'p','t':'وفي الإفصاح، يهم ذكر سياسة إدارة مخاطر العملة والأدوات المستخدمة، والتعرض القائم لكل عملة، وأي تحوط محاسبي (علاقة تحوط موثقة)، وأثر تغير سعر الصرف على النتيجة. والإفصاح عن التعرض لكل عملة أهم من ذكر أن الشركة «تتحوط»، لأن الثاني لا يقول شيئًا عن الحجم.'},
 {'type':'p','t':'وفي التطبيق الإداري، تُتابع ثلاثة أرقام: نسبة التعرض المحوط، وتكلفة التحوط كنسبة من الإيراد، وأثر حركة العملة على الهامش. والثالث هو ما يهم الإدارة: هامش انخفض نقطتين لأن العملة تحركت يجب أن يُفصل عن هامش انخفض بسبب التسعير.'},
]

s4 = [
 {'type':'h','t':'المثال ١: الآجل مقابل عدم التحوط'},
 {'type':'p','t':'التزام بمبلغ ١٬٠٠٠٬٠٠٠ دولار يُسدَّد بعد ٩٠ يومًا. السعر الحالي ٣٫٧٥، والسعر الآجل ٣٫٧٨.'},
 {'type':'calc','title':'الحساب','lines':[
   ['السعر الحالي × المبلغ = ١٬٠٠٠٬٠٠٠ × ٣٫٧٥','٣٬٧٥٠٬٠٠٠'],
   ['بالعقد الآجل = ١٬٠٠٠٬٠٠٠ × ٣٫٧٨','٣٬٧٨٠٬٠٠٠'],
   ['تكلفة التحوط الآن','٣٠٬٠٠٠ إضافية'],
   ['لو ارتفع السعر إلى ٣٫٩٠','توفير ١٢٠٬٠٠٠'],
   ['لو انخفض إلى ٣٫٦٥','خسارة فرصة ١٣٠٬٠٠٠']]},
 {'type':'p','t':'الآجل لم يوفّر شيئًا في اللحظة، لكنه حدد التكلفة. والقيمة ليست في توقع الاتجاه بل في إزالة عدم اليقين، وهذا هو الفرق بين التحوط والمضاربة. والشركة التي تتحوط ثم تحسب ربحها أو خسارتها من التحوط تُقيّم الأداة بمعيار خاطئ.'},
 {'type':'h','t':'المثال ٢: تعادل أسعار الفائدة'},
 {'type':'p','t':'سعر الفائدة المحلي ٥٪، والأجنبي ٢٪، والسعر الحالي ٣٫٧٥. ما السعر الآجل المتوقع لسنة؟'},
 {'type':'calc','title':'الحساب','lines':[
   ['نسبة الفرق = (١٫٠٥ ÷ ١٫٠٢)','١٫٠٢٩٤'],
   ['السعر الآجل = ٣٫٧٥ × ١٫٠٢٩٤','٣٫٨٦'],
   ['أي أن العملة الأجنبية تُتداول بعلاوة آجل',''],
   ['السبب','فائدتها أقل، فيعوّض الآجل الفرق']]},
 {'type':'p','t':'لو كان السعر الآجل في السوق ٣٫٩٥ بدلًا من ٣٫٨٦، لكان هناك فرق يمكن استغلاله بالاقتراض بالعملة الأجنبية والتحوط آجلًا. ووجود هذه الفرص نادرًا في الأسواق الفعالة لأن المراجحة تُغلقها، وظهورها المستمر مؤشر على تكاليف أو قيود لا على ذكاء.'},
 {'type':'h','t':'المثال ٣: الخيار مقابل الآجل'},
 {'type':'p','t':'التزام ١٬٠٠٠٬٠٠٠ دولار. الآجل ٣٫٧٨. وخيار شراء بسعر تنفيذ ٣٫٧٨ وعلاوة ٠٫٠٤ للدولار.'},
 {'type':'calc','title':'الحساب','lines':[
   ['تكلفة العلاوة = ١٬٠٠٠٬٠٠٠ × ٠٫٠٤','٤٠٬٠٠٠'],
   ['لو بقي السعر ٣٫٧٥: الخيار بلا استخدام','التكلفة ٣٧٥٠٬٠٠٠ + ٤٠٬٠٠٠ = ٣٧٩٠٬٠٠٠'],
   ['بالآجل في الحالتين','٣٬٧٨٠٬٠٠٠'],
   ['لو ارتفع السعر إلى ٣٫٩٥: الخيار يعطي ٣٬٧٨٠٬٠٠٠ + ٤٠٬٠٠٠','٣٬٨٢٠٬٠٠٠']]},
 {'type':'p','t':'الخيار يكلّف ٤٠٬٠٠٠ في كل الأحوال لكنه يحفظ الاستفادة إذا تحرك السعر في اتجاهك. والآجل أرخص إذا كنت تحتاج يقينًا ولا تريد دفع علاوة. والاختيار يعتمد على شهية الشركة للتقلب وقدرتها على تحمل العلاوة.'},
 {'type':'h','t':'المثال ٤: أثر التحوط على التقلب'},
 {'type':'p','t':'تعرض ١٠ ملايين دولار. في سيناريو ارتفاع السعر ١٠٪ تتغير التكلفة ٣٫٧٥ مليونًا، وفي سيناريو انخفاض ١٠٪ تنخفض بالمثل. التحوط بنسبة ٧٥٪.'},
 {'type':'calc','title':'الحساب','lines':[
   ['التعرض المكشوف بعد التحوط','٢٫٥ مليون دولار'],
   ['أثر حركة ١٠٪ على المكشوف = ٢٬٥٠٠٬٠٠٠ × ٠٫٣٧٥','٩٣٧٬٥٠٠'],
   ['مقابل ٣٬٧٥٠٬٠٠٠ بلا تحوط','انخفاض التقلب ٧٥٪'],
   ['تكلفة التحوط','الفرق الآجل على ٧٫٥ مليون']]},
 {'type':'p','t':'التحوط خفّض التقلب ٧٥٪ وترك ٢٥٪ مكشوفة عن قصد، لأن التعرض غير المؤكد قد يكون أقل من ١٠ ملايين، والتحوط الكامل عليه يخلق تعرضًا معاكسًا. وهذا هو الفرق بين سياسة تحوط مدروسة وحساب ساذج.'},
]

s5 = [
 {'type':'ul','items':[
  'التعرض ثلاثة أنواع: معاملة، وترجمة، واقتصادي.',
  'الاقتصادي أخطر لأنه لا يظهر في أي قيد.',
  'الآجل يثبت السعر، والخيار يدفع علاوة ويحفظ المرونة.',
  'المطابقة الطبيعية أرخص تحوط حين يتحقق الهيكل.',
  'تعادل القوة الشرائية يربط السعر بالفرق في التضخم.',
  'تعادل أسعار الفائدة يربط الفرق في الفائدة بالسعر الآجل.',
  'التحوط يخفض التقلب ولا يزيد العائد المتوقع.',
  'التحوط الكامل يمنع الاستفادة من حركة مواتية ويحوّل التقلب إلى تكلفة.',
  'مخاطر الدولة تُدار بالتنويع والتمويل المحلي والتأمين.',
  'يُفصل أثر العملة عن أثر التسعير في تحليل الهامش.'],
 },
 {'type':'note','t':'خطأ شائع: تقييم التحوط بالربح أو الخسارة عليه. الأداة تُقيّم بقدرتها على تخفيض تقلب التدفق بتكلفة معقولة، لا بسعر الصرف الذي تحقق. الحكم بالنتيجة بأثر رجعي يُنتج قرارات مضاربة لا تحوطًا.'},
 {'type':'note','t':'خطأ شائع آخر: التحوط بنسبة ١٠٠٪ على تعرض غير مؤكد. النتيجة تعرض معاكس إذا لم يتحقق التعرض المتوقع، وهو ما يسمى التحوط الزائد.'},
]

ar['summary'] = [
 {'type':'ul','items':[
  'التمويل الدولي إدارة تعرض لا توقع أسعار.',
  'المعاملة مقاسة، والترجمة محاسبية، والاقتصادي استراتيجي.',
  'الأدوات: آجل، مستقبلي، خيار، مبادلة، ومطابقة طبيعية.',
  'الآجل يقين بلا علاوة، والخيار مرونة بعلاوة.',
  'تعادل القوة الشرائية يربط السعر بفرق التضخم.',
  'تعادل أسعار الفائدة يربط الآجل بفرق الفائدة.',
  'التحوط يخفض التقلب لا يرفع العائد المتوقع.',
  'التحوط الجزئي يوازن اليقين بالمرونة.',
  'مخاطر الدولة تُعالج بعلاوة في معدل الخصم أو تعديل التدفقات.',
  'العملة الوظيفية تحدد أين يظهر فرق العملة.'].copy(),
 },
 {'type':'p','t':'الخلاصة: حدد التعرض أولًا، وطبّق سياسة مكتوبة بنسبة وأدوات، وقِس أثر العملة منفصلًا عن الأداء، ولا تجعل التحوط قرارًا بعد رؤية السعر.'},
]

ar['formulas'] = [
 {'n':'التعرض الصافي','f':'الالتزامات بالعملة − الإيرادات بالعملة','note':'بعد المطابقة الطبيعية'},
 {'n':'تكلفة العقد الآجل','f':'(السعر الآجل − السعر الحالي) × المبلغ','note':'تُقارن بعدم التحوط'},
 {'n':'السعر الآجل بتعادل الفائدة','f':'السعر الحالي × ((١ + فائدة محلية) ÷ (١ + فائدة أجنبية))','note':'للفترة نفسها'},
 {'n':'السعر المتوقع بتعادل القوة الشرائية','f':'السعر الحالي × ((١ + تضخم محلي) ÷ (١ + تضخم أجنبي))','note':'اتجاهي لا دقيق'},
 {'n':'تكلفة علاوة الخيار','f':'العلاوة × المبلغ','note':'تُدفع في كل الأحوال'},
 {'n':'نسبة التحوط','f':'المبلغ المحوط ÷ التعرض الصافي','note':'تُحدد بالسياسة'},
 {'n':'أثر حركة العملة على التكلفة','f':'المبلغ المكشوف × التغير في السعر','note':'على المكشوف فقط'},
 {'n':'معدل الخصم الدولي','f':'معدل الشركة + علاوة مخاطرة البلد','note':'أو تعديل التدفقات'},
]

ar['mcq'] = [
 {'q':'التزام مليون دولار وسعر حالي ٣٫٧٥ وآجل ٣٫٧٨. ما تكلفة التحوط الآجل مقابل السعر الحالي؟','opts':['٣٠٬٠٠٠','صفر','١٢٠٬٠٠٠','٣٬٧٨٠٬٠٠٠'],'a':0,'why':'(٣٫٧٨ − ٣٫٧٥) × ١٬٠٠٠٬٠٠٠ = ٣٠٬٠٠٠.'},
 {'q':'فائدة محلية ٥٪ وأجنبية ٢٪ وسعر ٣٫٧٥. ما السعر الآجل تقريبًا لسنة؟','opts':['٣٫٨٦','٣٫٦٤','٣٫٧٥','٤٫٠٠'],'a':0,'why':'٣٫٧٥ × (١٫٠٥ ÷ ١٫٠٢) ≈ ٣٫٨٦.'},
 {'q':'ما الذي يفعله التحوط بالعائد المتوقع والتقلب؟','opts':['يخفض التقلب ولا يزيد العائد المتوقع','يرفع الاثنين','يخفض الاثنين','لا يؤثر'],'a':0,'why':'التحوط أداة إدارة مخاطرة، وقيمته في تقليل التقلب لا في زيادة العائد.'},
 {'q':'ما أكبر خطر في التعرض الاقتصادي؟','opts':['أنه لا يظهر في أي قيد ويؤثر في التنافسية مستقبلًا','أنه يُترجم في النتيجة','أنه يُعترف في حقوق الملكية','أنه يخص الفروع فقط'],'a':0,'why':'يظهر كفقدان حصة سوقية بلا تغير في القيود، وقياسه طويل الأجل.'},
 {'q':'متى يُفضّل الخيار على العقد الآجل؟','opts':['عندما يكون المبلغ أو التاريخ غير مؤكد وتُحتاج مرونة','عندما تكون العلاوة مرتفعة','عندما يكون التعرض صفرًا','عندما يكون السعر ثابتًا'],'a':0,'why':'الخيار حق لا التزام، فيناسب التعرض غير المؤكد مقابل علاوة.'},
 {'q':'ما معنى تعادل أسعار الفائدة؟','opts':['أن فرق الفائدة بين عملتين ينعكس في السعر الآجل','أن أسعار الفائدة متساوية عالميًا','أن التضخم يحدد السعر','أن العملة لا تتغير'],'a':0,'why':'الفرق في الآجل يعوّض فرق الفائدة ويمنع المراجحة.'},
 {'q':'لماذا قد يكون التحوط بنسبة ١٠٠٪ خطأً؟','opts':['لأن التعرض قد لا يتحقق فينشأ تعرض معاكس','لأنه يخفض التقلب أكثر من اللازم','لأنه يرفع العائد','لأنه يلغي المطابقة'],'a':0,'why':'التحوط الزائد على تعرض غير مؤكد يخلق مخاطرة جديدة.'},
 {'q':'كيف يُعالج أثر العملة في تحليل الهامش؟','opts':['يُفصل عن أثر التسعير ويُعرض منفصلًا','يُدمج في الهامش التشغيلي','يُهمل لأنه غير متكرر','يُحسب في الضريبة'],'a':0,'why':'الفصل يسمح بمقارنة الأداء بين الفترات وبمعرفة مصدر التغير.'},
]

ar['essay'] = [
 {'q':'اشرح أنواع التعرض للعملة وأداة مناسبة لكل نوع.','a':[
   'تعرض المعاملة: التزام قائم محدد، ويُدار بعقد آجل أو خيار أو مطابقة.',
   'تعرض الترجمة: قوائم فرع أجنبي، ويُدار بمطابقة هيكل الأصول والالتزامات أو الاقتراض بالعملة نفسها.',
   'التعرض الاقتصادي: أثر السعر على التنافسية، ويُدار استراتيجيًا بتنويع الأسواق ومرونة التوريد وتحوط طويل الأجل.',
   'الترتيب في القياس: المعاملة أسهل، والترجمة محاسبية، والاقتصادي أصعب وأخطر.']},
 {'q':'اشرح تعادل القوة الشرائية وتعادل أسعار الفائدة واستخدامهما.','a':[
   'تعادل القوة الشرائية: السعر المستقبلي يتحدد بفرق التضخم، والعملة ذات التضخم الأعلى تنخفض.',
   'تعادل أسعار الفائدة: فرق الفائدة ينعكس في السعر الآجل، والعملة ذات الفائدة الأعلى تُتداول بخصم آجل.',
   'الأول تنبؤي طويل الأجل، والثاني يحدد تسعير الآجل ويمنع المراجحة.',
   'كلاهما تقريبي في المدى القصير لأن التدفقات والثقة والسياسة تحرك الأسعار.']},
 {'q':'كيف يُقرر حجم التحوط وكيف يُقيّم؟','a':[
   'يُحدد التعرض الصافي بعد المطابقة الطبيعية، وتُحدد نسبة التحوط في سياسة مكتوبة.',
   'يُختار بين الآجل والخيار بحسب اليقين المطلوب والمرونة المتاحة والعلاوة.',
   'يُقيّم التحوط بتخفيض تقلب التدفق مقابل تكلفته، لا بالربح أو الخسارة على الأداة.',
   'التحوط الجزئي يوازن اليقين بالمرونة ويجنب التعرض المعاكس على تعرض غير مؤكد.']},
]

en = {}
en['title'] = 'International Finance'
en['sub'] = 'Part 2 · Section B — currency exposure types, forwards, options and swaps, purchasing power parity and interest rate parity, the hedging decision and its effect on the result, and country risk and international capital budgeting, with worked numeric examples.'

en['tree'] = [
 {'t':'Exposure types','kids':['Transaction exposure on a firm obligation','Translation exposure on a subsidiary','Economic exposure on future competitiveness']},
 {'t':'Instruments','kids':['A forward fixes the rate','An option pays a premium and keeps flexibility','A currency swap exchanges flows','Futures are standardised']},
 {'t':'Price relationships','kids':['Purchasing power parity links inflation to the rate','Interest rate parity links the differential to the forward','A parity deviation is an opportunity or a risk']},
 {'t':'The hedging decision','kids':['Hedging lowers volatility, not expected return','Premium cost against certainty','Partial hedging by appetite']},
 {'t':'The international setting','kids':['Country, political and transfer risk','Discount at a rate reflecting country risk','Functional and reporting currency']},
]

e1 = [
 {'type':'p','t':'International finance deals with what happens when transactions cross borders: exports, imports, investment in another country, and borrowing in a currency other than your own. The practical question is not what the exchange rate will do, because that is unknowable, but what exposure exists and how it is managed with an instrument that fixes the cost in advance or caps the loss.'},
 {'type':'p','t':'The idea this chapter rests on: currency exposure has three types, each with a different instrument and management. Transaction exposure is a firm obligation in a foreign currency translated on settlement; translation exposure is a foreign subsidiary\'s statements translated into the parent currency; economic exposure is the effect of a rate change on the company\'s future competitiveness, the most dangerous and hardest to measure because it appears in no entry.'},
 {'type':'p','t':'Hedging does not raise the expected return, it lowers the volatility of the result. A hedging company pays a small cost (a premium or a forward differential) for certainty of cash flow, and that is justified because volatility itself has a cost: distress cost, refinancing cost, and the cost of being unable to plan. Hedging sold as a way to profit from currency moves is not hedging but speculation.'},
 {'type':'note','t':'The governing rule: hedging decisions are not made after seeing the rate or forecasting its direction, but on the existing exposure and a written policy setting the ratio, instruments and limits. A hedge made on a late decision becomes speculation with an accounting cover.'},
]

e2 = [
 {'type':'h','t':'1) Types of exposure'},
 {'type':'p','t':'Transaction exposure is specific and measurable: an export invoice or a loan in a foreign currency with a known date. It is managed with financial instruments, with matching (revenue in a currency against cost in the same currency), or by invoicing in the local currency. Translation exposure does not affect cash but equity, and is managed by matching the currency structure of assets and liabilities, or by borrowing in the same currency.'},
 {'type':'p','t':'Economic exposure is the effect of a rate change on the company\'s ability to compete: an exporter whose currency rises becomes more expensive in its markets and loses share with no entry changing. Its measurement is long term and its management strategic: diversifying markets, flexibility in sourcing, invoicing in the right currency, and hedging over several years.'},
 {'type':'h','t':'2) Hedging instruments'},
 {'type':'table','title':'What each instrument offers','head':['Instrument','What it does','Cost and flexibility'],
  'rows':[['Forward','Fixes the rate for a set date','No premium, but binds you to the rate'],
          ['Future','Like a forward but standardised and traded','Daily margin, more liquidity'],
          ['Option','The right, not the obligation, to buy or sell','Upfront premium, keeps the favourable side'],
          ['Currency swap','Exchanges principal and obligation in two currencies','Long-term hedge, implicit cost'],
          ['Natural matching','Revenue and cost in the same currency','No cost, needs the right structure']]},
 {'type':'p','t':'Choosing between a forward and an option is a choice between certainty and flexibility: a forward fixes the rate with no premium but forgoes a favourable move, while an option pays a premium and keeps the right to benefit. A company needing certain cash flow to service an obligation chooses the forward, and one needing flexibility on an uncertain amount chooses an option on part of the exposure.'},
 {'type':'h','t':'3) Purchasing power parity and interest rate parity'},
 {'type':'p','t':'Purchasing power parity holds that the future exchange rate is set by the inflation differential: the currency with higher inflation depreciates over time. It is used for directional forecasting and long-term analysis, but it does not work in the short run because rates move with capital flows, confidence and policy.'},
 {'type':'p','t':'Interest rate parity holds that the interest differential between two currencies is reflected in the forward rate, so the higher-interest currency trades at a forward discount. Its existence prevents arbitrage: if the forward differential exceeded the interest differential, one could borrow in one currency, deposit in the other and hedge forward with no risk. Deviations occur in practice because of transaction costs, capital controls and market liquidity.'},
 {'type':'h','t':'4) The hedging decision'},
 {'type':'p','t':'A hedge is measured on two effects: reducing the volatility of the result, and its cost. The cost may be an option premium, a forward differential or administration. The decision rests on the net exposure after natural matching and on a ratio set in advance, leaving the remainder open if appetite allows.'},
 {'type':'p','t':'The common error is hedging 100% always: full hedging forgoes a favourable move and turns volatility into a fixed cost, and can be expensive when the forward differential is large. Partial hedging, of 60 to 80% of confirmed exposure, balances certainty against flexibility and is what is commonly practised.'},
 {'type':'h','t':'5) Country risk and international budgeting'},
 {'type':'p','t':'Country risk includes political and regulatory risk, transfer risk (blocking the repatriation of profits), expropriation and currency disorder. It is managed by geographic diversification, local funding in the country itself, insurance, and a contractual structure that allows exit. In international capital budgeting, a country risk premium is added to the discount rate, or expected cash flows are adjusted for the probability of restrictions.'},
 {'type':'p','t':'Add to that the question of functional and reporting currency: which currency the operations are measured in, which currency the statements are prepared in, and how they are translated. The difference determines where the exchange difference appears: in profit or in equity. That is an accounting detail with an effect on distributable profit and on leverage ratios.'},
]

e3 = [
 {'type':'p','t':'The effect of international finance on the statements appears in several lines: exchange differences in profit, hedging instruments at fair value, translation differences in equity, and any foreign currency liability at its translated value. The reader needs to know which of those are realised and which are not, because the first affects cash profit and the second does not.'},
 {'type':'p','t':'On disclosure, the currency risk management policy and instruments matter, as does the exposure by currency, any hedge accounting (a documented hedging relationship), and the effect of a rate change on profit. Disclosure of exposure by currency matters more than saying the company "hedges", because the second says nothing about size.'},
 {'type':'p','t':'In management use, three numbers are tracked: the share of exposure hedged, the hedging cost as a share of revenue, and the effect of currency movement on margin. The third is what matters to management: a margin that fell two points because the currency moved must be separated from one that fell because of pricing.'},
]

e4 = [
 {'type':'h','t':'Example 1: forward against no hedge'},
 {'type':'p','t':'A liability of 1,000,000 dollars due in 90 days. The current rate is 3.75 and the forward rate 3.78.'},
 {'type':'calc','title':'The calculation','lines':[
   ['At the current rate = 1,000,000 × 3.75','3,750,000'],
   ['At the forward = 1,000,000 × 3.78','3,780,000'],
   ['Cost of hedging now','30,000 more'],
   ['If the rate rises to 3.90','a saving of 120,000'],
   ['If it falls to 3.65','a forgone benefit of 130,000']]},
 {'type':'p','t':'The forward saved nothing at the moment but fixed the cost. Its value is not in forecasting direction but in removing uncertainty, and that is the difference between hedging and speculation. A company that hedges and then computes its profit or loss on the hedge is judging the instrument by the wrong measure.'},
 {'type':'h','t':'Example 2: interest rate parity'},
 {'type':'p','t':'The local interest rate is 5%, the foreign rate 2%, and the current rate 3.75. What is the one-year forward rate?'},
 {'type':'calc','title':'The calculation','lines':[
   ['Differential ratio = (1.05 ÷ 1.02)','1.0294'],
   ['Forward rate = 3.75 × 1.0294','3.86'],
   ['So the foreign currency trades at a forward premium',''],
   ['The reason','Its interest is lower, so the forward offsets the difference']]},
 {'type':'p','t':'Had the market forward been 3.95 rather than 3.86, a differential could be exploited by borrowing the foreign currency and hedging forward. Such opportunities are rare in efficient markets because arbitrage closes them, and their persistence signals costs or controls rather than insight.'},
 {'type':'h','t':'Example 3: option against forward'},
 {'type':'p','t':'A liability of 1,000,000 dollars. The forward is 3.78. A call option at a strike of 3.78 costs a premium of 0.04 per dollar.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Premium cost = 1,000,000 × 0.04','40,000'],
   ['If the rate stays at 3.75, the option is unused','cost 3,750,000 + 40,000 = 3,790,000'],
   ['With the forward in either case','3,780,000'],
   ['If the rate rises to 3.95, the option gives 3,780,000 + 40,000','3,820,000']]},
 {'type':'p','t':'The option costs 40,000 in every case but preserves the benefit if the rate moves in your favour. The forward is cheaper when you need certainty and do not want to pay a premium. The choice depends on the company\'s tolerance for volatility and its ability to bear the premium.'},
 {'type':'h','t':'Example 4: the effect of hedging on volatility'},
 {'type':'p','t':'Exposure of 10 million dollars. In a 10% rate rise the cost changes by 3.75 million, and in a 10% fall it falls by the same. Hedging covers 75%.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Open exposure after hedging','2.5 million dollars'],
   ['Effect of a 10% move on the open part = 2,500,000 × 0.375','937,500'],
   ['Against 3,750,000 with no hedge','volatility cut by 75%'],
   ['The cost of hedging','the forward differential on 7.5 million']]},
 {'type':'p','t':'Hedging cut volatility by 75% and deliberately left 25% open, because the actual exposure may be less than 10 million and hedging it fully would create an opposite exposure. That is the difference between a considered hedging policy and a naive calculation.'},
]

e5 = [
 {'type':'ul','items':[
  'Exposure has three types: transaction, translation and economic.',
  'Economic exposure is the most dangerous because it appears in no entry.',
  'A forward fixes the rate; an option pays a premium and keeps flexibility.',
  'Natural matching is the cheapest hedge where the structure allows.',
  'Purchasing power parity links the rate to the inflation differential.',
  'Interest rate parity links the differential to the forward rate.',
  'Hedging lowers volatility and does not raise expected return.',
  'Full hedging forgoes favourable moves and turns volatility into a cost.',
  'Country risk is managed by diversification, local funding and insurance.',
  'The currency effect is separated from the pricing effect in margin analysis.'],
 },
 {'type':'note','t':'Common mistake: judging a hedge by the profit or loss on it. The instrument is judged by its ability to reduce cash flow volatility at a reasonable cost, not by the rate that happened. Judging in hindsight produces speculative decisions rather than hedges.'},
 {'type':'note','t':'Another common mistake: hedging 100% of an uncertain exposure. The result is an opposite exposure if the expected amount does not materialise, which is over-hedging.'},
]

en['summary'] = [
 {'type':'ul','items':[
  'International finance is managing exposure, not forecasting rates.',
  'Transaction is measurable, translation is accounting, economic is strategic.',
  'Instruments: forward, future, option, swap and natural matching.',
  'A forward gives certainty without a premium; an option gives flexibility for a premium.',
  'Purchasing power parity links the rate to the inflation differential.',
  'Interest rate parity links the forward to the interest differential.',
  'Hedging lowers volatility, not expected return.',
  'Partial hedging balances certainty against flexibility.',
  'Country risk is handled by a premium in the discount rate or adjusted cash flows.',
  'The functional currency determines where the exchange difference appears.'],
 },
 {'type':'p','t':'The conclusion: identify the exposure first, apply a written policy with a ratio and instruments, measure the currency effect separately from performance, and never make hedging a decision taken after seeing the rate.'},
]

en['formulas'] = [
 {'n':'Net exposure','f':'Liabilities in the currency − revenues in the currency','note':'After natural matching'},
 {'n':'Forward contract cost','f':'(Forward rate − current rate) × amount','note':'Compared with no hedge'},
 {'n':'Forward rate by interest parity','f':'Current rate × ((1 + local rate) ÷ (1 + foreign rate))','note':'For the same period'},
 {'n':'Expected rate by purchasing power parity','f':'Current rate × ((1 + local inflation) ÷ (1 + foreign inflation))','note':'Directional, not precise'},
 {'n':'Option premium cost','f':'Premium × amount','note':'Paid in every case'},
 {'n':'Hedge ratio','f':'Amount hedged ÷ net exposure','note':'Set by policy'},
 {'n':'Currency effect on cost','f':'Open amount × change in the rate','note':'On the open part only'},
 {'n':'International discount rate','f':'Company rate + country risk premium','note':'Or adjust the cash flows'},
]

en['mcq'] = [
 {'q':'A one million dollar liability, current rate 3.75 and forward 3.78. What is the cost of the forward against the current rate?','opts':['30,000','Zero','120,000','3,780,000'],'a':0,'why':'(3.78 − 3.75) × 1,000,000 = 30,000.'},
 {'q':'Local interest 5%, foreign 2%, current rate 3.75. What is the approximate one-year forward?','opts':['3.86','3.64','3.75','4.00'],'a':0,'why':'3.75 × (1.05 ÷ 1.02) ≈ 3.86.'},
 {'q':'What does hedging do to expected return and volatility?','opts':['It lowers volatility and does not raise expected return','It raises both','It lowers both','It has no effect'],'a':0,'why':'Hedging is a risk management tool, valued for lower volatility, not higher return.'},
 {'q':'What is the greatest danger of economic exposure?','opts':['It appears in no entry and affects future competitiveness','It is translated into profit','It is recognised in equity','It affects only subsidiaries'],'a':0,'why':'It shows as lost market share with no entry changing, and is measured over the long term.'},
 {'q':'When is an option preferred to a forward?','opts':['When the amount or date is uncertain and flexibility is needed','When the premium is high','When exposure is zero','When the rate is fixed'],'a':0,'why':'An option is a right rather than an obligation, suited to uncertain exposure for a premium.'},
 {'q':'What does interest rate parity mean?','opts':['That the interest differential is reflected in the forward rate','That interest rates are equal worldwide','That inflation sets the rate','That the currency never moves'],'a':0,'why':'The forward differential offsets the interest differential and prevents arbitrage.'},
 {'q':'Why can hedging 100% be a mistake?','opts':['Because the exposure may not materialise, creating an opposite exposure','Because it lowers volatility too much','Because it raises the return','Because it cancels matching'],'a':0,'why':'Over-hedging an uncertain exposure creates a new risk.'},
 {'q':'How is the currency effect treated in margin analysis?','opts':['Separated from the pricing effect and shown on its own','Merged into the operating margin','Ignored as non-recurring','Included in tax'],'a':0,'why':'Separation allows performance comparison and shows the source of the change.'},
]

en['essay'] = [
 {'q':'Explain the types of currency exposure and a suitable instrument for each.','a':[
   'Transaction exposure: a firm, measurable obligation, managed with a forward, an option or matching.',
   'Translation exposure: a foreign subsidiary\'s statements, managed by matching the currency structure of assets and liabilities or by borrowing in the same currency.',
   'Economic exposure: the effect of the rate on competitiveness, managed strategically by market diversification, sourcing flexibility and long-term hedging.',
   'Order of measurement: transaction is easiest, translation is accounting, economic is hardest and most dangerous.']},
 {'q':'Explain purchasing power parity and interest rate parity and their uses.','a':[
   'Purchasing power parity: the future rate is set by the inflation differential, and the higher-inflation currency depreciates.',
   'Interest rate parity: the interest differential is reflected in the forward rate, and the higher-interest currency trades at a forward discount.',
   'The first is a long-term forecasting relationship; the second prices forwards and prevents arbitrage.',
   'Both are approximate in the short run because flows, confidence and policy move rates.']},
 {'q':'How is the size of a hedge decided and how is it assessed?','a':[
   'Net exposure is determined after natural matching, and the hedge ratio is set in a written policy.',
   'The choice between forward and option follows the certainty required, the flexibility available and the premium.',
   'A hedge is assessed by the reduction in cash flow volatility against its cost, not by profit or loss on the instrument.',
   'Partial hedging balances certainty against flexibility and avoids an opposite exposure on an uncertain amount.']},
]

data = {
 'slug':'p2-10',
 'crumb_ar':'الجزء الثاني · القسم ب · الموضوع ١٠',
 'crumb_en':'Part 2 · Section B · Topic 10',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p2-10.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
