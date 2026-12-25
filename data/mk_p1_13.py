# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'أنظمة التكلفة: أوامر التشغيل والتكلفة على أساس النشاط'
ar['sub'] = 'الجزء الأول · القسم د — تكلفة أوامر التشغيل والتحميل الناقص والزائد، والتكلفة على أساس النشاط بمحركاتها، وتكلفة دورة حياة المنتج، مع مثال رقمي يقارن التحميل التقليدي بالتكلفة على أساس النشاط.'

ar['tree'] = [
 {'t':'تكلفة أوامر التشغيل','kids':[
   'أمر تشغيل لكل منتج أو دفعة','مواد مباشرة وعمالة مباشرة فعلية',
   'تحميل التكاليف غير المباشرة بمعدل مقدّر','تحميل ناقص أو زائد']},
 {'t':'التكلفة على أساس النشاط (ABC)','kids':[
   'تحديد الأنشطة ومجمعات التكلفة','محرك تكلفة لكل نشاط',
   'معدل = تكلفة المجمع ÷ حجم المحرك','تحميل على المنتج بحسب استهلاكه']},
 {'t':'مقارنة ABC بالتحميل التقليدي','kids':[
   'التقليدي يفترض تماثل استهلاك الموارد','ABC يكشف المنتجات كثيفة الأنشطة',
   'أثر ذلك على التسعير والقرار']},
 {'t':'تكلفة دورة الحياة','kids':[
   'من التصميم إلى الخدمة بعد البيع','تكاليف ما قبل الإنتاج وما بعده',
   'قرارات التصميم تحدد معظم التكلفة']},
 {'t':'أنظمة أخرى','kids':['التكلفة المرحلية والوحدات المكافئة','التكلفة المعيارية داخل النظام','تكلفة المشروع']},
]

s1 = [
 {'type':'p','t':'نظام التكلفة هو الآلية التي تُجمع بها التكاليف وتُنسب إلى المنتجات. والاختيار بين الأنظمة ليس تفضيلًا أكاديميًا: نظام خاطئ يعطي تكلفة وحدة خاطئة، فتسعّر خطأً وتقرر خطأً وتقيّم مخزونًا خطأً. والمشكلة أن الخطأ لا يظهر في القوائم، لأن الإجمالي يظل صحيحًا؛ الخطأ يظهر في توزيعه بين المنتجات.'},
 {'type':'p','t':'تكلفة أوامر التشغيل تناسب الإنتاج المتنوع أو حسب الطلب: كل أمر له مواده وعمالته وتحميله من التكاليف غير المباشرة. والتحميل يكون بمعدل مقدّر مضروبًا في أساس النشاط (ساعات عمل، ساعات آلة، تكلفة عمالة). والفرق بين المحمّل والفعلي يُعالج كتحميل ناقص أو زائد في نهاية الفترة.'},
 {'type':'p','t':'التكلفة على أساس النشاط تغيّر منطق التحميل: بدل معدل واحد لكل المصنع، تُقسّم التكاليف غير المباشرة إلى مجمعات بحسب النشاط (إعداد الآلات، الشراء، الفحص، الشحن)، ولكل مجمع محرك يقيس استهلاكه. ثم تُحمّل المنتجات بحسب استهلاكها الفعلي من كل نشاط.'},
 {'type':'note','t':'القاعدة التي تحكم المقارنة: إذا كانت كل المنتجات تستهلك الأنشطة بنفس النسب، فالتقليدي وABC يعطيان نفس النتيجة. والاختلاف يظهر فقط عندما تختلف كثافة استهلاك الأنشطة بين المنتجات — وهذا هو سبب وجود ABC أصلًا.'},
]

