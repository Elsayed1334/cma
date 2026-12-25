# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'مخاطر المؤسسة وإدارتها'
ar['sub'] = 'الجزء الثاني · القسم د — معنى المخاطرة، وشهية المخاطر، وخطوات إدارة المخاطر، وتقييم الأثر والاحتمال، والاستجابات الأربع، والتحوّط والتأمين، ومؤشرات المخاطر، مع أمثلة رقمية محلولة.'

ar['tree'] = [
 {'t':'ما المخاطرة','kids':[
   'عدم اليقين في النتيجة','فرصة ومصدر خسارة في الوقت نفسه',
   'تُقاس بالأثر والاحتمال معًا']},
 {'t':'الشهية والتحمّل','kids':[
   'الشهية ما تقبله الإدارة طوعًا','التحمّل أقصى خسارة يمكن استيعابها',
   'الحد بينهما يُكتب لا يُفترض']},
 {'t':'التعريف والتقييم','kids':[
   'حصر المصادر قبل قياسها','مصفوفة الأثر والاحتمال',
   'الخسارة المتوقعة = أثر × احتمال']},
 {'t':'الاستجابات الأربع','kids':[
   'تجنّب وتخفيض ونقل وقبول','الاختيار بحسب صافي المنفعة',
   'التحوّط والتأمين أدوات نقل']},
 {'t':'المتابعة والإبلاغ','kids':[
   'مؤشرات مخاطر مبكرة','تقرير للمجلس وحدود واضحة',
   'الإفصاح عن المخاطر الجوهرية']},
]

s1 = [
 {'type':'p','t':'المخاطرة هي عدم اليقين في النتيجة، وهي ليست الخسارة نفسها بل احتمالها. والمنشأة التي تتعامل مع المخاطرة كشيء يجب إزالته تُخطئ، لأن إزالة كل المخاطر تُزيل كل العائد: القرار الذي لا يحتمل خسارة لا يحتمل ربحًا. والمطلوب ليس تجنّب المخاطرة بل تحمّلها بوعي، أي معرفة نوعها وحجمها ومن يتحملها ومقابل ماذا.'},
 {'type':'p','t':'والفكرة التي يقوم عليها الفصل: إدارة المخاطر ليست نشاطًا منفصلًا عن القرار، بل هي طريقة لاتخاذ القرار. كل قرار استثماري أو تشغيلي يحمل مخاطرة، والسؤال ليس هل نتحمل المخاطرة بل أي مخاطرة نتحملها وبأي حجم ومقابل أي عائد. وهذا يجعل إدارة المخاطر جزءًا من التخطيط لا وظيفة إدارية تُضاف إليه.'},
 {'type':'p','t':'والخطأ الأشهر هو الخلط بين المخاطرة والشك: المخاطرة قابلة للتقدير باحتمال وأثر، والشك لا يُقدّر. فحين تكون الاحتمالات معروفة تقريبًا يمكن حساب خسارة متوقعة وبناء قرار عليها، وحين لا تكون معروفة يبقى القرار اجتهادًا يجب أن يُحاط بحدود وقدرة على الاستيعاب. والتعامل مع الشك كأنه مخاطرة مقاسة هو مصدر الثقة الزائدة التي تُسقط المنشآت.'},
 {'type':'note','t':'القاعدة الحاكمة: المخاطرة تُدار بقرار مكتوب عن مقدار ما نقبله، لا بتقدير شخصي عند كل حدث. والحدود المكتوبة هي ما يمنع أن يصبح تجنّب الخسارة ردّ فعل متأخرًا بعد أن تكون الخسارة قد وقعت.'},
]

