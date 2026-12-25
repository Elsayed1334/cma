# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'مراكز المسؤولية وأسعار التحويل'
ar['sub'] = 'الجزء الأول · القسم ج — أنواع مراكز المسؤولية، وهامش المساهمة وتقرير القطاعات، وأسعار التحويل الداخلية بين الأقسام، مع مثال رقمي لأقل سعر تحويل عادل وحساب هوامش القطاعات.'

ar['tree'] = [
 {'t':'مراكز المسؤولية','kids':[
   'مركز تكلفة: مسؤول عن التكلفة فقط',
   'مركز إيراد: مسؤول عن الإيراد فقط',
   'مركز ربح: مسؤول عن الإيراد والتكلفة',
   'مركز استثمار: مسؤول عن الربح ورأس المال المستثمر']},
 {'t':'مبدأ القابلية للرقابة','kids':[
   'يُحاسب المدير على ما يستطيع التأثير فيه','الفروق بين التكلفة المباشرة والموزعة','العدالة في التقييم']},
 {'t':'تقرير القطاعات','kids':[
   'هامش المساهمة','الهامش القابل للرقابة','هامش القطاع بعد التكاليف الموزعة']},
 {'t':'أسعار التحويل','kids':[
   'سعر السوق','التكلفة زائد هامش','التكلفة المتغيرة',
   'السعر التفاوضي','السعر المزدوج','أقل سعر تحويل']},
 {'t':'المواءمة','kids':[
   'توافق هدف القسم مع هدف الشركة','الطاقة العاطلة وأثرها على السعر',
   'الاستقلال الذاتي مقابل التنسيق']},
]

s1 = [
 {'type':'p','t':'مركز المسؤولية وحدة تنظيمية يُقيَّم مديرها على نتائج محددة. والتقسيم يخدم غرضًا واحدًا: أن يعرف كل مدير ما هو مسؤول عنه بالضبط، وأن يُقاس على ما يستطيع التأثير فيه. أي تقييم لمدير بما لا يتحكم فيه يُفسد الحوافز ويُنتج قرارات دفاعية.'},
 {'type':'p','t':'أنواع المراكز أربعة تتدرج في الاتساع: مركز التكلفة (مسؤول عن التكلفة داخل موازنة)، ومركز الإيراد (مسؤول عن توليد الإيراد)، ومركز الربح (مسؤول عن الإيراد والتكلفة معًا)، ومركز الاستثمار (مسؤول عن الربح وحجم رأس المال المستخدم). وكلما اتسع المركز زادت الحاجة إلى مقياس يجمع بين الربح ورأس المال، وهو ما يُعالج بمقاييس مثل ROI والدخل المتبقي.'},
 {'type':'p','t':'المشكلة العملية الكبرى تظهر عند تبادل المنتجات بين الأقسام: بأي سعر يُسلّم قسم الإنتاج إلى قسم التوزيع؟ السعر المنخفض يُحمّل الربح للإنتاج، والمرتفع يُحمّله للتوزيع. وسعر التحويل ليس مسألة محاسبية فقط، بل أداة سلوك: يحدد كيف يتصرف كل مدير، وهل يشتري من الداخل أم من الخارج، وهل يوافق على استثمار أم لا.'},
 {'type':'note','t':'القاعدة الحاكمة لسعر التحويل: لا يجوز أن يدفع القسم المشتري أكثر مما يدفعه للسوق، ولا أن يقبل القسم البائع أقل مما يفقده بالتخلي عن البيع الخارجي. النطاق بين هذين الحدين هو مجال التفاوض، وأي سعر خارجه يضر بأحد الطرفين أو بالشركة ككل.'},
]

