# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'عملية إعداد الموازنة الرأسمالية'
ar['sub'] = 'الجزء الثاني · القسم هـ — مراحل القرار الرأسمالي، والتدفقات النقدية ذات الصلة، والتكاليف الغارقة وتكلفة الفرصة، وأثر الاستهلاك والضريبة، ورأس المال العامل، والتقنين، والمراجعة اللاحقة، مع أمثلة رقمية محلولة.'

ar['tree'] = [
 {'t':'ما القرار الرأسمالي','kids':[
   'نقد اليوم مقابل نقد لاحق','طويل الأجل وغير قابل للتراجع بسهولة',
   'القرار يبدأ بتحديد المشروع']},
 {'t':'مراحل العملية','kids':[
   'تحديد ثم تقييم ثم اعتماد','تنفيذ ثم مراجعة لاحقة',
   'المراجعة تُعلّم القرار القادم']},
 {'t':'التدفقات ذات الصلة','kids':[
   'تزايدية وبعد الضريبة','الغارقة تُستبعد وتكلفة الفرصة تُضاف',
   'الاستهلاك ليس نقدًا لكن درعه النقدي نقد']},
 {'t':'رأس المال العامل والنهاية','kids':[
   'الاستثمار فيه تدفق خارج','يُسترد في نهاية العمر',
   'قيمة النهاية تُقدّر بحذر']},
 {'t':'التقنين والمراجعة','kids':[
   'سقف رأس المال يفرض ترتيبًا','الترتيب بالربحية لا بالحجم',
   'المراجعة تقارن الواقع بالخطة']},
]

s1 = [
 {'type':'p','t':'الموازنة الرأسمالية هي قرار إنفاق مبلغ كبير اليوم مقابل تدفقات نقدية لسنوات قادمة. وهي أهم قرارات الإدارة المالية لأنها تصنع طاقة المنشأة: المصنع الذي يُبنى اليوم يحدد ما تستطيع الشركة بيعه بعد خمس سنوات، والخطأ فيها لا يُصحّح بقرار تشغيلي. والقرار فيها لا يقبل التصحيح السريع، ولذلك تحتاج عملية لا تقديرًا فرديًا.'},
 {'type':'p','t':'والفكرة التي يقوم عليها الفصل: القرار الرأسمالي ليس حسابًا بل عملية. الحساب يأتي في خطوة واحدة منها، وأغلب الأخطاء لا تحدث في الحساب بل في تحديد المشروع وفي تقدير التدفقات. مشروع صحيح الحساب على تدفقات خاطئة يخرج بقرار خاطئ بثقة عالية، وهذه أخطر أنواع الأخطاء.'},
 {'type':'p','t':'والخطأ الأشهر هو حساب التدفقات من قائمة الدخل بدلًا من الحركة النقدية: تُؤخذ الأرباح المحاسبية كأنها نقد، ويُنسى الاستثمار في رأس المال العامل، ويُضاف الاستهلاك مرة ثانية. والنتيجة رقم يبدو معقولًا لكنه لا يمثل ما يخرج ويدخل فعليًا في خزينة الشركة.'},
 {'type':'note','t':'القاعدة الحاكمة: التدفق النقدي ذو الصلة هو التغير في نقد المنشأة الذي يحدث بسبب المشروع ولا يحدث بدونه. أي رقم لا يتغير بقرار القبول أو الرفض ليس له مكان في التحليل، وأي رقم يتغير بسبب المشروع يجب أن يكون فيه ولو لم يظهر في القوائم.'},
]

