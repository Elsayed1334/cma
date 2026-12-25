# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'مفاهيم قياس التكلفة وسلوكها'
ar['sub'] = 'الجزء الأول · القسم د — أنواع التكلفة وسلوكها، وفصل الثابت عن المتغير بطريقة الأعلى والأدنى، والتكلفة الفعلية والعادية والمعيارية، والتكلفة الكاملة مقابل المتغيرة وأثرها على الربح، والمنتجات المشتركة، مع أمثلة رقمية.'

ar['tree'] = [
 {'t':'أنواع التكلفة','kids':[
   'مباشرة وغير مباشرة','متغيرة وثابتة ومختلطة','تكلفة المنتج مقابل تكلفة الفترة',
   'تكلفة غارقة وتكلفة فرصة بديلة','تكلفة تفاضلية وحدّية']},
 {'t':'سلوك التكلفة','kids':[
   'متغيرة تمامًا','ثابتة في مدى ملائم','مختلطة (جزء ثابت وجزء متغير)','ثابتة متدرجة']},
 {'t':'فصل الثابت عن المتغير','kids':[
   'طريقة الأعلى والأدنى','طريقة الانحدار','طريقة النقطتين']},
 {'t':'أسس القياس','kids':[
   'التكلفة الفعلية','التكلفة العادية (بمعدل تحميل مقدّر)','التكلفة المعيارية']},
 {'t':'الكاملة مقابل المتغيرة','kids':[
   'تحميل التكاليف الثابتة على المخزون','أثر تغير المخزون على الربح','الاستخدام في القرارات']},
 {'t':'المنتجات المشتركة','kids':[
   'تخصيص التكلفة بالقيمة السوقية','صافي القيمة القابلة للتحقق','نقطة الانفصال والقرار بعدها']},
]

s1 = [
 {'type':'p','t':'قياس التكلفة يبدأ بسؤالين: ما نوع التكلفة؟ وكيف تتصرف عند تغير النشاط؟ الإجابة الأولى تحدد هل تُحمّل على المنتج أم تُصرف على الفترة، والثانية تحدد كيف تُبنى الموازنة المرنة وكيف يُحسب هامش المساهمة. الخطأ في التصنيف ينتقل إلى التسعير والقرار والموازنة.'},
 {'type':'p','t':'التكلفة المتغيرة تتغير كليًا مع النشاط وتبقى ثابتة للوحدة، والثابتة تبقى كليًا ثابتة وتتناقص للوحدة مع زيادة الإنتاج. والثابتة المتدرجة تبقى ثابتة داخل مدى معين ثم تقفز عند تجاوزه (مشرف إضافي لكل ٢٠ عاملًا). والتكلفة المختلطة تحتوي جزءًا ثابتًا وجزءًا متغيرًا معًا، وهي الأكثر شيوعًا في الواقع.'},
 {'type':'p','t':'المدى الملائم مفهوم جوهري: الثابتة ثابتة داخل نطاق نشاط محدد فقط. خارج هذا النطاق تتغير التكلفة (مصنع جديد، وردية إضافية). وأي موازنة تُبنى خارج المدى الملائم تُنتج تقديرًا خاطئًا، لأنها تفترض ثباتًا غير موجود.'},
 {'type':'note','t':'قاعدة القرار: تكلفة المنتج تشمل المواد والعمالة المباشرة والتكاليف الصناعية (متغيرة وثابتة)، وتكلفة الفترة تُصرف في قائمة الدخل (بيع وإدارة). والخلط بينهما يغيّر قيمة المخزون والربح معًا، وهو أساس الفرق بين التكلفة الكاملة والمتغيرة.'},
]