s2 = [
 {'type':'h','t':'١) مراكز التكلفة والإيراد'},
 {'type':'p','t':'مركز التكلفة يُقاس بموازنة مرنة: التكلفة الفعلية مقابل التكلفة المخططة عند الحجم الفعلي، مع فصل ما يمكن للمدير التأثير فيه. ومركز الإيراد يُقاس بالإيراد المتحقق مقابل المخطط، مع مراعاة السعر والكمية والمزيج؛ فقد يزيد الإيراد بخصومات تُقلل هامش الشركة، فلا يكفي الإيراد وحده كمقياس.'},
 {'type':'h','t':'٢) مراكز الربح والاستثمار'},
 {'type':'p','t':'مركز الربح يُقاس بهامش المساهمة أو الربح التشغيلي القابل للرقابة. ومركز الاستثمار يُقاس بالعائد على الاستثمار أو الدخل المتبقي، لأن الربح وحده لا يكشف حجم رأس المال المستخدم لتحقيقه: قسم يربح ١٠٠٬٠٠٠ برأس مال ٥٠٠٬٠٠٠ أفضل من قسم يربح ١٢٠٬٠٠٠ برأس مال ١٬٢٠٠٬٠٠٠.'},
 {'type':'h','t':'٣) مبدأ القابلية للرقابة وتقرير القطاعات'},
 {'type':'p','t':'التقرير الجيد يفصل ثلاث طبقات: هامش المساهمة (الإيراد − التكاليف المتغيرة)، ثم الهامش القابل للرقابة (بعد التكاليف الثابتة التي يتحكم فيها المدير)، ثم هامش القطاع (بعد التكاليف الموزعة من المقر الرئيسي). والمدير يُقاس بالهامش القابل للرقابة، أما هامش القطاع فيُستخدم لقرار الاستمرار أو التخارج لا لتقييم المدير.'},
 {'type':'p','t':'الخطأ الشائع تحميل المدير التكاليف الموزعة ثم محاسبته عليها، فيميل إلى رفض قرارات مربحة للشركة لأنها تزيد نصيبه من التوزيع. والحل أن تُعرض التكاليف الموزعة في التقرير ولكن تحت خط المسؤولية، مع توضيح أنها لأغراض قياس ربحية القطاع لا تقييم المدير.'},
 {'type':'h','t':'٤) أسعار التحويل: الطرق'},
 {'type':'p','t':'سعر السوق هو الأفضل عند وجود سوق تنافسي للمنتج الوسيط، لأنه يعكس تكلفة الفرصة الحقيقية ويحفظ استقلال القسمين. التكلفة زائد هامش تُستخدم عند غياب سعر سوق واضح، وعيبها أنها قد تُحمّل عدم كفاءة القسم البائع على المشتري. التكلفة المتغيرة مناسبة عند وجود طاقة عاطلة، لأن التكلفة الإضافية للبيع الداخلي هي المتغيرة فقط.'},
 {'type':'p','t':'السعر التفاوضي يترك القرار للطرفين بحدود عليا ودنيا واضحة، ويُستخدم حيث لا يوجد سعر سوق ولا تكلفة قابلة للقياس بسهولة. والسعر المزدوج يعطي البائع سعر السوق ويلزم المشتري بالتكلفة، فيُرضي الطرفين لكنه يُنشئ ربحًا وهميًا في الحسابات المجمعة ويحتاج إلغاءً عند التجميع.'},
 {'type':'h','t':'٥) أقل سعر تحويل'},
 {'type':'p','t':'أقل سعر يقبله القسم البائع = التكلفة المتغيرة للوحدة + تكلفة الفرصة البديلة. فإذا كان القسم يعمل بطاقة كاملة ويستطيع بيع كل إنتاجه خارجيًا، فتكلفة الفرصة هي الهامش الذي يفقده، فيصبح أقل سعر هو سعر السوق. وإذا كانت لديه طاقة عاطلة، فتكلفة الفرصة صفر، وأقل سعر هو التكلفة المتغيرة.'},
 {'type':'p','t':'هذه القاعدة هي جوهر أسئلة CMA: نفس المصنع، ونفس التكلفة، وسعران مختلفان بسبب الطاقة المتاحة. ومن يغفل الطاقة العاطلة يعطي إجابة واحدة خاطئة في نصف الحالات.'},
 {'type':'h','t':'٦) المواءمة والسلوك'},
 {'type':'p','t':'سعر التحويل الجيد يجعل القرار الذي يخدم القسم يخدم الشركة أيضًا. فإذا رفض القسم المشتري الشراء داخليًا لأنه يجد سعرًا أقل خارجيًا بينما القسم البائع لديه طاقة عاطلة، فالشركة تخسر هامشًا كان ممكنًا؛ والحل خفض السعر إلى التكلفة المتغيرة مع توزيع المنفعة، أو استخدام سعر مزدوج بحدود. وإذا رفض البائع البيع داخليًا لأنه يبيع خارجيًا بهامش أعلى، فقراره صحيح للشركة كلها ويجب ألا يُجبر على غيره.'},
]

s3 = [
 {'type':'h','t':'الإفصاح والعرض'},
 {'type':'p','t':'أسعار التحويل بين قطاعات الشركة نفسها تُلغى عند تجميع القوائم، لكنها تظهر في الإفصاح عن القطاعات التشغيلية عند وجود معاملات بين قطاعات قابلة للإفصاح، وفي الإفصاح عن الأطراف ذات العلاقة داخل المجموعة. وتُفصح الشركات عن أساس تسعير المعاملات بين القطاعات وعن سياسة الإلغاء.'},
 {'type':'h','t':'كيف يستخدمه المحاسب الإداري'},
 {'type':'p','t':'يستخدم تقرير القطاعات بثلاث طبقات لفصل مسؤولية المدير عن ربحية القطاع. ويحدد أقل سعر تحويل بالطاقة المتاحة لا بالتكلفة وحدها. ويستخدم السعر المتفاوض مع حدين واضحين لتجنب النزاعات. ويقيس أثر أي سياسة تحويل على القرارات الفعلية: هل زادت المعاملات الداخلية أم انخفضت؟ وهل خسرت الشركة هامشًا بسبب سعر غير مناسب؟'},
 {'type':'h','t':'أخطاء في التطبيق'},
 {'type':'p','t':'محاسبة المدير على تكاليف موزعة، وتحديد سعر التحويل بالتكلفة الكاملة مع وجود طاقة عاطلة، وإغفال تكلفة الفرصة عند الطلب الكامل، واستخدام السعر المزدوج دون إلغاء عند التجميع، وتقييم مركز استثمار بالربح وحده دون رأس المال، وخلط هامش المساهمة بالهامش القابل للرقابة.'},
]