s2 = [
 {'type':'h','t':'١) تكلفة أوامر التشغيل'},
 {'type':'p','t':'لكل أمر تشغيل بطاقة تجمع المواد المباشرة المصروفة والعمالة المباشرة المسجلة، ثم تُضاف التكاليف غير المباشرة المحمّلة بمعدل مقدّر × الأساس الفعلي للأمر. ومجموع البطاقة هو تكلفة الأمر، ويُقسم على عدد وحداته لتكلفة الوحدة. وإذا كان الأمر مشروعًا طويلًا (بناء، برمجيات)، تُستخدم تكلفة المشروع بنفس المنطق مع متابعة نسب الإنجاز.'},
 {'type':'p','t':'معدل التحميل المقدّر = التكاليف غير المباشرة المخططة ÷ أساس النشاط المخطط. ويُحدد في بداية الفترة قبل معرفة الفعلي، ولهذا ينشأ فرق. والفرق يُحلل: تحميل ناقص يعني أن المحمّل أقل من الفعلي فيُضاف إلى تكلفة المبيعات، وتحميل زائد يعني العكس. والفرق الجوهري يجب توزيعه بين المخزون وتكلفة المبيعات، لا صرفه كاملًا.'},
 {'type':'h','t':'٢) التكلفة على أساس النشاط'},
 {'type':'p','t':'الخطوات: تحليل العمليات إلى أنشطة، وتجميع تكاليف كل نشاط في مجمع، وتحديد محرك يقيس سبب التكلفة، وحساب معدل لكل مجمع، ثم تحميل المنتجات بمعدل × استهلاكها من المحرك. مثال: نشاط إعداد الآلات تكلفته ١٥٠٬٠٠٠ وعدد الإعدادات ٢٥٠، فالمعدل ٦٠٠ لكل إعداد؛ المنتج الذي يحتاج ٢٠٠ إعداد يتحمل ١٢٠٬٠٠٠.'},
 {'type':'p','t':'المحرك الجيد يجب أن يعكس سبب التكلفة فعلًا، لا مجرد ارتباط بها. فعدد الإعدادات محرك مناسب لتكاليف الإعداد لأنه يفسرها، أما عدد العاملين فليس محركًا لتكاليف الإعداد. واختيار محرك خاطئ يُفسد النظام كله ولو كانت الحسابات صحيحة.'},
 {'type':'h','t':'٣) ABC مقابل التحميل التقليدي'},
 {'type':'p','t':'التحميل التقليدي بمعدل واحد يفترض أن المنتجات تستهلك الموارد غير المباشرة بنفس نسبة الأساس المختار (ساعات آلة مثلًا). وهذا الافتراض يفشل عندما يستهلك منتج منخفض الحجم عددًا كبيرًا من الإعدادات وأوامر الشراء والفحوص، فيبدو غير مكلف، بينما منتج عالي الحجم بسيط العمليات يبدو مكلفًا أكثر من حقيقته.'},
 {'type':'p','t':'النتيجة العملية أن ABC يعيد توزيع التكلفة من المنتجات البسيطة عالية الحجم إلى المنتجات المعقدة منخفضة الحجم. وهذا يغيّر قرارات التسعير ومزيج المنتجات وقرار الاستمرار في منتج أو إسقاطه، ويكشف أن منتجًا يبدو مربحًا قد يكون خاسرًا.'},
 {'type':'p','t':'عيوب ABC: تكلفة إعداد النظام وجمع البيانات، والحاجة إلى تحديث المحركات دوريًا، ومقاومة الإدارات، واحتمال تعقيد النموذج أكثر من اللازم بحيث يصبح تحليليًا لا تشغيليًا. ولهذا يُطبّق عادةً على المنتجات أو الأقسام التي تختلف كثافة أنشطتها، لا على المصنع كله.'},
 {'type':'h','t':'٤) تكلفة دورة الحياة'},
 {'type':'p','t':'تكلفة دورة الحياة تجمع تكاليف المنتج من التصميم والتطوير والإنتاج والتسويق والخدمة بعد البيع وحتى التخلص. أهميتها أن معظم التكلفة تُحدد في مرحلة التصميم، بينما تُنفق فعليًا في الإنتاج والخدمة. ولهذا فإن قرار التصميم أهم من قرار خفض التكلفة في الإنتاج.'},
 {'type':'p','t':'الاستخدام العملي: مقارنة منتجين بتكلفة إنتاج متساوية لكن أحدهما يحتاج صيانة وضمانًا أكبر بعد البيع؛ فتكلفة دورة الحياة تكشف الفرق. وتُستخدم أيضًا في التسعير على مدى العمر وفي قرارات التطوير.'},
 {'type':'h','t':'٥) أنظمة أخرى'},
 {'type':'p','t':'التكلفة المرحلية تناسب الإنتاج المستمر المتجانس، وتُستخدم الوحدات المكافئة لقياس الإنتاج غير المكتمل: الوحدات المكافئة = الوحدات المكتملة + (الوحدات تحت التشغيل × نسبة الإتمام). والتكلفة المعيارية يمكن دمجها داخل أي نظام لتصبح أساس الرقابة.'},
]

s3 = [
 {'type':'h','t':'الإفصاح والعرض'},
 {'type':'p','t':'نظام التكلفة يؤثر في قيمة المخزون المعلنة: ABC قد يُغيّر توزيع التكلفة بين المنتجات فيغيّر قيمة المخزون وتكلفة المبيعات، وأي تغيير جوهري في نظام التكلفة يجب أن يُفصح عنه ويُطبّق بثبات. أما تكلفة دورة الحياة فأداة إدارية داخلية لا تدخل تقييم المخزون.'},
 {'type':'h','t':'كيف يستخدمه المحاسب الإداري'},
 {'type':'p','t':'يستخدم ABC لتسعير المنتجات المعقدة وقرارات المزيج، ويكشف المنتجات التي تبدو مربحة وهي خاسرة بعد تحميلها بأنشطتها الحقيقية. ويستخدم بطاقة الأمر لمراقبة التكلفة أثناء التنفيذ لا بعده فقط. ويستخدم تكلفة دورة الحياة في قرارات التصميم، حيث تُتخذ معظم التكلفة. ويختبر نظام التكلفة نفسه: هل يوزّع التكلفة كما تُستهلك فعلًا؟'},
 {'type':'h','t':'أخطاء في التطبيق'},
 {'type':'p','t':'استخدام أساس تحميل واحد مع منتجات مختلفة التعقيد، واختيار محرك لا يعكس سبب التكلفة، وإهمال التحميل الناقص أو الزائد، وتطبيق ABC على مصنع بمنتج واحد، وإغفال تكاليف ما بعد البيع في قرارات المنتج، ومقارنة تكلفة منتجين بنظامي تكلفة مختلفين.'},
]

