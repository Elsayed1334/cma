# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'أساليب التنبؤ: الانحدار ومنحنى التعلم والقيمة المتوقعة'
ar['sub'] = 'الجزء الأول · القسم ب — كيف تُبنى التوقعات بالأرقام: تحليل الانحدار ومعامل التحديد، منحنى التعلم التراكمي، والقيمة المتوقعة وقيمة المعلومة الكاملة، مع أمثلة محسوبة خطوة بخطوة.'

ar['tree'] = [
 {'t':'لماذا التنبؤ','kids':['أساس كل موازنة','تقدير التكاليف والمبيعات','اختيار بين بدائل تحت عدم التأكد']},
 {'t':'تحليل الانحدار','kids':[
   'الانحدار البسيط: ص = أ + ب س','المتغير التابع والمستقل',
   'معامل التحديد R²: نسبة التغير المفسَّر','الخطأ المعياري للتقدير','افتراضات النموذج']},
 {'t':'منحنى التعلم','kids':[
   'نسبة التعلم (٨٠٪ شائعة)','المتوسط التراكمي للوحدة','إجمالي الوقت التراكمي',
   'الوحدة الحدّية مقابل المتوسط','حدود التطبيق: العمل اليدوي المتكرر']},
 {'t':'القيمة المتوقعة','kids':[
   'الاحتمالات ومجموعها ١','القيمة المتوقعة للبديل','شجرة القرار',
   'قيمة المعلومة الكاملة','الموقف من المخاطر']},
 {'t':'السلاسل الزمنية','kids':[
   'الاتجاه','الموسمية ومعاملها','المتوسط المتحرك','التمهيد الأسي']},
]

s1 = [
 {'type':'p','t':'كل موازنة تبدأ بتوقع: كم سنبيع، وكم ستكلفنا الوحدة، وكم ساعة عمل تحتاج الدفعة القادمة. والتنبؤ الجيد ليس رقمًا واحدًا، بل رقم مصحوب بمدى ثقة: أفضل تقدير، وأسوأ حالة، ومقياس لجودة النموذج الذي أنتجه.'},
 {'type':'p','t':'ثلاث أدوات يتطلبها منهج CMA هنا: الانحدار لربط متغير بمتغير آخر وقياس قوة العلاقة، ومنحنى التعلم لتقدير انخفاض وقت الوحدة مع تكرار الإنتاج، والقيمة المتوقعة لاتخاذ قرار عندما تكون النتائج احتمالية. الأدوات الثلاث تُستخدم في مواضع مختلفة ولا تُستبدل إحداها بالأخرى.'},
 {'type':'p','t':'القاعدة الحاكمة أن التنبؤ ليس حقيقة. أي رقم تنبؤي يحمل خطأً، والمهم أن تعرف حجم الخطأ قبل أن تبني عليه موازنة أو قرارًا. ولهذا يُقرأ معامل التحديد والخطأ المعياري معًا: معامل تحدٍّ مرتفع مع خطأ معياري كبير يعني علاقة قوية لكن التوقع ما زال غير دقيق.'},
 {'type':'note','t':'احذر خطأً متكررًا: الانحدار يثبت ارتباطًا لا سببية. وجود علاقة بين إنفاق التدريب وإنتاجية العمال لا يعني بالضرورة أن زيادة الإنفاق ستنتج الزيادة نفسها في الإنتاجية.'},
]