s2 = [
 {'type':'h','t':'١) أنواع المشاريع الرأسمالية'},
 {'type':'p','t':'المشاريع أربعة أنواع: إحلال بأصول مماثلة للحفاظ على الطاقة الحالية، وتوسّع بزيادة الطاقة في أسواق قائمة، ومنتجات أو أسواق جديدة، ومشاريع إلزامية للامتثال أو السلامة أو البيئة. ونوع المشروع يحدد طريقة التحليل: مشروع الإحلال يُقاس بمقارنة تكلفة الاستمرار بتكلفة الإحلال، والمشروع الإلزامي يُقاس بأقل تكلفة تحقق الامتثال لا بأعلى عائد.'},
 {'type':'p','t':'والمشروع الاستراتيجي قد يبدو ضعيف الأرقام وحده، لكنه يفتح خيارات لاحقة: دخول سوق يسمح بمنتجات أخرى، أو بناء قدرة تقنية تُستخدم في مشاريع لم تُطرح بعد. وهذا ما يسمّى الخيارات الحقيقية، وهو مبرر مشروع للقبول لكنه لا يُستخدم كمبرر عام لتجاوز الأرقام، بل يُقدَّر بقيمة صريحة.'},
 {'type':'h','t':'٢) مراحل العملية'},
 {'type':'p','t':'العملية خمس مراحل: تحديد المشروعات وتوليد الأفكار، ثم تقدير التدفقات وتقييمها، ثم الاعتماد والموافقة، ثم التنفيذ، ثم المراجعة اللاحقة. والمرحلة التي تُهمَل عادة هي الأخيرة، وهي التي تحسّن المراحل السابقة لأنها تكشف من يبالغ في التقديرات ومن يقلل.'},
 {'type':'p','t':'وفي مرحلة التقييم تُجمع التقديرات من الإدارات التشغيلية لا من الإدارة المالية وحدها، لأن من يعرف الطاقة الإنتاجية ومعدل العيوب وتكلفة الصيانة هو من يعمل على الخط. ودور المالية توحيد الافتراضات واختبار اتساقها، لا اختراع أرقام لا يعرفها أحد.'},
 {'type':'p','t':'والاعتماد يحتاج مستويات صلاحية: مبلغ معين لمدير المصنع، وأعلى لمجلس الإدارة. والصلاحية بلا سقف مالي واضح تُنتج قرارات كبيرة تُتخذ في مستوى منخفض بلا مراجعة. والمراجعة اللاحقة تُقارن التدفق الفعلي بالمقدّر بعد سنة أو سنتين، وتُستخدم في تحسين التقديرات القادمة لا في محاسبة الأشخاص.'},
 {'type':'h','t':'٣) التدفقات النقدية ذات الصلة'},
 {'type':'p','t':'التدفق ذو الصلة تزايدي: هو الفرق بين نقد المنشأة مع المشروع وبدونه، ويُحسب بعد الضريبة لأن الضريبة تدفق خارج حقيقي. ويُستبعد ما لا يتغير: التكاليف الغارقة التي دُفعت ولا تُسترد، والتكاليف الموزعة الثابتة التي لا تزيد بسبب المشروع.'},
 {'type':'p','t':'وتكلفة الفرصة تُضاف ولو لم تظهر في أي فاتورة: مبنى مملوك يُستخدم للمشروع كانت إيجاره الممكن ٨٠٬٠٠٠ سنويًا، فاستخدامه له تكلفة ٨٠٬٠٠٠ لا صفر. وإهمال تكلفة الفرصة يجعل المشروع يبدو أرخص مما هو، وهو خطأ شائع في المشروعات التي تستخدم أصولًا قائمة.'},
 {'type':'p','t':'والأثر على المشروعات القائمة يجب أن يُحسب: إذا أخذ المنتج الجديد مبيعات من منتج قديم، فالمبيعات المنتزعة ليست إيرادًا تزايديًا بل انتقال. وتجاهل هذا الأثر يُظهر المشروع مربحًا وهو ينقل ربحًا من مكان إلى مكان داخل الشركة نفسها، بلا قيمة مضافة.'},
 {'type':'p','t':'والاستهلاك ليس تدفقًا نقديًا لكنه يخفض الضريبة، فيُضاف درعه الضريبي. والطريقة الصحيحة هي حساب الضريبة بعد الاستهلاك ثم إضافة الاستهلاك، لا إضافة الاستهلاك دون أثر ضريبي. وهذا الفرق يغيّر النتيجة في المشروعات ذات الاستهلاك الكبير.'},
 {'type':'h','t':'٤) رأس المال العامل وقيمة النهاية'},
 {'type':'p','t':'المشروع يحتاج نقدًا في المخزون والمدينين، وهذا استثمار يُخرج نقدًا في بداية العمر ويُسترد في نهايته عند تصفية المخزون وتحصيل المدينين. وإغفاله يجعل المشروع يبدو أفضل مما هو، خاصة في المشروعات التي تبيع بالأجل أو تحتفظ بمخزون كبير.'},
 {'type':'p','t':'وقيمة النهاية تشمل استرداد رأس المال العامل وبيع الأصول بقيمتها السوقية المتوقعة بعد الضريبة على الربح أو الخسارة من البيع. ويُخطئ من يستخدم القيمة الدفترية، لأن النقد المستلم هو السعر السوقي لا الرقم المحاسبي.'},
 {'type':'h','t':'٥) التقنين والاختيار بين المشاريع'},
 {'type':'p','t':'حين يكون رأس المال محدودًا لا يمكن قبول كل مشروع صافي قيمته الحالية موجبة، فيجب الترتيب. والترتيب الصحيح بمؤشر الربحية أي صافي القيمة الحالية لكل وحدة استثمار، لأنه يقيس العائد على القيد النادر وهو رأس المال. والترتيب بحجم صافي القيمة الحالية المطلق يُفضّل المشاريع الكبيرة ويُهمل مشروعًا صغيرًا عائده أعلى لكل ريال.'},
 {'type':'p','t':'وفي حال وجود أكثر من قيد، كسقف رأس المال وسقف العمالة المتاحة معًا، يصبح الاختيار مسألة برمجة لا مسألة ترتيب بسيط، ويُحل بالاختيار بين التوليفات الممكنة. والمهم أن يُفصح عن القيد وأن يُدار بوعي، لأن القيد غير المعلن يُنتج اختيارًا اعتباطيًا.'},
 {'type':'h','t':'٦) المراجعة اللاحقة'},
 {'type':'p','t':'المراجعة اللاحقة تقارن التدفقات الفعلية بالمقدّرة وتشرح الفرق: هل كان الخطأ في السعر؟ في الحجم؟ في التكلفة؟ في مدة التنفيذ؟ والغرض تحسين التقدير لا معاقبة المقدّر، وإلا تعلّم الناس المبالغة في التقدير لتجنّب المساءلة، وهو ما يسمّى الانحياز الاستراتيجي في التقديرات.'},
 {'type':'p','t':'والمراجعة تكشف أيضًا المشروعات التي تغيّر شكلها أثناء التنفيذ، وهي كثيرة. والمشروع الذي يتضخم بلا مراجعة يستهلك رأس مال لم يُعتمد، وهذا سبب وجيه لأن تكون المراجعة على مراحل لا في النهاية فقط.'},
]

