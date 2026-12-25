# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'الاعتراف والقياس والتقييم'
ar['sub'] = 'الجزء الأول · القسم أ — متى يُعترف بالبند، وبأي مبلغ يُقاس، وكيف يتحول ذلك إلى رقم في القوائم، مع مثال رقمي كامل للإيراد والضمان والسند والمخزون.'

ar['tree'] = [
 {'t':'الاعتراف (هل يدخل القوائم؟)','kids':[
   'احتمال تحقق منفعة اقتصادية','موثوقية القياس','انتقال السيطرة في الإيراد','الالتزام الحالي الناشئ عن حدث سابق']},
 {'t':'القياس (بأي مبلغ؟)','kids':[
   'التكلفة التاريخية','القيمة العادلة','القيمة القابلة للاسترداد','صافي القيمة القابلة للتحقق','القيمة الحالية']},
 {'t':'قياس الأصول','kids':[
   'المخزون: التكلفة أو صافي القيمة القابلة للتحقق أيهما أقل',
   'الأصول الثابتة: التكلفة ناقص الإهلاك أو إعادة التقييم',
   'الأصول غير الملموسة: التطوير يُرسمل بشرط',
   'انخفاض القيمة: مقارنة القيمة الدفترية بالقيمة القابلة للاسترداد']},
 {'t':'قياس الالتزامات','kids':[
   'المخصصات: أفضل تقدير للمبلغ المطلوب',
   'السندات: بالتكلفة المطفأة بخصم أو علاوة',
   'عقود الإيراد: التزام أداء غير محقق',
   'الإيجار: القيمة الحالية لمدفوعات الإيجار']},
 {'t':'حقوق الملكية','kids':[
   'الإصدار بعلاوة','الأسهم الخزينة تُخصم ولا تُعترف بربح',
   'التوزيعات عند الإعلان','توزيعات الأسهم لا تُغيّر إجمالي حقوق الملكية']},
 {'t':'الإيراد: نموذج الخطوات الخمس','kids':[
   'تحديد العقد','تحديد التزامات الأداء','تحديد سعر المعاملة',
   'تخصيص السعر على التزامات الأداء','الاعتراف عند الوفاء']},
]

s1 = [
 {'type':'p','t':'هذا الموضوع يجيب عن سؤالين يسبقان كل رقم في القوائم: هل يدخل البند القوائم أصلًا (الاعتراف)، وبأي مبلغ يدخلها (القياس). الخطأ في أحدهما يُفسد القوائم كلها، ولو كان الحساب بعدها صحيحًا.'},
 {'type':'p','t':'قاعدة الاعتراف الأساسية في الإطار المفاهيمي أن البند يُعترف به عند احتمال تحقق منفعة اقتصادية مستقبلية، وأن يكون قياسه موثوقًا. الأصل مورد يسيطر عليه المشروع ومن المتوقع أن يعطي منافع، والالتزام التزام حالي ناشئ عن حدث سابق يُتوقع أن يُسدَّد. والمقصود بالسيطرة هو القدرة على توجيه استخدام الأصل ومنع الآخرين منه، لا مجرد الملكية القانونية.'},
 {'type':'p','t':'أما القياس فهو اختيار أساس يناسب البند: التكلفة التاريخية للأصول التي تُستخدم في التشغيل، والقيمة العادلة للأدوات المالية والأصول الاستثمارية، وصافي القيمة القابلة للتحقق للمخزون، والقيمة الحالية للالتزامات طويلة الأجل. الاختيار ليس حرًا: كل معيار يحدد أساسه، والمشروع يفصح عن السياسات التي اختارها عندما يسمح المعيار بالاختيار.'},
 {'type':'note','t':'قاعدة عملية للحل: ابدأ بالبند نفسه. لو كان أصلًا متداولًا فقِسْه بأقل من التكلفة والقيمة القابلة للتحقق. لو كان أصلًا غير متداول فاختبر انخفاض القيمة. لو كان التزامًا فقِسْه بأفضل تقدير أو بالتكلفة المطفأة. ولو كان إيرادًا فاختبر أولًا انتقال السيطرة.'},
]