s4 = [
 {'type':'h','t':'المثال ١ — أمر تشغيل'},
 {'type':'p','t':'أمر رقم ١٠١: مواد مباشرة ٢٠٬٠٠٠، عمالة مباشرة ١٥٬٠٠٠، والتكاليف غير المباشرة تُحمّل بمعدل ١٥٠٪ من تكلفة العمالة المباشرة. إجمالي التكاليف غير المباشرة الفعلية للفترة ٣٠٬٠٠٠، والمحمّل على كل الأوامر ٣٧٬٥٠٠.'},
 {'type':'calc','title':'تكلفة الأمر ١٠١','lines':[
   ['مواد مباشرة','٢٠٬٠٠٠'],
   ['عمالة مباشرة','١٥٬٠٠٠'],
   ['تكاليف غير مباشرة محمّلة = ١٥٬٠٠٠ × ١٥٠٪','٢٢٬٥٠٠'],
   ['إجمالي تكلفة الأمر','٥٧٬٥٠٠']]},
 {'type':'p','t':'التكاليف غير المباشرة المحمّلة ٣٧٬٥٠٠ مقابل فعلية ٣٠٬٠٠٠، أي تحميل زائد ٧٬٥٠٠ يُخصم من تكلفة المبيعات ويخفضها. لو كان العكس (ناقص) لأُضيف إليها. وإغفال هذا الفرق يجعل ربح الفترة غير دقيق.'},
 {'type':'h','t':'المثال ٢ — ABC مقابل التحميل التقليدي'},
 {'type':'p','t':'مصنع بتكاليف غير مباشرة ٦٠٠٬٠٠٠، ومنتجان: X بحجم ٥٬٠٠٠ وحدة يستخدم ١٠٬٠٠٠ ساعة آلة و٢٠٠ إعداد و٤٠٠ أمر شراء و٢٠٠ فحص؛ وY بحجم ٢٠٬٠٠٠ وحدة يستخدم ٢٠٬٠٠٠ ساعة آلة و٥٠ إعدادًا و٢٠٠ أمر شراء و١٠٠ فحص. إجمالي الإعدادات ٢٥٠، وأوامر الشراء ٦٠٠، والفحوص ٣٠٠.'},
 {'type':'table','title':'مجمعات التكلفة والمعدلات','head':['النشاط','التكلفة','المحرك','حجم المحرك','المعدل'],'rows':[
   ['إعداد الآلات','١٥٠٬٠٠٠','عدد الإعدادات','٢٥٠','٦٠٠'],
   ['الشراء','١٢٠٬٠٠٠','أوامر الشراء','٦٠٠','٢٠٠'],
   ['الفحص','٩٠٬٠٠٠','عدد الفحوص','٣٠٠','٣٠٠'],
   ['تشغيل الآلات','٢٤٠٬٠٠٠','ساعات الآلة','٣٠٬٠٠٠','٨'],
   ['الإجمالي','٦٠٠٬٠٠٠','—','—','—']]},
 {'type':'h','t':'الخطوة ٣ — التحميل بطريقة ABC'},
 {'type':'table','head':['النشاط','المنتج X','المنتج Y'],'rows':[
   ['إعداد الآلات','٢٠٠ × ٦٠٠ = ١٢٠٬٠٠٠','٥٠ × ٦٠٠ = ٣٠٬٠٠٠'],
   ['الشراء','٤٠٠ × ٢٠٠ = ٨٠٬٠٠٠','٢٠٠ × ٢٠٠ = ٤٠٬٠٠٠'],
   ['الفحص','٢٠٠ × ٣٠٠ = ٦٠٬٠٠٠','١٠٠ × ٣٠٠ = ٣٠٬٠٠٠'],
   ['تشغيل الآلات','١٠٬٠٠٠ × ٨ = ٨٠٬٠٠٠','٢٠٬٠٠٠ × ٨ = ١٦٠٬٠٠٠'],
   ['الإجمالي','٣٤٠٬٠٠٠','٢٦٠٬٠٠٠']]},
 {'type':'h','t':'الخطوة ٤ — المقارنة بالتحميل التقليدي'},
 {'type':'calc','title':'معدل تقليدي موحد على ساعات الآلة = ٦٠٠٬٠٠٠ ÷ ٣٠٬٠٠٠ = ٢٠ للساعة','lines':[
   ['X تقليدي: ١٠٬٠٠٠ × ٢٠','٢٠٠٬٠٠٠'],
   ['Y تقليدي: ٢٠٬٠٠٠ × ٢٠','٤٠٠٬٠٠٠'],
   ['X بطريقة ABC','٣٤٠٬٠٠٠'],
   ['Y بطريقة ABC','٢٦٠٬٠٠٠']]},
 {'type':'calc','title':'تكلفة الوحدة','lines':[
   ['X تقليدي = ٢٠٠٬٠٠٠ ÷ ٥٬٠٠٠','٤٠ للوحدة'],
   ['X بطريقة ABC = ٣٤٠٬٠٠٠ ÷ ٥٬٠٠٠','٦٨ للوحدة'],
   ['Y تقليدي = ٤٠٠٬٠٠٠ ÷ ٢٠٬٠٠٠','٢٠ للوحدة'],
   ['Y بطريقة ABC = ٢٦٠٬٠٠٠ ÷ ٢٠٬٠٠٠','١٣ للوحدة']]},
 {'type':'note','t':'ABC نقلت ١٤٠٬٠٠٠ من Y إلى X: المنتج X منخفض الحجم ويستهلك أنشطة كثيرة، فكان يُحمّل أقل من حقيقته بمقدار ٢٨ للوحدة. النتيجة أن تسعير X عند ٤٥ على أساس التكلفة التقليدية يبدو مربحًا وهو خاسر، وتسعير Y عند ٢٥ يبدو منخفضًا وهو مربح جدًا. هذا هو سبب تطبيق ABC.'},
 {'type':'h','t':'المثال ٣ — تكلفة دورة الحياة'},
 {'type':'p','t':'منتجان بتكلفة إنتاج ١٠٠ للوحدة، لكن المنتج أ يحتاج تصميمًا أغلى بـ٣٠٠٬٠٠٠ وضمانًا وصيانة بـ٢٠ للوحدة على ٢٠٬٠٠٠ وحدة، والمنتج ب تصميمه ١٠٠٬٠٠٠ وصيانته ٥ للوحدة.'},
 {'type':'calc','title':'تكلفة دورة الحياة للوحدة','lines':[
   ['أ: ١٠٠ + (٣٠٠٬٠٠٠ ÷ ٢٠٬٠٠٠ = ١٥) + ٢٠','١٣٥'],
   ['ب: ١٠٠ + (١٠٠٬٠٠٠ ÷ ٢٠٬٠٠٠ = ٥) + ٥','١١٠'],
   ['الفرق رغم تساوي تكلفة الإنتاج','٢٥ للوحدة']]},
 {'type':'p','t':'القرار يتغير: منتج يبدو متعادلًا على أساس تكلفة الإنتاج يظهر خاسرًا بعد تكاليف دورة الحياة، والفرق ٢٥ للوحدة على ٢٠٬٠٠٠ وحدة = ٥٠٠٬٠٠٠. وهذا ما يجعل قرار التصميم أهم من خفض تكلفة الإنتاج لاحقًا.'},
]