s3 = [
 {'type':'p','t':'في القوائم، يظهر القرار الرأسمالي في بند الاستثمار في الأصول الثابتة داخل التدفقات النقدية من الأنشطة الاستثمارية، وفي زيادة الأصول والاستهلاك في الميزانية، وفي التزامات التمويل إن مُوّل بقرض. والمحلل يقارن النقد المستثمر بالاستهلاك ليعرف هل الشركة تستثمر لتبقى أم تتقلّص.'},
 {'type':'p','t':'وفي الإفصاح، تُذكر الالتزامات الرأسمالية التعاقدية للمشروعات المعتمدة وغير المنفذة، لأنها التزام مستقبلي على النقد. وتُذكر أيضًا أي تغييرات في تقديرات الأعمار الإنتاجية أو قيم الإنقاذ لأنها تغيّر الاستهلاك والنتيجة. وإخفاء الالتزامات الرأسمالية يجعل التدفق الحر يبدو أعلى مما هو.'},
 {'type':'p','t':'وفي التطبيق الإداري، يُتابع كل مشروع معتمد بثلاثة أرقام: المبلغ المنفق مقابل المعتمد، والتدفق الفعلي مقابل المقدّر، وتاريخ الإنجاز مقابل الخطة. والانحراف في التاريخ وحده مهم، لأن تأخر سنة في مشروع تكلفة رأس ماله ١٠٪ يستهلك جزءًا من عائده قبل أن يبدأ.'},
]

s4 = [
 {'type':'h','t':'المثال ١: بناء التدفق النقدي من الصفر'},
 {'type':'p','t':'آلة تكلفتها ٥٠٠٬٠٠٠، عمرها ٤ سنوات بلا قيمة إنقاذ، واستهلاكها بالقسط الثابت. تزيد الإيراد ٤٠٠٬٠٠٠ سنويًا وتكلفة التشغيل النقدية ١٦٠٬٠٠٠، ومعدل الضريبة ٢٥٪، وتحتاج رأس مال عامل ٦٠٬٠٠٠ يُسترد في النهاية.'},
 {'type':'calc','title':'التدفق السنوي التشغيلي','lines':[['الاستهلاك السنوي','٥٠٠٬٠٠٠ ÷ ٤ = ١٢٥٬٠٠٠'],['الربح قبل الضريبة','٤٠٠٬٠٠٠ − ١٦٠٬٠٠٠ − ١٢٥٬٠٠٠ = ١١٥٬٠٠٠'],['الضريبة ٢٥٪','١١٥٬٠٠٠ × ٢٥٪ = ٢٨٬٧٥٠'],['الربح بعد الضريبة','١١٥٬٠٠٠ − ٢٨٬٧٥٠ = ٨٦٬٢٥٠'],['إضافة الاستهلاك','٨٦٬٢٥٠ + ١٢٥٬٠٠٠ = ٢١١٬٢٥٠']]},
 {'type':'p','t':'القراءة: التدفق السنوي ٢١١٬٢٥٠ في السنوات الأربع، والتدفق الابتدائي ٥٦٠٬٠٠٠ (٥٠٠٬٠٠٠ آلة + ٦٠٬٠٠٠ رأس مال عامل)، والتدفق في السنة الرابعة يزيد ٦٠٬٠٠٠ لاسترداد رأس المال العامل. ولو أُضيف الاستهلاك دون حساب الضريبة بعد خصمه لكان التدفق ٣٠٥٬٠٠٠ وهو خطأ يبالغ في العائد ٤٥٪.'},
 {'type':'h','t':'المثال ٢: التكاليف الغارقة وتكلفة الفرصة'},
 {'type':'p','t':'مشروع جديد: أنفقت الشركة ٧٠٬٠٠٠ على دراسة جدوى، وتستخدم مبنى مملوكًا إيجاره الممكن ٥٠٬٠٠٠ سنويًا، ويستهلك معدات قائمة كانت ستُباع بـ ٣٠٬٠٠٠.'},
 {'type':'calc','title':'ما يدخل في التدفق وما يخرج','lines':[['دراسة الجدوى','غارقة تُستبعد = ٠'],['المبنى المملوك','تكلفة فرصة = ٥٠٬٠٠٠ سنويًا'],['المعدات القائمة','تكلفة فرصة = ٣٠٬٠٠٠ في سنة الصفر'],['مجموع ما يُضاف ولم يظهر في فاتورة','٨٠٬٠٠٠ + تكلفة سنوية']]},
 {'type':'p','t':'القراءة: التكلفة الغارقة لا تدخل لأنها دُفعت في كل الأحوال، ودخولها هو ما يسمّى «الاستمرار لأننا دفعنا» وهو تبرير لا تحليل. وتكلفة الفرصة تدخل لأن المشروع يمنع بديلًا حقيقيًا، وإغفالها يجعل المشروع يبدو أرخص بـ ٨٠٬٠٠٠.'},
 {'type':'h','t':'المثال ٣: أثر الاستهلاك المعجّل على التدفق'},
 {'type':'p','t':'أصل بـ ٤٠٠٬٠٠٠، والتدفق التشغيلي قبل الضريبة ١٥٠٬٠٠٠ سنويًا، والضريبة ٢٥٪. مقارنة استهلاك بالقسط الثابت ٤ سنوات مقابل استهلاك معجّل ٤٠٪ ثم ٣٠٪ ثم ٢٠٪ ثم ١٠٪.'},
 {'type':'table','title':'الدرع الضريبي للاستهلاك','head':['السنة','قسط ثابت','درعه','معجّل','درعه'],'rows':[
   ['١','١٠٠٬٠٠٠','٢٥٬٠٠٠','١٦٠٬٠٠٠','٤٠٬٠٠٠'],
   ['٢','١٠٠٬٠٠٠','٢٥٬٠٠٠','١٢٠٬٠٠٠','٣٠٬٠٠٠'],
   ['٣','١٠٠٬٠٠٠','٢٥٬٠٠٠','٨٠٬٠٠٠','٢٠٬٠٠٠'],
   ['٤','١٠٠٬٠٠٠','٢٥٬٠٠٠','٤٠٬٠٠٠','١٠٬٠٠٠'],
   ['المجموع','٤٠٠٬٠٠٠','١٠٠٬٠٠٠','٤٠٠٬٠٠٠','١٠٠٬٠٠٠']]},
 {'type':'p','t':'القراءة: المجموع واحد، لكن التوقيت مختلف: المعجّل يعطي ٤٠٬٠٠٠ بدل ٢٥٬٠٠٠ في السنة الأولى. والتوقيت له قيمة لأن النقد المبكر يُستثمر، فيرتفع صافي القيمة الحالية ولو لم يتغير مجموع الدرع. وهذا سبب اختيار الاستهلاك المعجّل في القرارات الاستثمارية.'},
 {'type':'h','t':'المثال ٤: الترتيب في ظل سقف رأس المال'},
 {'type':'p','t':'ثلاثة مشاريع مستقلة، وسقف الاستثمار ٥٠٠٬٠٠٠.'},
 {'type':'table','title':'مؤشر الربحية','head':['المشروع','الاستثمار','صافي القيمة الحالية','مؤشر الربحية'],'rows':[
   ['أ','٤٠٠٬٠٠٠','٨٠٬٠٠٠','٠٫٢٠'],
   ['ب','٢٠٠٬٠٠٠','٦٠٬٠٠٠','٠٫٣٠'],
   ['ج','١٠٠٬٠٠٠','٢٥٬٠٠٠','٠٫٢٥']]},
 {'type':'calc','title':'الاختيار تحت السقف','lines':[['الترتيب بمؤشر الربحية','ب ثم ج ثم أ'],['ب + ج','٣٠٠٬٠٠٠ استثمار و٨٥٬٠٠٠ صافي قيمة'],['المتبقي','٢٠٠٬٠٠٠ لا تكفي للمشروع أ'],['البديل: أ وحده','٤٠٠٬٠٠٠ استثمار و٨٠٬٠٠٠ فقط']]},
 {'type':'p','t':'القراءة: ب + ج يعطيان ٨٥٬٠٠٠ بصافي قيمة أعلى من أ وحده بـ ٥٬٠٠٠ مع استثمار أقل ١٠٠٬٠٠٠. والترتيب بحجم صافي القيمة الحالية كان سيختار أ أولًا فيخسر ٥٬٠٠٠ ويستهلك رأس مال أكثر. والقاعدة أن الترتيب بالمؤشر ما دامت المشاريع قابلة للتجزئة ومستقلة.'},
]