s2 = [
 {'type':'h','t':'١) تعريف المخاطرة وأنواعها'},
 {'type':'p','t':'تُعرّف المخاطرة بأنها أثر عدم اليقين على الأهداف. وهذا التعريف يجعلها نسبية: الحدث نفسه مخاطرة لهدف وفرصة لهدف آخر. وتُصنّف عادة إلى مخاطر استراتيجية تتعلق بالسوق والمنافسة والتقنية، ومخاطر تشغيلية تتعلق بالعمليات والأفراد والأنظمة، ومخاطر مالية تتعلق بأسعار الفائدة والعملات والسيولة والائتمان، ومخاطر امتثال تتعلق بالقوانين واللوائح.'},
 {'type':'p','t':'والتصنيف ليس أكاديميًا بل عملي: كل نوع له مالك وله أداة قياس وله استجابة مختلفة. المخاطرة المالية تُقاس بأرقام وتُدار بالتحوّط، والمخاطرة التشغيلية تُقاس بمعدل التكرار وحجم الخسارة وتُدار بالضوابط، ومخاطرة الامتثال تُدار بالسياسات والمراجعة. والخلط بينها يؤدي إلى استجابة خاطئة، كتأمين مخاطرة سمعة أو تحوّط مخاطرة تشغيلية.'},
 {'type':'h','t':'٢) شهية المخاطر وتحمّلها'},
 {'type':'p','t':'شهية المخاطر هي مقدار المخاطرة التي تقبلها المنشأة طوعًا لتحقيق أهدافها، وتحمّل المخاطر هو أقصى خسارة تستطيع استيعابها دون تهديد بقائها. والشهية قرار إدارة ومجلس، والتحمّل حد مالي يُحسب من رأس المال والسيولة والتدفقات. والفجوة بينهما هي المساحة التي تعمل فيها إدارة المخاطر.'},
 {'type':'p','t':'والشهية تُعبّر عنها حدود قابلة للقياس: أقصى تعرّض لعملة، وأقصى نسبة تركّز لدى عميل، وأقصى خسارة تشغيلية مقبولة سنويًا، وأدنى تصنيف ائتماني مسموح للمتعاملين. والشهية التي تُكتب كلمات بلا أرقام لا تُطبّق، لأنها لا تعطي أحدًا حدًا يُوقف عنده.'},
 {'type':'h','t':'٣) خطوات إدارة المخاطر'},
 {'type':'p','t':'العملية خمس خطوات: تحديد الأهداف والسياق، ثم تعريف المخاطر، ثم تقييمها، ثم اختيار الاستجابة، ثم المتابعة والإبلاغ. والترتيب مهم لأن التقييم بلا تعريف يُنتج قائمة مخاطر عامة لا تُدار، والاستجابة بلا متابعة تُنتج خطة على ورق.'},
 {'type':'p','t':'وفي التعريف تُستخدم أدوات: ورش العمل مع الإدارات، وتحليل سجلات الخسائر السابقة، ومسح العمليات خطوة بخطوة، ومقارنة بالممارسات في القطاع. والهدف ليس إحصاء كل شيء بل الوصول إلى قائمة قصيرة من المخاطر الجوهرية المرتبطة بالأهداف، لأن القائمة الطويلة تُشتت الموارد وتُخفي ما يهم.'},
 {'type':'h','t':'٤) تقييم المخاطر: الأثر والاحتمال'},
 {'type':'p','t':'يُقيّم كل خطر بأثر مالي واحتمال وقوع، ويُضرب الاثنان لإنتاج الخسارة المتوقعة. ويُستخدم التقييم بصيغتين: تقييم جوهري قبل الضوابط، وتقييم متبقٍ بعدها. والفرق بينهما يقيس فاعلية الضوابط، وهو ما يجب أن يُعرض على الإدارة لأن الضابط الذي لا يخفض المخاطرة ليس ضابطًا بل إجراء.'},
 {'type':'p','t':'ومصفوفة الأثر والاحتمال تصنّف المخاطر إلى مناطق: عالية عالية تُعالج أولًا، ومنخفضة منخفضة تُقبل وتُراقب. وخطرها أن الأرقام فيها تقديرية، فيجب أن يُسند التقدير إلى بيانات حيث توجد، وأن يُراجع دوريًا لا أن يُثبّت عند أول تقدير.'},
 {'type':'p','t':'ويُفرّق بين الخسارة المتوقعة والخسارة غير المتوقعة: الأولى تُحتسب في التكلفة، والثانية تُغطى برأس المال. والخسارة القصوى المحتملة تُستخدم لقياس ما يجب أن يتحمله رأس المال. وهذا التمييز هو أساس التسعير التأميني وتحديد الاحتياطيات.'},
 {'type':'h','t':'٥) الاستجابات الأربع'},
 {'type':'p','t':'الاستجابات أربع: التجنّب بإلغاء النشاط، والتخفيض بالضوابط والعمليات، والنقل إلى طرف آخر بالتأمين أو التحوّط أو التعاقد، والقبول بالوعي والمراقبة. والاختيار يُبنى على مقارنة تكلفة الاستجابة بالخسارة المتوقعة التي تُجنّبها، لا على تفضيل شخصي.'},
 {'type':'p','t':'والتجنّب ليس دائمًا الأفضل: تجنّب نشاط مربح لتجنّب خسارة محتملة صغيرة يخفض قيمة المنشأة. والقبول ليس إهمالًا إذا كان مكتوبًا بحدود ومتابعة. والخطر الحقيقي هو القبول الضمني، أي أن يبقى الخطر بلا قرار صريح لأن أحدًا لم يعالجه.'},
 {'type':'p','t':'وفي النقل، التأمين ينقل المخاطر ذات التكرار المنخفض والأثر المرتفع، والتحوّط ينقل مخاطر الأسعار والفوائد والعملات بأدوات مالية. والتأمين لا يزيل المخاطرة بل يحوّلها إلى تكلفة ثابتة، فإذا كان قسط التأمين أعلى من الخسارة المتوقعة بكثير فالقرار ليس تحوّطًا بل شراء راحة.'},
 {'type':'h','t':'٦) التحوّط والتنويع'},
 {'type':'p','t':'التحوّط يعني اتخاذ مركز معاكس لمركز قائم لتثبيت نتيجة. ومنه التحوّط الطبيعي: أن تُطابق الإيرادات بتكلفة بعملة واحدة، أو أن تُموّل أصلًا بأصل مشابه في المدة. والتحوّط الطبيعي أرخص من الأدوات المالية لأنه لا يحمل تكلفة عقد ولا متطلبات هامش.'},
 {'type':'p','t':'والتنويع يخفض المخاطرة غير المنتظمة، وهي الخاصة بالشركة أو القطاع، ولا يخفض المخاطرة المنتظمة الخاصة بالسوق. وهذه النتيجة أساسية في التمويل: المستثمر يستطيع تنويع محفظته بنفسه، فلا يكافئ السوق شركة على تنويع لا يضيف شيئًا لمالكه، ويكافئها على إدارة المخاطر المنتظمة التي لا يستطيع المالك تنويعها.'},
 {'type':'h','t':'٧) الضوابط ومؤشرات المخاطر'},
 {'type':'p','t':'الضابط إجراء يخفض الاحتمال أو الأثر: فصل المهام، والاعتماد المزدوج، والتسويات، والحدود على الصلاحيات، والنسخ الاحتياطي. والضابط الجيد يُختبر، لأن ضابطًا غير مُختبر قد يكون معطّلًا سنوات دون أن يلاحظ أحد. والاختبار نفسه هو ما يحوّل الضابط من نية إلى واقع.'},
 {'type':'p','t':'ومؤشرات المخاطر المبكرة أرقام تُنبّه قبل وقوع الخسارة: عدد الشكاوى، ومعدل دوران الموظفين، وتأخر السداد، وتكرار أعطال النظام، وحجم التعديلات اليدوية في القيود. وقيمة المؤشر في اتجاهه لا في قيمته المطلقة، فالمؤشر الذي يتجه صاعدًا لثلاثة أشهر يقول ما لا يقوله رقم واحد.'},
]

