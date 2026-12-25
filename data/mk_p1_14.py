# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'التكاليف غير المباشرة وتوزيعها'
ar['sub'] = 'الجزء الأول · القسم د — أساس التوزيع ومعدل التحميل، والمعدل الموحد مقابل المعدلات الإدارية، ومعدل مزدوج للثابت والمتغير، وتوزيع تكاليف الأقسام الخدمية بالطريقة المباشرة والتنازلية والتبادلية، مع أمثلة رقمية كاملة.'

ar['tree'] = [
 {'t':'لماذا نحتاج التوزيع أصلًا','kids':[
   'التكلفة غير المباشرة لا تُنسب مباشرة إلى الوحدة','قرار التسعير وتقييم المخزون يحتاجان رقمًا واحدًا',
   'التوزيع قرار تقديري لا قياس دقيق']},
 {'t':'أساس التوزيع','kids':[
   'علاقة السبب والنتيجة','المنافع المتلقاة والقدرة على التحمل',
   'أساس واحد للمصنع أو أساس لكل إدارة']},
 {'t':'المعدلات الإدارية','kids':[
   'المعدل الموحد يخلط الاستهلاك المختلف','المعدل الإداري يقرّب التكلفة من السبب',
   'المعدل المزدوج يفصل الثابت عن المتغير']},
 {'t':'توزيع الأقسام الخدمية','kids':[
   'الطريقة المباشرة تتجاهل الخدمات المتبادلة','الطريقة التنازلية ترتب الأقسام',
   'الطريقة التبادلية تحل بمعادلتين']},
 {'t':'المشكلات العملية','kids':[
   'توزيع المخطط لا الفعلي','توزيع الثابت على الطاقة العملية',
   'الطاقة العاطلة تكلفة فترة لا تكلفة منتج']},
]

s1 = [
 {'type':'p','t':'التكلفة غير المباشرة هي كل تكلفة لا يمكن نسبتها إلى وحدة منتج بعينها بسهولة اقتصادية: إيجار المصنع، رواتب المشرفين، كهرباء الآلات، صيانة، تأمين، إهلاك. وهي لا تُترك خارج التكلفة، لأن تقييم المخزون وتسعير المنتج يحتاجان تكلفة كاملة. فيُختار أساس لتوزيعها، وهذا الاختيار هو موضوع هذا الفصل.'},
 {'type':'p','t':'الفكرة الجوهرية: أي توزيع هو تقدير مبني على علاقة مفترضة بين التكلفة والمحرك الذي توزع عليه. لا يوجد توزيع «صحيح» بالمعنى الحسابي؛ يوجد توزيع معقول لأن علاقته بالسبب واضحة، وتوزيع اعتباطي لأنه يتبع سهولة القياس لا سبب التكلفة. والفرق بينهما يظهر في القرارات: منتج يبدو مربحًا لأن التكلفة وُزعت عليه بأساس لا يعكس استهلاكه الحقيقي قد يُسعّر بأقل من تكلفته سنوات، ويخسر المصنع وهو يظن أنه يكسب.'},
 {'type':'p','t':'ولأن التوزيع لا يغيّر إجمالي التكاليف، بل يغيّر توزيعها بين المنتجات والإدارات، فإن أخطاءه صامتة: قائمة الدخل تظل صحيحة، وقيمة المخزون الإجمالية تظل صحيحة، والذي يتغير هو نصيب كل منتج. لذلك لا يكشف الخطأ مراجعة الإجماليات، بل مقارنة التكلفة بالقرار الذي بُني عليها.'},
 {'type':'note','t':'القاعدة التي تحكم الفصل: التكلفة تُوزع على أساس علاقة السبب والنتيجة، وإذا تعارضت الأسس كان الأقرب إلى سبب التكلفة أولى، حتى لو كان أصعب في القياس. سهولة القياس ليست مبررًا لتوزيع اعتباطي.'},
]