s2 = [
 {'type':'h','t':'١) تحليل الانحدار'},
 {'type':'p','t':'الانحدار البسيط يفترض علاقة خطية بين متغير تابع (تكلفة، مبيعات) ومتغير مستقل واحد (حجم نشاط، عدد العملاء): ص = أ + ب س. الحد الثابت أ هو الجزء الثابت، والمعامل ب هو التغير في ص لكل وحدة تغير في س. والانحدار المتعدد يضيف متغيرات مستقلة أخرى، فيصبح ص = أ + ب١ س١ + ب٢ س٢.'},
 {'type':'p','t':'جودة النموذج تُقاس بثلاثة أرقام: معامل التحديد R² وهو نسبة التغير في المتغير التابع الذي يفسره النموذج، والخطأ المعياري للتقدير وهو الانحراف المعياري للفروق بين القيم الفعلية والمتوقعة، ومعنوية المعاملات إحصائيًا. R² = ٠٫٨٦ يعني أن ٨٦٪ من تغير التكلفة يفسره حجم النشاط، و١٤٪ يرجع لعوامل أخرى أو عشوائية.'},
 {'type':'p','t':'الافتراضات التي إذا اختلت ضعف النموذج: خطية العلاقة، ثبات نمط التغير في مدى البيانات المستخدمة، استقلال الأخطاء، وعدم وجود قيم شاذة تجرّ الخط إلى نقطة واحدة. والنموذج الجيد لا يُستخدم خارج مدى البيانات التي بُني عليها؛ توقع حجم نشاط أكبر بكثير من أعلى حجم في البيانات خطر.'},
 {'type':'h','t':'٢) منحنى التعلم'},
 {'type':'p','t':'منحنى التعلم يفترض أن الوقت اللازم للوحدة ينخفض بنسبة ثابتة كلما تضاعف الإنتاج التراكمي. نسبة التعلم ٨٠٪ تعني أن متوسط الوقت التراكمي للوحدات ينخفض إلى ٨٠٪ من قيمته السابقة عند كل تضاعف في الكمية المنتجة تراكميًا.'},
 {'type':'p','t':'الفرق الجوهري بين نموذجين: نموذج المتوسط التراكمي (الأشهر في CMA) يطبّق النسبة على المتوسط التراكمي، ونموذج الوحدة يطبّقها على زمن الوحدة الواحدة. الخلط بينهما هو أكثر خطأ يقع فيه الدارسون، لأنه يعطي أرقامًا مختلفة تمامًا لنفس البيانات.'},
 {'type':'p','t':'حدود التطبيق مهمة: المنحنى ينطبق على العمل اليدوي المتكرر الذي يتعلمه العامل، ولا ينطبق على العمل الآلي بالكامل ولا على منتج جديد كليًا في كل مرة. كما أن التحسن يتوقف عند حد معين، ولا يستمر إلى ما لا نهاية.'},
 {'type':'h','t':'٣) القيمة المتوقعة وقرارات عدم التأكد'},
 {'type':'p','t':'القيمة المتوقعة = مجموع (النتيجة × احتمالها). تُستخدم لمقارنة بدائل عندما تكون النتائج احتمالية، والبديل الأعلى قيمة متوقعة هو الأفضل ماليًا إذا كان صاحب القرار محايدًا تجاه المخاطر. أما صاحب القرار المتجنب للمخاطر فقد يفضّل بديلًا أقل قيمة متوقعة وأقل تقلبًا.'},
 {'type':'p','t':'قيمة المعلومة الكاملة = القيمة المتوقعة مع المعلومة الكاملة − القيمة المتوقعة دونها. وهي سقف ما يستحق أن يُدفع مقابل دراسة أو استشارة تزيل عدم التأكد تمامًا. وشجرة القرار تُعمّم الفكرة على قرارات متتابعة: قرار الآن، ثم نتيجة احتمالية، ثم قرار لاحق.'},
 {'type':'h','t':'٤) السلاسل الزمنية'},
 {'type':'p','t':'عندما يكون المتغير مرتبطًا بالزمن، تُفكك السلسلة إلى اتجاه (نمو أو انخفاض طويل الأجل)، وموسمية (نمط يتكرر كل ١٢ شهرًا أو كل ربع)، وتقلبات دورية، وعشوائية. والمتوسط المتحرك يُنعّم التقلبات لكشف الاتجاه، والتمهيد الأسي يعطي وزنًا أكبر للفترات الأحدث، ومعامل الموسمية = القيمة الفعلية ÷ المتوسط المتحرك المركزي.'},
 {'type':'p','t':'التنبؤ الموسمي يفيد في الموازنة الشهرية: شركة تبيع ١٢٠٬٠٠٠ في ديسمبر ومتوسطها الشهري ١٠٠٬٠٠٠ يكون معامل موسميتها ١٫٢، فتُوزّع الموازنة السنوية على الشهور بضرب المتوسط في المعامل.'},
]

s3 = [
 {'type':'h','t':'الإفصاح والعرض'},
 {'type':'p','t':'التوقعات داخلية، لكن أساسها يُفصح عنه عندما تكون تقديرًا جوهريًا: افتراضات النمو في الإيراد، ومعدل الخصم، والعمر الإنتاجي، ومعدل الخسائر الائتمانية المتوقعة. وفي الإفصاح عن التقديرات تُذكر الطريقة والافتراضات الأساسية وحساسية النتيجة لتغيرها.'},
 {'type':'h','t':'كيف يستخدمه المحاسب الإداري'},
 {'type':'p','t':'يستخدم الانحدار لفصل التكلفة الثابتة عن المتغيرة عند بناء الموازنة المرنة، ويستخدم منحنى التعلم في تسعير الدفعات الجديدة وتقدير العمالة المباشرة، ويستخدم القيمة المتوقعة في قرارات الطاقة والاستثمار عندما تكون النتائج احتمالية. والأهم أنه يوثّق النموذج ومداه، لأن التوقع الذي لا يُعرف مداه لا يمكن الدفاع عنه أمام الإدارة.'},
 {'type':'h','t':'أخطاء في التطبيق'},
 {'type':'p','t':'استخدام نموذج انحدار خارج مدى البيانات، وتفسير الارتباط سببية، والخلط بين نموذج المتوسط التراكمي ونموذج الوحدة في منحنى التعلم، واستخدام القيمة المتوقعة دون النظر إلى تقلب النتائج، وإغفال الموسمية في الموازنة الشهرية، وتطبيق منحنى التعلم على عملية آلية لا تتعلم.'},
]