s3 = [
 {'type':'p','t':'المخاطر تظهر في القوائم بأشكال: مخصصات الخسائر الائتمانية، وخسائر انخفاض قيمة الأصول، وتكلفة التحوّط، واحتياطيات الضمانات، والتزامات التقاضي المحتملة. والمنشأة التي تُخفي تكلفة المخاطرة في بنود عامة تُفقد المحلل القدرة على قراءة جودة الأرباح.'},
 {'type':'p','t':'وفي الإفصاح، تتطلب المعايير المالية إيضاح الأدوات المالية ومخاطرها: مخاطر الائتمان والسيولة والسوق، وكيف تُدار، مع تحليل حساسية للأسعار. ويُضاف إلى ذلك إفصاح الإدارة عن المخاطر الجوهرية وطبيعة الأعمال، وأي شك جوهري في الاستمرارية يجب أن يُفصح عنه بوضوح.'},
 {'type':'p','t':'وفي التطبيق الإداري، تُدار المخاطر بلوحة واحدة: خريطة المخاطر، ومالك كل خطر، والاستجابة، والمؤشر، والحد، وحالة المتابعة. والاجتماع الدوري يراجع التغيرات لا القائمة كلها. والمنشأة التي تراجع كل شيء في كل اجتماع لا تراجع شيئًا بعمق.'},
]

s4 = [
 {'type':'h','t':'المثال ١: الخسارة المتوقعة وقرار التأمين'},
 {'type':'p','t':'مخزون قيمته ٢٬٠٠٠٬٠٠٠، واحتمال السرقة ٣٪ سنويًا، والخسارة عند السرقة ٤٠٪ من القيمة إن لم يكن هناك ضابط.'},
 {'type':'calc','title':'حساب الخسارة المتوقعة','lines':[['الخسارة عند وقوع الحدث','٢٬٠٠٠٬٠٠٠ × ٤٠٪ = ٨٠٠٬٠٠٠'],['الخسارة المتوقعة سنويًا','٨٠٠٬٠٠٠ × ٣٪ = ٢٤٬٠٠٠'],['قسط التأمين المعروض','٣٦٬٠٠٠'],['صافي تكلفة التأمين','٣٦٬٠٠٠ − ٢٤٬٠٠٠ = ١٢٬٠٠٠ إضافية']]},
 {'type':'p','t':'القراءة: التأمين يكلّف ١٢٬٠٠٠ أكثر من الخسارة المتوقعة، وهو مبرر فقط إذا كانت الخسارة القصوى ٨٠٠٬٠٠٠ لا تُستوعب من التدفق النقدي. فالخسارة المتوقعة تقيس المتوسط، والقرار يحتاج أيضًا قياس ما يحدث في السنة السيئة. وهذا هو الفرق بين تسعير التأمين وقرار شرائه.'},
 {'type':'h','t':'المثال ٢: التقييم قبل الضوابط وبعدها'},
 {'type':'p','t':'خطر تعطّل نظام المبيعات: الأثر ٥٠٠٬٠٠٠، والاحتمال ٢٠٪ سنويًا. وأُضيف ضابط نسخ احتياطي سنوي بتكلفة ٤٠٬٠٠٠ خفّض الاحتمال إلى ٥٪.'},
 {'type':'calc','title':'قبل الضابط وبعده','lines':[['الخسارة المتوقعة قبل الضابط','٥٠٠٬٠٠٠ × ٢٠٪ = ١٠٠٬٠٠٠'],['الخسارة المتوقعة بعد الضابط','٥٠٠٬٠٠٠ × ٥٪ = ٢٥٬٠٠٠'],['الوفورات المتوقعة','١٠٠٬٠٠٠ − ٢٥٬٠٠٠ = ٧٥٬٠٠٠'],['صافي المنفعة','٧٥٬٠٠٠ − ٤٠٬٠٠٠ = ٣٥٬٠٠٠']]},
 {'type':'p','t':'القراءة: الضابط مجدٍ بصافي منفعة ٣٥٬٠٠٠، والقرار مبني على أرقام لا على رأي. ولو كان الاحتمال بعد الضابط ١٨٪ فقط لكان صافي المنفعة سالبًا، ولكان القبول مع المراقبة أفضل من الضابط. وهذا هو معنى أن الاستجابة تُحسب لا تُفضّل.'},
 {'type':'h','t':'المثال ٣: مصفوفة المخاطر وترتيب الأولوية'},
 {'type':'p','t':'أربعة مخاطر بأثر واحتمال مختلفين، والميزانية المتاحة للمعالجة ١٥٠٬٠٠٠ فقط.'},
 {'type':'table','title':'ترتيب المخاطر بالخسارة المتوقعة','head':['الخطر','الأثر','الاحتمال','الخسارة المتوقعة'],'rows':[
   ['انقطاع مورد وحيد','٦٠٠٬٠٠٠','٢٥٪','١٥٠٬٠٠٠'],
   ['خطأ في الفاتورة','٤٠٬٠٠٠','٦٠٪','٢٤٬٠٠٠'],
   ['تسرّب بيانات','٩٠٠٬٠٠٠','٥٪','٤٥٬٠٠٠'],
   ['خسارة موظف مفتاحي','١٢٠٬٠٠٠','٣٠٪','٣٦٬٠٠٠']]},
 {'type':'p','t':'القراءة: الترتيب بالخسارة المتوقعة يضع انقطاع المورد أولًا، لكن تسرّب البيانات يحتاج معالجة أولى رغم خسارته المتوقعة الأقل، لأن أثره ٩٠٠٬٠٠٠ قد يهدد الاستمرارية والقانون. فالخسارة المتوقعة ترتب الأولوية العادية، وتحليل السيناريو الأسوأ يحكم المخاطر الكارثية.'},
 {'type':'h','t':'المثال ٤: التحوّط الطبيعي'},
 {'type':'p','t':'شركة تبيع بـ ٤٠٠٬٠٠٠ دولار وتشتري مستلزمات بـ ٢٥٠٬٠٠٠ دولار. ارتفع الدولار ٥٪.'},
 {'type':'calc','title':'أثر التحوّط الطبيعي','lines':[['الإيراد بالعملة المحلية','٤٠٠٬٠٠٠ × ١٫٠٥ = ٤٢٠٬٠٠٠'],['التكلفة بالعملة المحلية','٢٥٠٬٠٠٠ × ١٫٠٥ = ٢٦٢٬٥٠٠'],['الهامش قبل التغير','٤٠٠٬٠٠٠ − ٢٥٠٬٠٠٠ = ١٥٠٬٠٠٠'],['الهامش بعد التغير','٤٢٠٬٠٠٠ − ٢٦٢٬٥٠٠ = ١٥٧٬٥٠٠'],['صافي الأثر','+٧٬٥٠٠ أي ٥٪ من الهامش']]},
 {'type':'p','t':'القراءة: لأن الإيراد والتكلفة بعملة واحدة، تحرّك الهامش بنفس النسبة تقريبًا ولم تُنشأ مخاطرة عملة صافية. ولو كانت التكلفة بالعملة المحلية لكان الهامش زاد ٢٠٬٠٠٠ فقط بلا مقابل، وهو ما يسمّى تعرّضًا مفتوحًا يحتاج تحوّطًا ماليًا.'},
]