s2 = [
 {'type':'h','t':'١) تصنيفات التكلفة'},
 {'type':'p','t':'التكلفة المباشرة تُنسب إلى وحدة المنتج بسهولة (مواد، عمالة)، وغير المباشرة تحتاج أساس تحميل (إيجار، إشراف، كهرباء). وتكلفة المنتج تدخل المخزون ولا تظهر في قائمة الدخل إلا عند البيع، وتكلفة الفترة تُصرف فورًا. والتكلفة الغارقة تكلفة حدثت ولا تتغير بأي قرار لاحق، وتكلفة الفرصة البديلة هي قيمة البديل المتنازل عنه عند اختيار، وهي غير مسجلة في الدفاتر لكنها جوهورية في القرارات.'},
 {'type':'p','t':'والتكلفة التفاضلية هي الفرق بين تكلفتين لبديلين، والتكلفة الحدّية هي تكلفة إنتاج وحدة إضافية. وهذه التصنيفات تُستخدم في قرارات القسم الثاني (صنع أو شراء، أمر خاص، إضافة أو إسقاط منتج)، ولا تُستخدم في تقييم المخزون.'},
 {'type':'h','t':'٢) سلوك التكلفة وطريقة الأعلى والأدنى'},
 {'type':'p','t':'طريقة الأعلى والأدنى تفصل الثابت عن المتغير باستخدام نقطتين: أعلى مستوى نشاط وأدنى مستوى. المعدل المتغير = (التكلفة عند الأعلى − التكلفة عند الأدنى) ÷ (النشاط الأعلى − النشاط الأدنى). ثم الجزء الثابت = التكلفة الكلية عند أي نقطة − (المعدل المتغير × النشاط عندها).'},
 {'type':'p','t':'ميزتها البساطة، وعيبها أنها تعتمد على نقطتين فقط وتتأثر بالقيم الشاذة، ولا تعطي مقياسًا لجودة التقدير كما يفعل الانحدار بمعامل التحديد والخطأ المعياري. وتُستخدم كتقدير سريع لا كتحليل نهائي.'},
 {'type':'h','t':'٣) التكلفة الفعلية والعادية والمعيارية'},
 {'type':'p','t':'التكلفة الفعلية تُسجل كما حدث، فتتقلب مع الأسعار والكفاءة ولا تسمح بمقارنة. والتكلفة العادية تستخدم معدل تحميل مقدّرًا للتكاليف غير المباشرة وتُسجل المواد والعمالة فعليًا، فتثبت التكلفة غير المباشرة للوحدة داخل الفترة. والتكلفة المعيارية تحدد مسبقًا ما يجب أن تكون عليه التكلفة، فتصبح الأساس للرقابة وحساب الانحرافات.'},
 {'type':'p','t':'في التكلفة العادية يظهر فرق بين التكاليف غير المباشرة المحمّلة والفعلية، ويُعالج كتحميل ناقص أو زائد: الناقص يزيد تكلفة المبيعات، والزائد يخفضها. وإغفال هذا الفرق يجعل المخزون والربح غير دقيقين.'},
 {'type':'h','t':'٤) التكلفة الكاملة مقابل المتغيرة'},
 {'type':'p','t':'في التكلفة الكاملة (الاستيعابية) تُحمّل التكاليف الصناعية الثابتة على الوحدة، فتدخل المخزون. وفي التكلفة المتغيرة تُعامل الثابتة الصناعية كتكلفة فترة تُصرف كاملة، ويبقى المخزون بالتكلفة المتغيرة فقط. النتيجة أن الربح يختلف بين الطريقتين بمقدار التكلفة الثابتة المحتجزة في المخزون.'},
 {'type':'p','t':'القاعدة: إذا زاد المخزون (الإنتاج أكبر من المبيعات) فالربح في التكلفة الكاملة أعلى، لأن جزءًا من الثابتة يُحتجز في المخزون. وإذا نقص المخزون فالربح في الكاملة أقل، لأن ثابتة فترات سابقة تُصرف الآن. وإذا تساوى الإنتاج والمبيعات تساوى الربحان.'},
 {'type':'p','t':'أي الطريقتين أفضل؟ للتقارير الخارجية تُستخدم الكاملة لأنها تتفق مع المعايير المحاسبية. وللقرارات الداخلية تُستخدم المتغيرة لأنها تُظهر هامش المساهمة وتفصل أثر الحجم عن أثر التكلفة. والاستخدام الصحيح هو الاثنان معًا: الكاملة للمخزون والتقارير، والمتغيرة للقرار.'},
 {'type':'h','t':'٥) المنتجات المشتركة والثانوية'},
 {'type':'p','t':'عندما ينتج عن عملية واحدة أكثر من منتج حتى نقطة الانفصال، تكون التكلفة مشتركة ولا تُنسب لأي منتج بمفرده. والتخصيص يكون بالقيمة السوقية عند نقطة الانفصال، أو بصافي القيمة القابلة للتحقق (القيمة السوقية ناقص تكاليف الإتمام والبيع بعد الانفصال). والمنتج الثانوي قيمته صغيرة وتُخصم من تكلفة المنتجات الرئيسية.'},
 {'type':'p','t':'قاعدة القرار: التكلفة المشتركة غارقة بالنسبة لقرار ما بعد نقطة الانفصال، فلا تدخل في قرار البيع عند الانفصال أو التصنيع الإضافي. القرار يُبنى على الإيراد الإضافي مقابل التكلفة الإضافية فقط.'},
]

s3 = [
 {'type':'h','t':'الإفصاح والعرض'},
 {'type':'p','t':'التكلفة الكاملة تحكم تقييم المخزون في القوائم المالية: تكلفة المخزون تشمل تكاليف التحويل بما فيها التحميل المنظم للثابتة. والإفصاح يبين سياسة تقييم المخزون وطريقة التكلفة، وأي تحميل ناقص أو زائد جوهري يجب أن يُفصح عنه لأنه يغيّر الربح. أما التكلفة المتغيرة فلا تُستخدم في التقارير الخارجية.'},
 {'type':'h','t':'كيف يستخدمه المحاسب الإداري'},
 {'type':'p','t':'يفصل الثابت عن المتغير بدقة لأن كل ما بعده يعتمد على هذا الفصل: الموازنة المرنة، هامش المساهمة، تحليل التعادل، قرارات التسعير. ويستخدم المدى الملائم لمنع توقعات خاطئة عند تغير كبير في النشاط. ويستخدم التكلفة المتغيرة للقرار والكاملة للمخزون، ويفسر الفرق بين الربحين عند سؤال الإدارة: لماذا اختلف الربح مع أن المبيعات لم تتغير؟'},
 {'type':'h','t':'أخطاء في التطبيق'},
 {'type':'p','t':'تصنيف تكلفة ثابتة كمتغيرة فتُحمّل على الوحدة خطأً، وتجاهل المدى الملائم، واستخدام طريقة الأعلى والأدنى مع قيم شاذة، وإغفال التحميل الناقص أو الزائد، وإدخال التكلفة المشتركة في قرار التصنيع الإضافي، ومقارنة ربح شهرين بأساليب تكلفة مختلفة دون تعديل.'},
]