s4 = [
 {'type':'h','t':'المثال ١ — تقرير القطاعات'},
 {'type':'p','t':'قطاع التجزئة: مبيعات ٥٠٠٬٠٠٠، تكاليف متغيرة ٣٠٠٬٠٠٠، تكاليف ثابتة يتحكم فيها مدير القطاع ٨٠٬٠٠٠، وتكاليف موزعة من المقر ٥٠٬٠٠٠.'},
 {'type':'table','title':'تقرير القطاع بثلاث طبقات','head':['البند','المبلغ'],'rows':[
   ['المبيعات','٥٠٠٬٠٠٠'],
   ['(−) التكاليف المتغيرة','(٣٠٠٬٠٠٠)'],
   ['هامش المساهمة','٢٠٠٬٠٠٠'],
   ['(−) التكاليف الثابتة القابلة للرقابة','(٨٠٬٠٠٠)'],
   ['الهامش القابل للرقابة','١٢٠٬٠٠٠'],
   ['(−) التكاليف الموزعة','(٥٠٬٠٠٠)'],
   ['هامش القطاع','٧٠٬٠٠٠']]},
 {'type':'p','t':'التقييم: مدير القطاع يُقاس بالـ١٢٠٬٠٠٠ لأنه لا يتحكم في الـ٥٠٬٠٠٠ الموزعة. أما قرار الاستمرار فيُبنى على الـ٧٠٬٠٠٠، لأن التكاليف الموزعة قد لا تُسترد بإيقاف القطاع.'},
 {'type':'h','t':'المثال ٢ — أقل سعر تحويل بطاقة كاملة'},
 {'type':'p','t':'قسم التصنيع ينتج مكوّنًا تكلفته المتغيرة ٤٠ للوحدة، ويبيعه خارجيًا بـ٧٥، ويعمل بكامل طاقته. قسم التجميع يطلب ٢٬٠٠٠ وحدة ويمكنه الشراء من السوق بـ٧٠.'},
 {'type':'calc','title':'أقل سعر تحويل = التكلفة المتغيرة + تكلفة الفرصة','lines':[
   ['التكلفة المتغيرة','٤٠'],
   ['تكلفة الفرصة = الهامش المفقود = ٧٥ − ٤٠','٣٥'],
   ['أقل سعر تحويل','٧٥']]},
 {'type':'p','t':'النتيجة: سعر السوق الخارجي (٧٠) أقل من أقل سعر يقبله قسم التصنيع (٧٥)، فلا يجب أن يتم التحويل داخليًا؛ الشركة تكسب أكثر بأن يبيع التصنيع خارجيًا ويشتري التجميع من السوق. لو أُجبر التصنيع على البيع بـ٧٠ لخسرت الشركة ٥ لكل وحدة، أي ١٠٬٠٠٠ على الكمية المطلوبة.'},
 {'type':'h','t':'المثال ٣ — نفس الحالة مع طاقة عاطلة'},
 {'type':'p','t':'لو كان قسم التصنيع يعمل بـ٦٠٪ من طاقته ولا يستطيع بيع الكمية الإضافية خارجيًا، تصبح تكلفة الفرصة صفرًا.'},
 {'type':'calc','title':'أقل سعر تحويل مع طاقة عاطلة','lines':[
   ['التكلفة المتغيرة','٤٠'],
   ['تكلفة الفرصة البديلة','صفر'],
   ['أقل سعر تحويل','٤٠']]},
 {'type':'p','t':'أي سعر بين ٤٠ و٧٠ يُحسّن نتيجة الشركة: كل وحدة تُباع داخليًا تضيف ٤٠ − ٤٠ = صفر للتصنيع و٧٠ − ٤٠ = ٣٠ للتجميع، أي ٣٠ ربحًا إضافيًا للشركة لكل وحدة. لو رفض المديران التحويل لعدم اتفاقهما على السعر، تخسر الشركة ٦٠٬٠٠٠ على ٢٬٠٠٠ وحدة — وهي خسارة ناتجة عن سياسة تسعير لا عن اقتصاديات.'},
 {'type':'note','t':'هذان المثالان هما قلب الموضوع: نفس الأرقام، وسعران مختلفان (٧٥ مقابل ٤٠) بسبب الطاقة المتاحة. في الامتحان ابحث أولًا عن عبارة «طاقة عاطلة» أو «يعمل بكامل طاقته».'},
]