s4 = [
 {'type':'h','t':'المثال ١ — الانحدار'},
 {'type':'p','t':'شركة قدّرت علاقة بين تكلفة الصيانة الشهرية (ص) وساعات التشغيل (س): ص = ١٬٢٠٠ + ٨٫٥ س، بمعامل تحدٍّ R² = ٠٫٨٦ وخطأ معياري ١٢٠. المطلوب توقع التكلفة عند ٣٠٠ ساعة تشغيل، وتفسير معامل التحديد.'},
 {'type':'calc','title':'التوقع عند س = ٣٠٠','lines':[
   ['الجزء الثابت','١٬٢٠٠'],
   ['الجزء المتغير: ٨٫٥ × ٣٠٠','٢٬٥٥٠'],
   ['التكلفة المتوقعة','٣٬٧٥٠']]},
 {'type':'p','t':'التفسير: كل ساعة تشغيل إضافية تضيف ٨٫٥ إلى تكلفة الصيانة، وهناك ١٬٢٠٠ تُدفع حتى لو توقفت الآلات. وR² = ٠٫٨٦ يعني أن ٨٦٪ من تغير التكلفة يفسره عدد ساعات التشغيل، والباقي عوامل أخرى. والخطأ المعياري ١٢٠ يعني أن التوقع ٣٬٧٥٠ قد ينحرف بنحو ±٢٤٠ في حدود الثقة التقريبية (٢ × الخطأ المعياري)، وهو مدى يجب أن تعرفه قبل بناء الموازنة عليه.'},
 {'type':'h','t':'المثال ٢ — منحنى التعلم'},
 {'type':'p','t':'العملية الأولى استغرقت ١٠٠ ساعة، ونسبة التعلم ٨٠٪. المطلوب متوسط الوقت التراكمي وإجمالي الوقت لـ٤ وحدات، ووقت الوحدتين الثالثة والرابعة.'},
 {'type':'table','title':'نموذج المتوسط التراكمي عند نسبة ٨٠٪','head':['الكمية التراكمية','المتوسط التراكمي','إجمالي الوقت'],'rows':[
   ['١ وحدة','١٠٠ ساعة','١٠٠ ساعة'],
   ['٢ وحدة','٨٠ ساعة','١٦٠ ساعة'],
   ['٤ وحدات','٦٤ ساعة','٢٥٦ ساعة'],
   ['٨ وحدات','٥١٫٢ ساعة','٤٠٩٫٦ ساعة']]},
 {'type':'calc','title':'وقت الوحدتين ٣ و٤','lines':[
   ['إجمالي ٤ وحدات','٢٥٦ ساعة'],
   ['إجمالي أول وحدتين','١٦٠ ساعة'],
   ['الوحدتان ٣ و٤ معًا','٩٦ ساعة'],
   ['بمتوسط للوحدة','٤٨ ساعة']]},
 {'type':'note','t':'لو استخدمت نموذج الوحدة بدل المتوسط التراكمي لخرج رقم مختلف تمامًا. في الامتحان: اقرأ أي نموذج يقصده السؤال قبل أن تحسب. ولو كانت نسبة التعلم ٩٠٪ فالمتوسط التراكمي للوحدتين = ٩٠ ساعة وللأربع = ٨١ ساعة.'},
 {'type':'h','t':'المثال ٣ — القيمة المتوقعة وقيمة المعلومة'},
 {'type':'p','t':'شركة تدرس توسيع الطاقة. الطلب المرتفع باحتمال ٦٠٪ والمنخفض باحتمال ٤٠٪. مع التوسيع: ربح ٢٠٠٬٠٠٠ في الطلب المرتفع و٥٠٬٠٠٠ في المنخفض. بدون توسيع: ٨٠٬٠٠٠ في المرتفع و٦٠٬٠٠٠ في المنخفض.'},
 {'type':'table','title':'مقارنة البديلين','head':['البديل','الطلب المرتفع (٦٠٪)','الطلب المنخفض (٤٠٪)','القيمة المتوقعة'],'rows':[
   ['التوسيع','٢٠٠٬٠٠٠','٥٠٬٠٠٠','١٤٠٬٠٠٠'],
   ['عدم التوسيع','٨٠٬٠٠٠','٦٠٬٠٠٠','٧٢٬٠٠٠']]},
 {'type':'calc','title':'قيمة المعلومة الكاملة','lines':[
   ['مع المعلومة الكاملة: ٢٠٠٬٠٠٠ × ٦٠٪','١٢٠٬٠٠٠'],
   ['+ ٦٠٬٠٠٠ × ٤٠٪','٢٤٬٠٠٠'],
   ['القيمة المتوقعة مع المعلومة الكاملة','١٤٤٬٠٠٠'],
   ['ناقص أفضل قيمة متوقعة دونها','(١٤٠٬٠٠٠)'],
   ['قيمة المعلومة الكاملة','٤٬٠٠٠']]},
 {'type':'p','t':'الاستنتاج: التوسيع أفضل بفارق ٦٨٬٠٠٠ في القيمة المتوقعة، وأي دراسة تزيل عدم التأكد تمامًا تستحق دفع ٤٬٠٠٠ كحد أقصى. لاحظ أن قيمة المعلومة صغيرة لأن القرار لا يتغير في الحالتين — وهي نقطة يخطئ فيها من يظن أن المعلومة قيمتها دائمًا كبيرة.'},
]