s5 = [
 {'type':'ul','t':'نقاط للحفظ','items':[
   'التدفق ذو الصلة تزايدي وبعد الضريبة.',
   'التكلفة الغارقة تُستبعد، وتكلفة الفرصة تُضاف.',
   'الاستهلاك ليس نقدًا، ودرعه الضريبي نقد.',
   'رأس المال العامل يُخرج نقدًا في البداية ويُسترد في النهاية.',
   'قيمة النهاية بالسعر السوقي بعد الضريبة لا بالقيمة الدفترية.',
   'مع سقف رأس المال، الترتيب بمؤشر الربحية.',
   'المراجعة اللاحقة تُحسّن التقدير ولا تعاقب المقدّر.',
   'الأثر على المبيعات القائمة يُطرح من الإيراد التزايدي.']},
 {'type':'h','t':'أخطاء شائعة'},
 {'type':'p','t':'الخطأ الأول: استخدام الأرباح المحاسبية كتدفق نقدي. الثاني: إضافة الاستهلاك دون حساب الضريبة بعد خصمه. الثالث: إدخال التكلفة الغارقة. الرابع: إهمال تكلفة الفرصة للأصول المملوكة. الخامس: تجاهل رأس المال العامل. السادس: استخدام القيمة الدفترية لقيمة النهاية.'},
 {'type':'p','t':'والخطأ السابع: عدّ المبيعات المنتزعة من منتج قائم إيرادًا جديدًا. الثامن: الترتيب بحجم صافي القيمة الحالية تحت سقف رأس المال. التاسع: تجاهل أثر التضخم في التقديرات وفي معدل الخصم معًا أو في أحدهما فقط. العاشر: اعتماد المشروع بلا سقف صلاحية مالي واضح، فتتضخم المشروعات أثناء التنفيذ.'},
]

ar['summary'] = [
 {'type':'p','t':'الموازنة الرأسمالية عملية قبل أن تكون حسابًا: تحديد المشروع، ثم تقدير تدفقات تزايدية بعد الضريبة، ثم تقييم واعتماد، ثم تنفيذ ومراجعة لاحقة. وصحة القرار تعتمد على صحة التدفقات أكثر من اعتمادها على الطريقة، ولذلك تُستبعد الغارقة وتُضاف تكلفة الفرصة ويُحسب درع الاستهلاك ويُستثمر رأس المال العامل ويُسترد، وتُقدَّر قيمة النهاية بالسوق. ومع سقف رأس المال يُرتَّب بمؤشر الربحية لا بالحجم.'},
]