s2 = [
 {'type':'h','t':'١) أسس التوزيع ومعايير اختيارها'},
 {'type':'p','t':'أساس التوزيع هو المقياس الذي يُنسب به مجمع التكلفة إلى وحدات التكلفة: ساعات العمل المباشر، ساعات الآلة، تكلفة المواد المباشرة، عدد أوامر التشغيل، عدد الفحوص، المساحة، عدد العاملين، الكيلوواط المستهلك. ويُختار الأساس بأربعة معايير متدرجة الأهمية: علاقة السبب والنتيجة، ثم المنافع المتلقاة، ثم العدالة والإنصاف، ثم القدرة على التحمل. الأول هو المعيار الفني، والرابع معيار تسعيري لا يصلح لقياس التكلفة.'},
 {'type':'p','t':'وتُستخدم الأسس على مستويين: أساس موحد على مستوى المصنع كله، أو أساس لكل إدارة إنتاجية. المعدل الموحد بسيط ورخيص، لكنه يفترض أن كل المنتجات تستهلك الموارد غير المباشرة بنفس النسبة. وهذا الافتراض يسقط في مصنع فيه إدارة آلية عالية الإهلاك وإدارة تجميع كثيفة العمالة: منتج يمر بالإدارة الآلية قليلًا يُحمّل جزءًا من إهلاكها لا يستهلكه.'},
 {'type':'h','t':'٢) المعدل الموحد مقابل المعدلات الإدارية'},
 {'type':'p','t':'المعدل الموحد = إجمالي التكاليف غير المباشرة المخططة ÷ إجمالي الأساس المخطط للمصنع. والمعدل الإداري = تكاليف الإدارة غير المباشرة المخططة ÷ أساسها المخطط، ويُحسب لكل إدارة على حدة. والفرق في الأثر كبير عندما تختلف كثافة الموارد بين الإدارات، كما يظهر في المثال الرقمي أدناه: نفس أمر التشغيل يُحمّل ٤٬٥٠٠ بالمعدل الموحد و١٤٬٠٠٠ بالمعدلات الإدارية.'},
 {'type':'h','t':'٣) المعدل المزدوج: فصل الثابت عن المتغير'},
 {'type':'p','t':'التكلفة غير المباشرة تحتوي عنصرًا ثابتًا لا يتغير مع حجم النشاط وعنصرًا متغيرًا يتغير معه. والمعدل الواحد يخلط الاثنين، فيُحمّل المنتج تكلفة طاقة عاطلة لم يسببها. والحل هو معدل مزدوج: جزء ثابت يُحمّل بمعدل = التكاليف الثابتة المخططة ÷ الطاقة العملية، وجزء متغير يُحمّل بمعدل = التكاليف المتغيرة المخططة ÷ الساعات المخططة. الطاقة العاطلة تبقى تكلفة فترة تُخصم من نتيجة الفترة، لأنها نتيجة قرار الطاقة لا قرار الإنتاج.'},
 {'type':'h','t':'٤) توزيع تكاليف الأقسام الخدمية'},
 {'type':'p','t':'الأقسام الخدمية (الصيانة، شؤون العاملين، المستودعات، قوة الحركة) لا تنتج منتجًا، فتُوزع تكاليفها على الأقسام الإنتاجية. وهنا ثلاث طرق. المباشرة: تُوزع تكلفة كل قسم خدمي على الأقسام الإنتاجية فقط، متجاهلة الخدمات التي يقدمها قسم خدمي لقسم خدمي آخر. التنازلية: تُرتّب الأقسام الخدمية (الأكبر خدمة أولًا أو الأكبر تكلفة أولًا)، فتُوزع تكلفة القسم الأول على الإنتاجية وعلى الأقسام الخدمية التي تليه، ثم تُوزع تكلفة القسم التالي بعد أن تكون قد استلمت نصيبها، ولا يُعاد شيء إلى الوراء. التبادلية: تعترف بالخدمة المتبادلة كاملة وتُحل بمعادلتين آنيتين، وهي الأدق حسابيًا والأصعب تطبيقًا.'},
 {'type':'table','title':'مقارنة طرق توزيع الأقسام الخدمية','head':['الطريقة','تعترف بالخدمة المتبادلة','الأثر على الدقة','الاستخدام'],
  'rows':[['المباشرة','لا','أقل دقة، وبسيطة','منشآت صغيرة أو خدمات متبادلة ضعيفة'],['التنازلية','جزئيًا بحسب الترتيب','دقة متوسطة تتأثر بالترتيب','الأكثر شيوعًا عمليًا'],['التبادلية','نعم بالكامل','الأدق','حيث الخدمة المتبادلة جوهرية']]},
 {'type':'h','t':'٥) المخطط مقابل الفعلي، والطاقة العملية'},
 {'type':'p','t':'تُوزع التكاليف المخططة بمعدلات مخططة، لا التكاليف الفعلية. السبب أن توزيع الفعلي ينقل كفاءة أو عدم كفاءة الإدارة إلى المنتج، فمنتج صُنع في شهر ارتفعت فيه فاتورة الكهرباء لسبب خارج عن الإنتاج يخرج بتكلفة أعلى، ولا يستطيع مدير المنتج تفسيرها. والتوزيع بالمخطط يجعل الانحراف مسؤولية الإدارة التي تسببه، ويُقفل الفرق في حساب مستقل.'},
 {'type':'p','t':'والثابت يُوزع على الطاقة العملية لا على الحجم المخطط للبيع، لأن الطاقة هي الموارد المتاحة فعلًا. توزيع الثابت على الحجم المخطط يرفع المعدل كلما انخفض الطلب، فتظهر تكلفة وحدة أعلى في أوقات الركود ويصبح المنتج غير قادر على المنافسة في اللحظة التي يحتاج فيها السوق إلى سعر أقل. والتوزيع على الطاقة العملية يثبّت المعدل ويجعل الطاقة العاطلة ظاهرة بندًا مستقلًا.'},
 {'type':'p','t':'وفي العرض: معايير المحاسبة تُلزم بتخصيص التكاليف غير المباشرة للإنتاج للمخزون بمستوى التشغيل العادي. والطاقة العاطلة غير العادية تُعترف تكلفة فترة لا تُحمّل على المخزون، وكذلك التكاليف غير العادية للهدر أو التخزين أو الإضراب. هذا التفصيل يهم لأن تحميل الطاقة العاطلة على المخزون يضخّم قيمة الأصل ويؤجل خسارة قائمة بالفعل.'},
]

s3 = [
 {'type':'p','t':'أثر التوزيع على القوائم يظهر في ثلاثة مواضع: قيمة المخزون وتكلفة المبيعات، وهو الأثر المباشر؛ وهامش كل منتج في التقارير الإدارية، وهو الأثر على القرار؛ ومؤشرات أداء الإدارات، وهو الأثر على الحوافز. الموضع الأول يخضع لمعيار، والثاني والثالث يخضعان لاختيار إداري يجب أن يكون معلنًا ومستقرًا.'},
 {'type':'p','t':'والإفصاح المطلوب عمليًا: السياسة المتبعة في التحميل (الأساس، المعدل، معالجة الطاقة العاطلة)، وأي تغيير في الأساس ومبرره وأثره، وفصل التكاليف غير المباشرة المحمّلة عن الفرق غير الموزع. وإذا كانت هناك مجمعات تكلفة غير موزعة في نهاية الفترة، فتُعالج إما بإقفالها على تكلفة المبيعات وإما بتوزيعها نسبيًا على المخزون وتكلفة المبيعات، والسياسة نفسها تُطبّق بثبات.'},
 {'type':'p','t':'وفي التطبيق الإداري، التوزيع أداة قرار لا أداة محاسبة فقط: به نعرف تكلفة المنتج الحقيقية فنقرر الاستمرار أو السحب، وبه نقيّم أداء مدير الإدارة على ما يتحكم فيه. والقاعدة أن المدير لا يُحاسب على تكلفة موزعة بأساس لا يتحكم فيه؛ تُعرض التكلفة الموزعة للمعلومة، ويُحاسب على التكلفة القابلة للتحكم. خلط الاثنين يولّد سلوكًا سيئًا: مدير يرفض منتجًا لرفع معدل التحميل، أو يخفض إنتاجه ليظهر بهامش أفضل.'},
]