s5 = [
 {'type':'h','t':'نقاط للحفظ'},
 {'type':'ul','items':[
   'الانحدار: أ الجزء الثابت وب المعامل المتغير؛ R² نسبة التغير المفسَّر.',
   'R² مرتفع مع خطأ معياري كبير يعني توقعًا غير دقيق رغم قوة العلاقة.',
   'لا تُستخدم معادلة الانحدار خارج مدى بياناتها.',
   'منحنى التعلم ٨٠٪ يخفض المتوسط التراكمي إلى ٨٠٪ عند كل تضاعف للكمية.',
   'الفرق بين نموذج المتوسط التراكمي ونموذج الوحدة يغيّر النتيجة تمامًا.',
   'منحنى التعلم ينطبق على العمل اليدوي المتكرر لا الآلي.',
   'القيمة المتوقعة = مجموع (النتيجة × احتمالها).',
   'قيمة المعلومة الكاملة = القيمة معها − القيمة دونها، وهي سقف ما يُدفع.']},
 {'type':'h','t':'أخطاء شائعة'},
 {'type':'ul','items':[
   'تفسير الارتباط سببية.',
   'تطبيق نسبة التعلم على زمن الوحدة بدل المتوسط التراكمي.',
   'إهمال الخطأ المعياري والاعتماد على R² وحده.',
   'استخدام القيمة المتوقعة كأنها نتيجة مؤكدة.',
   'إغفال تقلب النتائج عند مقارنة بديلين.',
   'إهمال الموسمية في توزيع الموازنة الشهرية.',
   'السماح لمنحنى التعلم بالاستمرار بلا حد.',
   'بناء توقع على بيانات فيها قيم شاذة دون فحصها.']},
]

s6 = [
 {'type':'h','t':'أسئلة اختيار من متعدد'},
 {'type':'p','t':'اختر إجابة واحدة. الإجابة والتفسير يظهران عند فتح السؤال.'},
]

ar['mcq'] = [
 {'q':'الوحدة الأولى استغرقت ١٠٠ ساعة ونسبة التعلم ٨٠٪ (نموذج المتوسط التراكمي). ما إجمالي الوقت لأربع وحدات؟',
  'opts':['٢٥٦ ساعة','٣٢٠ ساعة','٤٠٠ ساعة','١٦٠ ساعة'],'a':0,
  'why':'المتوسط التراكمي: ١٠٠ ثم ٨٠ ثم ٦٤ ساعة للوحدة عند ٤ وحدات، فيكون الإجمالي ٦٤ × ٤ = ٢٥٦ ساعة. الخطأ الشائع تطبيق ٨٠٪ على زمن الوحدة مباشرة.'},
 {'q':'في معادلة ص = ١٬٢٠٠ + ٨٫٥ س، ماذا يعني ٨٫٥؟',
  'opts':['التكلفة الثابتة','التغير في التكلفة لكل ساعة تشغيل','إجمالي التكلفة عند ٨٫٥ ساعة','معامل التحديد'],'a':1,
  'why':'٨٫٥ هو المعامل المتغير: كل ساعة تشغيل إضافية تزيد التكلفة المتوقعة بـ٨٫٥، أما ١٬٢٠٠ فهي الجزء الثابت.'},
 {'q':'نموذج انحدار R² = ٠٫٨٦ وخطؤه المعياري ١٢٠. ما التفسير الصحيح؟',
  'opts':['٨٦٪ من تغير التكلفة يفسره المتغير المستقل مع مدى خطأ حول التوقع','النموذج يفسر كل التغير','الخطأ المعياري لا علاقة له بالدقة','R² يقيس السببية'],'a':0,
  'why':'R² يقيس نسبة التغير المفسَّر، والخطأ المعياري يقيس دقة التوقع. الاثنان يُقرآن معًا، وR² لا يثبت السببية.'},
 {'q':'القيمة المتوقعة للتوسيع: ٢٠٠٬٠٠٠ باحتمال ٦٠٪ و٥٠٬٠٠٠ باحتمال ٤٠٪. ما القيمة المتوقعة؟',
  'opts':['١٢٥٬٠٠٠','١٤٠٬٠٠٠','١٥٠٬٠٠٠','٢٠٠٬٠٠٠'],'a':1,
  'why':'٠٫٦ × ٢٠٠٬٠٠٠ = ١٢٠٬٠٠٠، و٠٫٤ × ٥٠٬٠٠٠ = ٢٠٬٠٠٠، فالإجمالي ١٤٠٬٠٠٠.'},
 {'q':'إذا كانت القيمة المتوقعة مع المعلومة الكاملة ١٤٤٬٠٠٠ وأفضل قيمة متوقعة دونها ١٤٠٬٠٠٠، فقيمة المعلومة الكاملة:',
  'opts':['٤٬٠٠٠','١٤٤٬٠٠٠','٢٠٬٠٠٠','صفر'],'a':0,
  'why':'قيمة المعلومة الكاملة هي الفرق ٤٬٠٠٠، وهي الحد الأقصى الذي يستحق دفعه مقابل دراسة تزيل عدم التأكد تمامًا.'},
 {'q':'أي مما يلي يُعد حدًّا لتطبيق منحنى التعلم؟',
  'opts':['العمل اليدوي المتكرر','العمل الآلي بالكامل','ارتفاع سعر المواد','تغير سعر الصرف'],'a':0,
  'why':'منحنى التعلم ينطبق حيث يتعلم العامل من التكرار، أي العمل اليدوي المتكرر. العمل الآلي بالكامل لا «يتعلم» بالمعنى نفسه.'},
 {'q':'معامل الموسمية لشهر ديسمبر = ١٫٢. ماذا يعني ذلك؟',
  'opts':['مبيعات ديسمبر أعلى من المتوسط بنسبة ٢٠٪','مبيعات ديسمبر أقل بنسبة ٢٠٪','المبيعات ثابتة','الاتجاه العام صاعد ٢٠٪'],'a':0,
  'why':'معامل الموسمية = القيمة الفعلية ÷ المتوسط، فـ١٫٢ يعني زيادة ٢٠٪ عن المتوسط الشهري، ويُستخدم لتوزيع الموازنة السنوية على الشهور.'},
 {'q':'عند تضاعف الإنتاج التراكمي من ٢ إلى ٤ وحدات بنسبة تعلم ٨٠٪، يصبح المتوسط التراكمي:',
  'opts':['٨٠٪ من متوسط الوحدتين','٦٤٪ من زمن الوحدة الأولى','٨٠٪ من زمن الوحدة الأولى','ثابتًا'],'a':1,
  'why':'المتوسط عند وحدتين ٨٠ ساعة، وعند ٤ وحدات يصبح ٨٠٪ من ٨٠ = ٦٤ ساعة، أي ٦٤٪ من زمن الوحدة الأولى (١٠٠ ساعة).'},
]