ar['formulas'] = [
 {'n':'التدفق التشغيلي','f':'(الإيراد − التكلفة النقدية − الاستهلاك) × (١ − الضريبة) + الاستهلاك','note':'أو (الإيراد − التكلفة النقدية)(١ − الضريبة) + الاستهلاك × الضريبة'},
 {'n':'الدرع الضريبي للاستهلاك','f':'الاستهلاك × معدل الضريبة','note':'قيمته في توقيته لا في مجموعه'},
 {'n':'التدفق الابتدائي','f':'تكلفة الأصل + رأس المال العامل + تكلفة الفرصة − حصيلة بيع الأصل المستبدل ± الضريبة','note':'الغارقة لا تدخل'},
 {'n':'مؤشر الربحية','f':'صافي القيمة الحالية ÷ الاستثمار الابتدائي','note':'أداة الترتيب عند سقف رأس المال'},
 {'n':'التدفق الحر','f':'التدفق التشغيلي − الاستثمار في الأصول الثابتة − التغير في رأس المال العامل','note':'يُقارن بالاستهلاك لقياس النمو'},
]

ar['mcq'] = [
 {'q':'أي بند لا يدخل في التدفقات النقدية ذات الصلة؟','opts':['دراسة جدوى دُفعت قبل القرار','تكلفة فرصة مبنى مملوك','زيادة رأس المال العامل','درع ضريبي للاستهلاك'],'a':0,'why':'التكلفة الغارقة دُفعت في كل الأحوال ولا تتغير بالقرار.'},
 {'q':'أصل بـ ٤٠٠٬٠٠٠ يُستهلك ٥ سنوات بلا قيمة إنقاذ، والضريبة ٢٥٪. الدرع الضريبي السنوي؟','opts':['٢٠٬٠٠٠','٨٠٬٠٠٠','١٠٠٬٠٠٠','٥٬٠٠٠'],'a':0,'why':'الاستهلاك ٨٠٬٠٠٠ × ٢٥٪ = ٢٠٬٠٠٠.'},
 {'q':'مشروع استثماره ٢٠٠٬٠٠٠ وصافي قيمته الحالية ٦٠٬٠٠٠. مؤشر الربحية؟','opts':['٠٫٣٠','٠٫٢٣','٣٫٣٣','١٫٣٠'],'a':0,'why':'٦٠٬٠٠٠ ÷ ٢٠٠٬٠٠٠ = ٠٫٣٠.'},
 {'q':'مع سقف رأس مال، كيف تُرتّب المشاريع المستقلة؟','opts':['بمؤشر الربحية','بحجم صافي القيمة الحالية','بفترة الاسترداد','بحجم الاستثمار'],'a':0,'why':'المؤشر يقيس العائد على القيد النادر وهو رأس المال.'},
 {'q':'لماذا يُفضّل الاستهلاك المعجّل في قرارات الاستثمار؟','opts':['لأنه يقدّم الدرع الضريبي فيقلل الضريبة مبكرًا','لأنه يزيد مجموع الاستهلاك','لأنه يخفض الضريبة النهائية','لأنه يرفع قيمة الأصل الدفترية'],'a':0,'why':'المجموع واحد لكن التوقيت أقرب فترتفع القيمة الحالية.'},
 {'q':'ما معالجة قيمة بيع أصل في نهاية عمر المشروع؟','opts':['تُدخل بالسعر السوقي بعد ضريبة الربح أو الخسارة من البيع','تُدخل بالقيمة الدفترية','لا تُدخل لأنها غير تشغيلية','تُدخل بمجموع الاستهلاك'],'a':0,'why':'النقد المستلم هو السعر السوقي، وضريبته أثر نقدي.'},
 {'q':'استخدام منتج جديد لمبنى مملوك كانت ستُؤجَّر بـ ٥٠٬٠٠٠ سنويًا. كيف يُعالج؟','opts':['تكلفة فرصة ٥٠٬٠٠٠ تُضاف سنويًا','لا يُعالج لأنه مملوك','تكلفة غارقة تُستبعد','يُعالج بالقيمة الدفترية'],'a':0,'why':'المشروع يمنع بديلًا حقيقيًا فيُحسب كتكلفة.'},
 {'q':'ما الغرض الأساسي من المراجعة اللاحقة؟','opts':['تحسين التقديرات القادمة','معاقبة من بالغ في التقدير','إعادة تقييم المشروع بالقيمة الحالية','تعديل القوائم السابقة'],'a':0,'why':'الغرض تعلّم تنظيمي، والعقاب يُنتج انحيازًا في التقدير.'},
]

ar['essay'] = [
 {'q':'اشرح مراحل عملية الموازنة الرأسمالية وما يُميّز كل مرحلة.','a':[
   'تحديد المشروعات وتوليد الأفكار من الإدارات التشغيلية والإدارة الاستراتيجية.',
   'تقدير التدفقات التزايدية بعد الضريبة مع تكلفة الفرصة ورأس المال العامل.',
   'التقييم بالطرق المخصومة والاعتماد بمستويات صلاحية مالية واضحة.',
   'التنفيذ بمتابعة المبلغ المنفق والتاريخ والتدفق الفعلي.',
   'المراجعة اللاحقة لمقارنة الفعلي بالمقدّر وتحسين التقديرات القادمة.']},
 {'q':'ما التدفقات ذات الصلة؟ اذكر ما يدخل وما يُستبعد ولماذا.','a':[
   'يدخل: التغير التزايدي في الإيراد والتكلفة النقدية بعد الضريبة.',
   'يدخل: درع الاستهلاك الضريبي، وتكلفة الفرصة للأصول المستخدمة.',
   'يدخل: الاستثمار في رأس المال العامل واسترداده، وقيمة النهاية بالسوق بعد الضريبة.',
   'يُستبعد: التكلفة الغارقة، والتكاليف الموزعة الثابتة، والفوائد إذا خُصمت في معدل الخصم.',
   'السبب أن الصلة تقاس بالتغير في نقد المنشأة بسبب المشروع فقط.']},
 {'q':'كيف يتعامل القرار مع سقف رأس المال، وما مخاطر التقنين؟','a':[
   'الترتيب بمؤشر الربحية لأن رأس المال هو القيد النادر.',
   'المقارنة بين التوليفات الممكنة عند تعدد القيود لا الترتيب البسيط.',
   'المخاطر: إهمال مشروعات صغيرة عالية العائد، وتجميد مشروعات استراتيجية.',
   'المعالجة: الإفصاح عن القيد وتحديد معايير الاختيار مسبقًا ومراجعة السقف دوريًا.']},
]