s5 = [
 {'type':'h','t':'نقاط للحفظ'},
 {'type':'ul','items':[
   'أمر التشغيل يجمع مواد وعمالة فعلية وتحميلًا مقدّرًا.',
   'التحميل الناقص يزيد تكلفة المبيعات والزائد يخفضها.',
   'ABC يجمع التكلفة في مجمعات نشاط لكل منها محرك.',
   'المحرك يجب أن يعكس سبب التكلفة لا مجرد ارتباط.',
   'ABC ينقل التكلفة إلى المنتجات المعقدة منخفضة الحجم.',
   'التقليدي وABC يتساويان إذا تماثل استهلاك الأنشطة.',
   'تكلفة دورة الحياة تجمع ما قبل الإنتاج وما بعده.',
   'معظم التكلفة تُحدد في التصميم وتُنفق في الإنتاج.']},
 {'type':'h','t':'أخطاء شائعة'},
 {'type':'ul','items':[
   'استخدام أساس تحميل واحد لمنتجات مختلفة التعقيد.',
   'اختيار محرك لا يفسر التكلفة.',
   'إغفال التحميل الناقص أو الزائد.',
   'تطبيق ABC على بيئة بسيطة بمنتج واحد.',
   'إغفال تكاليف ما بعد البيع في قرارات المنتج.',
   'مقارنة تكاليف بنظامين مختلفين.',
   'تحميل التكاليف غير المباشرة على المواد بدل أساس مناسب.',
   'اعتبار ABC بديلًا عن الموازنة المرنة.']},
]

s6 = [
 {'type':'h','t':'أسئلة اختيار من متعدد'},
 {'type':'p','t':'اختر إجابة واحدة. الإجابة والتفسير يظهران عند فتح السؤال.'},
]

ar['mcq'] = [
 {'q':'أمر تشغيل بمواد ٢٠٬٠٠٠ وعمالة ١٥٬٠٠٠ وتحميل ١٥٠٪ من العمالة. ما تكلفة الأمر؟',
  'opts':['٥٧٬٥٠٠','٣٥٬٠٠٠','٤٢٬٥٠٠','٥٠٬٠٠٠'],'a':0,
  'why':'٢٠٬٠٠٠ + ١٥٬٠٠٠ + (١٥٬٠٠٠ × ١٫٥ = ٢٢٬٥٠٠) = ٥٧٬٥٠٠.'},
 {'q':'المحمّل ٣٧٬٥٠٠ والفعلي ٣٠٬٠٠٠. ما المعالجة؟',
  'opts':['تحميل ناقص ٧٬٥٠٠ يُضاف لتكلفة المبيعات','تحميل زائد ٧٬٥٠٠ يُخصم من تكلفة المبيعات','يُرحّل للأصول','يُغلق في حقوق الملكية'],'a':1,
  'why':'المحمّل أكبر من الفعلي = تحميل زائد، فيُخصم من تكلفة المبيعات ويخفضها. الناقص هو العكس.'},
 {'q':'في ABC، ما معدل نشاط الإعداد إذا كانت تكلفته ١٥٠٬٠٠٠ وعدد الإعدادات ٢٥٠؟',
  'opts':['٦٠٠ لكل إعداد','٧٥٠ لكل إعداد','٥٠٠ لكل إعداد','١٥٠ لكل إعداد'],'a':0,
  'why':'١٥٠٬٠٠٠ ÷ ٢٥٠ = ٦٠٠، ويُحمّل المنتج بعدد إعداداته الفعلي.'},
 {'q':'متى يعطي التحميل التقليدي نفس نتيجة ABC؟',
  'opts':['عندما تختلف كثافة الأنشطة بين المنتجات','عندما تستهلك المنتجات الأنشطة بالنسب نفسها','عندما يكون هناك منتج واحد فقط','دائمًا'],'a':1,
  'why':'الاختلاف ينشأ من اختلاف كثافة استهلاك الأنشطة. مع التماثل يتساوى التحميلان، ولهذا لا يفيد ABC في البيئات البسيطة.'},
 {'q':'أي مما يلي يُعد محرك تكلفة مناسبًا لتكاليف إعداد الآلات؟',
  'opts':['عدد العاملين','عدد الإعدادات','قيمة المواد','عدد العملاء'],'a':1,
  'why':'المحرك يجب أن يعكس سبب التكلفة، وعدد الإعدادات هو السبب المباشر لتكاليف الإعداد.'},
 {'q':'ما أثر ABC عادةً على المنتجات منخفضة الحجم عالية التعقيد؟',
  'opts':['تخفيض تكلفتها','زيادة تكلفتها','لا أثر','إلغاء تكلفتها'],'a':1,
  'why':'هذه المنتجات تستهلك أنشطة كثيرة (إعدادات، أوامر شراء، فحوص) فتحملها ABC بتكلفة أعلى من التحميل التقليدي.'},
 {'q':'تكلفة دورة الحياة تشمل:',
  'opts':['تكلفة الإنتاج فقط','التصميم والتطوير والإنتاج والتسويق والخدمة والتخلص','المواد والعمالة فقط','التكاليف غير المباشرة فقط'],'a':1,
  'why':'دورة الحياة تجمع تكاليف المنتج كاملة من التصميم حتى التخلص، وكثير منها يُتخذ قراره في التصميم.'},
 {'q':'الوحدات المكافئة تُستخدم في:',
  'opts':['تكلفة أوامر التشغيل','التكلفة المرحلية مع إنتاج غير مكتمل','تكلفة المشروع','ABC'],'a':1,
  'why':'الوحدات المكافئة = المكتملة + (تحت التشغيل × نسبة الإتمام)، وتُستخدم في التكلفة المرحلية لقياس الإنتاج غير المكتمل.'},
]