ar['essay'] = [
 {'q':'اشرح كيف يُقاس أداء نموذج الانحدار، وما الذي يجب التحقق منه قبل استخدامه في الموازنة.',
  'a':['يُقاس بمعامل التحديد R² الذي يبيّن نسبة التغير المفسَّر، وبالخطأ المعياري للتقدير الذي يبيّن مدى دقة التوقع، وبمعنوية معاملات النموذج.',
      'قبل الاستخدام يجب التحقق من خطية العلاقة، وثبات النمط داخل مدى البيانات، واستقلال الأخطاء، وخلو البيانات من القيم الشاذة، وعدم استخدام النموذج خارج مدى البيانات التي بُني عليها.',
      'كما يجب تذكر أن الارتباط لا يثبت السببية، وأن التوقع يجب أن يُقدَّم كمدى لا كرقم واحد: ٣٬٧٥٠ ± نحو ٢٤٠ في مثالنا.']},
 {'q':'باستخدام نسبة تعلم ٨٠٪ ووحدة أولى ١٠٠ ساعة، احسب إجمالي الوقت لأربع وحدات ووقت الوحدتين الثالثة والرابعة، ثم بيّن أثر الخطأ في اختيار النموذج.',
  'a':['المتوسط التراكمي: ١٠٠ للوحدة الأولى، ٨٠ للوحدتين، ٦٤ للأربع، فيكون الإجمالي ٢٥٦ ساعة.',
      'إجمالي أول وحدتين ١٦٠ ساعة، فزمن الوحدتين الثالثة والرابعة معًا ٢٥٦ − ١٦٠ = ٩٦ ساعة بمتوسط ٤٨ للوحدة.',
      'لو طُبّقت النسبة على زمن الوحدة بدل المتوسط التراكمي لكانت النتيجة أقل بكثير، فيُسعَّر العمل بأقل من تكلفته الحقيقية. هذا هو الخطأ الأكثر تكرارًا في أسئلة منحنى التعلم.']},
 {'q':'اشرح القيمة المتوقعة وقيمة المعلومة الكاملة، ولماذا قد تكون قيمة المعلومة صغيرة.',
  'a':['القيمة المتوقعة هي مجموع النتائج مضروبة في احتمالاتها، وتُستخدم لمقارنة البدائل تحت عدم التأكد بشرط أن يكون صاحب القرار محايدًا تجاه المخاطر.',
      'قيمة المعلومة الكاملة هي الفرق بين القيمة المتوقعة مع معلومة تزيل عدم التأكد وبين أفضل قيمة متوقعة بدونه، وهي سقف ما يستحق دفعه مقابل تلك المعلومة.',
      'في المثال كانت ٤٬٠٠٠ فقط لأن القرار لا يتغير: التوسيع أفضل في كل الحالات الممكنة، فالمعلومة لا تغيّر الفعل. قيمة المعلومة تُقاس بقدرتها على تغيير القرار لا بكمية البيانات فيها.']},
]

ar['summary'] = [
 {'type':'ul','items':[
   'التنبؤ رقم مصحوب بمدى ثقة لا رقم واحد.',
   'الانحدار البسيط ص = أ + ب س، وR² يقيس التغير المفسَّر والخطأ المعياري يقيس الدقة.',
   'الارتباط لا يثبت السببية، والنموذج لا يُستخدم خارج مداه.',
   'منحنى التعلم يخفض المتوسط التراكمي بنسبة ثابتة عند كل تضاعف.',
   'نموذج المتوسط التراكمي يختلف عن نموذج الوحدة، والخلط بينهما خطأ جوهري.',
   'منحنى التعلم ينطبق على العمل اليدوي المتكرر وله حد أدنى.',
   'القيمة المتوقعة تُقارن البدائل، وقيمة المعلومة الكاملة سقف ما يُدفع.',
   'الموسمية تُفكك السلسلة الزمنية وتُستخدم في توزيع الموازنة الشهرية.']},
]