en = {}
en['title'] = 'The capital budgeting process'
en['sub'] = 'Part 2 · Section E — stages of the capital decision, relevant cash flows, sunk costs and opportunity cost, depreciation and tax, working capital, rationing and post-audit, with worked examples.'

en['tree'] = [
 {'t':'What a capital decision is','kids':[
   'Cash today for cash later','Long term and hard to reverse',
   'It starts with defining the project']},
 {'t':'The stages','kids':[
   'Identify, evaluate, approve','Implement, then post-audit',
   'The audit teaches the next decision']},
 {'t':'Relevant cash flows','kids':[
   'Incremental and after tax','Sunk costs out, opportunity cost in',
   'Depreciation is not cash but its shield is']},
 {'t':'Working capital and terminal value','kids':[
   'Investment in it is an outflow','Recovered at the end',
   'Estimate terminal value with care']},
 {'t':'Rationing and audit','kids':[
   'A capital cap forces ranking','Rank by profitability not size',
   'The audit compares actual with plan']},
]

e1 = [
 {'type':'p','t':'Capital budgeting is the decision to spend a large sum today for cash flows over years. It matters most because it builds the company\'s capacity: the plant built today decides what the company can sell in five years, and a mistake here cannot be fixed by an operating decision. It is hard to reverse, so it needs a process rather than one person\'s estimate.'},
 {'type':'p','t':'The idea behind this chapter: the capital decision is a process, not a calculation. The calculation is one step inside it, and most errors happen in defining the project and estimating its cash flows, not in the arithmetic. A correct calculation on wrong cash flows produces a wrong decision with high confidence, which is the most dangerous kind.'},
 {'type':'p','t':'The commonest mistake is taking cash flows from the income statement: accounting profit treated as cash, working capital investment forgotten, depreciation added twice. The result looks plausible but does not represent what actually leaves and enters the company\'s bank account.'},
 {'type':'note','t':'The governing rule: a relevant cash flow is the change in the company\'s cash that happens because of the project and would not happen without it. Any figure that does not change with accept or reject has no place in the analysis, and any figure that does change belongs in it even if no invoice shows it.'},
]

e2 = [
 {'type':'h','t':'1) Types of capital project'},
 {'type':'p','t':'Four types: replacement of like-for-like assets to keep current capacity, expansion of capacity in existing markets, new products or markets, and mandatory projects for compliance, safety or environment. The type decides the analysis: a replacement is judged by comparing the cost of continuing with the cost of replacing, and a mandatory project by the least cost way to comply, not the highest return.'},
 {'type':'p','t':'A strategic project may look weak on its own numbers yet open later options: entry into a market that allows other products, or a technical capability used in projects not yet proposed. These are real options, a valid reason to accept, but not a general excuse to override numbers; the option is valued explicitly.'},
 {'type':'h','t':'2) The stages'},
 {'type':'p','t':'Five stages: identify and generate ideas, estimate and evaluate cash flows, approve, implement, then post-audit. The stage usually skipped is the last, and it is the one that improves the others because it shows who overestimates and who underestimates.'},
 {'type':'p','t':'Estimates come from operating managers, not from finance alone, because the people who know capacity, defect rates and maintenance cost work on the line. Finance\'s role is to align and test assumptions, not to invent figures nobody owns.'},
 {'type':'p','t':'Approval needs authority limits: one amount for a plant manager, a higher one for the board. Limits without a clear ceiling produce large decisions taken at a low level without review. The post-audit compares actual cash flow with the estimate after a year or two and is used to improve future estimates, not to blame people.'},
 {'type':'h','t':'3) Relevant cash flows'},
 {'type':'p','t':'A relevant flow is incremental: the difference between the company\'s cash with the project and without it, computed after tax because tax is a real outflow. What does not change is excluded: sunk costs already paid and unrecoverable, and allocated fixed costs that do not rise with the project.'},
 {'type':'p','t':'Opportunity cost is added even with no invoice: a company-owned building used by the project could have been rented for 80,000 a year, so using it costs 80,000, not zero. Ignoring opportunity cost makes a project look cheaper than it is, a frequent error where existing assets are used.'},
 {'type':'p','t':'The effect on existing products must be counted: if the new product takes sales from an old one, the diverted sales are a transfer, not incremental revenue. Ignoring the effect shows a project as profitable while it moves profit from one place to another inside the same company with no value added.'},
 {'type':'p','t':'Depreciation is not a cash flow but it reduces tax, so its tax shield is added. The correct method computes tax after depreciation then adds depreciation back, rather than adding depreciation with no tax effect. The difference changes the answer in projects with heavy depreciation.'},
 {'type':'h','t':'4) Working capital and terminal value'},
 {'type':'p','t':'A project needs cash tied up in inventory and receivables, an investment that leaves the company at the start and returns at the end when inventory is liquidated and receivables collected. Ignoring it flatters the project, especially where sales are on credit or inventory is large.'},
 {'type':'p','t':'Terminal value includes recovery of working capital and sale of assets at expected market value after tax on the gain or loss. Using book value is a mistake: the cash received is the market price, not the accounting number.'},
 {'type':'h','t':'5) Rationing and choosing between projects'},
 {'type':'p','t':'When capital is limited, not every positive NPV project can be taken, so ranking is needed. The right ranking is the profitability index, NPV per unit of investment, because it measures the return on the scarce constraint, which is capital. Ranking by absolute NPV favours large projects and ignores a small project with a higher return per riyal.'},
 {'type':'p','t':'With more than one constraint, such as a capital cap and a limit on available staff together, the choice becomes a programming problem solved by comparing feasible combinations rather than simple ranking. The constraint should be disclosed and managed knowingly, since an undisclosed constraint produces arbitrary choices.'},
 {'type':'h','t':'6) The post-audit'},
 {'type':'p','t':'The post-audit compares actual with estimated cash flows and explains the gap: was the error in price, volume, cost or the implementation period? The purpose is better estimation, not punishment, because punishment teaches people to pad estimates to avoid blame, the strategic bias in capital budgeting.'},
 {'type':'p','t':'The audit also reveals projects that changed shape during implementation, which is common. A project that expands without review consumes capital that was never approved, a good reason to audit at stages rather than only at the end.'},
]