s5 = [
 {'type':'ul','t':'نقاط للحفظ','items':[
   'المخاطرة أثر عدم اليقين على الأهداف، وتُقاس بالأثر × الاحتمال.',
   'الشهية ما تقبله الإدارة، والتحمّل أقصى خسارة تُستوعب، والفجوة بينهما مساحة العمل.',
   'الاستجابات أربع: تجنّب، تخفيض، نقل، قبول.',
   'الخسارة المتوقعة تُحتسب في التكلفة، والخسارة القصوى تُغطى برأس المال.',
   'التأمين يناسب الأثر المرتفع والتكرار المنخفض.',
   'التنويع يزيل المخاطرة غير المنتظمة فقط.',
   'الضابط لا يُعد ضابطًا حتى يُختبر.',
   'مؤشر المخاطر يُقرأ باتجاهه لا بقيمته.']},
 {'type':'h','t':'أخطاء شائعة'},
 {'type':'p','t':'الخطأ الأول: معاملة كل مخاطرة كأنها يجب أن تُزال. الخطأ الثاني: الخلط بين المخاطرة والشك فيُقدّر احتمال لا يُعرف. الخطأ الثالث: قبول ضمني بلا قرار مكتوب. الخطأ الرابع: ضابط بلا اختبار. الخطأ الخامس: ترتيب المخاطر بالخسارة المتوقعة وحدها فتأتي الكارثية في آخر القائمة.'},
 {'type':'p','t':'والخطأ السادس: تحوّط بمشتقّات على تعرّض لا وجود له، فيتحول التحوّط إلى مضاربة. والخطأ السابع: الاعتماد على تحوّط طبيعي غير محسوب، كأن تُطابق العملة وتُهمل مطابقة المدة. والخطأ الثامن: إخفاء تكلفة المخاطرة في بنود عامة فيضيع أثرها في التحليل.'},
]

ar['summary'] = [
 {'type':'p','t':'إدارة المخاطر قرار مكتوب عن مقدار ما نقبله ومقابل ماذا. تُعرّف المخاطر من الأهداف، وتُقيّم بالأثر والاحتمال، وتُستجاب بالتجنّب أو التخفيض أو النقل أو القبول، وتُتابع بمؤشرات وحدود. والقيمة ليست في القائمة الطويلة بل في أن يكون لكل خطر مالك وحد واستجابة ومتابعة، وأن يُقاس أثر الضوابط بأرقام قبلها وبعدها.'},
]