s2 = [
 {'type':'h','t':'١) قياس الأصول'},
 {'type':'p','t':'المخزون يُقاس بالتكلفة أو صافي القيمة القابلة للتحقق أيهما أقل. التكلفة تشمل الشراء والتحويل والتكاليف اللازمة لإيصال المخزون إلى مكانه وحالته، وتستبعد تكاليف التخزين غير الضرورية والهدر غير الطبيعي. صافي القيمة القابلة للتحقق هو سعر البيع المتوقع ناقص تكاليف الإتمام والبيع. وإذا انخفضت القيمة ثم ارتفعت لاحقًا، يسمح IFRS بعكس الانخفاض بحدود التكلفة الأصلية، بينما يمنع U.S. GAAP العكس بعد تخفيض المخزون.'},
 {'type':'p','t':'الأصول الثابتة تُقاس بالتكلفة ناقص الإهلاك المتراكم، أو بنموذج إعادة التقييم الذي يرفع الأصل إلى قيمته العادلة ويعالج الفرق في الدخل الشامل الآخر. الإهلاك توزيع منهجي للتكلفة ناقص القيمة المتبقية على العمر الإنتاجي، وليس تقييمًا للسوق. والأصل غير الملموس المولَّد داخليًا: البحث يُصرف دائمًا، والتطوير يُرسمل فقط عند استيفاء شروط: الجدوى الفنية، نية الإتمام، القدرة على الاستخدام أو البيع، توليد منافع مستقبلية، توافر الموارد، وقياس التكاليف بموثوقية.'},
 {'type':'p','t':'انخفاض القيمة اختبار مستقل: تُقارن القيمة الدفترية بالقيمة القابلة للاسترداد (الأعلى بين القيمة العادلة ناقص تكاليف البيع والقيمة الاستخدامية). الفرق يُعترف به خسارة في قائمة الدخل. وللشهرة قاعدة خاصة: تُختبر سنويًا، ولا يُعكس انخفاضها أبدًا.'},
 {'type':'h','t':'٢) قياس الالتزامات'},
 {'type':'p','t':'المخصص التزام ذو مبلغ أو توقيت غير محدد، يُعترف به إذا وُجد التزام حالي ناتج عن حدث سابق (الحدث المُوجِب) وكان تدفق المنافع محتملًا ويمكن تقدير المبلغ بموثوقية. يُقاس بأفضل تقدير، ويُخصم إلى قيمته الحالية إذا كان أثر الزمن جوهريًا. أما الالتزام المحتمل فلا يُعترف به، بل يُفصح عنه، لأنه لا يستوفي شرط الاحتمال.'},
 {'type':'p','t':'السندات تُقاس بالتكلفة المطفأة: يُسجل الإصدار بصافي المتحصلات، والفرق بين القيمة الاسمية والمتحصلات (خصم أو علاوة) يُطفأ على عمر السند بطريقة الفائدة الفعلية، فيزيد أو ينقص مصروف الفائدة السنوي. وفي عقود الإيراد يظهر التزام أداء غير محقق عندما يُحصّل النقد قبل الوفاء، ويُطفأ عند تنفيذ الالتزام.'},
 {'type':'h','t':'٣) معاملات حقوق الملكية'},
 {'type':'p','t':'إصدار الأسهم يُسجل بمتحصلات صافية: القيمة الاسمية في رأس المال والزيادة في علاوة الإصدار، وتكاليف الإصدار تُخصم من حقوق الملكية لا تُصرف في قائمة الدخل. الأسهم الخزينة تُخصم من حقوق الملكية بقيمتها، ولا يُعترف بربح أو خسارة عند بيعها؛ الفرق يُعالج داخل حقوق الملكية. التوزيعات النقدية تصبح التزامًا عند الإعلان وتُخصم من الأرباح المحتجزة. وتوزيعات الأسهم (المنحة) لا تغيّر إجمالي حقوق الملكية، لكنها تعيد توزيع الأسهم وتستوجب تعديل ربحية السهم بأثر رجعي.'},
 {'type':'h','t':'٤) الاعتراف بالإيراد: نموذج الخطوات الخمس'},
 {'type':'p','t':'الخطوة الأولى: تحديد العقد مع العميل وشروطه وقابليته للتحصيل. الثانية: تحديد التزامات الأداء، أي كل وعد قابل للفصل بسلعة أو خدمة. الثالثة: تحديد سعر المعاملة، بما يشمل المقابل المتغير (خصومات، حوافز، غرامات تأخير) والمقابل غير النقدي ومكوّن التمويل. الرابعة: تخصيص السعر على التزامات الأداء بنسبة أسعار البيع المستقلة لكل التزام. الخامسة: الاعتراف بالإيراد عند الوفاء بكل التزام، إما في نقطة زمنية أو على مدى فترة.'},
 {'type':'p','t':'متى يُعترف على مدى الفترة؟ إذا كان العميل يتلقى المنفعة ويستهلكها أثناء التنفيذ، أو كان التنفيذ يخلق أصلًا يسيطر عليه العميل، أو كان الأصل ليس له استخدام بديل وللمشروع حق في السداد مقابل الأداء المكتمل. القياس على مدى الفترة بطريقة المدخلات (تكاليف متكبدة) أو المخرجات (وحدات منجزة) بشرط أن تعكس التقدم فعليًا.'},
 {'type':'p','t':'ثلاث نقاط تُسأل كثيرًا: التركيب الذي ليس روتينيًا يُعتبر التزام أداء منفصلًا فيؤجل جزء من الإيراد؛ الضمان الممتد خدمة منفصلة تُؤجل ويُعترف بها على مدة الضمان، بخلاف ضمان الجودة الذي يُعالج كمخصص؛ والمقابل المتغير يُقدّر بأسلوب القيمة المتوقعة أو المبلغ الأكثر احتمالًا، ويُقيد بحد يمنع عكس الإيراد لاحقًا.'},
 {'type':'h','t':'٥) قياس الدخل'},
 {'type':'p','t':'الدخل هو الفرق بين حقوق الملكية في نهاية الفترة وبدايتها بعد استبعاد معاملات المالكين (إصدار أسهم وتوزيعات). لذلك تُقاس نتيجة الفترة بمقابلة الإيرادات المعترف بها بالمصروفات المرتبطة بها، لا بمقابلة النقد المتحصل بالنقد المدفوع. والتغيرات التي لا تمر بقائمة الدخل تُعرض في الدخل الشامل الآخر، وهو ما يفسر الفرق بين صافي الربح وإجمالي الدخل الشامل.'},
 {'type':'h','t':'٦) الفروق الجوهرية بين IFRS وU.S. GAAP في القياس'},
 {'type':'table','title':'فروق قياس تُسأل في الامتحان','head':['البند','IFRS','U.S. GAAP'],'rows':[
   ['عكس انخفاض قيمة المخزون','مسموح بحدود التكلفة','ممنوع'],
   ['إعادة تقييم الأصول الثابتة','مسموح','ممنوع'],
   ['تكاليف التطوير','تُرسمل بشروط','تُصرف عادةً'],
   ['عكس انخفاض قيمة الأصول غير الشهرة','مسموح بشروط','ممنوع'],
   ['قياس المخصصات','أفضل تقدير مع خصم','أفضل تقدير مع خصم']]},
]

s3 = [
 {'type':'h','t':'ما يجب الإفصاح عنه'},
 {'type':'p','t':'لكل بند مقياسه وسياسيته: أساس قياس المخزون وطريقة تكلفته، أعمار الإهلاك وطرقه والقيم المتبقية، حركة الأصول الثابتة والأصول غير الملموسة، مخصص انخفاض القيمة وعكسه، تفصيل المخصصات وحركتها، شروط السندات وأسعار الفائدة، وسياسة الاعتراف بالإيراد وتفصيل الإيراد حسب النوع والتوقيت، وأرصدة عقود العملاء (أصول والتزامات العقد).'},
 {'type':'h','t':'كيف يستخدمه المحاسب الإداري'},
 {'type':'p','t':'أولًا: يفصل بين ما يغيّر النقد وما يغيّر التقدير. كثير من قرارات الإدارة تتحسن بتغيير تقدير (عمر إهلاك أطول، مخصص أقل) دون تحسن حقيقي في التشغيل، وهنا يظهر دور المحاسب في كشف أثر التقديرات على الربح. ثانيًا: يبني خطط الربح على سياسات ثابتة حتى تكون المقارنة بين السنوات ذات معنى. ثالثًا: يراقب تركّز الإيراد وأرصدة عقود العملاء لأنها مؤشر على جودة الربح. رابعًا: يتحقق من الالتزام بالعهود المالية المبنية على أرقام القوائم، لأن أي تغيير في سياسة قياس قد يخرق العهد دون تغير في الاقتصاد.'},
 {'type':'h','t':'أخطاء في العرض'},
 {'type':'p','t':'خلط خسارة انخفاض القيمة مع تغيير التقدير، وإظهار عكس انخفاض المخزون كإيراد مستقل بدل تخفيض في تكلفة المبيعات، وتصنيف تكاليف الإصدار كمصروف، وإظهار التوزيعات كبند في قائمة الدخل. كل هذه أخطاء عرض تُفسد التحليل حتى لو كان الرقم النهائي صحيحًا.'},
]