ar['formulas'] = [
 {'n':'معادلة الانحدار البسيط','f':'ص = أ + ب س','note':'أ ثابت وب متغير لكل وحدة'},
 {'n':'القيمة المتوقعة','f':'مجموع (النتيجة × احتمالها)','note':'تُقارن بها البدائل'},
 {'n':'قيمة المعلومة الكاملة','f':'القيمة المتوقعة مع المعلومة − أفضل قيمة متوقعة دونها','note':'سقف ما يُدفع مقابل الدراسة'},
 {'n':'المتوسط التراكمي بمنحنى التعلم','f':'الزمن الأول × (الكمية التراكمية)^(لوغاريتم نسبة التعلم ÷ لوغاريتم ٢)','note':'أو بالجدول عند كل تضاعف'},
 {'n':'إجمالي الوقت التراكمي','f':'المتوسط التراكمي × الكمية التراكمية','note':'الفرق بين كميتين = وقت الوحدات المضافة'},
 {'n':'معامل الموسمية','f':'القيمة الفعلية ÷ المتوسط المتحرك المركزي','note':'يُستخدم في الموازنة الشهرية'},
 {'n':'الخطأ المعياري للتقدير','f':'جذر (مجموع مربعات الفروق ÷ (ن − ٢))','note':'مدى الثقة ≈ ±٢ خطأ معياري'},
]