s4 = [
 {'type':'h','t':'المثال ١: المعدل الموحد مقابل المعدلات الإدارية'},
 {'type':'p','t':'مصنع بإدارتين إنتاجيتين. التكاليف غير المباشرة المخططة: التشغيل ٦٠٠٬٠٠٠، والتجميع ٣٠٠٬٠٠٠، والإجمالي ٩٠٠٬٠٠٠. الأساس الموحد ساعات العمل المباشر المخططة ٦٠٬٠٠٠ ساعة. وفي إدارة التشغيل ساعات الآلة المخططة ٢٠٬٠٠٠ وساعات العمل المباشر ١٠٬٠٠٠؛ وفي إدارة التجميع ساعات العمل المباشر المخططة ٥٠٬٠٠٠.'},
 {'type':'calc','title':'المعدلات','lines':[
   ['المعدل الموحد = ٩٠٠٬٠٠٠ ÷ ٦٠٬٠٠٠ ساعة','١٥ للساعة'],
   ['معدل التشغيل = ٦٠٠٬٠٠٠ ÷ ٢٠٬٠٠٠ ساعة آلة','٣٠ لساعة الآلة'],
   ['معدل التجميع = ٣٠٠٬٠٠٠ ÷ ٥٠٬٠٠٠ ساعة عمل','٦ للساعة']]},
 {'type':'p','t':'أمر التشغيل ٢٠٥ استهلك ٤٠٠ ساعة آلة و١٠٠ ساعة عمل مباشر في التشغيل، و٢٠٠ ساعة عمل مباشر في التجميع.'},
 {'type':'calc','title':'مقارنة التحميل','lines':[
   ['بالمعدل الموحد: ٣٠٠ ساعة × ١٥','٤٬٥٠٠'],
   ['بالمعدلات الإدارية: ٤٠٠ × ٣٠ + ٢٠٠ × ٦','١٢٬٠٠٠ + ١٬٢٠٠ = ١٣٬٢٠٠'],
   ['الفرق في التكلفة المحمّلة','٨٬٧٠٠ (١٩٣٪ أعلى)']]},
 {'type':'p','t':'السبب واضح: أمر التشغيل يستهلك ساعات آلة كثيرة، وساعات الآلة هي سبب تكلفة التشغيل. المعدل الموحد اعتمد ساعات العمل المباشر فقط، فلم يرَ الاستهلاك الحقيقي للموارد الآلية. النتيجة أن المنتجات الآلية كانت تُسعّر بأقل من تكلفتها، والمنتجات كثيفة العمل تُحمّل أكثر من نصيبها.'},
 {'type':'h','t':'المثال ٢: المعدل المزدوج والطاقة العاطلة'},
 {'type':'p','t':'التكاليف الثابتة غير المباشرة المخططة ٤٨٠٬٠٠٠، والطاقة العملية ٤٠٬٠٠٠ ساعة، والحجم المخطط ٣٢٬٠٠٠ ساعة. التكاليف المتغيرة المخططة ٦ للساعة. أمر تشغيل استهلك ٢٥٠ ساعة.'},
 {'type':'calc','title':'المعدل الواحد مقابل المعدل المزدوج','lines':[
   ['المعدل الواحد: ٤٨٠٬٠٠٠ ÷ ٣٢٬٠٠٠ = ١٥ ثابت + ٦ متغير','٢١ للساعة'],
   ['التحميل بالمعدل الواحد: ٢٥٠ × ٢١','٥٬٢٥٠'],
   ['المعدل المزدوج: ثابت ٤٨٠٬٠٠٠ ÷ ٤٠٬٠٠٠ = ١٢ + متغير ٦','١٨ للساعة'],
   ['التحميل بالمعدل المزدوج: ٢٥٠ × ١٨','٤٬٥٠٠'],
   ['تكلفة الطاقة العاطلة: ٨٬٠٠٠ ساعة × ١٢','٩٦٬٠٠٠ تُعرض تكلفة فترة']]},
 {'type':'p','t':'لاحظ أن المعدل الواحد حمّل الأمر ٧٥٠ إضافية هي نصيبه من تكلفة طاقة لم يستهلكها. وبالمعدل المزدوج يبقى هذا المبلغ ظاهرًا في الفترة، فيعرف المدير أن لديه طاقة غير مستغلة، وهذا قرار (بيعها، أو تأجيرها، أو خفضها) لا يُخفى داخل تكلفة المنتج.'},
 {'type':'h','t':'المثال ٣: توزيع الأقسام الخدمية بالثلاث طرق'},
 {'type':'p','t':'قسم الصيانة تكلفته ١٢٠٬٠٠٠ وأساسه ساعات الصيانة، وقسم العاملين تكلفته ٨٠٬٠٠٠ وأساسه عدد العاملين. الاستهلاك: الصيانة ٦٬٠٠٠ ساعة للقسم الإنتاجي الأول، و٢٬٠٠٠ للثاني، و٤٠٠ لقسم العاملين. والعاملون يخدمون ٦٠ عاملاً في الأول، و٤٠ في الثاني، و٢٠ في الصيانة. الإجمالي ٢٠٠٬٠٠٠.'},
 {'type':'table','title':'النتيجة بالطرق الثلاث','head':['الطريقة','القسم الإنتاجي الأول','القسم الإنتاجي الثاني','الإجمالي الموزع'],
  'rows':[['المباشرة','٩٠٬٠٠٠ + ٤٨٬٠٠٠ = ١٣٨٬٠٠٠','٣٠٬٠٠٠ + ٣٢٬٠٠٠ = ٦٢٬٠٠٠','٢٠٠٬٠٠٠'],
          ['التنازلية (الصيانة أولًا)','٨٥٬٧١٤ + ٥١٬٤٢٩ = ١٣٧٬١٤٣','٢٨٬٥٧١ + ٣٤٬٢٨٦ = ٦٢٬٨٥٧','٢٠٠٬٠٠٠'],
          ['التبادلية','٩٦٬٠٠٠ + ٤٣٬٢٠٠ = ١٣٩٬٢٠٠','٣٢٬٠٠٠ + ٢٨٬٨٠٠ = ٦٠٬٨٠٠','٢٠٠٬٠٠٠']]},
 {'type':'calc','title':'الطريقة التبادلية بالمعادلتين','lines':[
   ['الصيانة = ١٢٠٬٠٠٠ + (٢٠ ÷ ١٢٠) × العاملون',''],
   ['العاملون = ٨٠٬٠٠٠ + (٤٠٠ ÷ ٨٬٤٠٠) × الصيانة',''],
   ['بالتعويض: الصيانة = ١٣٤٬٤٠٠ والعاملون = ٨٦٬٤٠٠',''],
   ['للإنتاجي الأول: ١٣٤٬٤٠٠ × (٦٬٠٠٠ ÷ ٨٬٤٠٠) + ٨٦٬٤٠٠ × (٦٠ ÷ ١٢٠)','١٣٩٬٢٠٠']]},
 {'type':'p','t':'الفرق بين الطرق صغير هنا لأن الخدمة المتبادلة ضعيفة، لكنه يتضخم كلما زادت الخدمة المتبادلة. والمهم في الامتحان أن تعرف ترتيب الدقة، وأن الطريقة المباشرة تُنتج أرقامًا تجمع دائمًا إلى الإجمالي نفسه، وأن الاختلاف في التوزيع بين الأقسام الإنتاجية لا في المجموع.'},
]