s4 = [
 {'type':'p','t':'شركة «النماء» باعت آلة بسعر ١٢٠,٠٠٠ مع تركيب غير روتيني وضمان ممتد سنتين. أسعار البيع المستقلة: الآلة ١١٠,٠٠٠، التركيب ١٥,٠٠٠، الضمان الممتد ٢٥,٠٠٠. تكلفة الآلة ٨٠,٠٠٠. ولدى الشركة مبيعات أخرى ٤٠٠,٠٠٠ تكلفتها ٢٦٠,٠٠٠. مخزون بتكلفة ٦٠,٠٠٠ وصافي قيمته القابلة للتحقق ٥٢,٠٠٠. أصدرت سندات بقيمة اسمية ١,٠٠٠,٠٠٠ بمتحصلات ٩٦٠,٠٠٠ (خصم ٤٠,٠٠٠) لعمر ٥ سنوات وقسيمة ٥٪. آلة أخرى تكلفتها ٣٠٠,٠٠٠ وقيمتها المتبقية ٢٠,٠٠٠ وعمرها ١٠ سنوات.'},
 {'type':'h','t':'الخطوة ١ — تخصيص سعر المعاملة'},
 {'type':'calc','title':'إجمالي الأسعار المستقلة = ١١٠,٠٠٠ + ١٥,٠٠٠ + ٢٥,٠٠٠ = ١٥٠,٠٠٠','lines':[
   ['الآلة: ١٢٠,٠٠٠ × (١١٠,٠٠٠ ÷ ١٥٠,٠٠٠)','٨٨,٠٠٠'],
   ['التركيب: ١٢٠,٠٠٠ × (١٥,٠٠٠ ÷ ١٥٠,٠٠٠)','١٢,٠٠٠'],
   ['الضمان الممتد: ١٢٠,٠٠٠ × (٢٥,٠٠٠ ÷ ١٥٠,٠٠٠)','٢٠,٠٠٠'],
   ['الإجمالي','١٢٠,٠٠٠']]},
 {'type':'p','t':'الآلة والتركيب يتحققان هذه السنة (التسليم وإتمام التركيب)، والضمان يُعترف به على سنتين: ١٠,٠٠٠ كل سنة. إذن الإيراد المعترف به هذه السنة = ٨٨,٠٠٠ + ١٢,٠٠٠ + ١٠,٠٠٠ = ١١٠,٠٠٠، ويتبقى ١٠,٠٠٠ التزام عقد مؤجل.'},
 {'type':'table','title':'قيود البيع والتحصيل','head':['الحساب','مدين','دائن'],'rows':[
   ['النقدية','١٢٠,٠٠٠','—'],
   ['إيراد بيع آلة','—','٨٨,٠٠٠'],
   ['إيراد تركيب','—','١٢,٠٠٠'],
   ['التزام ضمان ممتد (مؤجل)','—','٢٠,٠٠٠'],
   ['تكلفة المبيعات','٨٠,٠٠٠','—'],
   ['المخزون','—','٨٠,٠٠٠']]},
 {'type':'p','t':'ثم قيد الاعتراف بجزء الضمان عن السنة الأولى: مدين التزام ضمان ممتد ١٠,٠٠٠، دائن إيراد ضمان ١٠,٠٠٠.'},
 {'type':'h','t':'الخطوة ٢ — انخفاض قيمة المخزون'},
 {'type':'p','t':'التكلفة ٦٠,٠٠٠ وصافي القيمة القابلة للتحقق ٥٢,٠٠٠، فتُعترف خسارة ٨,٠٠٠: مدين خسارة انخفاض قيمة المخزون ٨,٠٠٠، دائن مخصص انخفاض المخزون ٨,٠٠٠. ويُعرض المخزون في الميزانية بـ٥٢,٠٠٠.'},
 {'type':'h','t':'الخطوة ٣ — إطفاء خصم السندات'},
 {'type':'calc','title':'القسيمة النقدية = ١,٠٠٠,٠٠٠ × ٥٪ = ٥٠,٠٠٠','lines':[
   ['إطفاء الخصم بالقسط الثابت = ٤٠,٠٠٠ ÷ ٥','٨,٠٠٠'],
   ['مصروف الفائدة للسنة = ٥٠,٠٠٠ + ٨,٠٠٠','٥٨,٠٠٠'],
   ['القيمة الدفترية للسند آخر السنة = ٩٦٠,٠٠٠ + ٨,٠٠٠','٩٦٨,٠٠٠']]},
 {'type':'p','t':'القيد: مدين مصروف فائدة ٥٨,٠٠٠، دائن نقد ٥٠,٠٠٠، دائن خصم سندات ٨,٠٠٠. لاحظ أن الخصم يُخفّض قيمة الالتزام في الميزانية ولا يُعرض كأصل.'},
 {'type':'h','t':'الخطوة ٤ — إهلاك الآلة الثانية'},
 {'type':'calc','title':'الإهلاك السنوي = (٣٠٠,٠٠٠ − ٢٠,٠٠٠) ÷ ١٠','lines':[['القيمة القابلة للإهلاك','٢٨٠,٠٠٠'],['الإهلاك السنوي','٢٨,٠٠٠']]},
 {'type':'h','t':'الخطوة ٥ — قائمة الدخل الناتجة'},
 {'type':'table','head':['البند','المبلغ'],'rows':[
   ['إيراد الآلة والتركيب والضمان','١١٠,٠٠٠'],
   ['مبيعات أخرى','٤٠٠,٠٠٠'],
   ['إجمالي الإيرادات','٥١٠,٠٠٠'],
   ['تكلفة المبيعات (٨٠,٠٠٠ + ٢٦٠,٠٠٠)','(٣٤٠,٠٠٠)'],
   ['الربح الإجمالي','١٧٠,٠٠٠'],
   ['إهلاك','(٢٨,٠٠٠)'],
   ['خسارة انخفاض قيمة مخزون','(٨,٠٠٠)'],
   ['الربح التشغيلي','١٣٤,٠٠٠'],
   ['مصروف الفائدة','(٥٨,٠٠٠)'],
   ['الربح قبل الضريبة','٧٦,٠٠٠'],
   ['ضريبة ٢٠٪','(١٥,٢٠٠)'],
   ['صافي الربح','٦٠,٨٠٠']]},
 {'type':'note','t':'لاحظ ما لم يظهر في قائمة الدخل: من الـ٢٠,٠٠٠ كلها لم يُعترف إلا بـ١٠,٠٠٠ هذه السنة والباقي التزام. ولو سجلت الشركة الـ١٢٠,٠٠٠ كلها إيرادًا لكان الربح ٧٠,٨٠٠ — فرق ١٠,٠٠٠ ينتقل إلى السنة القادمة. هذا هو جوهر سؤال الاعتراف مقابل التحصيل.'},
]