ar['formulas'] = [
 {'n':'الخسارة المتوقعة','f':'الأثر × الاحتمال','note':'تُحتسب في التكلفة وتُقارن بتكلفة الاستجابة'},
 {'n':'الخسارة القصوى','f':'أسوأ أثر محتمل','note':'تُغطى برأس المال لا بالتكلفة'},
 {'n':'صافي منفعة الضابط','f':'انخفاض الخسارة المتوقعة − تكلفة الضابط','note':'سالب يعني القبول مع المراقبة'},
 {'n':'معامل التباين','f':'الانحراف المعياري ÷ العائد المتوقع','note':'مقارنة مخاطرة استثمارين بعائدين مختلفين'},
 {'n':'الخسارة المتوقعة للتأمين','f':'القيمة × احتمال الحدث × نسبة الخسارة','note':'تُقارن بالقسط'},
]

ar['mcq'] = [
 {'q':'ما التعريف الأدق لمخاطرة الأعمال؟','opts':['أثر عدم اليقين على الأهداف','الخسارة المؤكدة','خطأ الموظفين','تغير القوانين'],'a':0,'why':'المخاطرة عدم يقين بأثر، وليست خسارة واقعة.'},
 {'q':'ما الفرق بين شهية المخاطر وتحمّل المخاطر؟','opts':['الشهية ما تقبله الإدارة طوعًا والتحمّل أقصى خسارة تُستوعب','الشهية للمجلس والتحمّل للإدارة','لا فرق بينهما','التحمّل أعلى دائمًا'],'a':0,'why':'الشهية قرار والتحمّل حد مالي يُحسب من رأس المال والسيولة.'},
 {'q':'خطر أثره ٣٠٠٬٠٠٠ واحتماله ١٠٪ وضابط يخفض الاحتمال إلى ٤٪ بتكلفة ١٢٬٠٠٠. صافي منفعة الضابط؟','opts':['٦٬٠٠٠','١٨٬٠٠٠','١٢٬٠٠٠','٣٠٬٠٠٠'],'a':0,'why':'الانخفاض = ٣٠٠٬٠٠٠ × ٦٪ = ١٨٬٠٠٠، وناقص ١٢٬٠٠٠ = ٦٬٠٠٠.'},
 {'q':'أي مخاطرة يناسبها التأمين أكثر؟','opts':['أثر مرتفع وتكرار منخفض','أثر منخفض وتكرار مرتفع','أثر مرتفع وتكرار مرتفع','مخاطر استراتيجية'],'a':0,'why':'التكرار المرتفع يجعل القسط أعلى من الخسارة المتوقعة بكثير.'},
 {'q':'ماذا يخفض التنويع من المخاطرة؟','opts':['غير المنتظمة فقط','المنتظمة فقط','الاثنين بالتساوي','لا شيء'],'a':0,'why':'المخاطرة المنتظمة خاصة بالسوق ولا تُزال بالتنويع.'},
 {'q':'ضابط داخلي لم يُختبر منذ سنتين. ما الحكم؟','opts':['لا يُعد ضابطًا فعّالًا حتى يُختبر','ضابط فعّال لأنه موجود','ضابط زائد يجب حذفه','يُقبل بلا اختبار إن كان مكتوبًا'],'a':0,'why':'الضابط غير المُختبر قد يكون معطّلًا دون أن يلاحظ أحد.'},
 {'q':'ترتيب المخاطر بالخسارة المتوقعة وحدها يُخطئ في أي حالة؟','opts':['المخاطر الكارثية ذات الاحتمال المنخفض','المخاطر المتكررة الصغيرة','المخاطر التشغيلية','المخاطر المالية'],'a':0,'why':'الأثر الكارثي قد يهدد الاستمرارية رغم خسارة متوقعة منخفضة.'},
 {'q':'شركة تبيع وتشتري بنفس العملة الأجنبية. ما نوع التحوّط؟','opts':['تحوّط طبيعي','تحوّط بمشتقّات','تأمين','قبول'],'a':0,'why':'مطابقة عملة الإيراد والتكلفة تُغلق التعرّض بلا أدوات مالية.'},
]

ar['essay'] = [
 {'q':'اشرح خطوات إدارة المخاطر ولماذا الترتيب مهم.','a':[
   'تحديد الأهداف والسياق، لأن المخاطرة تُقاس بالنسبة إلى هدف.',
   'تعريف المخاطر بأدوات كورش العمل وسجلات الخسائر ومسح العمليات.',
   'التقييم بالأثر والاحتمال جوهريًا وبعد الضوابط لإظهار فاعليتها.',
   'اختيار الاستجابة بمقارنة التكلفة بالخسارة المتوقعة، ثم المتابعة والإبلاغ بمؤشرات وحدود.',
   'الترتيب مهم لأن التقييم بلا تعريف يُنتج قائمة عامة، والاستجابة بلا متابعة تبقى خطة على ورق.']},
 {'q':'قارن بين الاستجابات الأربع للمخاطر بأمثلة.','a':[
   'التجنّب: إلغاء النشاط، ويناسب خطرًا أثره أكبر من العائد المتوقع منه.',
   'التخفيض: ضوابط تفصل المهام وتقلل الاحتمال أو الأثر.',
   'النقل: تأمين أو تحوّط أو تعاقد، ويناسب الأثر المرتفع والتكرار المنخفض.',
   'القبول: قرار مكتوب بحدود ومتابعة، وليس إهمالًا.',
   'الاختيار يُبنى على مقارنة تكلفة الاستجابة بالخسارة المتوقعة التي تُجنّبها.']},
 {'q':'كيف تُفصح المنشأة عن مخاطرها وما الذي يهم المحلل؟','a':[
   'إفصاح عن مخاطر الأدوات المالية: الائتمان والسيولة والسوق وكيف تُدار، مع تحليل حساسية.',
   'إفصاح الإدارة عن المخاطر الجوهرية وطبيعة الأعمال وأي شك في الاستمرارية.',
   'بيان تكلفة المخاطرة في بنود واضحة كالمخصصات وخسائر الانخفاض لا في بنود عامة.',
   'ما يهم المحلل هو قابلية التدفقات للتقدير وأثر الخسارة القصوى على رأس المال.']},
]