s5 = [
 {'type':'ul','items':[
  'التوزيع لا يغيّر الإجمالي، بل يغيّر نصيب كل منتج وإدارة.',
  'الأساس يُختار بعلاقة السبب والنتيجة أولًا، ثم المنافع المتلقاة.',
  'المعدل الموحد يفترض تماثل الاستهلاك، والمعدلات الإدارية تُصلح ذلك.',
  'المعدل المزدوج: الثابت على الطاقة العملية، والمتغير على الساعات المخططة.',
  'الطاقة العاطلة تكلفة فترة، ولا تُحمّل على المخزون.',
  'الطريقة المباشرة تتجاهل الخدمة المتبادلة، والتنازلية تعترف بها جزئيًا، والتبادلية كاملة.',
  'الترتيب في الطريقة التنازلية يبدأ بالأكبر خدمة أو الأكبر تكلفة.',
  'يُوزع المخطط بمعدلات مخططة، والفرق يُقفل في حساب مستقل.',
  'تكلفة الإدارة غير القابلة للتحكم لا تُحاسب عليها، وإن عُرضت للمعلومة.',
  'الطاقة العاطلة غير العادية تُعترف تكلفة فترة ولا تُرسمل في المخزون.'],
 },
 {'type':'note','t':'خطأ شائع: قسمة التكاليف الثابتة على الساعات الفعلية. النتيجة أن المعدل يرتفع عند انخفاض النشاط، فتظهر المنتجات أغلى في وقت الركود ويُحمّل المنتج تكلفة طاقة لم يسببها. الصواب: القسمة على الطاقة العملية أو الساعات المخططة، والفرق يبقى ظاهرًا.'},
 {'type':'note','t':'خطأ شائع آخر: توزيع التكاليف الفعلية بدلًا من المخططة. هذا ينقل عدم الكفاءة إلى المنتج ويجعل تكلفة الوحدة تتقلب بلا سبب إنتاجي، ويُفقد الانحراف قيمته الرقابية.'},
]

ar['summary'] = [
 {'type':'ul','items':[
  'التكلفة غير المباشرة تُوزع لأن تقييم المخزون والتسعير يحتاجان تكلفة كاملة.',
  'كل توزيع تقدير؛ جودته تُقاس بقرب الأساس من سبب التكلفة.',
  'المعدل = التكاليف المخططة ÷ الأساس المخطط، ويُحدد قبل الفترة.',
  'المعدلات الإدارية أدق حين تختلف كثافة الموارد بين الإدارات.',
  'المعدل المزدوج يفصل الثابت عن المتغير ويكشف الطاقة العاطلة.',
  'توزيع الأقسام الخدمية: مباشرة، تنازلية، تبادلية بالترتيب في الدقة.',
  'المجموع الموزع واحد في الطرق الثلاث، والتوزيع بين الأقسام هو المختلف.',
  'الطاقة العاطلة غير العادية والتكاليف غير العادية تكلفة فترة.'],
 },
 {'type':'p','t':'الخلاصة: اختر الأساس الذي يمثل سبب التكلفة، وافصل الثابت عن المتغير، واعترف بالخدمة المتبادلة بالقدر الذي تستحقه، وأبقِ الطاقة العاطلة ظاهرة بدل أن تخفيها في تكلفة المنتج.'},
]

ar['formulas'] = [
 {'n':'معدل التحميل المخطط','f':'التكاليف غير المباشرة المخططة ÷ الأساس المخطط','note':'يُحدد قبل الفترة'},
 {'n':'المعدل الإداري','f':'تكاليف الإدارة غير المباشرة ÷ أساس الإدارة','note':'لكل إدارة على حدة'},
 {'n':'المعدل الثابت المزدوج','f':'التكاليف الثابتة المخططة ÷ الطاقة العملية','note':'لا يُستخدم الحجم الفعلي'},
 {'n':'المعدل المتغير المزدوج','f':'التكاليف المتغيرة المخططة ÷ الساعات المخططة','note':'يتغير مع النشاط'},
 {'n':'التكلفة المحمّلة','f':'المعدل × الأساس الفعلي للوحدة','note':'المحمّل لا الفعلي'},
 {'n':'الفرق غير الموزع','f':'التكاليف الفعلية − التكاليف المحمّلة','note':'يُقفل في حساب مستقل'},
 {'n':'توزيع تنازلي','f':'تكلفة القسم ÷ (خدماته للإنتاجية + للأقسام التالية)','note':'لا يُعاد للخلف'},
 {'n':'توزيع تبادلي','f':'معادلتان آنيتان لكل قسم خدمي','note':'الأدق حسابيًا'},
 {'n':'تكلفة الطاقة العاطلة','f':'الساعات غير المستغلة × المعدل الثابت','note':'تكلفة فترة'},
]