ar['essay'] = [
 {'q':'اشرح تكلفة أوامر التشغيل وكيف يُعالج التحميل الناقص والزائد.',
  'a':['لكل أمر بطاقة تجمع المواد والعمالة الفعلية، ويُضاف تحميل التكاليف غير المباشرة بمعدل مقدّر × الأساس الفعلي، والمجموع هو تكلفة الأمر.',
      'معدل التحميل = التكاليف المخططة ÷ الأساس المخطط، ويُحدد قبل الفترة فينشأ فرق مع الفعلي.',
      'التحميل الزائد (المحمّل أكبر من الفعلي) يُخصم من تكلفة المبيعات، والناقص يُضاف إليها، والفرق الجوهري يوزّع بين المخزون وتكلفة المبيعات.']},
 {'q':'باستخدام بيانات المثال ٢، احسب تكلفة الوحدة للمنتجين بالطريقتين وفسّر سبب الاختلاف.',
  'a':['تقليدي بمعدل ٢٠ للساعة: X = ٢٠٠٬٠٠٠ أي ٤٠ للوحدة، وY = ٤٠٠٬٠٠٠ أي ٢٠ للوحدة.',
      'ABC: X = ٣٤٠٬٠٠٠ أي ٦٨ للوحدة، وY = ٢٦٠٬٠٠٠ أي ١٣ للوحدة.',
      'السبب أن X يستهلك ٨٠٪ من الإعدادات و٦٧٪ من أوامر الشراء و٦٧٪ من الفحوص مقابل ٣٣٪ فقط من ساعات الآلة، فالأساس الواحد ظلمه. النتيجة أن تسعيره على ٤٥ يبدو مربحًا وهو خاسر.']},
 {'q':'اشرح تكلفة دورة الحياة ولماذا تُعد أداة أهم من خفض تكلفة الإنتاج.',
  'a':['دورة الحياة تجمع تكاليف التصميم والتطوير والإنتاج والتسويق والخدمة والتخلص، فتظهر التكلفة الكاملة للمنتج.',
      'معظم التكلفة تُلتزم في مرحلة التصميم، بينما تُنفق فعليًا في الإنتاج والخدمة، فقرار التصميم يحدد سقف التكلفة.',
      'في المثال تساوت تكلفة الإنتاج ١٠٠ للوحدة لكن تكلفة دورة الحياة اختلفت ١٣٥ مقابل ١١٠، أي ٥٠٠٬٠٠٠ على الكمية، وهو ما لا يكشفه نظام تكلفة الإنتاج وحده.']},
]

ar['summary'] = [
 {'type':'ul','items':[
   'نظام التكلفة يوزّع التكاليف على المنتجات، والخطأ يظهر في التوزيع لا في الإجمالي.',
   'أوامر التشغيل تجمع مواد وعمالة فعلية وتحميلًا مقدّرًا.',
   'التحميل الزائد يخفض تكلفة المبيعات والناقص يزيدها.',
   'ABC يجمع التكلفة في مجمعات نشاط لكل منها محرك.',
   'ABC ينقل التكلفة إلى المنتجات المعقدة منخفضة الحجم.',
   'المحرك يجب أن يعكس سبب التكلفة.',
   'تكلفة دورة الحياة تكشف تكاليف ما بعد البيع وقبل الإنتاج.',
   'التصميم يحدد معظم التكلفة قبل إنفاقها.']},
]