s5 = [
 {'type':'h','t':'نقاط للحفظ'},
 {'type':'ul','items':[
   'الاعتراف = احتمال منفعة + قياس موثوق؛ الالتزام = التزام حالي ناشئ عن حدث سابق.',
   'المخزون: الأقل بين التكلفة وصافي القيمة القابلة للتحقق.',
   'انخفاض قيمة المخزون يُعكس في IFRS ولا يُعكس في U.S. GAAP.',
   'الشهرة تُختبر سنويًا ولا يُعكس انخفاضها أبدًا.',
   'البحث يُصرف دائمًا، والتطوير يُرسمل بشروط.',
   'الخصم على السندات يزيد مصروف الفائدة ويُطفأ على عمر السند.',
   'تكاليف إصدار الأسهم تُخصم من حقوق الملكية لا تُصرف.',
   'الأسهم الخزينة لا تُنتج ربحًا أو خسارة.',
   'الإيراد يُخصّص بنسبة أسعار البيع المستقلة لا بنسبة التكلفة.',
   'الضمان الممتد إيراد مؤجل يُعترف به على مدة الضمان.']},
 {'type':'h','t':'أخطاء شائعة'},
 {'type':'ul','items':[
   'الاعتراف بكامل سعر البيع عند التحصيل مع وجود التزام أداء مؤجل.',
   'قياس المخزون بالتكلفة مع أن صافي القيمة أقل.',
   'معالجة خصم السندات كأصل أو كخسارة فورية.',
   'خصم تكاليف إصدار الأسهم كمصروف في قائمة الدخل.',
   'إثبات ربح عند بيع أسهم خزينة.',
   'رسملة كل تكاليف التطوير دون اختبار الشروط.',
   'الخلط بين القيمة العادلة والقيمة الاستخدامية في اختبار الانخفاض.',
   'اعتبار تغيير العمر الإنتاجي تصحيح خطأ بأثر رجعي.']},
]

s6 = [
 {'type':'h','t':'أسئلة اختيار من متعدد'},
 {'type':'p','t':'اختر إجابة واحدة. الإجابة والتفسير يظهران عند فتح السؤال.'},
]

ar['mcq'] = [
 {'q':'بيع بسعر ١٢٠,٠٠٠ مع آلة وتركيب وضمان أسعارها المستقلة ١١٠,٠٠٠ و١٥,٠٠٠ و٢٥,٠٠٠. ما المبلغ المخصص للآلة؟',
  'opts':['٨٨,٠٠٠','٩٦,٠٠٠','١١٠,٠٠٠','٨٠,٠٠٠'],'a':0,
  'why':'إجمالي الأسعار المستقلة ١٥٠,٠٠٠، ونسبة الآلة ١١٠ ÷ ١٥٠، فيكون ١٢٠,٠٠٠ × (١١٠ ÷ ١٥٠) = ٨٨,٠٠٠. التخصيص بنسبة التكلفة أو بالسعر الإجمالي خطأ.'},
 {'q':'من بيع الضمان الممتد ٢٠,٠٠٠ لسنتين، كم يُعترف به إيرادًا في السنة الأولى؟',
  'opts':['٢٠,٠٠٠','١٠,٠٠٠','صفر','١٢,٠٠٠'],'a':1,
  'why':'الضمان الممتد التزام أداء يُنفذ على مدى سنتين، فيُعترف بـ١٠,٠٠٠ كل سنة. الاعتراف الكامل عند البيع يخالف الوفاء بالالتزام على مدى الفترة.'},
 {'q':'مخزون تكلفته ٦٠,٠٠٠ وصافي قيمته القابلة للتحقق ٥٢,٠٠٠. ما المعالجة الصحيحة؟',
  'opts':['يُعرض بالتكلفة ويُفصح عن الفرق','يُعرض بـ٥٢,٠٠٠ وتُعترف خسارة ٨,٠٠٠','يُعرض بـ٦٠,٠٠٠ ويُعترف إيراد مؤجل','يُعاد تقييمه بالقيمة العادلة'],'a':1,
  'why':'المخزون يُقاس بالأقل بين التكلفة وصافي القيمة القابلة للتحقق، فالفرق ٨,٠٠٠ خسارة في قائمة الدخل ويُعرض المخزون بـ٥٢,٠٠٠.'},
 {'q':'سندات اسمية ١,٠٠٠,٠٠٠ صدرت بـ٩٦٠,٠٠٠ لعمر ٥ سنوات وقسيمة ٥٪. ما مصروف الفائدة للسنة الأولى بإطفاء القسط الثابت؟',
  'opts':['٥٠,٠٠٠','٥٨,٠٠٠','٤٢,٠٠٠','٤٠,٠٠٠'],'a':1,
  'why':'القسيمة ٥٠,٠٠٠ + إطفاء الخصم ٨,٠٠٠ = ٥٨,٠٠٠. إغفال الإطفاء يعطي ٥٠,٠٠٠ وهو الخطأ الشائع.'},
 {'q':'آلة تكلفتها ٣٠٠,٠٠٠ وقيمتها المتبقية ٢٠,٠٠٠ وعمرها ١٠ سنوات. الإهلاك السنوي بالقسط الثابت:',
  'opts':['٣٠,٠٠٠','٢٨,٠٠٠','٣٢,٠٠٠','٢٠,٠٠٠'],'a':1,
  'why':'(٣٠٠,٠٠٠ − ٢٠,٠٠٠) ÷ ١٠ = ٢٨,٠٠٠. إهمال القيمة المتبقية يعطي ٣٠,٠٠٠ وهو خطأ.'},
 {'q':'أي مما يلي يُعالج داخل حقوق الملكية ولا يمر بقائمة الدخل؟',
  'opts':['ربح بيع آلة','بيع أسهم خزينة بفرق عن تكلفتها','خسارة انخفاض قيمة شهرة','مصروف فائدة'],'a':1,
  'why':'الأسهم الخزينة معاملة مع المالكين، والفرق عند بيعها يُسجل في حقوق الملكية ولا يُعترف بربح أو خسارة. الباقي يمر بقائمة الدخل.'},
 {'q':'عكس انخفاض قيمة المخزون بعد ارتفاع صافي القيمة القابلة للتحقق:',
  'opts':['مسموح في IFRS وU.S. GAAP','مسموح في IFRS وممنوع في U.S. GAAP','ممنوع في الاثنين','مسموح في U.S. GAAP فقط'],'a':1,
  'why':'IFRS يسمح بالعكس بحدود التكلفة الأصلية، بينما U.S. GAAP يمنع عكس انخفاض قيمة المخزون بعد تخفيضه.'},
 {'q':'عقد بيع يتضمن تركيبًا غير روتيني. متى يُعترف بإيراد الآلة؟',
  'opts':['عند الشحن','عند التحصيل','بعد إتمام التركيب','عند توقيع العقد'],'a':2,
  'why':'التركيب غير الروتيني التزام أداء منفصل ولا تنتقل السيطرة على الآلة قبل إتمامه، فيُؤجل الإيراد إلى ما بعد التركيب.'},
]