ar['mcq'] = [
 {'q':'تكاليف غير مباشرة مخططة ٩٠٠٬٠٠٠ وأساس موحد ٦٠٬٠٠٠ ساعة. ما المعدل الموحد؟','opts':['١٥ للساعة','١٨ للساعة','١٢ للساعة','٢٠ للساعة'],'a':0,'why':'٩٠٠٬٠٠٠ ÷ ٦٠٬٠٠٠ = ١٥ للساعة.'},
 {'q':'إدارة التشغيل تكاليفها ٦٠٠٬٠٠٠ وساعات الآلة ٢٠٬٠٠٠. أمر استهلك ٤٠٠ ساعة آلة. ما المحمّل عليه من هذه الإدارة؟','opts':['١٢٬٠٠٠','٦٬٠٠٠','٣٠٬٠٠٠','٢٤٬٠٠٠'],'a':0,'why':'٦٠٠٬٠٠٠ ÷ ٢٠٬٠٠٠ = ٣٠ لساعة الآلة، × ٤٠٠ = ١٢٬٠٠٠.'},
 {'q':'ثابت مخطط ٤٨٠٬٠٠٠، طاقة عملية ٤٠٬٠٠٠ ساعة، متغير ٦ للساعة. أمر استهلك ٢٥٠ ساعة. التحميل بالمعدل المزدوج؟','opts':['٤٬٥٠٠','٥٬٢٥٠','٣٬٠٠٠','٤٬٢٠٠'],'a':0,'why':'المعدل الثابت ١٢ + المتغير ٦ = ١٨، × ٢٥٠ = ٤٬٥٠٠.'},
 {'q':'ما معالجة تكلفة الطاقة العاطلة غير العادية؟','opts':['تكلفة فترة تُخصم من نتيجة الفترة','تُحمّل على المخزون','تُحمّل على المنتجات بنسبة المبيعات','تُؤجل إلى الفترة التالية'],'a':0,'why':'الطاقة العاطلة غير العادية لا تُرسمل في المخزون، بل تُعترف تكلفة فترة.'},
 {'q':'في الطريقة التنازلية، بعد توزيع تكلفة القسم الأول على الأقسام التالية، هل يُعاد توزيع نصيب الأقسام التالية من تكلفة القسم الأول إليها مرة أخرى؟','opts':['لا، التوزيع يسير في اتجاه واحد فقط','نعم، بالتكرار حتى الإقفال','نعم، بنسبة عكسية','نعم، بمعادلتين'],'a':0,'why':'التنازلية توزع في اتجاه واحد؛ التبادل الكامل هو ما تعترف به الطريقة التبادلية بمعادلتين.'},
 {'q':'لماذا تُوزع التكاليف المخططة بدلًا من الفعلية؟','opts':['حتى لا تنتقل عدم كفاءة الإدارة إلى تكلفة المنتج','لأن المخطط أدق حسابيًا','لأن المعايير تُلزم بذلك فقط','لتبسيط القيود'],'a':0,'why':'توزيع الفعلي ينقل تقلبات الكفاءة إلى المنتج ويُفقد الانحراف قيمته الرقابية.'},
 {'q':'قسمان خدميان: صيانة ١٢٠٬٠٠٠ على ٨٬٠٠٠ ساعة إنتاجية، وعاملون ٨٠٬٠٠٠ على ١٠٠ عامل إنتاجي. بالطريقة المباشرة، ما نصيب القسم الإنتاجي الأول إذا استهلك ٦٬٠٠٠ ساعة و٦٠ عاملاً؟','opts':['١٣٨٬٠٠٠','١٢٠٬٠٠٠','١٥٠٬٠٠٠','١٢٦٬٠٠٠'],'a':0,'why':'٦٬٠٠٠ × ١٥ = ٩٠٬٠٠٠، و٦٠ × ٨٠٠ = ٤٨٬٠٠٠، والمجموع ١٣٨٬٠٠٠.'},
 {'q':'أي أساس توزيع هو الأنسب لتكاليف إدارة آلية كثيفة الإهلاك؟','opts':['ساعات الآلة','ساعات العمل المباشر','تكلفة المواد المباشرة','عدد العاملين'],'a':0,'why':'سبب التكلفة هو استخدام الآلة، فساعات الآلة تعكس الاستهلاك الحقيقي.'},
]

ar['essay'] = [
 {'q':'اشرح معايير اختيار أساس التوزيع، وأثر اختيار أساس غير مناسب على قرارات التسعير.','a':[
   'المعايير بترتيب الأهمية: علاقة السبب والنتيجة، ثم المنافع المتلقاة، ثم العدالة، ثم القدرة على التحمل، والأخير معيار تسعيري لا يقيس التكلفة.',
   'الأساس غير المناسب يعطي تكلفة وحدة لا تعكس استهلاك الموارد، فتسعّر منتجات بأقل من تكلفتها وأخرى بأعلى من سعر السوق.',
   'الأثر لا يظهر في الإجماليات لأن التوزيع لا يغيّر المجموع، بل يظهر في هوامش المنتجات وقرارات الاستمرار أو السحب.',
   'العلاج: مراجعة الأساس دوريًا، ومقارنة الاستهلاك الفعلي للمحركات، والانتقال إلى معدلات إدارية أو ABC حين تختلف كثافة الاستهلاك.']},
 {'q':'قارن بين الطريقة المباشرة والتنازلية والتبادلية في توزيع تكاليف الأقسام الخدمية، مع بيان أثر كل طريقة على تكلفة القسم الإنتاجي.','a':[
   'المباشرة: تُوزع تكلفة كل قسم خدمي على الأقسام الإنتاجية فقط، وتتجاهل الخدمة المتبادلة، فهي الأبسط والأقل دقة.',
   'التنازلية: تُرتّب الأقسام، ويُوزع كل قسم على الإنتاجية والأقسام التالية فقط، دون إعادة توزيع للخلف، فتتأثر النتيجة بالترتيب المختار.',
   'التبادلية: تُحل بمعادلتين آنيتين فتعترف بالخدمة المتبادلة كاملة، وهي الأدق والأصعب تطبيقًا.',
   'في المثال: ١٣٨٬٠٠٠ و١٣٧٬١٤٣ و١٣٩٬٢٠٠ للقسم الإنتاجي الأول بالطرق الثلاث، والمجموع ٢٠٠٬٠٠٠ في كل الحالات.']},
 {'q':'كيف يؤثر توزيع التكاليف غير المباشرة على سلوك مديري الإدارات، وما الضوابط التي تحد من السلوك غير المرغوب؟','a':[
   'المدير قد يرفض منتجًا أو يخفض إنتاجه لأن التكلفة الموزعة تخفض هامشه الظاهر، أو يبالغ في الإنتاج لتوزيع الثابت على وحدات أكثر.',
   'العلاج الأول: عدم محاسبة المدير على تكاليف لا يتحكم فيها، وعرضها للمعلومة فقط.',
   'العلاج الثاني: فصل الثابت عن المتغير بمعدل مزدوج، وإظهار الطاقة العاطلة بندًا مستقلًا.',
   'العلاج الثالث: ثبات السياسة وإفصاحها، لأن تغيير أساس التوزيع كل فترة يجعل المقارنة بين الفترات بلا معنى.']},
]