ar['formulas'] = [
 {'n':'معدل التحميل المقدّر','f':'التكاليف غير المباشرة المخططة ÷ أساس النشاط المخطط','note':'يُحدد قبل الفترة'},
 {'n':'التكاليف المحمّلة','f':'المعدل المقدّر × الأساس الفعلي','note':'لكل أمر أو منتج'},
 {'n':'التحميل الزائد أو الناقص','f':'المحمّل − الفعلي','note':'موجب = زائد، سالب = ناقص'},
 {'n':'معدل نشاط ABC','f':'تكلفة مجمع النشاط ÷ حجم محرك التكلفة','note':'لكل نشاط'},
 {'n':'تكلفة المنتج بطريقة ABC','f':'مجموع (معدل كل نشاط × استهلاكه)','note':'+ المواد والعمالة المباشرة'},
 {'n':'الوحدات المكافئة','f':'الوحدات المكتملة + (تحت التشغيل × نسبة الإتمام)','note':'التكلفة المرحلية'},
 {'n':'تكلفة دورة الحياة للوحدة','f':'(تكاليف التصميم والتطوير + الإنتاج + التسويق + الخدمة) ÷ الوحدات','note':'تشمل ما بعد البيع'},
]

# ---------- English ----------
en = {}
en['title'] = 'Costing Systems: Job Order and Activity-Based Costing'
en['sub'] = 'Part 1 · Section D — job order costing with under- and over-absorption, activity-based costing with its drivers, and life-cycle costing, with a numeric comparison of traditional and ABC overhead allocation.'
en['tree'] = [
 {'t':'Job order costing','kids':['A job for each product or batch','Actual direct materials and labour','Overhead applied at a predetermined rate','Under- or over-absorption']},
 {'t':'Activity-based costing','kids':['Identify activities and cost pools','A cost driver for each activity','Rate = pool cost ÷ driver volume','Charge products by consumption']},
 {'t':'ABC against traditional','kids':['Traditional assumes uniform consumption','ABC exposes activity-intensive products','Effect on pricing and decisions']},
 {'t':'Life-cycle costing','kids':['From design to after-sales service','Pre-production and post-production costs','Design decisions commit most cost']},
 {'t':'Other systems','kids':['Process costing and equivalent units','Standard costing within a system','Project costing']},
]
e1 = [
 {'type':'p','t':'A costing system collects costs and assigns them to products. The choice is not academic: a wrong system produces a wrong unit cost, so prices are wrong, decisions are wrong and inventory is wrong. The error does not show in the totals, because the total stays correct; it shows in how it is distributed across products.'},
 {'type':'p','t':'Job order costing suits varied or made-to-order production: each job carries its own materials, labour and overhead application. Overhead is applied at a predetermined rate times the actual activity base, and the difference between applied and actual is under- or over-absorption.'},
 {'type':'p','t':'Activity-based costing changes the logic: instead of one plant-wide rate, overhead is split into activity pools (set-ups, purchasing, inspection, shipping), each with a driver that measures its consumption, and products are charged for what they actually consume.'},
 {'type':'note','t':'A rule for the comparison: if all products consume activities in the same proportions, traditional and ABC give the same answer. The difference appears only when activity intensity differs across products — which is why ABC exists.'},
]
e2 = [
 {'type':'h','t':'1) Job order costing'},
 {'type':'p','t':'Each job has a cost sheet collecting direct materials issued and direct labour recorded, then overhead applied at a predetermined rate times the job’s actual base. The total is the job cost, divided by units for the unit cost. Long projects use project costing on the same logic with progress measurement.'},
 {'type':'p','t':'The predetermined rate = planned overhead ÷ planned activity base. It is set before the period, so a difference arises. Under-absorption means applied is below actual and is added to cost of sales; over-absorption means the reverse. A material difference should be allocated between inventory and cost of sales, not expensed in full.'},
 {'type':'h','t':'2) Activity-based costing'},
 {'type':'p','t':'The steps: analyse operations into activities, pool each activity’s cost, choose a driver that measures its cause, calculate a rate per pool, and charge products at rate × driver consumption. A set-up activity costing 150,000 over 250 set-ups gives a rate of 600, and a product needing 200 set-ups carries 120,000.'},
 {'type':'p','t':'The driver must reflect the cause of the cost, not merely correlate with it. Set-up counts explain set-up cost; headcount does not. A wrong driver ruins the system even when the arithmetic is right.'},
 {'type':'h','t':'3) ABC against traditional costing'},
 {'type':'p','t':'A single traditional rate assumes products consume overhead in the same proportion as the chosen base, typically machine hours. That fails when a low-volume product consumes many set-ups, purchase orders and inspections: it looks cheap, while a high-volume simple product looks expensive.'},
 {'type':'p','t':'The practical result is that ABC shifts cost from simple high-volume products to complex low-volume ones, which changes pricing, product mix and keep-or-drop decisions, and can reveal that a seemingly profitable product is loss-making.'},
 {'type':'p','t':'Its drawbacks: the cost of building and maintaining the system, the need to refresh drivers, resistance from departments, and the risk of over-complication that turns it into an analytical exercise. It is therefore applied where activity intensity genuinely differs, not to the whole plant by default.'},
 {'type':'h','t':'4) Life-cycle costing'},
 {'type':'p','t':'Life-cycle costing collects all costs from design and development through production, marketing, service and disposal. Its point is that most cost is committed at design while most spending happens later in production and service, so the design decision matters more than later cost cutting.'},
 {'type':'p','t':'In practice it compares two products with equal production cost where one needs more warranty and service, and it supports whole-life pricing and development decisions.'},
 {'type':'h','t':'5) Other systems'},
 {'type':'p','t':'Process costing suits continuous homogeneous production and uses equivalent units for work in progress: equivalent units = completed units + (closing work in progress × percentage complete). Standard costing can be embedded in any system as the control basis.'},
]
e3 = [
 {'type':'h','t':'Disclosure and presentation'},
 {'type':'p','t':'The costing system affects reported inventory: ABC can change the distribution of cost across products and therefore inventory value and cost of sales, and a material change in system must be disclosed and applied consistently. Life-cycle costing is an internal tool and does not enter inventory valuation.'},
 {'type':'h','t':'How a management accountant uses it'},
 {'type':'p','t':'ABC prices complex products and guides mix decisions, exposing products that look profitable until their activities are charged. Job sheets control cost during execution rather than after. Life-cycle costing informs design decisions where most cost is committed. And the system itself is tested: does it distribute cost as it is consumed?'},
 {'type':'h','t':'Application errors'},
 {'type':'p','t':'Using one allocation base with products of differing complexity, choosing a driver that does not explain the cost, ignoring under- or over-absorption, applying ABC to a single-product plant, omitting after-sales costs from product decisions, and comparing two products costed under different systems.'},
]
e4 = [
 {'type':'h','t':'Example 1 — Job order'},
 {'type':'p','t':'Job 101: direct materials 20,000, direct labour 15,000, overhead applied at 150% of direct labour. Actual overhead for the period is 30,000 and overhead applied to all jobs is 37,500.'},
 {'type':'calc','title':'Cost of job 101','lines':[
   ['Direct materials','20,000'],['Direct labour','15,000'],
   ['Overhead applied = 15,000 × 150%','22,500'],['Total job cost','57,500']]},
 {'type':'p','t':'Applied overhead of 37,500 against actual 30,000 is 7,500 over-absorbed, deducted from cost of sales. If it were under-absorbed it would be added. Ignoring the difference misstates period profit.'},
 {'type':'h','t':'Example 2 — ABC against traditional'},
 {'type':'p','t':'A plant has overhead of 600,000 and two products: X with 5,000 units using 10,000 machine hours, 200 set-ups, 400 purchase orders and 200 inspections; Y with 20,000 units using 20,000 machine hours, 50 set-ups, 200 purchase orders and 100 inspections. Totals are 250 set-ups, 600 orders and 300 inspections.'},
 {'type':'table','title':'Cost pools and rates','head':['Activity','Cost','Driver','Driver volume','Rate'],'rows':[
   ['Machine set-ups','150,000','Set-ups','250','600'],
   ['Purchasing','120,000','Purchase orders','600','200'],
   ['Inspection','90,000','Inspections','300','300'],
   ['Machine running','240,000','Machine hours','30,000','8'],
   ['Total','600,000','—','—','—']]},
 {'type':'h','t':'Step 3 — Charging under ABC'},
 {'type':'table','head':['Activity','Product X','Product Y'],'rows':[
   ['Set-ups','200 × 600 = 120,000','50 × 600 = 30,000'],
   ['Purchasing','400 × 200 = 80,000','200 × 200 = 40,000'],
   ['Inspection','200 × 300 = 60,000','100 × 300 = 30,000'],
   ['Machine running','10,000 × 8 = 80,000','20,000 × 8 = 160,000'],
   ['Total','340,000','260,000']]},
 {'type':'h','t':'Step 4 — The traditional comparison'},
 {'type':'calc','title':'Single rate on machine hours = 600,000 ÷ 30,000 = 20 per hour','lines':[
   ['X traditional: 10,000 × 20','200,000'],['Y traditional: 20,000 × 20','400,000'],
   ['X under ABC','340,000'],['Y under ABC','260,000']]},
 {'type':'calc','title':'Unit cost','lines':[
   ['X traditional = 200,000 ÷ 5,000','40 per unit'],['X under ABC = 340,000 ÷ 5,000','68 per unit'],
   ['Y traditional = 400,000 ÷ 20,000','20 per unit'],['Y under ABC = 260,000 ÷ 20,000','13 per unit']]},
 {'type':'note','t':'ABC moved 140,000 from Y to X: X is low-volume and activity-heavy, so traditional costing undercharged it by 28 per unit. Pricing X at 45 on the traditional cost looks profitable and is loss-making, while Y at 25 looks thin and is very profitable. That is why ABC exists.'},
 {'type':'h','t':'Example 3 — Life-cycle costing'},
 {'type':'p','t':'Two products have the same production cost of 100 per unit, but product A needs 300,000 of design and 20 per unit of warranty and service over 20,000 units, while B needs 100,000 of design and 5 per unit of service.'},
 {'type':'calc','title':'Life-cycle cost per unit','lines':[
   ['A: 100 + (300,000 ÷ 20,000 = 15) + 20','135'],
   ['B: 100 + (100,000 ÷ 20,000 = 5) + 5','110'],
   ['Difference despite equal production cost','25 per unit']]},
 {'type':'p','t':'The decision changes: a product that looks break-even on production cost is loss-making on life-cycle cost, and 25 per unit over 20,000 units is 500,000. That is why the design decision matters more than later production cost cutting.'},
]
e5 = [
 {'type':'h','t':'Memory points'},
 {'type':'ul','items':['A job sheet collects actual materials and labour plus applied overhead.','Under-absorption raises cost of sales and over-absorption lowers it.','ABC pools cost by activity, each with a driver.','The driver must explain the cost, not merely correlate.','ABC shifts cost to complex low-volume products.','Traditional and ABC agree when activity consumption is uniform.','Life-cycle costing spans design to disposal.','Most cost is committed at design and spent later.']},
 {'type':'h','t':'Common mistakes'},
 {'type':'ul','items':['Using one allocation base for products of different complexity.','Choosing a driver that does not explain the cost.','Ignoring under- or over-absorption.','Applying ABC in a single-product plant.','Omitting after-sales costs from product decisions.','Comparing costs across different systems.','Allocating overhead on materials instead of a suitable base.','Treating ABC as a replacement for a flexible budget.']},
]
en['summary'] = [
 {'type':'ul','items':[
   'The costing system distributes cost, and errors show in the distribution not the total.',
   'Job order costing uses actual materials and labour plus applied overhead.',
   'Over-absorption lowers cost of sales and under-absorption raises it.',
   'ABC pools cost by activity with a driver for each.',
   'ABC shifts cost to complex low-volume products.',
   'The driver must reflect the cause of the cost.',
   'Life-cycle costing exposes pre-production and after-sales costs.',
   'Design commits most of the cost before it is spent.']},
]
en['mcq'] = [
 {'q':'A job uses materials of 20,000 and labour of 15,000 with overhead at 150% of labour. The job cost is:',
  'opts':['57,500','35,000','42,500','50,000'],'a':0,
  'why':'20,000 + 15,000 + (15,000 × 1.5 = 22,500) = 57,500.'},
 {'q':'Applied overhead is 37,500 against actual of 30,000. The treatment is:',
  'opts':['Under-absorbed 7,500 added to cost of sales','Over-absorbed 7,500 deducted from cost of sales','Capitalised','Closed to equity'],'a':1,
  'why':'Applied above actual is over-absorption, deducted from cost of sales; under-absorption is the reverse.'},
 {'q':'In ABC, the set-up rate with a pool cost of 150,000 and 250 set-ups is:',
  'opts':['600 per set-up','750 per set-up','500 per set-up','150 per set-up'],'a':0,
  'why':'150,000 ÷ 250 = 600, and each product is charged for its own number of set-ups.'},
 {'q':'Traditional costing matches ABC when:',
  'opts':['Products differ in activity intensity','Products consume activities in the same proportions','There is only one product','Always'],'a':1,
  'why':'The difference comes from differing activity intensity; with uniform consumption the two methods agree, which is why ABC adds little in simple settings.'},
 {'q':'Which is a suitable driver for machine set-up costs?',
  'opts':['Number of employees','Number of set-ups','Material value','Number of customers'],'a':1,
  'why':'The driver must reflect the cause, and set-up counts are the direct cause of set-up cost.'},
 {'q':'ABC usually has which effect on low-volume complex products?',
  'opts':['Lowers their cost','Raises their cost','No effect','Removes their cost'],'a':1,
  'why':'They consume many activities such as set-ups, purchase orders and inspections, so ABC charges them more than a single rate does.'},
 {'q':'Life-cycle costing includes:',
  'opts':['Production cost only','Design, development, production, marketing, service and disposal','Materials and labour only','Overhead only'],'a':1,
  'why':'It collects the full product cost from design to disposal, much of which is committed at the design stage.'},
 {'q':'Equivalent units are used in:',
  'opts':['Job order costing','Process costing with work in progress','Project costing','ABC'],'a':1,
  'why':'Equivalent units = completed units + (closing WIP × percentage complete), used in process costing to measure partial output.'},
]
en['essay'] = [
 {'q':'Explain job order costing and how under- and over-absorption are treated.',
  'a':['Each job sheet collects actual materials and labour and adds overhead at a predetermined rate times the actual base, and the total is the job cost.',
      'The predetermined rate is planned overhead ÷ planned base, set before the period, which creates a difference from actual.',
      'Over-absorption is deducted from cost of sales and under-absorption added, with material differences allocated between inventory and cost of sales.']},
 {'q':'Using the data in example 2, compute unit cost under both methods and explain the difference.',
  'a':['Traditional at 20 per hour: X = 200,000 or 40 per unit, and Y = 400,000 or 20 per unit.',
      'ABC: X = 340,000 or 68 per unit, and Y = 260,000 or 13 per unit.',
      'X consumes 80% of set-ups and two thirds of orders and inspections but only a third of machine hours, so the single base undercharged it; pricing X at 45 on that cost looks profitable and is loss-making.']},
 {'q':'Explain life-cycle costing and why it matters more than cutting production cost.',
  'a':['It collects design, development, production, marketing, service and disposal costs, showing the full cost of the product.',
      'Most cost is committed at design while most spending happens later, so the design decision sets the cost ceiling.',
      'In the example production cost was equal at 100 per unit but life-cycle cost was 135 against 110, a 500,000 difference that a production cost system cannot reveal.']},
]
en['formulas'] = [
 {'n':'Predetermined overhead rate','f':'Planned overhead ÷ planned activity base','note':'Set before the period'},
 {'n':'Overhead applied','f':'Rate × actual base','note':'Per job or product'},
 {'n':'Under- or over-absorption','f':'Applied − actual','note':'Positive is over-absorbed'},
 {'n':'ABC activity rate','f':'Pool cost ÷ driver volume','note':'Per activity'},
 {'n':'ABC product cost','f':'Sum of (activity rate × consumption)','note':'Plus direct materials and labour'},
 {'n':'Equivalent units','f':'Completed units + (closing WIP × completion %)','note':'Process costing'},
 {'n':'Life-cycle cost per unit','f':'(Design and development + production + marketing + service) ÷ units','note':'Includes after-sales'},
]

data = {
 'slug':'p1-13',
 'crumb_ar':'الجزء الأول · القسم د · الموضوع ١٣',
 'crumb_en':'Part 1 · Section D · Topic 13',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p1-13.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