# ---------- English ----------
en = {}
en['title'] = 'Forecasting: Regression, Learning Curves and Expected Value'
en['sub'] = 'Part 1 · Section B — building numeric forecasts: regression and R-squared, the cumulative learning curve, and expected value with the value of perfect information, worked step by step.'
en['tree'] = [
 {'t':'Why forecast','kids':['The base of every budget','Cost and sales estimation','Choosing between alternatives under uncertainty']},
 {'t':'Regression','kids':['Simple regression y = a + bx','Dependent and independent variables','R-squared: variation explained','Standard error of the estimate','Model assumptions']},
 {'t':'Learning curves','kids':['Learning rate (80% common)','Cumulative average time','Cumulative total time','Unit versus cumulative average','Limits: repetitive manual work']},
 {'t':'Expected value','kids':['Probabilities summing to 1','Expected value of an alternative','Decision trees','Value of perfect information','Attitude to risk']},
 {'t':'Time series','kids':['Trend','Seasonal index','Moving average','Exponential smoothing']},
]
e1 = [
 {'type':'p','t':'Every budget starts with a forecast: how much we will sell, what a unit will cost, how many hours the next batch needs. A good forecast is not a single number but a number with a range: a best estimate, a downside, and a measure of how good the model is.'},
 {'type':'p','t':'The CMA outline asks for three tools here: regression to link one variable to another and measure the strength of the relationship, the learning curve to estimate how unit time falls with repetition, and expected value to decide when outcomes are probabilistic. They are used in different places and do not replace one another.'},
 {'type':'p','t':'The governing rule is that a forecast is not a fact. Every forecast carries error, and what matters is knowing its size before building a budget or a decision on it. That is why R-squared and the standard error are read together: a high R-squared with a large standard error means a strong relationship but still an imprecise prediction.'},
 {'type':'note','t':'Beware a common error: regression establishes correlation, not causation. A relationship between training spend and productivity does not by itself mean more spend will produce the same gain.'},
]
e2 = [
 {'type':'h','t':'1) Regression analysis'},
 {'type':'p','t':'Simple regression assumes a linear relationship between a dependent variable (cost, sales) and one independent variable (activity, customers): y = a + bx. The intercept a is the fixed element and b is the change in y per unit of x. Multiple regression adds variables: y = a + b1x1 + b2x2.'},
 {'type':'p','t':'Model quality is read from three numbers: R-squared, the share of variation in the dependent variable explained by the model; the standard error of the estimate, the standard deviation of actual values around predicted values; and the statistical significance of the coefficients. An R-squared of 0.86 means 86% of cost variation is explained by activity, and 14% by other or random factors.'},
 {'type':'p','t':'The assumptions that break the model: linearity, a stable pattern within the data range, independent errors, and no outliers pulling the line to one point. A model should not be used outside the range of data it was built on; predicting activity far above the highest observation is risky.'},
 {'type':'h','t':'2) The learning curve'},
 {'type':'p','t':'The learning curve assumes unit time falls by a fixed percentage each time cumulative production doubles. An 80% learning rate means cumulative average time falls to 80% of its previous level at each doubling of cumulative quantity.'},
 {'type':'p','t':'Two models differ materially: the cumulative average model (the one used in CMA) applies the rate to cumulative average time, while the unit model applies it to the time of a single unit. Mixing them is the most common error because they give very different answers from the same data.'},
 {'type':'p','t':'The limits matter: the curve applies to repetitive manual work that a worker learns, not to fully automated work or a product that is new every time. Improvement also stops at a floor rather than continuing indefinitely.'},
 {'type':'h','t':'3) Expected value and decisions under uncertainty'},
 {'type':'p','t':'Expected value is the sum of each outcome multiplied by its probability. It compares alternatives when outcomes are probabilistic, and the highest expected value is best for a risk-neutral decision maker. A risk-averse decision maker may prefer a lower expected value with less variability.'},
 {'type':'p','t':'The value of perfect information is the expected value with perfect information minus the best expected value without it. It is the ceiling on what a study that removes uncertainty is worth paying for. A decision tree extends the idea to sequential decisions: decide now, a probabilistic outcome, then decide again.'},
 {'type':'h','t':'4) Time series'},
 {'type':'p','t':'Where a variable is tied to time, the series splits into trend, seasonality, cyclical movement and randomness. A moving average smooths fluctuations to reveal the trend, exponential smoothing weights recent periods more heavily, and the seasonal index is actual value divided by the centred moving average.'},
 {'type':'p','t':'Seasonality matters in monthly budgets: a company selling 120,000 in December against a 100,000 monthly average has a seasonal index of 1.2, and the annual budget is spread across months by multiplying the average by the index.'},
]
e3 = [
 {'type':'h','t':'Disclosure and presentation'},
 {'type':'p','t':'Forecasts are internal, but their basis is disclosed when it is a material estimate: revenue growth assumptions, discount rates, useful lives and expected credit loss rates. Disclosure of estimates states the method, the key assumptions and the sensitivity of the result to changes in them.'},
 {'type':'h','t':'How a management accountant uses it'},
 {'type':'p','t':'Regression separates fixed from variable cost when building a flexible budget, the learning curve prices new batches and estimates direct labour, and expected value supports capacity and investment decisions when outcomes are uncertain. Most importantly, the model and its range are documented, because a forecast whose range is unknown cannot be defended to management.'},
 {'type':'h','t':'Application errors'},
 {'type':'p','t':'Using a regression outside its data range, reading causation into correlation, mixing the cumulative average and unit learning models, using expected value without looking at variability, ignoring seasonality in monthly budgets, and applying a learning curve to an automated process that does not learn.'},
]
e4 = [
 {'type':'h','t':'Example 1 — Regression'},
 {'type':'p','t':'A company estimated monthly maintenance cost (y) against machine hours (x): y = 1,200 + 8.5x, with R-squared of 0.86 and a standard error of 120. Predict the cost at 300 machine hours and interpret R-squared.'},
 {'type':'calc','title':'Prediction at x = 300','lines':[
   ['Fixed element','1,200'],['Variable element: 8.5 × 300','2,550'],['Predicted cost','3,750']]},
 {'type':'p','t':'Each additional machine hour adds 8.5 to maintenance cost, and 1,200 is incurred even if the machines stop. R-squared of 0.86 means 86% of cost variation is explained by hours. With a standard error of 120, the 3,750 prediction may move by roughly ±240 at about 95% confidence (two standard errors), a range to know before budgeting on it.'},
 {'type':'h','t':'Example 2 — Learning curve'},
 {'type':'p','t':'The first unit took 100 hours and the learning rate is 80%. Find the cumulative average and total time for four units, and the time for units three and four.'},
 {'type':'table','title':'Cumulative average model at 80%','head':['Cumulative quantity','Cumulative average','Total time'],'rows':[
   ['1 unit','100 hours','100 hours'],['2 units','80 hours','160 hours'],
   ['4 units','64 hours','256 hours'],['8 units','51.2 hours','409.6 hours']]},
 {'type':'calc','title':'Time for units three and four','lines':[
   ['Total for four units','256 hours'],['Total for the first two','160 hours'],
   ['Units three and four together','96 hours'],['Average per unit','48 hours']]},
 {'type':'note','t':'Using the unit model instead of the cumulative average gives a completely different answer. In the exam, read which model the question asks for before computing. At a 90% rate the cumulative average would be 90 hours for two units and 81 for four.'},
 {'type':'h','t':'Example 3 — Expected value and perfect information'},
 {'type':'p','t':'A company is considering expanding capacity. High demand has a 60% probability and low demand 40%. With expansion: profit of 200,000 if demand is high and 50,000 if low. Without expansion: 80,000 if high and 60,000 if low.'},
 {'type':'table','title':'Comparing the alternatives','head':['Alternative','High demand (60%)','Low demand (40%)','Expected value'],'rows':[
   ['Expand','200,000','50,000','140,000'],['Do not expand','80,000','60,000','72,000']]},
 {'type':'calc','title':'Value of perfect information','lines':[
   ['With perfect information: 200,000 × 60%','120,000'],['plus 60,000 × 40%','24,000'],
   ['Expected value with perfect information','144,000'],['less the best expected value without it','(140,000)'],
   ['Value of perfect information','4,000']]},
 {'type':'p','t':'Expansion is better by 68,000 of expected value, and any study that removes uncertainty entirely is worth at most 4,000. The value is small because the decision does not change either way, which is the point candidates miss when they assume information is always worth a lot.'},
]
e5 = [
 {'type':'h','t':'Memory points'},
 {'type':'ul','items':['In y = a + bx, a is fixed and b is the variable rate; R-squared is the variation explained.','A high R-squared with a large standard error still gives an imprecise prediction.','Never use a regression outside its data range.','An 80% learning curve cuts cumulative average time to 80% at each doubling.','The cumulative average and unit models give different answers.','The learning curve applies to repetitive manual work.','Expected value is the sum of outcomes times probabilities.','The value of perfect information is the ceiling on what a study is worth.']},
 {'type':'h','t':'Common mistakes'},
 {'type':'ul','items':['Reading causation into correlation.','Applying the learning rate to unit time instead of the cumulative average.','Ignoring the standard error and relying on R-squared.','Treating expected value as a certain outcome.','Comparing alternatives without their variability.','Ignoring seasonality in monthly budgets.','Letting the learning curve continue without a floor.','Building a model on data containing outliers.']},
]
en['summary'] = [
 {'type':'ul','items':[
   'A forecast is a number with a range, not a single figure.',
   'Regression is y = a + bx, with R-squared for explained variation and the standard error for precision.',
   'Correlation is not causation, and a model stays inside its data range.',
   'The learning curve reduces cumulative average time by a fixed percentage at each doubling.',
   'The cumulative average model and the unit model are not interchangeable.',
   'The learning curve applies to repetitive manual work and has a floor.',
   'Expected value compares alternatives, and perfect information has a ceiling value.',
   'Seasonality is separated from trend and used to spread the annual budget.']},
]
en['mcq'] = [
 {'q':'The first unit took 100 hours and the learning rate is 80% on the cumulative average model. What is total time for four units?',
  'opts':['256 hours','320 hours','400 hours','160 hours'],'a':0,
  'why':'Cumulative average is 100, then 80, then 64 hours at four units, so the total is 64 × 4 = 256 hours. Applying 80% to unit time is the common error.'},
 {'q':'In y = 1,200 + 8.5x, what does 8.5 represent?',
  'opts':['The fixed cost','The change in cost per machine hour','Total cost at 8.5 hours','The coefficient of determination'],'a':1,
  'why':'8.5 is the variable rate: each additional machine hour raises expected cost by 8.5, while 1,200 is the fixed element.'},
 {'q':'A regression has R-squared of 0.86 and a standard error of 120. The correct reading is:',
  'opts':['86% of cost variation is explained, with a range of error around the prediction','The model explains all variation','The standard error is irrelevant to accuracy','R-squared measures causation'],'a':0,
  'why':'R-squared measures explained variation and the standard error measures prediction precision; they are read together, and R-squared does not prove causation.'},
 {'q':'Expansion gives 200,000 at 60% probability and 50,000 at 40%. The expected value is:',
  'opts':['125,000','140,000','150,000','200,000'],'a':1,
  'why':'0.6 × 200,000 = 120,000 plus 0.4 × 50,000 = 20,000, so 140,000.'},
 {'q':'Expected value with perfect information is 144,000 and the best expected value without it is 140,000. The value of perfect information is:',
  'opts':['4,000','144,000','20,000','nil'],'a':0,
  'why':'The value is the 4,000 difference, the maximum worth paying for a study that removes uncertainty entirely.'},
 {'q':'Which is a limit on applying a learning curve?',
  'opts':['Repetitive manual work','Fully automated work','Rising material prices','Exchange rate movements'],'a':1,
  'why':'Learning curves apply where workers learn from repetition; fully automated processes do not learn in that sense.'},
 {'q':'A December seasonal index of 1.2 means:',
  'opts':['December sales are 20% above the average','December sales are 20% below the average','Sales are flat','The trend is rising 20%'],'a':0,
  'why':'The seasonal index is actual divided by the average, so 1.2 is 20% above the monthly average and is used to spread the annual budget.'},
 {'q':'With an 80% learning rate, cumulative average time at four units compared with the first unit is:',
  'opts':['80% of the two-unit average','64% of the first unit time','80% of the first unit time','unchanged'],'a':1,
  'why':'The two-unit average is 80 hours and the four-unit average is 64 hours, which is 64% of the 100-hour first unit.'},
]
en['essay'] = [
 {'q':'Explain how regression model quality is measured and what must be checked before using it in a budget.',
  'a':['Quality is measured by R-squared for explained variation, the standard error of the estimate for precision, and the significance of the coefficients.',
      'Before use, check linearity, a stable pattern within the data range, independent errors, absence of outliers, and avoid predicting outside the range of the data.',
      'Also remember that correlation is not causation, and present the forecast as a range: 3,750 ± about 240 in the example.']},
 {'q':'Using an 80% learning rate and a 100-hour first unit, compute total time for four units and for units three and four, and explain the effect of choosing the wrong model.',
  'a':['Cumulative average is 100 for one unit, 80 for two and 64 for four, so the total is 256 hours.',
      'The first two units take 160 hours, so units three and four together take 96 hours, an average of 48 each.',
      'Applying the rate to unit time instead gives a much lower figure, so the work is priced below its real cost. That is the most frequent learning-curve error.']},
 {'q':'Explain expected value and the value of perfect information, and why the value of information can be small.',
  'a':['Expected value is the sum of outcomes multiplied by probabilities, used to compare alternatives under uncertainty for a risk-neutral decision maker.',
      'The value of perfect information is the expected value with information that removes uncertainty minus the best expected value without it, a ceiling on what that information is worth.',
      'In the example it was only 4,000 because expansion wins in both states, so the information does not change the decision. Information is worth what it changes, not what it contains.']},
]
en['formulas'] = [
 {'n':'Simple regression','f':'y = a + bx','note':'a fixed, b variable per unit'},
 {'n':'Expected value','f':'Sum of (outcome × probability)','note':'Used to compare alternatives'},
 {'n':'Value of perfect information','f':'EV with information − best EV without it','note':'Ceiling on the study cost'},
 {'n':'Cumulative average time','f':'First unit time × (cumulative quantity)^(log rate ÷ log 2)','note':'Or step down at each doubling'},
 {'n':'Cumulative total time','f':'Cumulative average × cumulative quantity','note':'Difference gives added units’ time'},
 {'n':'Seasonal index','f':'Actual ÷ centred moving average','note':'Used to spread the budget'},
 {'n':'Standard error of the estimate','f':'Square root of (sum of squared deviations ÷ (n − 2))','note':'Confidence range ≈ ±2 standard errors'},
]

data = {
 'slug':'p1-05',
 'crumb_ar':'الجزء الأول · القسم ب · الموضوع ٥',
 'crumb_en':'Part 1 · Section B · Topic 5',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p1-05.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