s5 = [
 {'type':'h','t':'نقاط للحفظ'},
 {'type':'ul','items':[
   'مركز التكلفة يقاس بالموازنة المرنة، ومركز الربح بالهامش، ومركز الاستثمار بالعائد على رأس المال.',
   'المدير يُحاسب على ما يستطيع التأثير فيه فقط.',
   'الهامش القابل للرقابة = هامش المساهمة − الثابتة التي يتحكم فيها المدير.',
   'هامش القطاع = الهامش القابل للرقابة − التكاليف الموزعة، ويُستخدم لقرار الاستمرار.',
   'أقل سعر تحويل = التكلفة المتغيرة + تكلفة الفرصة البديلة.',
   'مع طاقة عاطلة تكون تكلفة الفرصة صفرًا وأقل سعر هو التكلفة المتغيرة.',
   'مع طاقة كاملة يكون أقل سعر هو سعر السوق.',
   'السعر المزدوج يُلغي عند التجميع لأنه يُنشئ ربحًا وهميًا.']},
 {'type':'h','t':'أخطاء شائعة'},
 {'type':'ul','items':[
   'محاسبة المدير على التكاليف الموزعة.',
   'استخدام التكلفة الكاملة كسعر تحويل مع طاقة عاطلة.',
   'إغفال تكلفة الفرصة عند الطلب الكامل.',
   'تقييم مركز استثمار بالربح فقط.',
   'الخلط بين هامش المساهمة والهامش القابل للرقابة.',
   'إلغاء السعر المزدوج في تقارير الأقسام الداخلية.',
   'إجبار البائع على سعر أقل من تكلفة الفرصة.',
   'استخدام سعر السوق عند غياب سوق تنافسي.']},
]

s6 = [
 {'type':'h','t':'أسئلة اختيار من متعدد'},
 {'type':'p','t':'اختر إجابة واحدة. الإجابة والتفسير يظهران عند فتح السؤال.'},
]

ar['mcq'] = [
 {'q':'قسم مبيعات ٥٠٠٬٠٠٠ وتكاليف متغيرة ٣٠٠٬٠٠٠ وثابتة قابلة للرقابة ٨٠٬٠٠٠ وموزعة ٥٠٬٠٠٠. ما الهامش القابل للرقابة؟',
  'opts':['٢٠٠٬٠٠٠','١٢٠٬٠٠٠','٧٠٬٠٠٠','١٥٠٬٠٠٠'],'a':1,
  'why':'هامش المساهمة ٢٠٠٬٠٠٠ ناقص الثابتة القابلة للرقابة ٨٠٬٠٠٠ = ١٢٠٬٠٠٠، وهي أساس تقييم المدير. الموزعة تُستبعد من تقييمه.'},
 {'q':'تكلفة متغيرة ٤٠، سعر السوق ٧٥، والقسم يعمل بكامل طاقته. ما أقل سعر تحويل؟',
  'opts':['٤٠','٧٥','٧٠','٣٥'],'a':1,
  'why':'تكلفة الفرصة = ٧٥ − ٤٠ = ٣٥، فأقل سعر = ٤٠ + ٣٥ = ٧٥، أي سعر السوق لأنه لا يوجد فائض طاقة.'},
 {'q':'نفس الحالة لكن مع طاقة عاطلة. ما أقل سعر تحويل؟',
  'opts':['٤٠','٧٥','٧٠','صفر'],'a':0,
  'why':'مع الطاقة العاطلة تكون تكلفة الفرصة صفرًا، فأقل سعر هو التكلفة المتغيرة ٤٠، وأي سعر فوقها يحسّن نتيجة الشركة.'},
 {'q':'أي مركز مسؤولية يُقاس عادةً بالعائد على رأس المال المستثمر؟',
  'opts':['مركز التكلفة','مركز الإيراد','مركز الربح','مركز الاستثمار'],'a':3,
  'why':'مركز الاستثمار مسؤول عن الربح وحجم رأس المال معًا، فيُقاس بـROI أو الدخل المتبقي.'},
 {'q':'لماذا لا يُحاسب مدير القطاع على التكاليف الموزعة؟',
  'opts':['لأنها غير حقيقية','لأنه لا يستطيع التأثير فيها','لأنها تُلغى عند التجميع','لأنها متغيرة'],'a':1,
  'why':'مبدأ القابلية للرقابة: يُحاسب المدير على ما يستطيع التأثير فيه. الموزعة تُعرض لقياس ربحية القطاع لا لتقييم المدير.'},
 {'q':'السعر المزدوج في التحويل يعني:',
  'opts':['سعرًا أعلى من السوق','البائع يحصل على سعر السوق والمشتري يُحمّل بالتكلفة','سعرين متغيرين شهريًا','سعرًا تفاوضيًا مفتوحًا'],'a':1,
  'why':'السعر المزدوج يرضي الطرفين لكنه يُنشئ ربحًا وهميًا يجب إلغاؤه عند تجميع حسابات الشركة.'},
 {'q':'أي طريقة تحويل تُناسب غياب سوق تنافسي للمنتج الوسيط؟',
  'opts':['سعر السوق','التكلفة زائد هامش','السعر المزدوج','سعر الصرف'],'a':1,
  'why':'عند غياب سعر سوق واضح تُستخدم التكلفة زائد هامش، مع خطر تحميل عدم كفاءة البائع على المشتري.'},
 {'q':'قرار إيقاف قطاع خاسر يجب أن يُبنى على:',
  'opts':['هامش المساهمة','الهامش القابل للرقابة','هامش القطاع بعد التكاليف الموزعة','الإيراد'],'a':2,
  'why':'قرار الاستمرار أو التخارج يُبنى على ربحية القطاع كاملة بعد التكاليف الموزعة، لا على تقييم المدير.'},
]