en = {}
en['title'] = 'Enterprise risk and its management'
en['sub'] = 'Part 2 · Section D — what risk is, risk appetite, the ERM process, impact and probability, the four responses, hedging and insurance, risk indicators, with worked examples.'

en['tree'] = [
 {'t':'What risk is','kids':[
   'Uncertainty in outcomes','Both an opportunity and a source of loss',
   'Measured by impact and probability together']},
 {'t':'Appetite and tolerance','kids':[
   'Appetite is what management accepts','Tolerance is the loss that can be absorbed',
   'The line between them is written']},
 {'t':'Identify and assess','kids':[
   'List sources before measuring','Impact and probability matrix',
   'Expected loss = impact × probability']},
 {'t':'The four responses','kids':[
   'Avoid, reduce, transfer, accept','Choose by net benefit',
   'Hedging and insurance transfer']},
 {'t':'Monitor and report','kids':[
   'Early risk indicators','Board reporting and clear limits',
   'Disclose material risks']},
]

e1 = [
 {'type':'p','t':'Risk is uncertainty in outcomes, not loss itself but its possibility. A company that treats risk as something to remove gets it wrong, because removing all risk removes all return: a decision with no downside has no upside. The task is not to avoid risk but to carry it knowingly, knowing its kind, its size, who bears it and in return for what.'},
 {'type':'p','t':'The idea behind this chapter: risk management is not an activity separate from decisions, it is a way of making them. Every investment or operating decision carries risk, and the question is not whether we take risk but which risk, how much, and for what return. That makes risk management part of planning rather than a staff function added to it.'},
 {'type':'p','t':'The most common mistake is confusing risk with uncertainty: risk can be estimated with probability and impact, uncertainty cannot. Where probabilities are roughly known an expected loss can be computed and a decision built on it; where they are not, the decision stays a judgement that needs limits and absorption capacity. Treating uncertainty as measured risk is the overconfidence that brings companies down.'},
 {'type':'note','t':'The governing rule: risk is managed by a written decision on how much we accept, not by a personal judgement at each event. Written limits are what stop loss avoidance from becoming a late reaction after the loss has happened.'},
]

e2 = [
 {'type':'h','t':'1) Definition and types'},
 {'type':'p','t':'Risk is the effect of uncertainty on objectives. That makes it relative: the same event is a risk to one objective and an opportunity to another. It is usually classified into strategic risk from markets, competition and technology; operational risk from processes, people and systems; financial risk from interest, currency, liquidity and credit; and compliance risk from laws and regulations.'},
 {'type':'p','t':'The classification is practical, not academic: each type has an owner, a measurement and a different response. Financial risk is measured in numbers and managed by hedging; operational risk is measured by frequency and severity and managed by controls; compliance risk is managed by policy and review. Mixing them produces the wrong response, such as insuring reputation risk or hedging an operational one.'},
 {'type':'h','t':'2) Risk appetite and tolerance'},
 {'type':'p','t':'Risk appetite is how much risk the company willingly accepts to reach its objectives; risk tolerance is the largest loss it can absorb without threatening its survival. Appetite is a board and management decision; tolerance is a financial limit computed from capital, liquidity and cash flow. The gap between them is where risk management works.'},
 {'type':'p','t':'Appetite is expressed in measurable limits: maximum currency exposure, maximum customer concentration, maximum acceptable annual operating loss, minimum credit rating for counterparties. Appetite written as words without numbers is never applied, because it gives no one a line to stop at.'},
 {'type':'h','t':'3) The risk process'},
 {'type':'p','t':'The process has five steps: set objectives and context, identify risks, assess them, choose a response, then monitor and report. Order matters because assessment without identification produces a generic list nobody manages, and response without monitoring produces a plan on paper.'},
 {'type':'p','t':'Identification uses workshops with the functions, analysis of past loss records, step-by-step process mapping and comparison with sector practice. The aim is not to list everything but to reach a short list of material risks tied to objectives, since a long list scatters resources and hides what matters.'},
 {'type':'h','t':'4) Assessment: impact and probability'},
 {'type':'p','t':'Each risk is assessed for financial impact and likelihood, multiplied into expected loss. Two assessments are used: inherent before controls and residual after them. The difference measures control effectiveness, which is what management must see, because a control that does not reduce risk is a procedure, not a control.'},
 {'type':'p','t':'The impact and probability matrix sorts risks into zones: high-high handled first, low-low accepted and watched. Its weakness is that the numbers are estimates, so estimates should rest on data where it exists and be reviewed, not fixed at the first guess.'},
 {'type':'p','t':'Expected loss differs from unexpected loss: the first is charged to cost, the second is covered by capital. Maximum probable loss measures what capital must carry. This distinction underlies insurance pricing and reserve setting.'},
 {'type':'h','t':'5) The four responses'},
 {'type':'p','t':'Avoid by ending the activity, reduce by controls and process, transfer to another party by insurance, hedging or contract, or accept knowingly with monitoring. The choice compares the cost of the response with the expected loss it avoids, not a personal preference.'},
 {'type':'p','t':'Avoidance is not always best: avoiding a profitable activity to dodge a small possible loss lowers the value of the firm. Acceptance is not neglect when it is written with limits and monitoring. The real danger is implicit acceptance, where a risk stays without an explicit decision because nobody dealt with it.'},
 {'type':'p','t':'In transfer, insurance handles low-frequency high-severity risk and hedging transfers price, interest and currency risk with financial instruments. Insurance does not remove risk, it converts it into a fixed cost; if the premium is far above expected loss the decision is buying comfort, not hedging.'},
 {'type':'h','t':'6) Hedging and diversification'},
 {'type':'p','t':'Hedging takes an offsetting position to fix an outcome. Natural hedging matches revenue and cost in one currency, or funds an asset with a liability of similar maturity. Natural hedging is cheaper than derivatives because it carries no contract cost or margin requirement.'},
 {'type':'p','t':'Diversification removes unsystematic risk, the part specific to a company or sector, and leaves systematic market risk. This is a foundation of finance: investors can diversify for themselves, so the market does not reward a company for diversification its owner can do, and does reward managing systematic risk the owner cannot diversify away.'},
 {'type':'h','t':'7) Controls and risk indicators'},
 {'type':'p','t':'A control is a procedure that lowers probability or impact: segregation of duties, dual approval, reconciliations, authority limits, backups. A good control is tested, because an untested control can be broken for years without notice. Testing is what turns a control from intent into fact.'},
 {'type':'p','t':'Key risk indicators give warning before the loss: complaints, staff turnover, late payments, system failures, manual journal entries. The value is in the trend, not the level: an indicator rising for three months says what one number cannot.'},
]