ar['essay'] = [
 {'q':'اشرح متى يُعترف بالإيراد في عقد يتضمن آلة وتركيبًا وضمانًا ممتدًا، وكيف يُخصّص سعر المعاملة.',
  'a':['يُحدد العقد أولًا ثم تُحدد التزامات الأداء القابلة للفصل: الآلة، والتركيب غير الروتيني، والضمان الممتد. كل واحد وعد منفصل لأنه يمنح العميل منفعة مستقلة.',
      'يُحدد سعر المعاملة ١٢٠,٠٠٠ ثم يُخصّص بنسبة أسعار البيع المستقلة (١١٠,٠٠٠ و١٥,٠٠٠ و٢٥,٠٠٠) فيكون نصيب الآلة ٨٨,٠٠٠ والتركيب ١٢,٠٠٠ والضمان ٢٠,٠٠٠.',
      'يُعترف بإيراد الآلة عند انتقال السيطرة، والتركيب عند إتمامه، والضمان على مدى السنتين بـ١٠,٠٠٠ سنويًا. النتيجة أن ١٠,٠٠٠ فقط تُؤجل، لا ٢٠,٠٠٠، لأن جزءًا من الضمان يخص السنة الأولى.']},
 {'q':'باستخدام مثال النماء، احسب صافي الربح ثم بيّن أثر الاعتراف الكامل بالإيراد عند التحصيل على الربح.',
  'a':['الإيرادات ٥١٠,٠٠٠ وتكلفة المبيعات ٣٤٠,٠٠٠ فيكون الربح الإجمالي ١٧٠,٠٠٠. تُخصم الإهلاك ٢٨,٠٠٠ وخسارة المخزون ٨,٠٠٠ فيكون الربح التشغيلي ١٣٤,٠٠٠. تُخصم الفائدة ٥٨,٠٠٠ (تشمل إطفاء خصم ٨,٠٠٠) فيكون الربح قبل الضريبة ٧٦,٠٠٠، وبضريبة ٢٠٪ يصبح صافي الربح ٦٠,٨٠٠.',
      'لو اعترفت الشركة بكامل ١٢٠,٠٠٠ إيرادًا لارتفع صافي الربح إلى ٧٠,٨٠٠، أي بزيادة ١٠,٠٠٠ تُخصم من ربح السنة القادمة، وهي مبالغة في نتيجة الفترة الحالية وليست خطأ حسابيًا فقط.',
      'الخلاصة أن سياسة الاعتراف تغيّر توقيت الربح لا مجموعه على عمر العقد، لكنها تغيّر تقييم الأداء السنوي وتوزيع الأرباح والعهود المالية.']},
 {'q':'قارن معالجة انخفاض قيمة المخزون والأصول الثابتة بين IFRS وU.S. GAAP، وبيّن أثر الفرق على تحليل الأداء.',
  'a':['المخزون: IFRS يسمح بعكس الانخفاض بحدود التكلفة الأصلية عند ارتفاع صافي القيمة القابلة للتحقق، بينما U.S. GAAP يمنع العكس بعد التخفيض.',
      'الأصول الثابتة: IFRS يسمح بإعادة التقييم ويسمح بعكس انخفاض القيمة بشروط، بينما U.S. GAAP يمنع إعادة التقييم ويقصر العكس على الأصول غير الشهرة. وفي الاثنين لا يُعكس انخفاض الشهرة.',
      'أثر التحليل: شركة IFRS قد تعرض أرباحًا أعلى في سنوات التعافي بسبب العكس، وشركة U.S. GAAP لا. لذلك يجب تعديل الأرقام قبل المقارنة، وقراءة حركة المخصصات في الإيضاحات لأنها تكشف أثر التقديرات على الربح.']},
]

ar['summary'] = [
 {'type':'ul','items':[
   'الاعتراف يسبق القياس: أولًا هل يدخل البند القوائم، ثم بأي مبلغ.',
   'المخزون بالأقل من التكلفة وصافي القيمة القابلة للتحقق، والعكس مسموح في IFRS فقط.',
   'انخفاض قيمة الأصول غير المتداولة يُختبر بمقارنة القيمة الدفترية بالقيمة القابلة للاسترداد.',
   'المخصص يُعترف به عند وجود حدث مُوجِب وتقدير موثوق، والالتزام المحتمل يُفصح عنه فقط.',
   'السندات بالتكلفة المطفأة، والخصم يزيد مصروف الفائدة على عمر السند.',
   'حقوق الملكية لا تعترف بأرباح من معاملات المالكين، وتكاليف الإصدار تُخصم منها.',
   'الإيراد يمر بخمس خطوات تبدأ بالعقد وتنتهي بالاعتراف عند الوفاء.',
   'تخصيص سعر المعاملة بأسعار البيع المستقلة هو أساس توقيت الإيراد في العقود المركبة.']},
]