en = {}
en['title'] = 'Indirect Costs and Their Allocation'
en['sub'] = 'Part 1 · Section D — allocation bases and predetermined rates, plantwide versus departmental rates, dual rates for fixed and variable overhead, and allocating service department costs by the direct, step-down and reciprocal methods, with full numeric examples.'

en['tree'] = [
 {'t':'Why allocate at all','kids':['Indirect cost cannot be traced to a unit','Pricing and inventory need one number','Every allocation is an estimate']},
 {'t':'Allocation bases','kids':['Cause and effect first','Benefits received and ability to bear','Plantwide base or one per department']},
 {'t':'Departmental rates','kids':['A plantwide rate assumes equal consumption','Departmental rates follow the driver','Dual rates split fixed from variable']},
 {'t':'Service department costs','kids':['Direct method ignores mutual service','Step-down method ranks departments','Reciprocal method solves two equations']},
 {'t':'Practical issues','kids':['Allocate budgeted, not actual','Allocate fixed cost on practical capacity','Idle capacity is a period cost']},
]

e1 = [
 {'type':'p','t':'Indirect costs are the costs that cannot be traced to a single unit at reasonable economic effort: factory rent, supervisors, machine power, maintenance, insurance, depreciation. They are not left out of product cost, because inventory valuation and pricing both need a full cost. An allocation base is chosen instead, and that choice is what this chapter is about.'},
 {'type':'p','t':'The central idea: every allocation is an estimate built on an assumed link between the cost and the driver it is spread over. There is no arithmetically "correct" allocation. There is an allocation that is defensible because its link to cause is clear, and an arbitrary one that follows ease of measurement rather than the cause of the cost. The difference shows up in decisions: a product that looks profitable because cost was spread on a base that ignores its real consumption may be priced below cost for years, and the plant loses money while believing it earns.'},
 {'type':'p','t':'Because allocation does not change total cost, only its split between products and departments, its errors are silent. The income statement stays right, total inventory value stays right, and what changes is each product\'s share. So the error never shows up in a check of totals, only in a comparison of cost with the decision built on it.'},
 {'type':'note','t':'The rule that governs the chapter: allocate on cause and effect, and when bases conflict prefer the one closest to the cause of the cost, even when it is harder to measure. Ease of measurement is not a reason for an arbitrary allocation.'},
]

e2 = [
 {'type':'h','t':'1) Allocation bases and how to choose them'},
 {'type':'p','t':'An allocation base is the measure used to spread a cost pool over cost objects: direct labour hours, machine hours, direct material cost, number of production runs, number of inspections, floor area, headcount, kilowatt hours. Bases are chosen by four criteria in order of weight: cause and effect, benefits received, fairness, and ability to bear. The first is the technical criterion; the last is a pricing criterion and does not measure cost.'},
 {'type':'p','t':'Bases are used at two levels: one plantwide base, or one base per production department. A plantwide rate is simple and cheap, but it assumes every product consumes indirect resources in the same proportion. That assumption fails in a plant with a heavily automated, depreciation-intensive department next to a labour-intensive assembly department: a product that barely passes through the automated department is charged part of its depreciation it never consumed.'},
 {'type':'h','t':'2) Plantwide versus departmental rates'},
 {'type':'p','t':'The plantwide rate is total budgeted overhead divided by total budgeted base for the plant. A departmental rate is a department\'s budgeted overhead divided by its own budgeted base, computed department by department. The effect is large when departments differ in resource intensity, as the worked example shows: the same job is charged 4,500 at the plantwide rate and 13,200 at departmental rates.'},
 {'type':'h','t':'3) Dual rates: separating fixed from variable'},
 {'type':'p','t':'Indirect cost contains a fixed element that does not move with activity and a variable element that does. A single rate blends the two, so a product is charged for idle capacity it did not cause. A dual rate fixes this: the fixed part is charged at budgeted fixed cost divided by practical capacity, and the variable part at budgeted variable cost divided by budgeted hours. Idle capacity stays a period cost, because it results from a capacity decision, not a production decision.'},
 {'type':'h','t':'4) Allocating service department costs'},
 {'type':'p','t':'Service departments (maintenance, human resources, stores, security) produce no product, so their costs are allocated to production departments. Three methods exist. Direct: each service department\'s cost goes only to production departments, ignoring service given to other service departments. Step-down: service departments are ranked (largest service first, or largest cost first), the first is allocated to production and to the departments below it, and each later department is allocated after receiving its share, with nothing allocated back. Reciprocal: mutual service is fully recognised and solved with simultaneous equations. It is the most accurate and the hardest to apply.'},
 {'type':'table','title':'Comparing service department methods','head':['Method','Recognises mutual service','Effect on accuracy','Typical use'],
  'rows':[['Direct','No','Least accurate, simplest','Small plants or weak mutual service'],['Step-down','Partly, depending on ranking','Moderate, sensitive to ranking','Most common in practice'],['Reciprocal','Yes, fully','Most accurate','Where mutual service is material']]},
 {'type':'h','t':'5) Budgeted versus actual, and practical capacity'},
 {'type':'p','t':'Budgeted costs are allocated at predetermined rates, not actual costs. Allocating actual cost passes a department\'s efficiency, or lack of it, into product cost: a product made in a month when the power bill spiked for reasons outside production leaves with a higher cost the product manager cannot explain. Budgeted allocation keeps the variance with the department that caused it and closes the difference in a separate account.'},
 {'type':'p','t':'Fixed cost is allocated on practical capacity, not on budgeted sales volume, because capacity is the resource actually available. Allocating fixed cost on planned volume raises the rate whenever demand falls, so unit cost rises in a downturn and the product becomes uncompetitive exactly when the market needs a lower price. Allocating on practical capacity keeps the rate stable and makes idle capacity visible on its own line.'},
 {'type':'p','t':'On presentation: accounting standards require indirect production costs to be assigned to inventory at the normal level of activity. Abnormal idle capacity is a period expense and is not capitalised in inventory, and the same applies to abnormal waste, storage and strike costs. The detail matters because loading idle capacity into inventory inflates an asset and defers a loss that already exists.'},
]