s4 = [
 {'type':'h','t':'المثال ١ — فصل الثابت والمتغير بالأعلى والأدنى'},
 {'type':'p','t':'بيانات ستة أشهر: أعلى نشاط ٨٬٠٠٠ ساعة بتكلفة ١٠٠٬٠٠٠، وأدنى نشاط ٥٬٠٠٠ ساعة بتكلفة ٧٦٬٠٠٠.'},
 {'type':'calc','title':'المعدل المتغير والثابت','lines':[
   ['المعدل المتغير = (١٠٠٬٠٠٠ − ٧٦٬٠٠٠) ÷ (٨٬٠٠٠ − ٥٬٠٠٠)','٨ لكل ساعة'],
   ['الثابت = ١٠٠٬٠٠٠ − (٨ × ٨٬٠٠٠)','٣٦٬٠٠٠'],
   ['التحقق عند ٥٬٠٠٠ ساعة: ٣٦٬٠٠٠ + (٨ × ٥٬٠٠٠)','٧٦٬٠٠٠']]},
 {'type':'p','t':'معادلة التكلفة: التكلفة = ٣٦٬٠٠٠ + ٨ × الساعات. وعند ٧٬٠٠٠ ساعة تكون التكلفة المتوقعة ٣٦٬٠٠٠ + ٥٦٬٠٠٠ = ٩٢٬٠٠٠. لاحظ أن هذا التوقع صالح داخل المدى ٥٬٠٠٠–٨٬٠٠٠ فقط؛ عند ١٢٬٠٠٠ ساعة قد تظهر تكلفة ثابتة جديدة (وردية إضافية) فيفشل التوقع.'},
 {'type':'h','t':'المثال ٢ — الكاملة مقابل المتغيرة'},
 {'type':'p','t':'إنتاج ١٠٬٠٠٠ وحدة، مبيعات ٨٬٠٠٠ وحدة بسعر ٦٠، تكلفة متغيرة للوحدة ٢٠، تكاليف صناعية ثابتة ٢٠٠٬٠٠٠، ولا مخزون بداية.'},
 {'type':'calc','title':'التكلفة المتغيرة','lines':[
   ['الإيراد = ٨٬٠٠٠ × ٦٠','٤٨٠٬٠٠٠'],
   ['(−) التكلفة المتغيرة للمبيعات = ٨٬٠٠٠ × ٢٠','(١٦٠٬٠٠٠)'],
   ['هامش المساهمة','٣٢٠٬٠٠٠'],
   ['(−) التكاليف الثابتة كاملة','(٢٠٠٬٠٠٠)'],
   ['الربح','١٢٠٬٠٠٠']]},
 {'type':'calc','title':'التكلفة الكاملة','lines':[
   ['تكلفة الوحدة = ٢٠ + (٢٠٠٬٠٠٠ ÷ ١٠٬٠٠٠ = ٢٠)','٤٠'],
   ['تكلفة المبيعات = ٨٬٠٠٠ × ٤٠','(٣٢٠٬٠٠٠)'],
   ['الربح = ٤٨٠٬٠٠٠ − ٣٢٠٬٠٠٠','١٦٠٬٠٠٠']]},
 {'type':'note','t':'الفرق ٤٠٬٠٠٠ = ٢٬٠٠٠ وحدة في المخزون × ٢٠ ثابتة للوحدة. الفرق ليس خطأً في أي من الطريقتين، بل أثر احتجاز التكلفة الثابتة في المخزون. وإذا بيعت الـ٢٬٠٠٠ وحدة في الشهر التالي بلا إنتاج، ينقلب الفرق ويصبح ربح المتغيرة أعلى.'},
 {'type':'h','t':'المثال ٣ — المنتجات المشتركة'},
 {'type':'p','t':'تكلفة مشتركة ١٠٠٬٠٠٠ أنتجت ٢٬٠٠٠ كجم من أ و١٬٠٠٠ كجم من ب. سعر أ عند الانفصال ٣٠ للكجم، وسعر ب ٤٠ للكجم. تكاليف إضافية بعد الانفصال: أ ١٠٬٠٠٠ وب ٥٬٠٠٠.'},
 {'type':'table','title':'التخصيص بصافي القيمة القابلة للتحقق','head':['المنتج','الإيراد','تكاليف إضافية','صافي القيمة','النسبة','التكلفة المخصصة'],'rows':[
   ['أ','٦٠٬٠٠٠','١٠٬٠٠٠','٥٠٬٠٠٠','٥٥٫٦٪','٥٥٬٥٥٦'],
   ['ب','٤٠٬٠٠٠','٥٬٠٠٠','٣٥٬٠٠٠','٣٨٫٩٪','٣٨٬٨٨٩'],
   ['الإجمالي','١٠٠٬٠٠٠','١٥٬٠٠٠','٨٥٬٠٠٠','١٠٠٪','١٠٠٬٠٠٠']]},
 {'type':'p','t':'القرار: التكلفة المشتركة ١٠٠٬٠٠٠ غارقة عند تقييم التصنيع الإضافي. فلو عرض مشترٍ ٥٥٬٠٠٠ لكمية أ بعد الانفصال مقابل تكلفة إضافية ١٠٬٠٠٠، فالقرار يُبنى على ٥٥٬٠٠٠ − ٦٠٬٠٠٠ = خسارة ٥٬٠٠٠ مقابل البيع بالسوق، لا على التكلفة المخصصة ٥٥٬٥٥٦.'},
]