e3 = [
 {'type':'p','t':'Risk appears in the statements as credit loss allowances, impairment, hedging cost, warranty provisions and contingent litigation. A company that buries the cost of risk in general lines denies the analyst the ability to read earnings quality.'},
 {'type':'p','t':'Disclosure requires the financial instruments note to explain credit, liquidity and market risk, how each is managed, and a sensitivity analysis. Management also discloses material risks and the nature of the business, and any material going concern doubt must be stated clearly.'},
 {'type':'p','t':'In management use, risk is run from one page: the risk map, an owner per risk, the response, the indicator, the limit and the follow-up status. Periodic meetings review changes, not the whole list; a company that reviews everything reviews nothing in depth.'},
]

e4 = [
 {'type':'h','t':'Example 1: expected loss and the insurance decision'},
 {'type':'p','t':'Inventory of 2,000,000 with a 3% annual theft probability and a 40% loss of value when theft occurs with no control in place.'},
 {'type':'calc','title':'Computing expected loss','lines':[['Loss if the event occurs','2,000,000 × 40% = 800,000'],['Expected annual loss','800,000 × 3% = 24,000'],['Insurance premium offered','36,000'],['Net cost of insurance','36,000 − 24,000 = 12,000 extra']]},
 {'type':'p','t':'Reading: insurance costs 12,000 more than expected loss and is justified only if the 800,000 maximum cannot be absorbed from cash flow. Expected loss measures the average; the decision also needs the bad year. That is the difference between pricing insurance and deciding to buy it.'},
 {'type':'h','t':'Example 2: assessment before and after controls'},
 {'type':'p','t':'A sales system failure risk has impact 500,000 and 20% annual probability. A backup control costing 40,000 cut probability to 5%.'},
 {'type':'calc','title':'Before and after the control','lines':[['Expected loss before','500,000 × 20% = 100,000'],['Expected loss after','500,000 × 5% = 25,000'],['Expected saving','100,000 − 25,000 = 75,000'],['Net benefit','75,000 − 40,000 = 35,000']]},
 {'type':'p','t':'Reading: the control is worth a net 35,000 and the decision rests on numbers, not opinion. Had probability fallen only to 18%, net benefit would be negative and acceptance with monitoring would beat the control. That is what computing a response means.'},
 {'type':'h','t':'Example 3: ranking risks'},
 {'type':'p','t':'Four risks with different impact and probability, and only 150,000 available for treatment.'},
 {'type':'table','title':'Ranking by expected loss','head':['Risk','Impact','Probability','Expected loss'],'rows':[
   ['Single supplier failure','600,000','25%','150,000'],
   ['Invoice error','40,000','60%','24,000'],
   ['Data breach','900,000','5%','45,000'],
   ['Loss of a key employee','120,000','30%','36,000']]},
 {'type':'p','t':'Reading: expected loss ranks the supplier failure first, yet the data breach is treated first despite a lower expected loss, because its 900,000 impact threatens continuity and legality. Expected loss orders ordinary priorities; worst-case analysis governs catastrophic ones.'},
 {'type':'h','t':'Example 4: natural hedging'},
 {'type':'p','t':'A company sells for 400,000 dollars and buys supplies for 250,000 dollars. The dollar rises 5%.'},
 {'type':'calc','title':'Effect of natural hedging','lines':[['Revenue in local currency','400,000 × 1.05 = 420,000'],['Cost in local currency','250,000 × 1.05 = 262,500'],['Margin before the move','400,000 − 250,000 = 150,000'],['Margin after the move','420,000 − 262,500 = 157,500'],['Net effect','+7,500, or 5% of the margin']]},
 {'type':'p','t':'Reading: because revenue and cost are in one currency, the margin moved by roughly the same percentage and no net currency risk arose. Had cost been local, the margin would have gained 20,000 with no offset, which is open exposure needing a financial hedge.'},
]