ar['essay'] = [
 {'q':'اشرح أنواع مراكز المسؤولية ومقياس الأداء المناسب لكل منها.',
  'a':['مركز التكلفة مسؤول عن التكلفة داخل موازنة، ويُقاس بالموازنة المرنة مع فصل ما يمكن للمدير التأثير فيه.',
      'مركز الإيراد مسؤول عن توليد الإيراد، ويُقاس بالإيراد مقابل المخطط مع مراعاة السعر والكمية والمزيج، لأن الإيراد وحده قد يزيد بخصومات تضر بالهامش.',
      'مركز الربح يُقاس بالهامش القابل للرقابة، ومركز الاستثمار يُقاس بالعائد على رأس المال أو الدخل المتبقي لأن الربح وحده لا يكشف حجم رأس المال المستخدم.']},
 {'q':'باستخدام مثال التصنيع والتجميع، احسب أقل سعر تحويل في حالتي الطاقة الكاملة والعاطلة، وبيّن القرار الصحيح في كل حالة.',
  'a':['بطاقة كاملة: أقل سعر = ٤٠ + (٧٥ − ٤٠) = ٧٥. ولأن التجميع يجد ٧٠ في السوق، لا يجب التحويل داخليًا؛ البيع الخارجي والشراء من السوق أفضل للشركة، والإجبار على ٧٠ يخسر ٥ لكل وحدة أي ١٠٬٠٠٠.',
      'بطاقة عاطلة: أقل سعر = ٤٠ + صفر = ٤٠. أي سعر بين ٤٠ و٧٠ يحسّن نتيجة الشركة بـ٣٠ لكل وحدة.',
      'الدرس أن سعر التحويل يعتمد على تكلفة الفرصة لا على التكلفة وحدها، وأن رفض التحويل عند وجود طاقة عاطلة يخسر الشركة ٦٠٬٠٠٠ على ٢٬٠٠٠ وحدة.']},
 {'q':'اشرح كيف يُعدّ تقرير القطاعات بثلاث طبقات، ولماذا يُفصل الهامش القابل للرقابة عن هامش القطاع.',
  'a':['الطبقة الأولى هامش المساهمة = الإيراد − التكاليف المتغيرة. الثانية الهامش القابل للرقابة = هامش المساهمة − التكاليف الثابتة التي يتحكم فيها المدير. الثالثة هامش القطاع = الهامش القابل للرقابة − التكاليف الموزعة.',
      'الفصل ضروري لأن تقييم المدير يجب أن يقتصر على ما يؤثر فيه، أما قرار الاستمرار أو التخارج فيحتاج ربحية القطاع كاملة.',
      'وإغفال الفصل يدفع المدير إلى رفض قرارات مربحة للشركة لأنها تزيد نصيبه من التوزيع، وهو ما يُعرف بمشكلة المواءمة بين هدف القسم وهدف الشركة.']},
]

ar['summary'] = [
 {'type':'ul','items':[
   'مراكز المسؤولية أربعة، ولكل منها مقياس يناسب نطاق مسؤوليته.',
   'المدير يُحاسب على ما يستطيع التأثير فيه فقط.',
   'تقرير القطاع ثلاث طبقات: مساهمة، قابلة للرقابة، هامش القطاع.',
   'التكاليف الموزعة تُعرض ولا تُحمّل على المدير.',
   'أقل سعر تحويل = التكلفة المتغيرة + تكلفة الفرصة البديلة.',
   'مع طاقة عاطلة: التكلفة المتغيرة؛ ومع طاقة كاملة: سعر السوق.',
   'سعر التحويل أداة سلوك ومواءمة لا حساب فقط.',
   'السعر المزدوج يُلغي عند التجميع.']},
]

ar['formulas'] = [
 {'n':'هامش المساهمة','f':'المبيعات − التكاليف المتغيرة','note':'الطبقة الأولى'},
 {'n':'الهامش القابل للرقابة','f':'هامش المساهمة − التكاليف الثابتة التي يتحكم فيها المدير','note':'أساس تقييم المدير'},
 {'n':'هامش القطاع','f':'الهامش القابل للرقابة − التكاليف الموزعة','note':'أساس قرار الاستمرار'},
 {'n':'أقل سعر تحويل','f':'التكلفة المتغيرة + تكلفة الفرصة البديلة','note':'القاعدة الحاكمة'},
 {'n':'تكلفة الفرصة عند الطلب الكامل','f':'سعر السوق − التكلفة المتغيرة','note':'صفر مع الطاقة العاطلة'},
 {'n':'نسبة هامش المساهمة','f':'هامش المساهمة ÷ المبيعات','note':'مقارنة القطاعات'},
 {'n':'العائد على الاستثمار','f':'الربح التشغيلي ÷ الأصول المستثمرة','note':'مقياس مركز الاستثمار'},
]