s5 = [
 {'type':'h','t':'نقاط للحفظ'},
 {'type':'ul','items':[
   'المتغيرة ثابتة للوحدة، والثابتة تتناقص للوحدة مع زيادة الإنتاج.',
   'المدى الملائم شرط لصحة أي توقع تكلفة.',
   'المعدل المتغير = فرق التكلفة ÷ فرق النشاط، والثابت = الإجمالي − المتغير.',
   'تكلفة المنتج تدخل المخزون، وتكلفة الفترة تُصرف فورًا.',
   'التحميل الناقص يزيد تكلفة المبيعات والزائد يخفضها.',
   'زيادة المخزون ترفع ربح التكلفة الكاملة مقابل المتغيرة.',
   'تساوي الإنتاج والمبيعات يساوي الربحين.',
   'التكلفة المشتركة غارقة في قرار ما بعد الانفصال.']},
 {'type':'h','t':'أخطاء شائعة'},
 {'type':'ul','items':[
   'معالجة تكلفة ثابتة كمتغيرة.',
   'استخدام توقع خارج المدى الملائم.',
   'إغفال التحميل الناقص أو الزائد.',
   'مقارنة أرباح فترات بأساليب تكلفة مختلفة.',
   'إدخال التكلفة المشتركة في قرار التصنيع الإضافي.',
   'تخصيص التكلفة المشتركة بالكميات بدل القيمة السوقية.',
   'اعتبار التكلفة الغارقة في قرار لاحق.',
   'إغفال تكلفة الفرصة البديلة في قرار البدائل.']},
]

s6 = [
 {'type':'h','t':'أسئلة اختيار من متعدد'},
 {'type':'p','t':'اختر إجابة واحدة. الإجابة والتفسير يظهران عند فتح السؤال.'},
]

ar['mcq'] = [
 {'q':'أعلى نشاط ٨٬٠٠٠ ساعة بتكلفة ١٠٠٬٠٠٠ وأدنى نشاط ٥٬٠٠٠ ساعة بتكلفة ٧٦٬٠٠٠. ما المعدل المتغير؟',
  'opts':['٨ لكل ساعة','١٢ لكل ساعة','١٠ لكل ساعة','٥ لكل ساعة'],'a':0,
  'why':'(١٠٠٬٠٠٠ − ٧٦٬٠٠٠) ÷ (٨٬٠٠٠ − ٥٬٠٠٠) = ٢٤٬٠٠٠ ÷ ٣٬٠٠٠ = ٨، والثابت ٣٦٬٠٠٠.'},
 {'q':'إنتاج ١٠٬٠٠٠ ومبيعات ٨٬٠٠٠ وتكلفة متغيرة ٢٠ للوحدة وثابتة صناعية ٢٠٠٬٠٠٠. ما الفرق بين ربح التكلفة الكاملة والمتغيرة؟',
  'opts':['٤٠٬٠٠٠ لصالح الكاملة','٤٠٬٠٠٠ لصالح المتغيرة','صفر','٢٠٠٬٠٠٠'],'a':0,
  'why':'٢٬٠٠٠ وحدة في المخزون × ٢٠ ثابتة للوحدة = ٤٠٬٠٠٠، وربح الكاملة أعلى لأن الثابتة احتُجزت في المخزون.'},
 {'q':'أي تكلفة تُعد تكلفة فترة؟',
  'opts':['المواد المباشرة','العمالة المباشرة','مصاريف البيع والإدارة','التكاليف الصناعية المتغيرة'],'a':2,
  'why':'تكلفة المنتج تشمل المواد والعمالة والتكاليف الصناعية، أما مصاريف البيع والإدارة فتُصرف في الفترة.'},
 {'q':'التحميل الناقص للتكاليف غير المباشرة يعني:',
  'opts':['تحميل أكثر من الفعلي','تحميل أقل من الفعلي فيزيد تكلفة المبيعات','إلغاء التحميل','لا أثر له'],'a':1,
  'why':'التحميل الناقص يعني أن المحمّل أقل من الفعلي، فيُضاف الفرق إلى تكلفة المبيعات ويخفض الربح.'},
 {'q':'ما شرط صحة توقع التكلفة بمعادلة الأعلى والأدنى؟',
  'opts':['أن يكون النشاط داخل المدى الملائم','أن تكون التكلفة ثابتة تمامًا','أن تكون البيانات شهرية','أن يكون هناك مخزون'],'a':0,
  'why':'المعادلة تعكس سلوك التكلفة داخل المدى الذي بُنيت عليه؛ خارج المدى قد تظهر تكاليف ثابتة جديدة فيفشل التوقع.'},
 {'q':'عند تساوي الإنتاج والمبيعات فإن الربح في التكلفة الكاملة والمتغيرة:',
  'opts':['يختلف بفارق الثابتة','يتساوى','يكون أعلى في المتغيرة','يكون سالبًا'],'a':1,
  'why':'لا يتغير المخزون فلا تُحتجز ثابتة ولا تُصرف ثابتة سابقة، فيتساوى الربحان.'},
 {'q':'في تخصيص التكلفة المشتركة، الأفضل استخدام:',
  'opts':['الكميات المنتجة','صافي القيمة القابلة للتحقق','ساعات العمل','التكلفة المعيارية'],'a':1,
  'why':'صافي القيمة القابلة للتحقق يعكس المنفعة الاقتصادية لكل منتج، بخلاف الكميات التي تُحمّل منتجًا رخيصًا تكلفة لا يستحقها.'},
 {'q':'قرار التصنيع الإضافي بعد نقطة الانفصال يُبنى على:',
  'opts':['التكلفة المشتركة المخصصة','الإيراد الإضافي مقابل التكلفة الإضافية','التكلفة الكلية للمنتج','سعر السوق فقط'],'a':1,
  'why':'التكلفة المشتركة غارقة في هذه المرحلة، فالقرار يعتمد على الإيراد الإضافي والتكلفة الإضافية فقط.'},
]