e3 = [
 {'type':'p','t':'The effect of allocation reaches three places: inventory value and cost of sales, which is the direct effect; each product\'s margin in management reports, which is the effect on decisions; and departmental performance measures, which is the effect on incentives. The first is governed by a standard; the second and third are management choices that must be disclosed and stable.'},
 {'type':'p','t':'The disclosure expected in practice: the allocation policy (base, rate, treatment of idle capacity), any change in base with its reason and effect, and the separation of overhead applied from the unallocated difference. Where pools remain unallocated at period end, they are either closed to cost of sales or prorated between inventory and cost of sales, and the same policy is applied consistently.'},
 {'type':'p','t':'In management use, allocation is a decision tool, not only a bookkeeping one: it tells us the real product cost so we can keep or drop a line, and it measures a department manager on what that manager controls. The rule is that no manager is charged with an allocated cost driven by a base the manager does not control; allocated cost is shown for information, and the manager is measured on controllable cost. Mixing the two produces bad behaviour: a manager refusing a product to raise the loading rate, or cutting output to show a better margin.'},
]

e4 = [
 {'type':'h','t':'Example 1: plantwide versus departmental rates'},
 {'type':'p','t':'A plant with two production departments. Budgeted overhead: machining 600,000 and assembly 300,000, total 900,000. The plantwide base is 60,000 budgeted direct labour hours. Machining has 20,000 budgeted machine hours and 10,000 direct labour hours; assembly has 50,000 budgeted direct labour hours.'},
 {'type':'calc','title':'The rates','lines':[
   ['Plantwide = 900,000 ÷ 60,000 hours','15 per hour'],
   ['Machining = 600,000 ÷ 20,000 machine hours','30 per machine hour'],
   ['Assembly = 300,000 ÷ 50,000 labour hours','6 per hour']]},
 {'type':'p','t':'Job 205 used 400 machine hours and 100 direct labour hours in machining, and 200 direct labour hours in assembly.'},
 {'type':'calc','title':'Comparing the loading','lines':[
   ['Plantwide: 300 hours × 15','4,500'],
   ['Departmental: 400 × 30 + 200 × 6','12,000 + 1,200 = 13,200'],
   ['Difference in cost charged','8,700 (193% higher)']]},
 {'type':'p','t':'The cause is clear: the job consumes many machine hours, and machine hours are the cause of machining cost. The plantwide rate used labour hours only, so it never saw the real consumption of machine resources. The result is that machine-intensive products were priced below cost while labour-intensive products carried more than their share.'},
 {'type':'h','t':'Example 2: dual rate and idle capacity'},
 {'type':'p','t':'Budgeted fixed overhead is 480,000, practical capacity 40,000 hours, planned volume 32,000 hours, and budgeted variable overhead 6 per hour. A job used 250 hours.'},
 {'type':'calc','title':'Single rate versus dual rate','lines':[
   ['Single rate: 480,000 ÷ 32,000 = 15 fixed + 6 variable','21 per hour'],
   ['Charged at single rate: 250 × 21','5,250'],
   ['Dual rate: fixed 480,000 ÷ 40,000 = 12 + 6 variable','18 per hour'],
   ['Charged at dual rate: 250 × 18','4,500'],
   ['Idle capacity: 8,000 hours × 12','96,000 shown as a period cost']]},
 {'type':'p','t':'The single rate charged the job 750 extra, its share of capacity it never used. Under the dual rate that amount stays visible in the period, so the manager knows capacity is idle, which is a decision (sell it, lease it, or cut it) rather than something hidden inside product cost.'},
 {'type':'h','t':'Example 3: allocating service departments three ways'},
 {'type':'p','t':'Maintenance costs 120,000 on maintenance hours; human resources costs 80,000 on headcount. Usage: maintenance 6,000 hours to production department 1, 2,000 to department 2, and 400 to human resources. Human resources serves 60 staff in department 1, 40 in department 2, and 20 in maintenance. Total is 200,000.'},
 {'type':'table','title':'Result under the three methods','head':['Method','Production department 1','Production department 2','Total allocated'],
  'rows':[['Direct','90,000 + 48,000 = 138,000','30,000 + 32,000 = 62,000','200,000'],
          ['Step-down (maintenance first)','85,714 + 51,429 = 137,143','28,571 + 34,286 = 62,857','200,000'],
          ['Reciprocal','96,000 + 43,200 = 139,200','32,000 + 28,800 = 60,800','200,000']]},
 {'type':'calc','title':'Reciprocal method in two equations','lines':[
   ['Maintenance = 120,000 + (20 ÷ 120) × Human resources',''],
   ['Human resources = 80,000 + (400 ÷ 8,400) × Maintenance',''],
   ['Solving: maintenance = 134,400 and human resources = 86,400',''],
   ['Department 1: 134,400 × (6,000 ÷ 8,400) + 86,400 × (60 ÷ 120)','139,200']]},
 {'type':'p','t':'The spread between methods is small here because mutual service is weak, but it grows as mutual service grows. What matters for the exam is the order of accuracy, that every method allocates the same total, and that the difference is in the split between production departments, never in the total.'},
]

e5 = [
 {'type':'ul','items':[
  'Allocation does not change the total, only each product\'s and department\'s share.',
  'The base is chosen by cause and effect first, then benefits received.',
  'A plantwide rate assumes equal consumption; departmental rates correct that.',
  'Dual rate: fixed on practical capacity, variable on budgeted hours.',
  'Idle capacity is a period cost and is not loaded into inventory.',
  'Direct ignores mutual service, step-down recognises it partly, reciprocal fully.',
  'Step-down ranking starts with the largest service or the largest cost.',
  'Budgeted costs are allocated at predetermined rates, and the difference is closed separately.',
  'A manager is not measured on an allocated cost the manager cannot control.',
  'Abnormal idle capacity is a period expense and is not capitalised in inventory.'],
 },
 {'type':'note','t':'Common mistake: dividing fixed cost by actual hours. The rate then rises when activity falls, products look more expensive in a downturn, and a product is charged for capacity it did not cause. Correct: divide by practical capacity or budgeted hours and leave the difference visible.'},
 {'type':'note','t':'Another common mistake: allocating actual rather than budgeted cost. That passes inefficiency into the product, makes unit cost swing with no production reason, and destroys the control value of the variance.'},
]