# ---------- English ----------
en = {}
en['title'] = 'Responsibility Centres and Transfer Pricing'
en['sub'] = 'Part 1 · Section C — types of responsibility centre, contribution and segment reporting, and internal transfer prices, with a numeric example of the minimum transfer price and a three-layer segment report.'
en['tree'] = [
 {'t':'Responsibility centres','kids':['Cost centre: accountable for cost','Revenue centre: accountable for revenue','Profit centre: revenue and cost','Investment centre: profit and capital employed']},
 {'t':'Controllability','kids':['Judge managers on what they can influence','Direct versus allocated costs','Fair performance evaluation']},
 {'t':'Segment reporting','kids':['Contribution margin','Controllable margin','Segment margin after allocated costs']},
 {'t':'Transfer pricing','kids':['Market price','Cost plus','Variable cost','Negotiated','Dual pricing','Minimum transfer price']},
 {'t':'Goal congruence','kids':['Division goals versus company goals','Idle capacity and the price','Autonomy versus coordination']},
]
e1 = [
 {'type':'p','t':'A responsibility centre is an organisational unit whose manager is evaluated on specified results. The split serves one purpose: each manager knows exactly what they own and is measured on what they can influence. Judging a manager on what they do not control destroys incentives and produces defensive decisions.'},
 {'type':'p','t':'The four types widen in scope: cost centre (cost within a budget), revenue centre (generating revenue), profit centre (revenue and cost), and investment centre (profit and the capital employed). The wider the centre, the more the measure must combine profit with capital, which is where ROI and residual income come in.'},
 {'type':'p','t':'The big practical problem appears when divisions trade with each other: at what price does production hand a component to distribution? A low price moves profit into production, a high price moves it into distribution. Transfer pricing is not only accounting, it is behaviour: it decides whether a manager buys inside or outside and whether an investment is accepted.'},
 {'type':'note','t':'The governing rule: the buying division should never pay more than the market price, and the selling division should never accept less than it loses by giving up the external sale. The range between those limits is the negotiating space, and any price outside it harms a division or the company.'},
]
e2 = [
 {'type':'h','t':'1) Cost and revenue centres'},
 {'type':'p','t':'A cost centre is measured on a flexible budget: actual against planned at actual volume, separating what the manager can influence. A revenue centre is measured on revenue against plan, adjusted for price, volume and mix, because revenue alone can rise on discounts that cut the company’s margin.'},
 {'type':'h','t':'2) Profit and investment centres'},
 {'type':'p','t':'A profit centre is measured on contribution or controllable operating profit. An investment centre is measured on ROI or residual income, because profit alone hides the capital used: a division earning 100,000 on 500,000 of capital is better than one earning 120,000 on 1,200,000.'},
 {'type':'h','t':'3) Controllability and segment reporting'},
 {'type':'p','t':'A good report separates three layers: contribution margin (revenue less variable costs), controllable margin (after fixed costs the manager controls), and segment margin (after head office allocations). The manager is judged on the controllable margin; the segment margin is used for keep-or-drop decisions, not for judging the manager.'},
 {'type':'p','t':'The common error is allocating costs and then judging the manager on them, which pushes managers to reject decisions that are good for the company because they increase their allocation. The fix is to show allocated costs below the responsibility line, marked as segment profitability rather than manager performance.'},
 {'type':'h','t':'4) Transfer pricing methods'},
 {'type':'p','t':'Market price is best where a competitive market exists for the intermediate product, because it reflects the true opportunity cost and preserves autonomy. Cost plus is used where no market price is clear, but it can load the selling division’s inefficiency onto the buyer. Variable cost suits a division with idle capacity, because the incremental cost of an internal sale is the variable cost only.'},
 {'type':'p','t':'Negotiated prices leave the decision to the divisions within clear upper and lower limits, where there is neither a market price nor an easily measured cost. Dual pricing gives the seller the market price and charges the buyer the cost, which satisfies both but creates fictitious profit in the consolidated accounts and must be eliminated on consolidation.'},
 {'type':'h','t':'5) The minimum transfer price'},
 {'type':'p','t':'The lowest price the selling division will accept = unit variable cost + opportunity cost. At full capacity, with all output sellable outside, the opportunity cost is the margin given up, so the minimum price is the market price. With idle capacity the opportunity cost is zero, and the minimum price is variable cost.'},
 {'type':'p','t':'This rule is the heart of the CMA questions: same plant, same cost, two different prices because of capacity. Anyone who ignores idle capacity gives the wrong answer half the time.'},
 {'type':'h','t':'6) Congruence and behaviour'},
 {'type':'p','t':'A good transfer price makes the decision that serves the division serve the company. If the buyer refuses an internal purchase because it finds a cheaper external price while the seller has idle capacity, the company loses a margin it could have had; the answer is to price at variable cost with a share of the benefit, or to use dual pricing within limits. If the seller refuses because it can sell outside at a higher margin, its decision is right for the company and should not be overridden.'},
]
e3 = [
 {'type':'h','t':'Disclosure and presentation'},
 {'type':'p','t':'Intra-group transfer prices are eliminated on consolidation, but they appear in disclosure of operating segments where reportable segments transact with each other, and in related party disclosures within the group. Companies disclose the basis of pricing inter-segment transactions and the elimination policy.'},
 {'type':'h','t':'How a management accountant uses it'},
 {'type':'p','t':'The three-layer segment report separates manager responsibility from segment profitability. The minimum transfer price is set from capacity rather than cost alone. Negotiated prices carry clear upper and lower limits to avoid disputes. And the effect of any pricing policy is measured in behaviour: did internal transactions rise or fall, and did the company lose margin through an unsuitable price?'},
 {'type':'h','t':'Application errors'},
 {'type':'p','t':'Judging a manager on allocated costs, setting the transfer price at full cost when capacity is idle, ignoring opportunity cost at full capacity, using dual pricing without elimination on consolidation, measuring an investment centre on profit alone, and confusing contribution with controllable margin.'},
]
e4 = [
 {'type':'h','t':'Example 1 — Segment report'},
 {'type':'p','t':'Retail segment: sales 500,000, variable costs 300,000, fixed costs controlled by the segment manager 80,000, and head office allocations 50,000.'},
 {'type':'table','title':'Three-layer segment report','head':['Line','Amount'],'rows':[
   ['Sales','500,000'],['Less variable costs','(300,000)'],['Contribution margin','200,000'],
   ['Less controllable fixed costs','(80,000)'],['Controllable margin','120,000'],
   ['Less allocated costs','(50,000)'],['Segment margin','70,000']]},
 {'type':'p','t':'The segment manager is judged on 120,000 because the 50,000 is not controllable. The keep-or-drop decision uses 70,000, because allocated costs may not be recovered by closing the segment.'},
 {'type':'h','t':'Example 2 — Minimum transfer price at full capacity'},
 {'type':'p','t':'Manufacturing produces a component with a variable cost of 40, sells it externally at 75, and runs at full capacity. Assembly needs 2,000 units and can buy externally at 70.'},
 {'type':'calc','title':'Minimum price = variable cost + opportunity cost','lines':[
   ['Variable cost','40'],['Opportunity cost = margin forgone = 75 − 40','35'],['Minimum transfer price','75']]},
 {'type':'p','t':'The external price of 70 is below the minimum of 75, so no internal transfer should happen: the company is better off selling outside and buying outside. Forcing a transfer at 70 would lose 5 per unit, 10,000 on the quantity.'},
 {'type':'h','t':'Example 3 — The same case with idle capacity'},
 {'type':'p','t':'If manufacturing runs at 60% capacity and cannot sell the extra output outside, the opportunity cost is zero.'},
 {'type':'calc','title':'Minimum price with idle capacity','lines':[
   ['Variable cost','40'],['Opportunity cost','nil'],['Minimum transfer price','40']]},
 {'type':'p','t':'Any price between 40 and 70 improves the company result: each unit sold internally adds 30 for the company (70 − 40). If the two managers fail to agree and no transfer happens, the company loses 60,000 on 2,000 units — a loss caused by pricing policy, not economics.'},
 {'type':'note','t':'These two examples are the heart of the topic: the same numbers and two different prices (75 against 40) because of capacity. In the exam, look first for idle capacity or full capacity.'},
]
e5 = [
 {'type':'h','t':'Memory points'},
 {'type':'ul','items':['Cost centres are measured on a flexible budget, profit centres on margin, investment centres on return on capital.','Managers are judged only on what they can influence.','Controllable margin = contribution − controllable fixed costs.','Segment margin = controllable margin − allocated costs, and it drives keep-or-drop.','Minimum transfer price = variable cost + opportunity cost.','Idle capacity means zero opportunity cost and a variable-cost price.','Full capacity means the market price is the minimum.','Dual pricing is eliminated on consolidation.']},
 {'type':'h','t':'Common mistakes'},
 {'type':'ul','items':['Judging managers on allocated costs.','Using full cost as the transfer price with idle capacity.','Ignoring opportunity cost at full capacity.','Measuring an investment centre on profit only.','Confusing contribution with controllable margin.','Failing to eliminate dual pricing internally.','Forcing the seller below its opportunity cost.','Using market price where no competitive market exists.']},
]
en['summary'] = [
 {'type':'ul','items':[
   'There are four responsibility centres, each with a fitting measure.',
   'Managers are judged only on what they can influence.',
   'The segment report has three layers: contribution, controllable, segment margin.',
   'Allocated costs are shown but not charged to the manager.',
   'Minimum transfer price = variable cost + opportunity cost.',
   'Idle capacity gives variable cost; full capacity gives the market price.',
   'Transfer pricing is a behavioural and congruence tool, not only a calculation.',
   'Dual pricing is eliminated on consolidation.']},
]
en['mcq'] = [
 {'q':'A segment has sales of 500,000, variable costs of 300,000, controllable fixed costs of 80,000 and allocations of 50,000. The controllable margin is:',
  'opts':['200,000','120,000','70,000','150,000'],'a':1,
  'why':'Contribution of 200,000 less 80,000 controllable fixed costs gives 120,000, the basis for judging the manager; allocations are excluded from that judgement.'},
 {'q':'Variable cost is 40, market price 75 and the division runs at full capacity. The minimum transfer price is:',
  'opts':['40','75','70','35'],'a':1,
  'why':'Opportunity cost is 75 − 40 = 35, so the minimum is 40 + 35 = 75, the market price, because no capacity is spare.'},
 {'q':'The same case with idle capacity gives a minimum price of:',
  'opts':['40','75','70','nil'],'a':0,
  'why':'With idle capacity the opportunity cost is zero, so the minimum is the 40 variable cost, and any price above it improves the company result.'},
 {'q':'Which centre is normally measured on return on capital employed?',
  'opts':['Cost centre','Revenue centre','Profit centre','Investment centre'],'a':3,
  'why':'An investment centre owns profit and the capital employed, so it is measured by ROI or residual income.'},
 {'q':'Why is a segment manager not judged on allocated costs?',
  'opts':['Because they are not real','Because the manager cannot influence them','Because they are eliminated on consolidation','Because they are variable'],'a':1,
  'why':'Controllability: managers are judged on what they can influence. Allocations are shown to measure segment profitability, not manager performance.'},
 {'q':'Dual pricing means:',
  'opts':['A price above market','The seller receives market price while the buyer is charged cost','A price changed monthly','An open negotiated price'],'a':1,
  'why':'Dual pricing satisfies both parties but creates fictitious profit that must be eliminated when the group accounts are consolidated.'},
 {'q':'Which method suits an intermediate product with no competitive market?',
  'opts':['Market price','Cost plus','Dual pricing','Exchange rate'],'a':1,
  'why':'With no clear market price, cost plus is used, with the risk of loading the seller’s inefficiency onto the buyer.'},
 {'q':'A decision to drop a loss-making segment should be based on:',
  'opts':['Contribution margin','Controllable margin','Segment margin after allocations','Revenue'],'a':2,
  'why':'The keep-or-drop decision uses full segment profitability after allocated costs, not the manager’s controllable measure.'},
]
en['essay'] = [
 {'q':'Explain the types of responsibility centre and the performance measure that fits each.',
  'a':['A cost centre owns cost within a budget and is measured on a flexible budget, separating controllable items.',
      'A revenue centre owns revenue against plan, adjusted for price, volume and mix, because revenue alone can rise on discounts.',
      'A profit centre is measured on controllable margin, and an investment centre on ROI or residual income because profit alone hides the capital used.']},
 {'q':'Using the manufacturing and assembly example, compute the minimum transfer price at full and idle capacity and state the right decision in each case.',
  'a':['At full capacity the minimum is 40 + (75 − 40) = 75, and since assembly can buy at 70 no transfer should occur; forcing one at 70 loses 5 per unit, 10,000 in total.',
      'With idle capacity the minimum is 40 + 0 = 40, and any price between 40 and 70 improves the company result by 30 per unit.',
      'The lesson is that transfer pricing depends on opportunity cost, and refusing to transfer with idle capacity costs the company 60,000 on 2,000 units.']},
 {'q':'Explain the three-layer segment report and why controllable margin is separated from segment margin.',
  'a':['Layer one is contribution margin, layer two controllable margin after controllable fixed costs, layer three segment margin after allocations.',
      'The separation matters because manager evaluation must cover only what the manager influences, while the keep-or-drop decision needs full segment profitability.',
      'Without it managers reject decisions that are good for the company because they increase their allocation, which is the classic goal congruence problem.']},
]
en['formulas'] = [
 {'n':'Contribution margin','f':'Sales − variable costs','note':'Layer one'},
 {'n':'Controllable margin','f':'Contribution − controllable fixed costs','note':'Manager evaluation'},
 {'n':'Segment margin','f':'Controllable margin − allocated costs','note':'Keep-or-drop decision'},
 {'n':'Minimum transfer price','f':'Variable cost + opportunity cost','note':'The governing rule'},
 {'n':'Opportunity cost at full capacity','f':'Market price − variable cost','note':'Zero with idle capacity'},
 {'n':'Contribution margin ratio','f':'Contribution ÷ sales','note':'Comparing segments'},
 {'n':'Return on investment','f':'Operating profit ÷ assets employed','note':'Investment centre measure'},
]

data = {
 'slug':'p1-10',
 'crumb_ar':'الجزء الأول · القسم ج · الموضوع ١٠',
 'crumb_en':'Part 1 · Section C · Topic 10',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p1-10.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