e5 = [
 {'type':'ul','t':'Memory points','items':[
   'Risk is the effect of uncertainty on objectives, measured as impact × probability.',
   'Appetite is what management accepts; tolerance is the loss that can be absorbed.',
   'Four responses: avoid, reduce, transfer, accept.',
   'Expected loss is charged to cost; maximum loss is covered by capital.',
   'Insurance suits high severity and low frequency.',
   'Diversification removes only unsystematic risk.',
   'A control is not a control until it is tested.',
   'A risk indicator is read by its trend, not its level.']},
 {'type':'h','t':'Common mistakes'},
 {'type':'p','t':'Treating every risk as one to remove. Confusing risk with uncertainty and estimating a probability that is unknown. Implicit acceptance with no written decision. An untested control. Ranking by expected loss alone so catastrophic risks fall to the bottom of the list.'},
 {'type':'p','t':'Also: hedging with derivatives against an exposure that does not exist, which turns a hedge into speculation. Relying on a natural hedge without checking maturity as well as currency. Burying the cost of risk in general lines so its effect is lost in analysis.'},
]

en['summary'] = [
 {'type':'p','t':'Risk management is a written decision on how much risk we accept and in return for what. Risks come from objectives, are assessed by impact and probability, are answered by avoiding, reducing, transferring or accepting, and are monitored with indicators and limits. The value is not a long list but an owner, a limit, a response and a follow-up for each risk, with control effects measured in numbers before and after.'},
]

en['formulas'] = [
 {'n':'Expected loss','f':'Impact × probability','note':'Charged to cost, compared with response cost'},
 {'n':'Maximum loss','f':'Worst plausible impact','note':'Covered by capital, not cost'},
 {'n':'Net benefit of a control','f':'Fall in expected loss − control cost','note':'Negative means accept and monitor'},
 {'n':'Coefficient of variation','f':'Standard deviation ÷ expected return','note':'Compares risk across different returns'},
 {'n':'Insured expected loss','f':'Value × event probability × loss rate','note':'Compare with the premium'},
]

en['mcq'] = [
 {'q':'What is the most accurate definition of business risk?','opts':['The effect of uncertainty on objectives','A confirmed loss','An employee error','A change in regulations'],'a':0,'why':'Risk is uncertainty with an effect, not a loss already suffered.'},
 {'q':'How do risk appetite and risk tolerance differ?','opts':['Appetite is what management accepts; tolerance is the loss that can be absorbed','Appetite is the board and tolerance is management','They are the same','Tolerance is always higher'],'a':0,'why':'Appetite is a decision and tolerance a financial limit from capital and liquidity.'},
 {'q':'Impact 300,000, probability 10%, a control cuts probability to 4% at a cost of 12,000. Net benefit?','opts':['6,000','18,000','12,000','30,000'],'a':0,'why':'Reduction = 300,000 × 6% = 18,000, less 12,000 = 6,000.'},
 {'q':'Which risk best suits insurance?','opts':['High severity, low frequency','Low severity, high frequency','High severity, high frequency','Strategic risk'],'a':0,'why':'High frequency pushes the premium far above expected loss.'},
 {'q':'What does diversification reduce?','opts':['Unsystematic risk only','Systematic risk only','Both equally','Neither'],'a':0,'why':'Systematic market risk cannot be diversified away.'},
 {'q':'An internal control untested for two years. How is it judged?','opts':['Not effective until tested','Effective because it exists','Redundant and to be removed','Accepted without testing if documented'],'a':0,'why':'An untested control may have been broken without anyone noticing.'},
 {'q':'Ranking risks by expected loss alone misleads in which case?','opts':['Low-probability catastrophic risks','Small recurring risks','Operational risks','Financial risks'],'a':0,'why':'A catastrophic impact can threaten survival despite low expected loss.'},
 {'q':'A company sells and buys in the same foreign currency. What hedge is that?','opts':['A natural hedge','A derivative hedge','Insurance','Acceptance'],'a':0,'why':'Matching revenue and cost currency closes the exposure with no instrument.'},
]

en['essay'] = [
 {'q':'Explain the risk management steps and why the order matters.','a':[
   'Set objectives and context, because risk is measured against an objective.',
   'Identify risks with workshops, loss records and process mapping.',
   'Assess impact and probability inherently and after controls to show effectiveness.',
   'Choose a response by comparing cost with expected loss, then monitor and report with indicators and limits.',
   'Order matters: assessment without identification gives a generic list, and response without monitoring stays on paper.']},
 {'q':'Compare the four risk responses with examples.','a':[
   'Avoid: end the activity, suited where the risk exceeds the return it offers.',
   'Reduce: controls that separate duties and lower probability or impact.',
   'Transfer: insurance, hedging or contract, suited to high severity and low frequency.',
   'Accept: a written decision with limits and monitoring, not neglect.',
   'The choice compares response cost with the expected loss it avoids.']},
 {'q':'How does a company disclose risk and what matters to the analyst?','a':[
   'A note on financial instrument risk: credit, liquidity and market, how each is managed, with sensitivity.',
   'Management disclosure of material risks, the nature of the business and any going concern doubt.',
   'Stating the cost of risk in identifiable lines such as allowances and impairment.',
   'What matters is the predictability of cash flows and the effect of maximum loss on capital.']},
]

data = {
 'slug':'p2-14',
 'crumb_ar':'الجزء الثاني · القسم د · الموضوع ١٤',
 'crumb_en':'Part 2 · Section D · Topic 14',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p2-14.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