e3 = [
 {'type':'p','t':'In the statements, the decision appears as capital expenditure in investing cash flows, in the rise in assets and depreciation on the balance sheet, and in financing liabilities if debt funded it. The analyst compares cash invested with depreciation to see whether the company invests to stay or is shrinking.'},
 {'type':'p','t':'Disclosure includes contractual capital commitments for approved but unexecuted projects, because they are a future claim on cash. Changes in estimated useful lives or residual values are disclosed because they change depreciation and profit. Hiding capital commitments makes free cash flow look higher than it is.'},
 {'type':'p','t':'In management use, each approved project is tracked on three numbers: amount spent against approved, actual cash flow against estimate, and completion date against plan. A date slip alone matters: a one-year delay on a project with a 10% cost of capital consumes part of its return before it starts.'},
]

e4 = [
 {'type':'h','t':'Example 1: building the cash flow from scratch'},
 {'type':'p','t':'A machine costs 500,000, has a four-year life and no residual value, and is depreciated straight line. It adds 400,000 of revenue a year and 160,000 of cash operating cost. Tax is 25% and working capital of 60,000 is needed and recovered at the end.'},
 {'type':'calc','title':'Annual operating cash flow','lines':[['Annual depreciation','500,000 ÷ 4 = 125,000'],['Profit before tax','400,000 − 160,000 − 125,000 = 115,000'],['Tax at 25%','115,000 × 25% = 28,750'],['Profit after tax','115,000 − 28,750 = 86,250'],['Add back depreciation','86,250 + 125,000 = 211,250']]},
 {'type':'p','t':'Reading: 211,250 a year for four years, an initial outflow of 560,000 (machine plus working capital), and 60,000 more in year four from recovering working capital. Adding depreciation without computing tax after it would give 305,000, overstating the return by 45%.'},
 {'type':'h','t':'Example 2: sunk cost and opportunity cost'},
 {'type':'p','t':'A new project: the company already spent 70,000 on a feasibility study, will use a building it owns that could be rented for 50,000 a year, and will use existing equipment that could have been sold for 30,000.'},
 {'type':'calc','title':'What enters the cash flow','lines':[['Feasibility study','sunk, excluded = 0'],['Owned building','opportunity cost = 50,000 a year'],['Existing equipment','opportunity cost = 30,000 at time zero'],['Total added with no invoice','80,000 plus the annual cost']]},
 {'type':'p','t':'Reading: the sunk cost is excluded because it is paid either way, and including it is the "we already paid" justification rather than analysis. Opportunity cost enters because the project blocks a real alternative, and ignoring it makes the project look 80,000 cheaper.'},
 {'type':'h','t':'Example 3: accelerated depreciation and cash flow'},
 {'type':'p','t':'An asset of 400,000 with pre-tax operating cash flow of 150,000 and 25% tax. Compare straight-line over four years with 40%, 30%, 20% and 10% accelerated rates.'},
 {'type':'table','title':'Depreciation tax shield','head':['Year','Straight line','Shield','Accelerated','Shield'],'rows':[
   ['1','100,000','25,000','160,000','40,000'],
   ['2','100,000','25,000','120,000','30,000'],
   ['3','100,000','25,000','80,000','20,000'],
   ['4','100,000','25,000','40,000','10,000'],
   ['Total','400,000','100,000','400,000','100,000']]},
 {'type':'p','t':'Reading: the total is the same but the timing differs, with 40,000 instead of 25,000 in year one. Timing has value because early cash can be invested, so NPV rises even though total shield does not. That is why accelerated depreciation is preferred in investment decisions.'},
 {'type':'h','t':'Example 4: ranking under a capital cap'},
 {'type':'p','t':'Three independent projects and a 500,000 investment cap.'},
 {'type':'table','title':'Profitability index','head':['Project','Investment','NPV','Profitability index'],'rows':[
   ['A','400,000','80,000','0.20'],
   ['B','200,000','60,000','0.30'],
   ['C','100,000','25,000','0.25']]},
 {'type':'calc','title':'Choice under the cap','lines':[['Rank by profitability index','B then C then A'],['B plus C','300,000 invested and 85,000 NPV'],['Remaining','200,000, not enough for A'],['Alternative: A alone','400,000 invested and only 80,000']]},
 {'type':'p','t':'Reading: B plus C give 85,000, which is 5,000 more than A alone while investing 100,000 less. Ranking by absolute NPV would have picked A first, losing 5,000 and tying up more capital. Ranking by index works while projects are independent and divisible.'},
]