ar['essay'] = [
 {'q':'اشرح سلوك التكلفة والمدى الملائم، وكيف تُفصل التكلفة الثابتة عن المتغيرة بطريقة الأعلى والأدنى.',
  'a':['التكلفة المتغيرة تتغير كليًا مع النشاط وثابتة للوحدة، والثابتة ثابتة كليًا ومتناقصة للوحدة، والمختلطة تجمع الاثنين، والمتدرجة تقفز عند حدود نشاط.',
      'المدى الملائم هو نطاق النشاط الذي تبقى فيه التكلفة الثابتة ثابتة؛ خارجه تتغير فيفشل أي توقع مبني على المعادلة القديمة.',
      'طريقة الأعلى والأدنى: المعدل المتغير = فرق التكلفة ÷ فرق النشاط، ثم الثابت = الإجمالي − (المعدل × النشاط). ميزتها البساطة وعيبها الاعتماد على نقطتين وتأثرها بالقيم الشاذة.']},
 {'q':'باستخدام أرقام المثال ٢، احسب الربح بالطريقتين وفسّر الفرق.',
  'a':['التكلفة المتغيرة: إيراد ٤٨٠٬٠٠٠ − متغيرة ١٦٠٬٠٠٠ = هامش مساهمة ٣٢٠٬٠٠٠ − ثابتة ٢٠٠٬٠٠٠ = ربح ١٢٠٬٠٠٠.',
      'التكلفة الكاملة: تكلفة الوحدة ٤٠ (٢٠ متغيرة + ٢٠ ثابتة)، فتكلفة المبيعات ٣٢٠٬٠٠٠ والربح ١٦٠٬٠٠٠.',
      'الفرق ٤٠٬٠٠٠ يمثل ٢٬٠٠٠ وحدة في المخزون × ٢٠ ثابتة للوحدة؛ أي أن الكاملة احتجزت جزءًا من الثابتة في المخزون بدل صرفه. ولو بيع المخزون لاحقًا بلا إنتاج ينقلب الفرق.']},
 {'q':'اشرح كيف تُخصّص التكلفة المشتركة، ولماذا لا تدخل في قرار التصنيع الإضافي.',
  'a':['التكلفة المشتركة تُخصّص بصافي القيمة القابلة للتحقق أو بالقيمة السوقية عند نقطة الانفصال، لأن المنفعة الاقتصادية هي الأساس العادل.',
      'في المثال خُصصت ٥٥٬٥٥٦ للمنتج أ و٣٨٬٨٨٩ للمنتج ب بنسبة صافي القيمة ٥٠٬٠٠٠ و٣٥٬٠٠٠.',
      'أما قرار التصنيع الإضافي فلا تدخل فيه التكلفة المشتركة لأنها غارقة، ويُبنى على الإيراد الإضافي مقابل التكلفة الإضافية فقط.']},
]

ar['summary'] = [
 {'type':'ul','items':[
   'التكلفة تُصنّف بحسب طبيعتها وبحسب سلوكها مع النشاط.',
   'المدى الملائم شرط لصحة التقدير.',
   'الأعلى والأدنى يفصل الثابت عن المتغير بنقطتين، والانحدار أدق.',
   'تكلفة المنتج تدخل المخزون وتكلفة الفترة تُصرف.',
   'التحميل الناقص يزيد تكلفة المبيعات والزائد يخفضها.',
   'زيادة المخزون ترفع ربح الكاملة، ونقصه يخفضه.',
   'التكلفة المتغيرة للقرار والكاملة للتقارير الخارجية.',
   'التكلفة المشتركة تُخصّص بصافي القيمة ولا تدخل قرار ما بعد الانفصال.']},
]