ar['formulas'] = [
 {'n':'صافي القيمة القابلة للتحقق','f':'سعر البيع المتوقع − تكاليف الإتمام والبيع','note':'يُقارن بالتكلفة ويُعترف بالفرق خسارة'},
 {'n':'القيمة القابلة للاسترداد','f':'الأعلى بين القيمة العادلة ناقص تكاليف البيع والقيمة الاستخدامية','note':'أساس اختبار انخفاض القيمة'},
 {'n':'الإهلاك بالقسط الثابت','f':'(التكلفة − القيمة المتبقية) ÷ العمر الإنتاجي','note':'توزيع تكلفة لا تقييم سوق'},
 {'n':'إطفاء خصم السند','f':'الخصم ÷ عمر السند (قسط ثابت) أو بطريقة الفائدة الفعلية','note':'يزيد مصروف الفائدة'},
 {'n':'مصروف الفائدة على سند','f':'القسيمة النقدية + إطفاء الخصم (أو − إطفاء العلاوة)','note':'الفرق بين الفائدة الاسمية والفعلية'},
 {'n':'تخصيص سعر المعاملة','f':'سعر العقد × (سعر البيع المستقل للالتزام ÷ مجموع الأسعار المستقلة)','note':'أساس الاعتراف في العقود المركبة'},
 {'n':'ربحية السهم بعد توزيع أسهم','f':'ربحية السهم السابقة ÷ معامل التوزيع','note':'تُعدّل بأثر رجعي'},
 {'n':'المخصص المخفض','f':'أفضل تقدير ÷ (١ + معدل الخصم)^عدد السنوات','note':'عندما يكون أثر الزمن جوهريًا'},
]