e5 = [
 {'type':'ul','t':'Memory points','items':[
   'A relevant flow is incremental and after tax.',
   'Sunk costs are excluded; opportunity costs are included.',
   'Depreciation is not cash; its tax shield is.',
   'Working capital goes out at the start and returns at the end.',
   'Terminal value uses market price after tax, not book value.',
   'Under a capital cap, rank by profitability index.',
   'The post-audit improves estimates, it does not punish.',
   'Sales taken from existing products are deducted from incremental revenue.']},
 {'type':'h','t':'Common mistakes'},
 {'type':'p','t':'Using accounting profit as cash flow. Adding depreciation without computing tax after it. Including a sunk cost. Ignoring the opportunity cost of owned assets. Forgetting working capital. Using book value for terminal value.'},
 {'type':'p','t':'Also: counting diverted sales as new revenue. Ranking by absolute NPV under a capital cap. Treating inflation in the estimates but not the discount rate, or the reverse. Approving a project without a clear financial authority ceiling, so it grows during implementation.'},
]

en['summary'] = [
 {'type':'p','t':'Capital budgeting is a process before it is a calculation: define the project, estimate incremental after-tax cash flows, evaluate and approve, implement, then audit. The decision rests more on the cash flows than on the method, so sunk costs are excluded, opportunity cost is added, the depreciation shield is computed, working capital is invested and recovered, and terminal value is estimated at market. Under a capital cap, rank by profitability index rather than size.'},
]

en['formulas'] = [
 {'n':'Operating cash flow','f':'(Revenue − cash cost − depreciation) × (1 − tax) + depreciation','note':'Or (Revenue − cash cost)(1 − tax) + depreciation × tax'},
 {'n':'Depreciation tax shield','f':'Depreciation × tax rate','note':'Value lies in its timing, not its total'},
 {'n':'Initial cash flow','f':'Asset cost + working capital + opportunity cost − proceeds of replaced asset ± tax','note':'Sunk costs excluded'},
 {'n':'Profitability index','f':'NPV ÷ initial investment','note':'The ranking tool under a capital cap'},
 {'n':'Free cash flow','f':'Operating cash flow − capital expenditure − change in working capital','note':'Compared with depreciation to see growth'},
]

en['mcq'] = [
 {'q':'Which item is excluded from relevant cash flows?','opts':['A feasibility study paid before the decision','The opportunity cost of an owned building','An increase in working capital','The depreciation tax shield'],'a':0,'why':'A sunk cost is paid either way and does not change with the decision.'},
 {'q':'An asset of 400,000 depreciated over five years with no residual value and 25% tax. Annual tax shield?','opts':['20,000','80,000','100,000','5,000'],'a':0,'why':'Depreciation is 80,000 × 25% = 20,000.'},
 {'q':'A project invests 200,000 with an NPV of 60,000. Profitability index?','opts':['0.30','0.23','3.33','1.30'],'a':0,'why':'60,000 ÷ 200,000 = 0.30.'},
 {'q':'With a capital cap, how are independent projects ranked?','opts':['By profitability index','By absolute NPV','By payback','By size of investment'],'a':0,'why':'The index measures return on the scarce constraint, capital.'},
 {'q':'Why is accelerated depreciation preferred in investment decisions?','opts':['It brings the tax shield forward, cutting tax sooner','It raises total depreciation','It lowers the final tax bill','It raises the asset book value'],'a':0,'why':'The total is the same but earlier cash raises present value.'},
 {'q':'How is the sale of an asset at the end of a project treated?','opts':['At market price after tax on the gain or loss','At book value','Excluded as non-operating','At accumulated depreciation'],'a':0,'why':'Cash received is the market price and its tax is a cash effect.'},
 {'q':'A new product uses an owned building that could be rented for 50,000 a year. How is it treated?','opts':['A 50,000 annual opportunity cost','Nothing, because it is owned','A sunk cost, excluded','At book value'],'a':0,'why':'The project blocks a real alternative, so it is a cost.'},
 {'q':'What is the main purpose of the post-audit?','opts':['Improving future estimates','Punishing those who overestimated','Re-evaluating the project at present value','Restating prior statements'],'a':0,'why':'Its purpose is organizational learning, and blame creates estimate bias.'},
]

en['essay'] = [
 {'q':'Explain the stages of the capital budgeting process and what each one does.','a':[
   'Identifying projects and generating ideas from operating and strategic management.',
   'Estimating incremental after-tax cash flows with opportunity cost and working capital.',
   'Evaluating with discounted methods and approving against clear financial authority limits.',
   'Implementing with tracking of amount spent, date and actual cash flow.',
   'Post-auditing to compare actual with estimate and improve future estimates.']},
 {'q':'What are relevant cash flows? State what enters and what is excluded, and why.','a':[
   'In: the incremental change in revenue and cash cost after tax.',
   'In: the depreciation tax shield and the opportunity cost of assets used.',
   'In: working capital investment and its recovery, and terminal value at market after tax.',
   'Out: sunk costs, allocated fixed costs, and interest if it is in the discount rate.',
   'The reason is that relevance is measured by the change in company cash caused by the project.']},
 {'q':'How does the decision work under a capital cap, and what are the risks of rationing?','a':[
   'Rank by profitability index because capital is the scarce constraint.',
   'Compare feasible combinations when several constraints bind rather than simple ranking.',
   'Risks: ignoring small high-return projects and shelving strategic projects.',
   'Treatment: disclose the constraint, set selection criteria in advance, and review the cap periodically.']},
]

data = {
 'slug':'p2-15',
 'crumb_ar':'الجزء الثاني · القسم هـ · الموضوع ١٥',
 'crumb_en':'Part 2 · Section E · Topic 15',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p2-15.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