ar['formulas'] = [
 {'n':'المعدل المتغير','f':'(تكلفة أعلى نشاط − تكلفة أدنى نشاط) ÷ (النشاط الأعلى − الأدنى)','note':'طريقة الأعلى والأدنى'},
 {'n':'التكلفة الثابتة','f':'إجمالي التكلفة − (المعدل المتغير × النشاط)','note':'عند أي نقطة داخل المدى'},
 {'n':'معادلة التكلفة','f':'التكلفة = الثابتة + (المتغير × النشاط)','note':'صحيحة داخل المدى الملائم'},
 {'n':'تكلفة الوحدة بالتكلفة الكاملة','f':'المتغيرة للوحدة + (الثابتة الصناعية ÷ الإنتاج)','note':'تُحمّل على المخزون'},
 {'n':'هامش المساهمة','f':'المبيعات − التكاليف المتغيرة','note':'أساس قرارات التكلفة المتغيرة'},
 {'n':'فرق الربح بين الطريقتين','f':'تغير المخزون بالوحدات × الثابتة للوحدة','note':'زيادة المخزون ترفع ربح الكاملة'},
 {'n':'صافي القيمة القابلة للتحقق','f':'القيمة السوقية − التكاليف الإضافية بعد الانفصال','note':'أساس تخصيص التكلفة المشتركة'},
]