# ---------- English ----------
en = {}
en['title'] = 'Recognition, Measurement and Valuation'
en['sub'] = 'Part 1 · Section A — when an item enters the statements, at what amount, and how that becomes a number in the accounts, with a full worked example for revenue, a warranty, a bond and inventory.'
en['tree'] = [
 {'t':'Recognition (does it enter the statements?)','kids':['Probable future economic benefit','Reliable measurement','Control passes for revenue','Present obligation from a past event']},
 {'t':'Measurement (at what amount?)','kids':['Historical cost','Fair value','Recoverable amount','Net realisable value','Present value']},
 {'t':'Measuring assets','kids':['Inventory: lower of cost and NRV','PPE: cost less depreciation or revaluation','Intangibles: development capitalised when criteria met','Impairment: carrying amount vs recoverable amount']},
 {'t':'Measuring liabilities','kids':['Provisions: best estimate','Bonds: amortised cost with discount or premium','Revenue contracts: deferred performance obligation','Leases: present value of payments']},
 {'t':'Equity','kids':['Issue at a premium','Treasury shares deducted, no gain recognised','Dividends when declared','Share dividends do not change total equity']},
 {'t':'Revenue: five steps','kids':['Identify the contract','Identify performance obligations','Determine the transaction price','Allocate the price','Recognise on satisfaction']},
]
e1 = [
 {'type':'p','t':'This topic answers the two questions that come before every number in the statements: does the item belong in the statements at all (recognition), and at what amount (measurement). Get either wrong and the statements are wrong even if the arithmetic is perfect.'},
 {'type':'p','t':'The conceptual framework recognises an item when a future economic benefit is probable and its measurement is reliable. An asset is a resource controlled by the entity from which benefits are expected; a liability is a present obligation arising from a past event. Control, not legal ownership, is the test.'},
 {'type':'p','t':'Measurement then picks the basis that fits the item: historical cost for operating assets, fair value for financial instruments and investment property, net realisable value for inventory, present value for long-term liabilities. The choice is not free: each standard sets its basis, and where a choice exists the policy is disclosed.'},
 {'type':'note','t':'A practical rule: start with the item. A current asset is measured at the lower of cost and realisable value. A non-current asset is tested for impairment. A liability is measured at a best estimate or at amortised cost. Revenue waits for control to pass.'},
]
e2 = [
 {'type':'h','t':'1) Measuring assets'},
 {'type':'p','t':'Inventory is the lower of cost and net realisable value. Cost includes purchase, conversion and the costs of bringing inventory to its present location and condition, and excludes unnecessary storage and abnormal waste. NRV is expected selling price less costs of completion and sale. IFRS allows a reversal of a write-down up to original cost; U.S. GAAP prohibits it.'},
 {'type':'p','t':'PPE is cost less accumulated depreciation, or a revalued amount with the surplus in OCI. Depreciation allocates cost less residual value over the useful life; it is not a market valuation. Internally generated intangibles: research is always expensed, development is capitalised only when technical feasibility, intention and ability to complete, probable future benefits, available resources and reliable measurement are all present.'},
 {'type':'p','t':'Impairment compares carrying amount with recoverable amount, the higher of fair value less costs of disposal and value in use. Goodwill is tested annually and its impairment is never reversed.'},
 {'type':'h','t':'2) Measuring liabilities'},
 {'type':'p','t':'A provision is a liability of uncertain timing or amount, recognised when a present obligation from a past event is probable and can be estimated reliably. It is measured at the best estimate, discounted when the time value is material. A contingent liability is not recognised, only disclosed.'},
 {'type':'p','t':'Bonds are measured at amortised cost: proceeds are recorded net, and the discount or premium is amortised over the life so that interest expense reflects the effective rate. In revenue contracts, cash received before performance creates a contract liability that is released as the obligation is met.'},
 {'type':'h','t':'3) Equity transactions'},
 {'type':'p','t':'Shares are recorded at net proceeds: nominal amount in share capital and the excess in share premium; issue costs are deducted from equity, not expensed. Treasury shares are deducted from equity, and no gain or loss is recognised on their resale. Cash dividends become a liability when declared. Share dividends do not change total equity but require retrospective restatement of EPS.'},
 {'type':'h','t':'4) Revenue recognition: five steps'},
 {'type':'p','t':'Identify the contract; identify the performance obligations, each distinct promise; determine the transaction price including variable consideration and financing components; allocate that price in proportion to standalone selling prices; recognise revenue when each obligation is satisfied, at a point in time or over time.'},
 {'type':'p','t':'Revenue is recognised over time when the customer receives and consumes the benefit as the entity performs, when performance creates an asset the customer controls, or when the asset has no alternative use and the entity has a right to payment for performance to date. Progress is measured by input or output methods that faithfully depict completion.'},
 {'type':'p','t':'Three points repeat in exams: a non-routine installation is a separate obligation that defers revenue; an extended warranty is a separate service recognised over the warranty period, unlike an assurance warranty which is a provision; variable consideration is estimated and constrained so that revenue is not reversed later.'},
 {'type':'h','t':'5) Measuring income'},
 {'type':'p','t':'Income is the change in equity during a period excluding transactions with owners. It is measured by matching recognised revenue with the expenses incurred to earn it, not by matching cash in with cash out. Items that bypass profit or loss go to OCI, which explains the gap between profit and total comprehensive income.'},
 {'type':'h','t':'6) IFRS and U.S. GAAP measurement differences'},
 {'type':'table','title':'Measurement differences tested in exams','head':['Item','IFRS','U.S. GAAP'],'rows':[
   ['Reversal of inventory write-down','Allowed up to original cost','Prohibited'],
   ['Revaluation of PPE','Permitted','Prohibited'],
   ['Development costs','Capitalised when criteria met','Usually expensed'],
   ['Impairment reversal other than goodwill','Allowed with conditions','Prohibited'],
   ['Provisions','Best estimate, discounted','Best estimate, discounted']]},
]
e3 = [
 {'type':'h','t':'What is disclosed'},
 {'type':'p','t':'Every measurement carries a policy: inventory basis and cost formula, depreciation lives, methods and residual values, movements in PPE and intangibles, impairment and reversals, provisions and their movement, bond terms and rates, revenue policy split by type and timing, and contract asset and liability balances.'},
 {'type':'h','t':'How a management accountant uses it'},
 {'type':'p','t':'First, separate what changes cash from what changes an estimate. Many apparent improvements come from a longer life or a smaller provision, and the accountant’s job is to expose the effect of estimates on profit. Second, build profit plans on stable policies so years are comparable. Third, watch revenue concentration and contract balances as signals of earnings quality. Fourth, check financial covenants, because a change in measurement policy can breach one without any change in economics.'},
 {'type':'h','t':'Presentation errors'},
 {'type':'p','t':'Mixing an impairment loss with a change in estimate, showing an inventory reversal as separate revenue instead of a reduction of cost of sales, expensing share issue costs, and showing dividends as an expense. Each distorts analysis even when the closing figure looks right.'},
]
e4 = [
 {'type':'p','t':'Al-Namaa sold a machine for 120,000 with a non-routine installation and a two-year extended warranty. Standalone prices: machine 110,000, installation 15,000, warranty 25,000. Machine cost 80,000. Other sales were 400,000 at a cost of 260,000. Inventory costing 60,000 has an NRV of 52,000. Bonds of 1,000,000 nominal were issued for 960,000 (discount 40,000) over five years at a 5% coupon. A second machine cost 300,000 with a 20,000 residual value and a ten-year life.'},
 {'type':'h','t':'Step 1 — Allocate the transaction price'},
 {'type':'calc','title':'Total standalone price = 110,000 + 15,000 + 25,000 = 150,000','lines':[
   ['Machine: 120,000 × (110,000 ÷ 150,000)','88,000'],
   ['Installation: 120,000 × (15,000 ÷ 150,000)','12,000'],
   ['Warranty: 120,000 × (25,000 ÷ 150,000)','20,000'],
   ['Total','120,000']]},
 {'type':'p','t':'Machine and installation are satisfied this year; the warranty is recognised over two years at 10,000 a year. Revenue recognised this year is 88,000 + 12,000 + 10,000 = 110,000, leaving 10,000 as a contract liability.'},
 {'type':'table','title':'Sale and cost entries','head':['Account','Debit','Credit'],'rows':[
   ['Cash','120,000','—'],['Revenue — machine','—','88,000'],['Revenue — installation','—','12,000'],
   ['Contract liability — warranty','—','20,000'],['Cost of sales','80,000','—'],['Inventory','—','80,000']]},
 {'type':'p','t':'Then the first-year warranty entry: debit contract liability 10,000, credit warranty revenue 10,000.'},
 {'type':'h','t':'Step 2 — Inventory write-down'},
 {'type':'p','t':'Cost 60,000 against an NRV of 52,000 gives an 8,000 loss: debit the loss, credit the inventory allowance. Inventory is presented at 52,000.'},
 {'type':'h','t':'Step 3 — Bond discount amortisation'},
 {'type':'calc','title':'Cash coupon = 1,000,000 × 5% = 50,000','lines':[
   ['Straight-line amortisation = 40,000 ÷ 5','8,000'],
   ['Interest expense for the year = 50,000 + 8,000','58,000'],
   ['Carrying amount at year end = 960,000 + 8,000','968,000']]},
 {'type':'p','t':'Entry: debit interest expense 58,000; credit cash 50,000 and the bond discount 8,000. The discount reduces the liability, and is never shown as an asset.'},
 {'type':'h','t':'Step 4 — Depreciation of the second machine'},
 {'type':'calc','title':'Annual depreciation = (300,000 − 20,000) ÷ 10','lines':[['Depreciable amount','280,000'],['Annual depreciation','28,000']]},
 {'type':'h','t':'Step 5 — The resulting income statement'},
 {'type':'table','head':['Line','Amount'],'rows':[
   ['Machine, installation and warranty revenue','110,000'],['Other sales','400,000'],['Total revenue','510,000'],
   ['Cost of sales (80,000 + 260,000)','(340,000)'],['Gross profit','170,000'],
   ['Depreciation','(28,000)'],['Inventory write-down','(8,000)'],['Operating profit','134,000'],
   ['Interest expense','(58,000)'],['Profit before tax','76,000'],['Tax at 20%','(15,200)'],['Net income','60,800']]},
 {'type':'note','t':'Notice what did not appear: of the 20,000 warranty, only 10,000 was recognised this year and the rest stayed a liability. Recognising the full 120,000 would have produced 70,800 of profit — 10,000 too much, taken from next year. That is the recognition-versus-collection question in one line.'},
]
e5 = [
 {'type':'h','t':'Memory points'},
 {'type':'ul','items':['Recognition needs probable benefit and reliable measurement.','Inventory at the lower of cost and NRV; reversal is IFRS-only.','Goodwill is tested annually and never reversed.','Research is expensed; development is capitalised on criteria.','A bond discount increases interest expense over the life.','Share issue costs are deducted from equity.','Treasury shares produce no gain or loss.','Revenue is allocated by standalone selling prices.','An extended warranty is deferred revenue over its term.']},
 {'type':'h','t':'Common mistakes'},
 {'type':'ul','items':['Recognising the full price while an obligation remains.','Measuring inventory at cost when NRV is lower.','Treating a bond discount as an asset or an immediate loss.','Expensing share issue costs.','Recording a gain on treasury share resale.','Capitalising all development spend without the criteria.','Confusing fair value with value in use.','Treating a change in useful life as a prior period error.']},
]
en['summary'] = [
 {'type':'ul','items':[
   'Recognition comes before measurement: does it enter the statements, then at what amount.',
   'Inventory at the lower of cost and NRV, with IFRS-only reversal.',
   'Non-current assets are tested by comparing carrying amount with recoverable amount.',
   'A provision needs a past event and a reliable estimate; a contingent liability is disclosed only.',
   'Bonds sit at amortised cost, and a discount raises interest expense over the life.',
   'Equity never records profit from owner transactions, and issue costs reduce it.',
   'Revenue follows five steps from contract to satisfaction.',
   'Allocation by standalone selling prices drives the timing of revenue in bundled contracts.']},
]
en['mcq'] = [
 {'q':'A sale for 120,000 includes a machine, installation and warranty with standalone prices of 110,000, 15,000 and 25,000. How much is allocated to the machine?',
  'opts':['88,000','96,000','110,000','80,000'],'a':0,
  'why':'Total standalone price is 150,000, so the machine takes 110 ÷ 150 of 120,000 = 88,000. Allocating by cost or by the total price is wrong.'},
 {'q':'Of a 20,000 extended warranty covering two years, how much is revenue in year one?',
  'opts':['20,000','10,000','nil','12,000'],'a':1,
  'why':'The warranty is satisfied over two years, so 10,000 a year. Recognising it all at sale ignores the unfulfilled obligation.'},
 {'q':'Inventory costs 60,000 with an NRV of 52,000. The correct treatment is:',
  'opts':['Carry at cost and disclose the difference','Carry at 52,000 and recognise an 8,000 loss','Carry at 60,000 with deferred revenue','Revalue to fair value'],'a':1,
  'why':'Inventory is the lower of cost and NRV, so the 8,000 difference is a loss in profit or loss and inventory is shown at 52,000.'},
 {'q':'Bonds of 1,000,000 were issued for 960,000 over five years at a 5% coupon. First-year interest expense on a straight-line basis is:',
  'opts':['50,000','58,000','42,000','40,000'],'a':1,
  'why':'The 50,000 coupon plus 8,000 of discount amortisation gives 58,000. Ignoring amortisation gives 50,000, a common error.'},
 {'q':'A machine costs 300,000 with a 20,000 residual value and a ten-year life. Straight-line depreciation is:',
  'opts':['30,000','28,000','32,000','20,000'],'a':1,
  'why':'(300,000 − 20,000) ÷ 10 = 28,000. Ignoring the residual value gives 30,000.'},
 {'q':'Which item is recorded in equity and never in profit or loss?',
  'opts':['Gain on disposal of a machine','Resale of treasury shares at a premium','Goodwill impairment','Interest expense'],'a':1,
  'why':'Treasury share transactions are with owners, so any difference goes to equity. The others pass through profit or loss.'},
]
en['essay'] = [
 {'q':'Explain when revenue is recognised in a contract with a machine, installation and an extended warranty, and how the price is allocated.',
  'a':['Identify the contract, then the distinct performance obligations: machine, non-routine installation and extended warranty, each delivering a separate benefit.',
      'Allocate the 120,000 price by standalone selling prices of 110,000, 15,000 and 25,000, giving 88,000, 12,000 and 20,000.',
      'Recognise the machine when control passes, installation on completion, and the warranty over two years at 10,000 a year, so only 10,000 is deferred at year end.']},
 {'q':'Using the Al-Namaa example, compute net income and show the effect of recognising the full price on collection.',
  'a':['Revenue 510,000 less cost of sales 340,000 gives gross profit of 170,000; depreciation 28,000 and the inventory write-down 8,000 give operating profit of 134,000; interest of 58,000 gives 76,000 before tax and 60,800 after 20% tax.',
      'Recognising the full 120,000 would raise profit to 70,800, borrowing 10,000 from next year.',
      'The total over the contract life is unchanged; what changes is the timing of profit, dividends and covenant tests.']},
]
en['formulas'] = [
 {'n':'Net realisable value','f':'Expected selling price − costs to complete and sell','note':'Compared with cost'},
 {'n':'Recoverable amount','f':'Higher of fair value less costs of disposal and value in use','note':'Impairment test base'},
 {'n':'Straight-line depreciation','f':'(Cost − residual value) ÷ useful life','note':'Allocation, not valuation'},
 {'n':'Bond discount amortisation','f':'Discount ÷ life (straight line) or effective interest method','note':'Increases interest expense'},
 {'n':'Bond interest expense','f':'Cash coupon + discount amortisation (or − premium amortisation)','note':'Nominal vs effective rate'},
 {'n':'Transaction price allocation','f':'Contract price × (standalone price ÷ total standalone prices)','note':'Drives bundled revenue timing'},
 {'n':'Discounted provision','f':'Best estimate ÷ (1 + discount rate)^n','note':'When the time value is material'},
]