en['summary'] = [
 {'type':'ul','items':[
  'Indirect costs are allocated because inventory valuation and pricing need a full cost.',
  'Every allocation is an estimate; its quality depends on how close the base is to cause.',
  'The rate is budgeted cost divided by budgeted base, set before the period.',
  'Departmental rates are more accurate when departments differ in resource intensity.',
  'Dual rates separate fixed from variable and expose idle capacity.',
  'Service department methods: direct, step-down, reciprocal, in that order of accuracy.',
  'The total allocated is the same under all three; only the split differs.',
  'Abnormal idle capacity and abnormal costs are period costs.'],
 },
 {'type':'p','t':'The conclusion: choose the base that represents the cause of the cost, separate fixed from variable, recognise mutual service to the extent it exists, and keep idle capacity visible instead of burying it in product cost.'},
]

en['formulas'] = [
 {'n':'Predetermined overhead rate','f':'Budgeted overhead ÷ budgeted base','note':'Set before the period'},
 {'n':'Departmental rate','f':'Department overhead ÷ department base','note':'One per department'},
 {'n':'Dual fixed rate','f':'Budgeted fixed cost ÷ practical capacity','note':'Never actual volume'},
 {'n':'Dual variable rate','f':'Budgeted variable cost ÷ budgeted hours','note':'Moves with activity'},
 {'n':'Overhead applied','f':'Rate × actual base of the unit','note':'Applied, not actual'},
 {'n':'Unallocated difference','f':'Actual overhead − applied overhead','note':'Closed separately'},
 {'n':'Step-down allocation','f':'Department cost ÷ (service to production + to later departments)','note':'No allocation back'},
 {'n':'Reciprocal allocation','f':'Two simultaneous equations per service department','note':'Most accurate'},
 {'n':'Idle capacity cost','f':'Unused hours × fixed rate','note':'Period cost'},
]

en['mcq'] = [
 {'q':'Budgeted overhead is 900,000 and the plantwide base is 60,000 hours. What is the plantwide rate?','opts':['15 per hour','18 per hour','12 per hour','20 per hour'],'a':0,'why':'900,000 ÷ 60,000 = 15 per hour.'},
 {'q':'A machining department has 600,000 overhead and 20,000 machine hours. A job used 400 machine hours. What is charged from that department?','opts':['12,000','6,000','30,000','24,000'],'a':0,'why':'600,000 ÷ 20,000 = 30 per machine hour, × 400 = 12,000.'},
 {'q':'Fixed overhead 480,000, practical capacity 40,000 hours, variable 6 per hour. A job used 250 hours. What is charged under a dual rate?','opts':['4,500','5,250','3,000','4,200'],'a':0,'why':'Fixed rate 12 + variable 6 = 18, × 250 = 4,500.'},
 {'q':'How is abnormal idle capacity treated?','opts':['As a period cost in the period','Charged to inventory','Charged to products in proportion to sales','Deferred to the next period'],'a':0,'why':'Abnormal idle capacity is not capitalised; it is recognised as a period cost.'},
 {'q':'Under the step-down method, after the first service department is allocated, is its share received by later departments reallocated again?','opts':['No, allocation moves in one direction only','Yes, iterated until closed','Yes, in inverse proportion','Yes, through two equations'],'a':0,'why':'Step-down allocates in one direction; full mutual service is what the reciprocal method recognises with two equations.'},
 {'q':'Why are budgeted costs allocated rather than actual costs?','opts':['So a department\'s inefficiency is not passed into product cost','Because budgeted figures are arithmetically more exact','Only because standards require it','To simplify the entries'],'a':0,'why':'Allocating actual cost passes efficiency swings into the product and destroys the control value of the variance.'},
 {'q':'Two service departments: maintenance 120,000 over 8,000 production hours, and human resources 80,000 over 100 production staff. Under the direct method, what does production department 1 receive if it uses 6,000 hours and 60 staff?','opts':['138,000','120,000','150,000','126,000'],'a':0,'why':'6,000 × 15 = 90,000 and 60 × 800 = 48,000, total 138,000.'},
 {'q':'Which base best suits a heavily automated, depreciation-intensive department?','opts':['Machine hours','Direct labour hours','Direct material cost','Headcount'],'a':0,'why':'The cause of the cost is machine use, so machine hours reflect real consumption.'},
]

en['essay'] = [
 {'q':'Explain the criteria for choosing an allocation base and the effect of a poor base on pricing decisions.','a':[
   'Criteria in order of weight: cause and effect, benefits received, fairness, ability to bear; the last is a pricing criterion and does not measure cost.',
   'A poor base gives a unit cost that does not reflect resource consumption, so some products are priced below cost and others above the market.',
   'The effect does not show in totals, since allocation does not change the total, but in product margins and keep-or-drop decisions.',
   'The remedy: review the base periodically, compare actual driver consumption, and move to departmental rates or activity-based costing when consumption intensity differs.']},
 {'q':'Compare the direct, step-down and reciprocal methods of allocating service department costs, and state the effect of each on a production department\'s cost.','a':[
   'Direct: each service department is allocated only to production departments, ignoring mutual service, so it is the simplest and least accurate.',
   'Step-down: departments are ranked, and each is allocated to production and to later departments only, with no allocation back, so the result depends on the ranking chosen.',
   'Reciprocal: solved with two simultaneous equations, fully recognising mutual service, the most accurate and the hardest to apply.',
   'In the example, production department 1 receives 138,000, 137,143 and 139,200 under the three methods, and the total is 200,000 in every case.']},
 {'q':'How does indirect cost allocation affect the behaviour of department managers, and what controls limit unwanted behaviour?','a':[
   'A manager may refuse a product or cut output because allocated cost reduces the visible margin, or overproduce to spread fixed cost over more units.',
   'First control: do not measure a manager on costs the manager cannot control; show them for information only.',
   'Second control: separate fixed from variable with a dual rate and show idle capacity on its own line.',
   'Third control: keep the policy stable and disclosed, because changing the allocation base every period makes period-to-period comparison meaningless.']},
]

data = {
 'slug':'p1-14',
 'crumb_ar':'الجزء الأول · القسم د · الموضوع ١٤',
 'crumb_en':'Part 1 · Section D · Topic 14',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p1-14.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