# ---------- English ----------
en = {}
en['title'] = 'Measurement Concepts and Cost Behaviour'
en['sub'] = 'Part 1 · Section D — cost types and behaviour, separating fixed from variable with the high-low method, actual, normal and standard cost, absorption versus variable costing and their profit effect, and joint products, with numeric examples.'
en['tree'] = [
 {'t':'Cost types','kids':['Direct and indirect','Variable, fixed and mixed','Product versus period cost','Sunk and opportunity cost','Differential and marginal cost']},
 {'t':'Cost behaviour','kids':['Purely variable','Fixed within the relevant range','Mixed (fixed plus variable)','Step fixed']},
 {'t':'Separating fixed and variable','kids':['High-low method','Regression','Scattergraph']},
 {'t':'Measurement bases','kids':['Actual cost','Normal cost (predetermined rate)','Standard cost']},
 {'t':'Absorption versus variable','kids':['Fixed cost absorbed into inventory','Profit effect of inventory change','Use in decisions']},
 {'t':'Joint products','kids':['Allocation at market value','Net realisable value','Split-off and the further processing decision']},
]
e1 = [
 {'type':'p','t':'Cost measurement starts with two questions: what type of cost is it, and how does it behave as activity changes? The first decides whether it is charged to the product or expensed in the period, the second decides how the flexible budget and contribution margin are built. Misclassification flows into pricing, decisions and budgets.'},
 {'type':'p','t':'A variable cost changes in total with activity and stays constant per unit; a fixed cost stays constant in total and falls per unit as output rises. A step fixed cost is constant within a range and jumps beyond it, and a mixed cost contains both elements, which is the most common case in practice.'},
 {'type':'p','t':'The relevant range is fundamental: a fixed cost is fixed only within a defined activity range. Beyond it the cost changes through a new plant or shift, and any budget built outside the range assumes a stability that does not exist.'},
 {'type':'note','t':'A decision rule: product cost includes materials, direct labour and production overhead, variable and fixed; period cost is expensed as selling and administration. Confusing them changes inventory and profit together, which is the basis of the absorption versus variable difference.'},
]
e2 = [
 {'type':'h','t':'1) Cost classifications'},
 {'type':'p','t':'A direct cost is traced to the unit, an indirect cost needs an allocation base. Product cost enters inventory and reaches profit only when sold, while period cost is expensed immediately. A sunk cost has already happened and cannot change with any decision, and an opportunity cost is the value of the alternative given up — unrecorded in the books but central to decisions.'},
 {'type':'p','t':'A differential cost is the difference between two alternatives and a marginal cost is the cost of one more unit. These classifications belong to the decisions in Part 2 (make or buy, special orders, add or drop), not to inventory valuation.'},
 {'type':'h','t':'2) Cost behaviour and the high-low method'},
 {'type':'p','t':'The high-low method separates fixed from variable using two points: the highest and lowest activity. Variable rate = (cost at high − cost at low) ÷ (high activity − low activity). Fixed cost = total cost at either point − (variable rate × activity at that point).'},
 {'type':'p','t':'It is simple, but it relies on two points, is sensitive to outliers and gives no measure of fit, unlike regression with its R-squared and standard error. It is a quick estimate rather than a final analysis.'},
 {'type':'h','t':'3) Actual, normal and standard cost'},
 {'type':'p','t':'Actual cost records what happened and fluctuates with prices and efficiency, making comparison impossible. Normal cost uses a predetermined overhead rate while materials and labour stay actual, stabilising unit overhead within the period. Standard cost sets what the cost should be in advance, and becomes the basis for control and variance analysis.'},
 {'type':'p','t':'Under normal costing a difference arises between overhead applied and actual, treated as under- or over-absorption: under-absorption increases cost of sales and over-absorption reduces it. Ignoring the difference misstates inventory and profit.'},
 {'type':'h','t':'4) Absorption versus variable costing'},
 {'type':'p','t':'Under absorption costing fixed production cost is charged to the unit and enters inventory. Under variable costing it is a period cost, charged in full, and inventory carries variable cost only. Profit therefore differs by the fixed cost held in inventory.'},
 {'type':'p','t':'The rule: when inventory rises (production above sales) absorption profit is higher, because part of the fixed cost is held in inventory. When inventory falls, absorption profit is lower because earlier fixed cost is expensed now. When production equals sales the two profits are equal.'},
 {'type':'p','t':'Which is better? External reporting uses absorption because it follows accounting standards; internal decisions use variable costing because it shows contribution and separates volume from cost. The right use is both: absorption for inventory and reports, variable for decisions.'},
 {'type':'h','t':'5) Joint and by-products'},
 {'type':'p','t':'When one process yields several products up to the split-off point, the cost is joint and cannot be attributed to one product alone. Allocation uses market value at split-off or net realisable value (market value less costs after split-off). A by-product has a small value, deducted from the main products’ cost.'},
 {'type':'p','t':'The decision rule: joint cost is sunk for any decision after split-off, so it does not enter the sell-or-process-further decision. That decision compares incremental revenue with incremental cost only.'},
]
e3 = [
 {'type':'h','t':'Disclosure and presentation'},
 {'type':'p','t':'Absorption costing governs inventory valuation in the financial statements: inventory cost includes conversion costs, including a systematic allocation of fixed overhead. Disclosure states the inventory valuation policy and cost formula, and any material under- or over-absorption must be disclosed because it changes profit. Variable costing is not used externally.'},
 {'type':'h','t':'How a management accountant uses it'},
 {'type':'p','t':'Separate fixed from variable accurately, because everything else depends on it: the flexible budget, contribution margin, break-even and pricing decisions. Use the relevant range to prevent wrong projections when activity changes materially. Use variable costing for decisions and absorption for inventory, and be ready to explain the profit difference when sales have not changed.'},
 {'type':'h','t':'Application errors'},
 {'type':'p','t':'Treating a fixed cost as variable and loading it into unit cost, ignoring the relevant range, using high-low with outliers, omitting under- or over-absorption, putting joint cost into a further processing decision, and comparing monthly profits across different costing methods.'},
]
e4 = [
 {'type':'h','t':'Example 1 — High-low separation'},
 {'type':'p','t':'Six months of data: the highest activity is 8,000 hours at 100,000 and the lowest is 5,000 hours at 76,000.'},
 {'type':'calc','title':'Variable rate and fixed cost','lines':[
   ['Variable rate = (100,000 − 76,000) ÷ (8,000 − 5,000)','8 per hour'],
   ['Fixed = 100,000 − (8 × 8,000)','36,000'],
   ['Check at 5,000 hours: 36,000 + (8 × 5,000)','76,000']]},
 {'type':'p','t':'The cost equation is 36,000 + 8 per hour, giving 92,000 at 7,000 hours. That forecast holds only within 5,000–8,000 hours; at 12,000 hours a new fixed cost, such as an extra shift, would appear and the forecast would fail.'},
 {'type':'h','t':'Example 2 — Absorption against variable'},
 {'type':'p','t':'Production 10,000 units, sales 8,000 at 60, variable cost 20 per unit, fixed production cost 200,000 and no opening inventory.'},
 {'type':'calc','title':'Variable costing','lines':[
   ['Revenue = 8,000 × 60','480,000'],['Variable cost of sales = 8,000 × 20','(160,000)'],
   ['Contribution margin','320,000'],['Fixed costs in full','(200,000)'],['Profit','120,000']]},
 {'type':'calc','title':'Absorption costing','lines':[
   ['Unit cost = 20 + (200,000 ÷ 10,000 = 20)','40'],
   ['Cost of sales = 8,000 × 40','(320,000)'],['Profit = 480,000 − 320,000','160,000']]},
 {'type':'note','t':'The 40,000 difference is 2,000 units in inventory × 20 fixed cost per unit. Neither figure is wrong: absorption held fixed cost in inventory. If those units sell next month with no production, the difference reverses.'},
 {'type':'h','t':'Example 3 — Joint products'},
 {'type':'p','t':'Joint cost of 100,000 produced 2,000 kg of A and 1,000 kg of B. Split-off prices are 30 for A and 40 for B, with further costs of 10,000 for A and 5,000 for B.'},
 {'type':'table','title':'Allocation by net realisable value','head':['Product','Revenue','Further cost','Net value','Share','Allocated cost'],'rows':[
   ['A','60,000','10,000','50,000','55.6%','55,556'],
   ['B','40,000','5,000','35,000','38.9%','38,889'],
   ['Total','100,000','15,000','85,000','100%','100,000']]},
 {'type':'p','t':'For the further processing decision the joint cost is sunk: a 55,000 offer for A against a 60,000 market price and a 10,000 further cost is decided on 55,000 − 60,000, a 5,000 loss against selling at split-off, not on the 55,556 allocation.'},
]
e5 = [
 {'type':'h','t':'Memory points'},
 {'type':'ul','items':['Variable cost is constant per unit, fixed cost falls per unit.','The relevant range limits every cost forecast.','Variable rate = change in cost ÷ change in activity.','Product cost enters inventory and period cost is expensed.','Under-absorption raises cost of sales and over-absorption lowers it.','Rising inventory makes absorption profit higher.','Equal production and sales give equal profits.','Joint cost is sunk after split-off.']},
 {'type':'h','t':'Common mistakes'},
 {'type':'ul','items':['Treating a fixed cost as variable.','Forecasting outside the relevant range.','Ignoring under- or over-absorption.','Comparing periods across different costing methods.','Including joint cost in a further processing decision.','Allocating joint cost by volume rather than value.','Using a sunk cost in a later decision.','Ignoring opportunity cost between alternatives.']},
]
en['summary'] = [
 {'type':'ul','items':[
   'Costs are classified by nature and by behaviour.',
   'The relevant range is a condition for any valid estimate.',
   'High-low separates fixed and variable from two points; regression is more precise.',
   'Product cost enters inventory and period cost is expensed.',
   'Under-absorption raises cost of sales and over-absorption lowers it.',
   'Rising inventory raises absorption profit and falling inventory lowers it.',
   'Variable costing serves decisions and absorption serves external reports.',
   'Joint cost is allocated by net realisable value and is sunk after split-off.']},
]
en['mcq'] = [
 {'q':'High activity of 8,000 hours costs 100,000 and low activity of 5,000 hours costs 76,000. The variable rate is:',
  'opts':['8 per hour','12 per hour','10 per hour','5 per hour'],'a':0,
  'why':'(100,000 − 76,000) ÷ (8,000 − 5,000) = 24,000 ÷ 3,000 = 8, with fixed cost of 36,000.'},
 {'q':'Production 10,000, sales 8,000, variable cost 20 and fixed production cost 200,000. The profit difference between absorption and variable costing is:',
  'opts':['40,000 in favour of absorption','40,000 in favour of variable','nil','200,000'],'a':0,
  'why':'2,000 units in inventory × 20 fixed cost per unit = 40,000, with absorption profit higher because fixed cost was held in inventory.'},
 {'q':'Which is a period cost?',
  'opts':['Direct materials','Direct labour','Selling and administration','Variable production overhead'],'a':2,
  'why':'Product cost covers materials, labour and production overhead; selling and administration is expensed in the period.'},
 {'q':'Under-absorption of overhead means:',
  'opts':['More than actual was applied','Less than actual was applied, raising cost of sales','No application','No effect'],'a':1,
  'why':'Under-absorption means applied is below actual, so the difference is added to cost of sales and reduces profit.'},
 {'q':'A high-low forecast is valid only when:',
  'opts':['Activity is within the relevant range','Cost is entirely fixed','Data are monthly','There is inventory'],'a':0,
  'why':'The equation reflects behaviour within the range it was built on; outside it new fixed costs appear and the forecast fails.'},
 {'q':'When production equals sales, absorption and variable profit:',
  'opts':['Differ by fixed cost','Are equal','Are higher under variable','Are negative'],'a':1,
  'why':'Inventory does not change, so no fixed cost is held or released, and the two profits are equal.'},
 {'q':'Joint cost allocation is best based on:',
  'opts':['Units produced','Net realisable value','Labour hours','Standard cost'],'a':1,
  'why':'Net realisable value reflects each product’s economic benefit, unlike volume which loads a cheap product with cost it does not deserve.'},
 {'q':'A further processing decision after split-off is based on:',
  'opts':['The allocated joint cost','Incremental revenue against incremental cost','Total product cost','Market price alone'],'a':1,
  'why':'Joint cost is sunk at that point, so only the incremental revenue and incremental cost are relevant.'},
]
en['essay'] = [
 {'q':'Explain cost behaviour and the relevant range, and how high-low separates fixed from variable cost.',
  'a':['Variable cost changes in total and is constant per unit, fixed cost is constant in total and falls per unit, mixed cost contains both, and step fixed cost jumps at activity thresholds.',
      'The relevant range is the activity band within which fixed cost stays fixed; outside it cost changes and any forecast from the old equation fails.',
      'High-low: variable rate = change in cost ÷ change in activity, then fixed = total − (rate × activity). It is simple but depends on two points and is sensitive to outliers.']},
 {'q':'Using example 2, compute profit under both methods and explain the difference.',
  'a':['Variable costing: revenue 480,000 − variable 160,000 = contribution 320,000 − fixed 200,000 = profit 120,000.',
      'Absorption: unit cost 40 (20 variable + 20 fixed), cost of sales 320,000, profit 160,000.',
      'The 40,000 difference is 2,000 units × 20 fixed cost: absorption held part of the fixed cost in inventory. If those units sell later with no production, the difference reverses.']},
 {'q':'Explain joint cost allocation and why it is excluded from the further processing decision.',
  'a':['Joint cost is allocated by net realisable value or market value at split-off, because economic benefit is the fair basis.',
      'In the example 55,556 went to A and 38,889 to B, in proportion to net values of 50,000 and 35,000.',
      'The further processing decision excludes joint cost because it is sunk, and compares incremental revenue with incremental cost only.']},
]
en['formulas'] = [
 {'n':'Variable rate','f':'(Cost at high − cost at low) ÷ (high activity − low activity)','note':'High-low method'},
 {'n':'Fixed cost','f':'Total cost − (variable rate × activity)','note':'At any point in the range'},
 {'n':'Cost equation','f':'Total cost = fixed + (variable rate × activity)','note':'Valid within the relevant range'},
 {'n':'Absorption unit cost','f':'Variable unit cost + (fixed production cost ÷ production)','note':'Charged to inventory'},
 {'n':'Contribution margin','f':'Sales − variable costs','note':'Variable costing basis'},
 {'n':'Profit difference','f':'Change in inventory units × fixed cost per unit','note':'Rising inventory favours absorption'},
 {'n':'Net realisable value','f':'Market value − further costs after split-off','note':'Joint cost allocation basis'},
]

data = {
 'slug':'p1-12',
 'crumb_ar':'الجزء الأول · القسم د · الموضوع ١٢',
 'crumb_en':'Part 1 · Section D · Topic 12',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p1-12.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