data = {
 'slug':'p1-02',
 'crumb_ar':'الجزء الأول · القسم أ · الموضوع ٢',
 'crumb_en':'Part 1 · Section A · Topic 2',
 'chips':[('الفكرة ببساطة','The idea'),('التفاصيل','Detail'),('الإفصاح والتطبيق','Disclosure'),('مثال رقمي','Worked example'),('حفظ وأخطاء','Memory'),('ملخص','Summary'),('المعادلات','Formulas'),('أسئلة','Questions')],
 'sections':[
  {'h_ar':'١) الفكرة ببساطة','h_en':'1) The idea in plain words','ar':s1,'en':e1},
  {'h_ar':'٢) التفاصيل بند بند','h_en':'2) Detail by detail','ar':s2,'en':e2},
  {'h_ar':'٣) الإفصاح والعرض والتطبيق الإداري','h_en':'3) Disclosure, presentation and management use','ar':s3,'en':e3},
  {'h_ar':'٤) مثال رقمي موسّع بالقيود','h_en':'4) Full worked example with entries','ar':s4,'en':e4},
  {'h_ar':'٥) نقاط للحفظ وأخطاء شائعة','h_en':'5) Memory points and common mistakes','ar':s5,'en':e5},
  {'h_ar':'٦) ملخص الفصل','h_en':'6) Chapter summary','ar':ar['summary'],'en':en['summary']},
  {'h_ar':'٧) المعادلات والقوانين','h_en':'7) Formulas and rules','ar':[{'type':'table','head':['القانون','الصيغة','ملاحظة'],'rows':[[f['n'],f['f'],f['note']] for f in ar['formulas']]}],
   'en':[{'type':'table','head':['Formula','Expression','Note'],'rows':[[f['n'],f['f'],f['note']] for f in en['formulas']]}]},
 ],
 'ar':{'title':ar['title'],'sub':ar['sub'],'tree':ar['tree'],'mcq':ar['mcq'],'essay':ar['essay']},
 'en':{'title':en['title'],'sub':en['sub'],'tree':en['tree'],'mcq':en['mcq'],'essay':en['essay']},
}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p1-02.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
