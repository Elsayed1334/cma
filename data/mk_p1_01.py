# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'القوائم المالية الأساسية والعلاقات بينها'
ar['sub'] = 'الجزء الأول · القسم أ (التقارير المالية الخارجية) — القوائم الأربع، أسس القياس، الإفصاح، والفروق بين IFRS والمعايير الأمريكية، بمثال رقمي كامل من الميزان إلى قائمة التدفقات النقدية.'

ar['tree'] = [
 {'t': 'القوائم المالية الأربع', 'kids': [
   'قائمة المركز المالي (الأصول = الالتزامات + حقوق الملكية)',
   'قائمة الدخل (نتيجة الفترة على أساس الاستحقاق)',
   'قائمة الدخل الشامل (الدخل + بنود الدخل الشامل الآخر)',
   'قائمة التغيرات في حقوق الملكية (رأس المال، الاحتياطيات، الأرباح المحتجزة)',
   'قائمة التدفقات النقدية (تشغيل / استثمار / تمويل)']},
 {'t': 'العلاقات التي تُسأل عنها في الامتحان', 'kids': [
   'صافي الربح ← الأرباح المحتجزة ← حقوق الملكية',
   'صافي الربح + التسويات ← التدفق التشغيلي',
   'نقد آخر المدة في قائمة التدفقات = النقد في الميزانية',
   'إجمالي حقوق الملكية = إجمالي الأصول − إجمالي الالتزامات']},
 {'t': 'أسس القياس', 'kids': [
   'التكلفة التاريخية', 'القيمة العادلة', 'القيمة القابلة للاسترداد',
   'صافي القيمة القابلة للتحقق', 'القيمة الحالية للتدفقات']},
 {'t': 'أساس الاستحقاق مقابل الأساس النقدي', 'kids': [
   'الإيراد يُعترف به عند انتقال المنفعة لا عند التحصيل',
   'المصروف يُقابل الإيراد في نفس الفترة',
   'الفرق بينهما يظهر في التسويات والاستحقاقات']},
 {'t': 'الإفصاح والعرض', 'kids': [
   'الحد الأدنى للعرض في كل قائمة', 'السياسات المحاسبية والأحكام والتقديرات',
   'الأطراف ذات العلاقة', 'القطاعات التشغيلية', 'الأحداث اللاحقة']},
 {'t': 'الفروق الجوهرية: IFRS مقابل U.S. GAAP', 'kids': [
   'المخزون (LIFO ممنوع في IFRS)', 'إعادة تقييم الأصول الثابتة (مسموح في IFRS)',
   'تكاليف التطوير (تُرسمل بشروط في IFRS)', 'عرض صافي الربح (بند غير عادي)',
   'ترتيب بنود الميزانية (بلا ترتيب إلزامي في IFRS)']}
]

s1 = [
 {'type':'p','t':'المحاسب الإداري لا يُعدّ القوائم المالية عادةً، لكنه يعيش عليها: كل تحليل انحراف، وكل قرار تسعير، وكل خطة ربح سنوية تبدأ من قراءة صحيحة للقوائم. ولهذا يشترط منهج CMA أن تعرف القوائم الأربع ومَن يقرأ ماذا فيها، وما هي العلاقات التي تربطها، قبل أن تلمس أي أداة تحليل.'},
 {'type':'p','t':'الفكرة الأساسية أن القوائم ليست أربع صور منفصلة، بل نموذج واحد متصل. قائمة الدخل تقيس أداء الفترة، وناتجها (صافي الربح) ينتقل إلى الأرباح المحتجزة داخل قائمة التغيرات في حقوق الملكية، وحقوق الملكية هذه تظهر في الميزانية. وفي الوقت نفسه، صافي الربح هو نقطة البداية لقائمة التدفقات النقدية بطريقة غير مباشرة، لكنه يُعدّل بكل بند استحقاقي حتى يتحول من ربح محاسبي إلى نقد فعلي. أي سؤال في الامتحان يطلب رقمًا من قائمة واحدة يعطيك بيانات القائمة الأخرى، فالحل يبدأ دائمًا من تحديد القائمة التي ينتمي إليها الرقم المطلوب.'},
 {'type':'p','t':'الفرق الجوهري بين الربح والنقد هو أصل الموضوع. الربح يُقاس بأساس الاستحقاق: تُثبت الإيرادات عند انتقال السيطرة على السلعة أو الخدمة، وتُقابلها التكاليف في نفس الفترة، بغض النظر عن حركة النقد. لذلك قد تُعلن شركة ربحًا كبيرًا وهي تعاني عجزًا نقديًا، لأن بيعها على الحساب ولم تُحصّل بعد. ولهذا لا يقبل المحاسب الإداري ولا المحلل المالي على قائمة الدخل وحدها: قائمة التدفقات النقدية هي اختبار جودة الربح.'},
 {'type':'note','t':'قاعدة تحكم الفصل كله: أي رقم في القوائم يجب أن يظل متوازنًا. لو تغيّر بند في قائمة الدخل ولم يتغيّر ما يقابله في الميزانية أو في حقوق الملكية أو في التدفقات، فالحل خطأ — حتى لو بدا الحساب صحيحًا.'},
]

s2 = [
 {'type':'h','t':'١) قائمة المركز المالي: تصنيف وقياس'},
 {'type':'p','t':'قائمة المركز المالي صورة لحظية في تاريخ محدد. تُصنّف الأصول والالتزامات إلى متداولة وغير متداولة. الأصل متداول إذا كان متوقعًا تحقيقه أو استهلاكه خلال دورة التشغيل العادية، أو محتفظًا به للتداول، أو متوقعًا تحقيقه خلال اثني عشر شهرًا، أو نقدًا أو ما يعادله. الالتزام متداول بنفس المنطق: يُسدّد خلال دورة التشغيل، أو خلال اثني عشر شهرًا، أو لا يحق للمنشأة تأجيل سداده.'},
 {'type':'p','t':'القياس لا يكون على أساس واحد. المخزون يُقاس بالتكلفة أو صافي القيمة القابلة للتحقق أيهما أقل. المدينون بصافي القيمة القابلة للتحقق بعد مخصص الخسائر الائتمانية المتوقعة. الأصول الثابتة بالتكلفة ناقص الإهلاك المتراكم، أو بنموذج إعادة التقييم إن اختارته المنشأة. الأدوات المالية بالقيمة العادلة. والقاعدة التي يحبها الامتحان: الأصل لا يُقاس بأعلى من قيمته القابلة للاسترداد، والالتزام لا يُقاس بأقل من المبلغ المتوقع سداده.'},
 {'type':'h','t':'٢) قائمة الدخل: من الإيراد إلى صافي الربح'},
 {'type':'p','t':'الصيغة متعددة الخطوات هي الأكثر استخدامًا في التحليل: الإيرادات − تكلفة المبيعات = الربح الإجمالي؛ − مصاريف البيع والإدارة = الربح التشغيلي؛ ± بنود أخرى ومصاريف تمويل = الربح قبل الضريبة؛ − الضريبة = صافي الربح من العمليات المستمرة؛ ± نتيجة العمليات غير المستمرة = صافي الربح.'},
 {'type':'p','t':'نقطتان تُسألان كثيرًا. الأولى: مصروف الفائدة يُعرض عادةً ضمن تكاليف التمويل خارج الربح التشغيلي، لأن التحليل يريد قياس كفاءة التشغيل منفصلة عن قرار التمويل. الثانية: العمليات غير المستمرة تُعرض منفصلة بصافيها بعد الضريبة، ولا تُخلط بالعمليات المستمرة، لأنها لا تتكرر.'},
 {'type':'p','t':'ربحية السهم تُعرض في قائمة الدخل: ربحية أساسية = (صافي الربح − توزيعات الأسهم الممتازة) ÷ المتوسط المرجح لعدد الأسهم العادية القائمة خلال الفترة. والمتوسط المرجح هو ما يخطئ فيه الدارسون: الأسهم المصدرة في منتصف السنة تُوزن بجزء السنة.'},
 {'type':'h','t':'٣) الدخل الشامل الآخر'},
 {'type':'p','t':'بعض التغيرات في القيمة لا تمر بقائمة الدخل، بل تُعرض في الدخل الشامل الآخر: فروق ترجمة العملات الأجنبية، وإعادة قياس خطط المنافع المحددة، وأرباح وخسائر الأدوات المالية المصنفة بالقيمة العادلة عبر الدخل الشامل، وأرباح إعادة تقييم الأصول الثابتة. مجموع صافي الربح + هذه البنود = إجمالي الدخل الشامل، وهو ما ينتقل إلى حقوق الملكية، لا صافي الربح وحده.'},
 {'type':'h','t':'٤) قائمة التغيرات في حقوق الملكية'},
 {'type':'p','t':'تُعرض فيها حركة كل مكوّن من مكونات حقوق الملكية: رأس المال، علاوة الإصدار، الاحتياطيات، الأسهم الخزينة، الأرباح المحتجزة. معادلة الأرباح المحتجزة هي أهم سطر في القائمة: رصيد أول المدة + صافي الربح − التوزيعات المعلنة = رصيد آخر المدة. أي تعديل بأثر رجعي (تصحيح خطأ أو تغيير سياسة محاسبية) يظهر كتسوية على رصيد أول المدة، لا كبند في قائمة الدخل.'},
 {'type':'h','t':'٥) قائمة التدفقات النقدية'},
 {'type':'p','t':'ثلاثة أقسام لا غير: الأنشطة التشغيلية، والاستثمارية، والتمويلية. التشغيلية تُعرض بالطريقة المباشرة (تحصيلات ومدفوعات) أو غير المباشرة (صافي الربح معدّلًا). الاستثمارية تشمل شراء وبيع الأصول طويلة الأجل والاستثمارات. التمويلية تشمل إصدار الأسهم والقروض وسدادها والتوزيعات المدفوعة.'},
 {'type':'p','t':'التسويات في الطريقة غير المباشرة نوعان: بنود غير نقدية تُضاف للربح (الإهلاك، الاستهلاك، خسائر انخفاض القيمة)، وبنود لا تنتمي للتشغيل تُستبعد (ربح أو خسارة بيع أصل). ثم التغيرات في رأس المال العامل: زيادة المدينين تُخصم، نقص المخزون يُضاف، زيادة الدائنين تُضاف. القاعدة العملية: زيادة أصل متداول تستهلك نقدًا، وزيادة التزام متداول توفّر نقدًا.'},
 {'type':'h','t':'٦) الإيضاحات: نصف القوائم'},
 {'type':'p','t':'القوائم وحدها أرقام مضغوطة؛ الإيضاحات هي التي تجعلها مفهومة: السياسات المحاسبية، الأحكام والتقديرات الجوهرية، تفصيل بنود الميزانية، أعمار الديون، التزامات الإيجار، الالتزامات المحتملة، الأطراف ذات العلاقة، الأحداث اللاحقة لتاريخ القوائم. لهذا يُشترط في CMA أن تعرف أن الإفصاح جزء من القوائم لا ملحق اختياري.'},
 {'type':'h','t':'٧) الفروق الجوهرية بين IFRS وU.S. GAAP'},
 {'type':'table','title':'أكثر الفروق تكرارًا في الأسئلة','head':['الموضوع','IFRS','U.S. GAAP'],'rows':[
   ['المخزون','LIFO ممنوع','LIFO مسموح'],
   ['الأصول الثابتة','نموذج التكلفة أو إعادة التقييم','نموذج التكلفة فقط'],
   ['تكاليف التطوير','تُرسمل عند استيفاء الشروط','تُصرف عادةً'],
   ['العمليات غير المستمرة','تُعرض بصافيها بعد الضريبة','شروط عرض أضيق'],
   ['ترتيب الميزانية','لا ترتيب إلزامي','ترتيب أكثر تحديدًا'],
   ['عكس انخفاض قيمة الشهرة','ممنوع','ممنوع (نفس القاعدة)']]},
]

s3 = [
 {'type':'h','t':'الحد الأدنى للعرض'},
 {'type':'p','t':'كل قائمة لها حد أدنى من البنود يجب عرضها بشكل منفصل: الممتلكات والآلات والمعدات، العقارات الاستثمارية، الأصول غير الملموسة، الأصول المالية، المخزون، المدينون، النقد، الالتزامات المالية، المخصصات، رأس المال والاحتياطيات. وأي بند جوهري لا ينتمي لهذه الفئات يُعرض منفصلًا بحسب طبيعته أو وظيفته.'},
 {'type':'h','t':'كيف يستخدم المحاسب الإداري هذه القوائم'},
 {'type':'p','t':'أولًا: تحليل الاتجاه بأرقام مقارنة (سنة أساس أو تحليل رأسي بنسب من الإيرادات). ثانيًا: بناء خطة الربح السنوية على هيكل القائمة نفسه: تكلفة مبيعات، مصاريف تشغيل، فائدة، ضريبة. ثالثًا: ربط الانحرافات بأسبابها: هل تراجع الربح التشغيلي من انخفاض هامش الربح الإجمالي أم من ارتفاع المصاريف الثابتة؟ رابعًا: اختبار جودة الربح بمقارنة صافي الربح بالتدفق التشغيلي: فجوة كبيرة ومتكررة تعني استحقاقات مبالغ فيها أو سياسات إيراد متحررة.'},
 {'type':'h','t':'ما لا يجب فعله'},
 {'type':'p','t':'لا تُستخدم أرقام القوائم كأنها نقد. ولا تُقارن شركتين قبل التأكد من تماثل السياسات المحاسبية (خاصة الإهلاك والمخزون والإيجار). ولا يُعامل تغير التقدير المحاسبي كخطأ: التغير في تقدير العمر الإنتاجي يُطبّق مستقبلًا، أما تصحيح الخطأ الجوهري فيُطبّق بأثر رجعي.'},
]

s4 = [
 {'type':'p','t':'شركة «الرواد» — بيانات سنة ٢٠٢٥ (بالريال): المبيعات ١٬٢٠٠٬٠٠٠، تكلفة المبيعات ٧٢٠٬٠٠٠، مصاريف بيع وإدارية ١٨٠٬٠٠٠ منها إهلاك ٤٠٬٠٠٠، مصاريف فائدة ٣٠٬٠٠٠، ضريبة ٢٠٪. تغيرات السنة: المدينون زادوا ٦٠٬٠٠٠، المخزون نقص ٢٥٬٠٠٠، الدائنون زادوا ٣٠٬٠٠٠، المصاريف المستحقة زادت ١٠٬٠٠٠. بيع أصل ثابت بتكلفة ٩٠٬٠٠٠ ومجمع إهلاك ٥٥٬٠٠٠ مقابل ٥٠٬٠٠٠ نقدًا. شراء أصول ثابتة ٣٠٠٬٠٠٠. إصدار أسهم ١٠٠٬٠٠٠. توزيعات مدفوعة ٦٠٬٠٠٠. نقد أول المدة ١٢٠٬٠٠٠.'},
 {'type':'h','t':'الخطوة ١ — قائمة الدخل'},
 {'type':'table','head':['البند','المبلغ'],'rows':[
   ['المبيعات','١٬٢٠٠٬٠٠٠'],['(−) تكلفة المبيعات','(٧٢٠٬٠٠٠)'],
   ['الربح الإجمالي','٤٨٠٬٠٠٠'],['(−) مصاريف بيع وإدارية','(١٨٠٬٠٠٠)'],
   ['الربح التشغيلي','٣٠٠٬٠٠٠'],['(−) مصاريف فائدة','(٣٠٬٠٠٠)'],
   ['الربح قبل الضريبة','٢٧٠٬٠٠٠'],['(−) ضريبة ٢٠٪','(٥٤٬٠٠٠)'],
   ['صافي الربح','٢١٦٬٠٠٠']]},
 {'type':'calc','title':'نسبتان يطلبهما الامتحان من نفس الأرقام','lines':[
   ['هامش الربح الإجمالي = ٤٨٠٬٠٠٠ ÷ ١٬٢٠٠٬٠٠٠','٤٠٪'],
   ['هامش الربح التشغيلي = ٣٠٠٬٠٠٠ ÷ ١٬٢٠٠٬٠٠٠','٢٥٪'],
   ['هامش صافي الربح = ٢١٦٬٠٠٠ ÷ ١٬٢٠٠٬٠٠٠','١٨٪']]},
 {'type':'h','t':'الخطوة ٢ — قيد بيع الأصل الثابت'},
 {'type':'p','t':'القيمة الدفترية = ٩٠٬٠٠٠ − ٥٥٬٠٠٠ = ٣٥٬٠٠٠، وثمن البيع ٥٠٬٠٠٠، فربح البيع ١٥٬٠٠٠. القيد: مدين نقد ٥٠٬٠٠٠، مدين مجمع الإهلاك ٥٥٬٠٠٠، دائن أصل ثابت ٩٠٬٠٠٠، دائن ربح بيع أصل ١٥٬٠٠٠.'},
 {'type':'table','title':'قيد البيع','head':['الحساب','مدين','دائن'],'rows':[
   ['النقدية','٥٠٬٠٠٠','—'],['مجمع إهلاك الأصل','٥٥٬٠٠٠','—'],
   ['الأصول الثابتة','—','٩٠٬٠٠٠'],['ربح بيع أصل ثابت','—','١٥٬٠٠٠']]},
 {'type':'h','t':'الخطوة ٣ — الأرباح المحتجزة'},
 {'type':'calc','title':'معادلة الأرباح المحتجزة','lines':[
   ['رصيد أول المدة','٤٠٠٬٠٠٠'],['(+) صافي الربح','٢١٦٬٠٠٠'],
   ['(−) توزيعات معلنة ومدفوعة','(٦٠٬٠٠٠)'],['رصيد آخر المدة','٥٥٦٬٠٠٠']]},
 {'type':'h','t':'الخطوة ٤ — قائمة التدفقات النقدية (غير مباشرة)'},
 {'type':'table','head':['البند','المبلغ'],'rows':[
   ['صافي الربح','٢١٦٬٠٠٠'],['(+) إهلاك','٤٠٬٠٠٠'],
   ['(−) ربح بيع أصل','(١٥٬٠٠٠)'],['(−) زيادة المدينين','(٦٠٬٠٠٠)'],
   ['(+) نقص المخزون','٢٥٬٠٠٠'],['(+) زيادة الدائنين','٣٠٬٠٠٠'],
   ['(+) زيادة المصاريف المستحقة','١٠٬٠٠٠'],
   ['= التدفق النقدي من التشغيل','٢٤٦٬٠٠٠'],
   ['شراء أصول ثابتة','(٣٠٠٬٠٠٠)'],['بيع أصل ثابت','٥٠٬٠٠٠'],
   ['= التدفق من الاستثمار','(٢٥٠٬٠٠٠)'],
   ['إصدار أسهم','١٠٠٬٠٠٠'],['توزيعات مدفوعة','(٦٠٬٠٠٠)'],
   ['= التدفق من التمويل','٤٠٬٠٠٠'],
   ['صافي التغير في النقد','٣٦٬٠٠٠'],['نقد أول المدة','١٢٠٬٠٠٠'],
   ['نقد آخر المدة','١٥٦٬٠٠٠']]},
 {'type':'note','t':'اختبار التوازن: نقد آخر المدة ١٥٦٬٠٠٠ يجب أن يظهر بنفس الرقم في الميزانية. لو اختلف الرقم، فالتسوية ناقصة بندًا — وغالبًا البند المنسي هو الإهلاك أو ربح بيع الأصل.'},
 {'type':'p','t':'ملاحظة مهمة عن الفائدة: تحت IFRS يجوز تصنيف الفائدة المدفوعة ضمن التشغيل أو التمويل بشرط الثبات، وتحت U.S. GAAP تُصنّف ضمن التشغيل. في المثال أعلاه عُرضت ضمن التمويل. المهم أن تكون السياسة معلنة وثابتة، وأن يظهر أثرها عند المقارنة.'},
]

s5 = [
 {'type':'h','t':'نقاط للحفظ'},
 {'type':'ul','items':[
   'الأصول = الالتزامات + حقوق الملكية، دائمًا وفي كل تاريخ.',
   'صافي الربح ينتقل إلى الأرباح المحتجزة وإلى التدفق التشغيلي؛ لا ينتقل إلى النقد مباشرة.',
   'زيادة الأصل المتداول تستهلك نقدًا، وزيادة الالتزام المتداول توفّر نقدًا.',
   'ربح بيع أصل يُخصم من التدفق التشغيلي لأنه يظهر في الاستثمار.',
   'الإهلاك بند غير نقدي يُضاف للربح ولا يظهر في الاستثمار.',
   'التوزيعات المعلنة تُخصم من الأرباح المحتجزة، والمدفوعة فقط تظهر في التمويل.',
   'التغير في التقدير المحاسبي يُطبّق مستقبلًا؛ تصحيح الخطأ الجوهري بأثر رجعي.',
   'الدخل الشامل = صافي الربح + الدخل الشامل الآخر، وهو ما ينتقل لحقوق الملكية.',
   'ربحية السهم تستخدم المتوسط المرجح لعدد الأسهم لا عدد آخر السنة.',
   'LIFO ممنوع في IFRS ومسموح في U.S. GAAP — سؤال شبه ثابت.']},
 {'type':'h','t':'أخطاء شائعة'},
 {'type':'ul','items':[
   'إضافة ربح بيع الأصل للربح بدل خصمه.',
   'نسيان أن شراء الأصول الثابتة يظهر في الاستثمار لا في التشغيل.',
   'معالجة زيادة المدينين كتدفق موجب لأن المبيعات زادت.',
   'استخدام صافي الربح بدل التدفق التشغيلي في حساب جودة الربح.',
   'إدراج التوزيعات المعلنة غير المدفوعة في التمويل.',
   'الخلط بين إعادة التقييم (دخل شامل آخر) وربح بيع الأصل (دخل).',
   'حساب هامش الربح الإجمالي على الربح التشغيلي بدل الربح الإجمالي.',
   'إغفال أن الأسهم المصدرة وسط السنة تدخل المتوسط المرجح بجزء السنة.']},
]

s6 = [
 {'type':'h','t':'أسئلة اختيار من متعدد'},
 {'type':'p','t':'اختر إجابة واحدة. الإجابة والتفسير يظهران عند فتح السؤال.'},
]

ar['mcq'] = [
 {'q':'شركة مبيعاتها ١٬٢٠٠٬٠٠٠ وتكلفة مبيعاتها ٧٢٠٬٠٠٠ ومصاريفها التشغيلية ١٨٠٬٠٠٠. ما هامش الربح الإجمالي؟',
  'opts':['٢٥٪','٤٠٪','١٨٪','٦٠٪'],'a':1,
  'why':'الربح الإجمالي = ١٬٢٠٠٬٠٠٠ − ٧٢٠٬٠٠٠ = ٤٨٠٬٠٠٠، والهامش = ٤٨٠٬٠٠٠ ÷ ١٬٢٠٠٬٠٠٠ = ٤٠٪. المصاريف التشغيلية لا تدخل في هذا الهامش، وإدخالها يعطي ٢٥٪ وهو هامش الربح التشغيلي.'},
 {'q':'صافي الربح ٢١٦٬٠٠٠، إهلاك ٤٠٬٠٠٠، ربح بيع أصل ١٥٬٠٠٠، زيادة المدينين ٦٠٬٠٠٠، نقص المخزون ٢٥٬٠٠٠، زيادة الدائنين ٣٠٬٠٠٠، زيادة المصاريف المستحقة ١٠٬٠٠٠. ما التدفق النقدي من التشغيل؟',
  'opts':['١٥٦٬٠٠٠','٢٤٦٬٠٠٠','٢٢١٬٠٠٠','١٩١٬٠٠٠'],'a':1,
  'why':'٢١٦٬٠٠٠ + ٤٠٬٠٠٠ − ١٥٬٠٠٠ − ٦٠٬٠٠٠ + ٢٥٬٠٠٠ + ٣٠٬٠٠٠ + ١٠٬٠٠٠ = ٢٤٦٬٠٠٠. الخطأ الشائع إضافة ربح البيع بدل خصمه فيعطي ٢٧٦٬٠٠٠، أو نسيان الإهلاك.'},
 {'q':'أي بند يُضاف إلى صافي الربح عند إعداد التدفق التشغيلي بالطريقة غير المباشرة؟',
  'opts':['ربح بيع أصل ثابت','زيادة المدينين','مصروف الإهلاك','سداد قرض طويل الأجل'],'a':2,
  'why':'الإهلاك مصروف غير نقدي خُصم من الربح ولم يخرج نقدًا، فيُعاد إضافته. ربح بيع الأصل يُخصم، وزيادة المدينين تُخصم، وسداد القرض بند تمويلي لا يدخل التشغيل.'},
 {'q':'أرباح محتجزة أول المدة ٤٠٠٬٠٠٠، صافي الربح ٢١٦٬٠٠٠، توزيعات معلنة ٦٠٬٠٠٠ منها ٤٥٬٠٠٠ مدفوعة. ما رصيد الأرباح المحتجزة آخر المدة؟',
  'opts':['٥٥٦٬٠٠٠','٥٧١٬٠٠٠','٦١٦٬٠٠٠','٥٤١٬٠٠٠'],'a':0,
  'why':'التوزيعات المعلنة تُخصم بالكامل من الأرباح المحتجزة عند الإعلان (تصبح التزامًا)، فيكون الرصيد ٤٠٠٬٠٠٠ + ٢١٦٬٠٠٠ − ٦٠٬٠٠٠ = ٥٥٦٬٠٠٠. المدفوع ٤٥٬٠٠٠ يظهر في التمويل، والباقي ١٥٬٠٠٠ يبقى ضمن توزيعات مستحقة.'},
 {'q':'أي مما يلي صحيح بشأن طريقة تكلفة المخزون؟',
  'opts':['LIFO مسموح في IFRS وممنوع في U.S. GAAP','LIFO ممنوع في IFRS ومسموح في U.S. GAAP','الطريقتان تمنعان LIFO','الطريقتان تسمحان LIFO'],'a':1,
  'why':'IFRS (IAS 2) يمنع LIFO، بينما U.S. GAAP يسمح به. لذلك عند مقارنة شركتين تتبعان معيارين مختلفين يجب تعديل التكلفة والربح قبل المقارنة.'},
 {'q':'أي بند يُعرض في الدخل الشامل الآخر لا في قائمة الدخل؟',
  'opts':['خسارة انخفاض قيمة المخزون','فروق ترجمة العملات الأجنبية','مصروف الفائدة','ربح بيع آلة'],'a':1,
  'why':'فروق ترجمة العملات الأجنبية وإعادة قياس خطط المنافع المحددة وإعادة تقييم الأصول تُعرض في الدخل الشامل الآخر. أما انخفاض قيمة المخزون والفائدة وربح بيع الأصل فتمر بقائمة الدخل.'},
 {'q':'عدد الأسهم العادية ١٠٠٬٠٠٠ سهم في أول يناير، وأُصدر ٢٤٬٠٠٠ سهم في أول يوليو. صافي الربح ٢١٦٬٠٠٠ ولا توجد أسهم ممتازة. ما ربحية السهم؟',
  'opts':['١٫٧٧','١٫٩٣','٢٫١٦','١٫٦٢'],'a':1,
  'why':'المتوسط المرجح = ١٠٠٬٠٠٠ + (٢٤٬٠٠٠ × ٦÷١٢) = ١١٢٬٠٠٠. ربحية السهم = ٢١٦٬٠٠٠ ÷ ١١٢٬٠٠٠ = ١٫٩٣. استخدام عدد آخر السنة (١٢٤٬٠٠٠) يعطي ١٫٧٤ وهو خطأ.'},
 {'q':'شركة باعت آلة بتكلفة ٩٠٬٠٠٠ ومجمع إهلاك ٥٥٬٠٠٠ مقابل ٥٠٬٠٠٠ نقدًا، واشترت أصولًا بـ٣٠٠٬٠٠٠. ما صافي التدفق من أنشطة الاستثمار؟',
  'opts':['(٢٥٠٬٠٠٠)','(٣٠٠٬٠٠٠)','(٢٣٥٬٠٠٠)','(٢٦٥٬٠٠٠)'],'a':0,
  'why':'المتحصلات ٥٠٬٠٠٠ ناقص المدفوعات ٣٠٠٬٠٠٠ = (٢٥٠٬٠٠٠). ربح البيع ١٥٬٠٠٠ لا يدخل الاستثمار؛ هو مجرد فرق بين الثمن والقيمة الدفترية ويُستبعد من التشغيل.'},
]

ar['essay'] = [
 {'q':'اشرح لماذا يختلف صافي الربح عن النقد المتولد من التشغيل، وكيف تعالج الطريقة غير المباشرة هذا الاختلاف.',
  'a':['الربح يُقاس بأساس الاستحقاق: الإيراد يُثبت عند انتقال السيطرة والمصروف يُقابل الإيراد في نفس الفترة، بغض النظر عن حركة النقد. لذلك يوجد ربح بلا نقد (بيع على الحساب) ونقد بلا ربح (تحصيل مستحقات سابقة).',
      'الطريقة غير المباشرة تبدأ بصافي الربح ثم تعيده إلى الأساس النقدي في ثلاث خطوات: إضافة البنود غير النقدية مثل الإهلاك وانخفاض القيمة، واستبعاد بنود لا تنتمي للتشغيل مثل ربح بيع الأصول، ثم تعديل التغيرات في رأس المال العامل: زيادة المدينين تُخصم، نقص المخزون يُضاف، زيادة الدائنين والمستحقات تُضاف.',
      'النتيجة أن الرقم النهائي يعبّر عن النقد الناتج فعليًا من العمليات، وهو الأساس في تقييم جودة الربح وقدرة الشركة على سداد التزاماتها دون تمويل خارجي.']},
 {'q':'باستخدام بيانات المثال (صافي ربح ٢١٦٬٠٠٠، إهلاك ٤٠٬٠٠٠، ربح بيع ١٥٬٠٠٠، مدينون +٦٠٬٠٠٠، مخزون −٢٥٬٠٠٠، دائنون +٣٠٬٠٠٠، مستحقات +١٠٬٠٠٠): احسب التدفق التشغيلي، ثم علّق على جودة الربح إذا كانت المبيعات الآجلة هي سبب زيادة المدينين.',
  'a':['التدفق التشغيلي = ٢١٦٬٠٠٠ + ٤٠٬٠٠٠ − ١٥٬٠٠٠ − ٦٠٬٠٠٠ + ٢٥٬٠٠٠ + ٣٠٬٠٠٠ + ١٠٬٠٠٠ = ٢٤٦٬٠٠٠.',
      'جودة الربح مقبولة: التدفق التشغيلي أكبر من صافي الربح بنسبة ١٤٪ تقريبًا، وهذا يعني أن الربح مدعوم نقديًا لا مجرد استحقاقات.',
      'لكن يجب الحذر من نقطتين: الأولى أن زيادة المدينين ٦٠٬٠٠٠ = ٥٪ من المبيعات، فإن استمرت الزيادة أسرع من نمو المبيعات فهذا إنذار على التحصيل. الثانية أن جزءًا من التدفق جاء من نقص المخزون ٢٥٬٠٠٠، وهو مصدر لا يتكرر كل سنة؛ فالتدفق المستدام أقرب إلى ٢٢١٬٠٠٠.']},
 {'q':'اذكر ثلاثة فروق جوهرية بين IFRS وU.S. GAAP تخص القوائم المالية، وبيّن أثر كل فرق على المقارنة بين شركتين.',
  'a':['المخزون: LIFO ممنوع في IFRS ومسموح في U.S. GAAP. في فترات ارتفاع الأسعار يخفض LIFO الربح والضريبة ويقلل قيمة المخزون، فتبدو الشركة الأمريكية أقل ربحية وأعلى سيولة ظاهريًا من نظيرتها.',
      'الأصول الثابتة: IFRS يسمح بنموذج إعادة التقييم، فيظهر الأصل بقيمته العادلة ويرتفع حقوق الملكية عبر الدخل الشامل الآخر، بينما تبقى الشركة الأمريكية على التكلفة. المقارنة تحتاج تعديل الأصل والإهلاك.',
      'تكاليف التطوير: تُرسمل في IFRS عند استيفاء شروط معينة وتُصرف عادةً في U.S. GAAP، فتظهر الشركة الأولى بأصول أعلى ومصروف سنوي أقل. وأيضًا عرض العمليات غير المستمرة وترتيب بنود الميزانية يختلفان، وهو ما يستلزم إعادة تبويب قبل التحليل.']},
]

ar['summary'] = [
 {'type':'ul','items':[
   'القوائم الأربع نموذج واحد: صافي الربح يربط الدخل بحقوق الملكية، والتسويات تربطه بالتدفق التشغيلي.',
   'الميزانية صورة لحظية مصنفة إلى متداول وغير متداول، ومقاسة بأسس مختلفة لا أساس واحد.',
   'قائمة الدخل متعددة الخطوات تفصل الربح الإجمالي والتشغيلي وقبل الضريبة وصافي الربح.',
   'الدخل الشامل الآخر يحمل بنودًا لا تمر بالدخل، ومجموعه مع صافي الربح ينتقل لحقوق الملكية.',
   'التوزيعات تُخصم من الأرباح المحتجزة عند الإعلان، والمدفوع منها فقط يظهر في التمويل.',
   'الطريقة غير المباشرة تعيد الربح إلى النقد: بنود غير نقدية تُضاف، بنود غير تشغيلية تُستبعد، ورأس المال العامل يُعدّل.',
   'الفروق بين IFRS وU.S. GAAP في المخزون وإعادة التقييم والتطوير تمنع المقارنة المباشرة قبل التعديل.',
   'الإيضاحات جزء من القوائم، وبدونها لا يمكن الحكم على السياسات والتقديرات والمخاطر.']},
]

ar['formulas'] = [
 {'n':'معادلة الميزانية','f':'الأصول = الالتزامات + حقوق الملكية','note':'تُستخدم للتحقق من أي رقم ناقص'},
 {'n':'الربح الإجمالي','f':'المبيعات − تكلفة المبيعات','note':'أساس هامش الربح الإجمالي'},
 {'n':'الربح التشغيلي','f':'الربح الإجمالي − مصاريف البيع والإدارة','note':'لا تدخل الفائدة والضريبة'},
 {'n':'صافي الربح','f':'الربح قبل الضريبة − الضريبة','note':'يُضاف إليه/يُخصم منه نتيجة العمليات غير المستمرة'},
 {'n':'الدخل الشامل','f':'صافي الربح + الدخل الشامل الآخر','note':'هو ما ينتقل إلى حقوق الملكية'},
 {'n':'الأرباح المحتجزة','f':'رصيد أول المدة + صافي الربح − التوزيعات المعلنة','note':'تصحيح الأخطاء بأثر رجعي يعدّل رصيد أول المدة'},
 {'n':'التدفق التشغيلي (غير مباشر)','f':'صافي الربح ± البنود غير النقدية ± التغير في رأس المال العامل','note':'زيادة الأصل المتداول تُخصم، زيادة الالتزام المتداول تُضاف'},
 {'n':'ربحية السهم الأساسية','f':'(صافي الربح − توزيعات الأسهم الممتازة) ÷ المتوسط المرجح للأسهم','note':'الأسهم المصدرة وسط السنة تُوزن بجزء السنة'},
 {'n':'هامش الربح الإجمالي','f':'الربح الإجمالي ÷ المبيعات','note':'مؤشر على قوة التسعير وتكلفة الإنتاج'},
 {'n':'نسبة التداول','f':'الأصول المتداولة ÷ الالتزامات المتداولة','note':'من تحليل السيولة في الجزء الثاني'},
]

# ---------- English ----------
en = {}
en['title'] = 'Primary Financial Statements and How They Fit Together'
en['sub'] = 'Part 1 · Section A (External Financial Reporting Decisions) — the four statements, measurement bases, disclosure, IFRS vs U.S. GAAP, and one full worked example from profit to cash flow.'
en['tree'] = [
 {'t':'The four statements','kids':['Statement of financial position (assets = liabilities + equity)','Statement of profit or loss (accrual based)','Statement of comprehensive income (P&L + OCI)','Statement of changes in equity','Statement of cash flows (operating / investing / financing)']},
 {'t':'Links tested in the exam','kids':['Net income → retained earnings → equity','Net income + adjustments → operating cash flow','Closing cash in the cash flow statement = cash on the balance sheet','Total equity = total assets − total liabilities']},
 {'t':'Measurement bases','kids':['Historical cost','Fair value','Recoverable amount','Net realisable value','Present value']},
 {'t':'Accrual vs cash','kids':['Revenue recognised when control passes','Expenses matched to the same period','The gap is reconciled in the cash flow statement']},
 {'t':'Disclosure','kids':['Minimum line items','Accounting policies, judgements and estimates','Related parties','Operating segments','Events after the reporting period']},
 {'t':'IFRS vs U.S. GAAP','kids':['LIFO','Revaluation of PPE','Development costs','Discontinued operations','Balance sheet ordering']},
]
en['sections'] = []

e1 = [
 {'type':'p','t':'A management accountant rarely prepares external statements, but every variance, price decision and annual profit plan starts from reading them correctly. That is why the CMA outline puts financial statements at the front of Part 1: you are expected to know what each statement reports, how they connect, and what the numbers cannot tell you.'},
 {'type':'p','t':'The key idea is that the four statements are one connected model, not four pictures. Profit or loss measures the period. Its result moves to retained earnings inside the statement of changes in equity, which feeds the balance sheet. At the same time, net income is the starting point of the indirect cash flow statement, where it is adjusted for every accrual until profit becomes cash. Exam questions usually give data from one statement and ask for a figure in another, so always identify which statement owns the number first.'},
 {'type':'p','t':'Profit is accrual based: revenue is recognised when control of the goods or service passes, and expenses are matched in the same period, whatever the cash movement. A company can report a healthy profit and still run short of cash because it sold on credit. That is why neither the management accountant nor the analyst stops at the income statement: the cash flow statement is the test of earnings quality.'},
 {'type':'note','t':'One rule governs the whole chapter: the statements must stay in balance. If a line in profit or loss moves, something must move in equity, in the balance sheet, or in cash flow. A calculation that breaks that link is wrong even if the arithmetic looks right.'},
]

e2 = [
 {'type':'h','t':'1) Statement of financial position'},
 {'type':'p','t':'A snapshot at a date, classified into current and non-current. An asset is current when it is expected to be realised or consumed within the normal operating cycle, held for trading, due within twelve months, or is cash. A liability is current on the same logic: settled within the operating cycle or twelve months, or with no right to defer settlement.'},
 {'type':'p','t':'Measurement is not one basis. Inventory is the lower of cost and net realisable value. Receivables are net of expected credit losses. Property, plant and equipment is cost less accumulated depreciation, or a revalued amount under the revaluation model. Financial instruments sit at fair value. An asset is never carried above its recoverable amount.'},
 {'type':'h','t':'2) Statement of profit or loss'},
 {'type':'p','t':'The multi-step layout is what analysis uses: revenue − cost of sales = gross profit; − selling and administrative costs = operating profit; ± other items and finance costs = profit before tax; − tax = profit from continuing operations; ± discontinued operations = net income.'},
 {'type':'p','t':'Two points are tested constantly. Finance costs are shown outside operating profit so operating efficiency is measured separately from financing choices. Discontinued operations are shown net of tax on one line and never mixed into continuing operations, because they do not repeat.'},
 {'type':'p','t':'Earnings per share is presented: (net income − preference dividends) ÷ weighted average number of ordinary shares. The weighted average is where candidates slip: shares issued mid-year are weighted for the part of the year they existed.'},
 {'type':'h','t':'3) Other comprehensive income'},
 {'type':'p','t':'Some value changes bypass profit or loss: foreign currency translation differences, remeasurement of defined benefit plans, fair value movements on instruments designated at FVOCI, and revaluation surpluses. Profit or loss plus OCI equals total comprehensive income, and total comprehensive income, not profit alone, moves equity.'},
 {'type':'h','t':'4) Statement of changes in equity'},
 {'type':'p','t':'It shows the movement in every component of equity: share capital, share premium, reserves, treasury shares and retained earnings. The retained earnings line is the one to memorise: opening balance + profit − dividends declared = closing balance. Prior period errors and changes in accounting policy are adjusted against the opening balance, never shown as an expense.'},
 {'type':'h','t':'5) Statement of cash flows'},
 {'type':'p','t':'Three sections only: operating, investing and financing. Operating is presented directly (cash receipts and payments) or indirectly (profit adjusted). Investing covers purchases and sales of long-term assets. Financing covers share issues, borrowings, repayments and dividends paid.'},
 {'type':'p','t':'In the indirect method there are two families of adjustments: non-cash items added back (depreciation, amortisation, impairment) and non-operating items removed (gain or loss on disposal). Then working capital: an increase in receivables is deducted, a decrease in inventory is added, an increase in payables is added. The working rule: a current asset increase uses cash, a current liability increase provides cash.'},
 {'type':'h','t':'6) Notes are half the statements'},
 {'type':'p','t':'The face of the statements is compressed. The notes carry accounting policies, critical judgements and estimates, breakdowns of balance sheet lines, ageing of receivables, lease obligations, contingent liabilities, related parties and events after the reporting period. Disclosure is part of the financial statements, not an optional appendix.'},
 {'type':'h','t':'7) Main IFRS and U.S. GAAP differences'},
 {'type':'table','title':'Differences that repeat in exam questions','head':['Topic','IFRS','U.S. GAAP'],'rows':[
   ['Inventory cost','LIFO prohibited','LIFO allowed'],
   ['Property, plant and equipment','Cost or revaluation model','Cost model only'],
   ['Development costs','Capitalised when criteria are met','Usually expensed'],
   ['Discontinued operations','Presented net of tax','Narrower presentation criteria'],
   ['Balance sheet order','No prescribed order','More prescriptive'],
   ['Reversal of goodwill impairment','Prohibited','Prohibited']]},
]

e3 = [
 {'type':'h','t':'Minimum presentation'},
 {'type':'p','t':'Each statement has a minimum set of lines: property plant and equipment, investment property, intangible assets, financial assets, inventories, receivables, cash, financial liabilities, provisions, and capital and reserves. Any material item outside those classes is presented separately by nature or function.'},
 {'type':'h','t':'How a management accountant uses the statements'},
 {'type':'p','t':'First, trend analysis on comparative figures and common-size percentages of revenue. Second, building the annual profit plan on the same structure: cost of sales, operating costs, finance cost, tax. Third, tying variances to causes: did operating profit fall because gross margin fell or because fixed costs rose? Fourth, testing earnings quality by comparing profit with operating cash flow: a large and repeated gap points to aggressive revenue recognition or overstated accruals.'},
 {'type':'h','t':'What not to do'},
 {'type':'p','t':'Never treat statement figures as cash. Never compare two companies before aligning accounting policies, especially depreciation, inventory and leases. And never treat a change in estimate as an error: a change in useful life is applied prospectively, while a material prior period error is corrected retrospectively.'},
]

e4 = [
 {'type':'p','t':'Al-Rowad Company, year 2025: sales 1,200,000; cost of sales 720,000; selling and administrative costs 180,000 including depreciation of 40,000; finance cost 30,000; tax 20%. Working capital movements: receivables up 60,000, inventory down 25,000, payables up 30,000, accrued expenses up 10,000. Equipment with a cost of 90,000 and accumulated depreciation of 55,000 was sold for 50,000 cash. New equipment of 300,000 was bought. Shares of 100,000 were issued and dividends of 60,000 were paid. Opening cash was 120,000.'},
 {'type':'h','t':'Step 1 — Profit or loss'},
 {'type':'table','head':['Line','Amount'],'rows':[
   ['Sales','1,200,000'],['Cost of sales','(720,000)'],['Gross profit','480,000'],
   ['Selling and administrative costs','(180,000)'],['Operating profit','300,000'],
   ['Finance cost','(30,000)'],['Profit before tax','270,000'],
   ['Tax at 20%','(54,000)'],['Net income','216,000']]},
 {'type':'calc','title':'Margins the exam asks for from the same numbers','lines':[
   ['Gross margin = 480,000 ÷ 1,200,000','40%'],
   ['Operating margin = 300,000 ÷ 1,200,000','25%'],
   ['Net margin = 216,000 ÷ 1,200,000','18%']]},
 {'type':'h','t':'Step 2 — Journal entry for the disposal'},
 {'type':'p','t':'Carrying amount = 90,000 − 55,000 = 35,000, proceeds 50,000, so the gain is 15,000. Debit cash 50,000 and accumulated depreciation 55,000; credit equipment 90,000 and the gain on disposal 15,000.'},
 {'type':'h','t':'Step 3 — Retained earnings'},
 {'type':'calc','title':'Retained earnings roll-forward','lines':[
   ['Opening balance','400,000'],['Add net income','216,000'],
   ['Less dividends declared and paid','(60,000)'],['Closing balance','556,000']]},
 {'type':'h','t':'Step 4 — Cash flow statement, indirect method'},
 {'type':'table','head':['Line','Amount'],'rows':[
   ['Net income','216,000'],['Add depreciation','40,000'],['Less gain on disposal','(15,000)'],
   ['Less increase in receivables','(60,000)'],['Add decrease in inventory','25,000'],
   ['Add increase in payables','30,000'],['Add increase in accrued expenses','10,000'],
   ['Operating cash flow','246,000'],['Purchase of equipment','(300,000)'],
   ['Proceeds from disposal','50,000'],['Investing cash flow','(250,000)'],
   ['Issue of shares','100,000'],['Dividends paid','(60,000)'],['Financing cash flow','40,000'],
   ['Net change in cash','36,000'],['Opening cash','120,000'],['Closing cash','156,000']]},
 {'type':'note','t':'Balance test: closing cash of 156,000 must appear on the balance sheet at the same figure. If it does not, an adjustment is missing, most often depreciation or the gain on disposal.'},
 {'type':'p','t':'Note on interest: IFRS allows interest paid to be classified as operating or financing as long as the policy is consistent, while U.S. GAAP classifies it as operating. Here it is shown in financing. What matters is that the policy is disclosed and applied consistently.'},
]

e5 = [
 {'type':'h','t':'Memory points'},
 {'type':'ul','items':['Assets = liabilities + equity at every date.','Net income feeds retained earnings and operating cash flow, never cash directly.','A current asset increase uses cash; a current liability increase provides cash.','A gain on disposal is deducted from operating cash flow.','Depreciation is added back and never appears in investing.','Dividends reduce retained earnings when declared; only those paid appear in financing.','Changes in estimate are prospective; material errors are corrected retrospectively.','Total comprehensive income = profit or loss + OCI, and that total moves equity.','EPS uses the weighted average number of shares.','LIFO is prohibited under IFRS and allowed under U.S. GAAP.']},
 {'type':'h','t':'Common mistakes'},
 {'type':'ul','items':['Adding the gain on disposal instead of deducting it.','Leaving the equipment purchase out of investing.','Treating an increase in receivables as an inflow because sales grew.','Using net income instead of operating cash flow to judge earnings quality.','Putting declared but unpaid dividends in financing.','Mixing revaluation surplus (OCI) with a disposal gain (profit or loss).','Computing the gross margin on operating profit.','Using year-end share count instead of the weighted average.']},
]

en['summary'] = [
 {'type':'ul','items':[
   'The four statements are one model: profit links profit or loss to equity, and the indirect method links profit to cash.',
   'The balance sheet is a classified snapshot measured on several bases, not one.',
   'The multi-step income statement separates gross, operating, pre-tax and net results.',
   'OCI holds items that bypass profit, and profit plus OCI moves equity.',
   'Dividends reduce retained earnings when declared; only paid dividends appear in financing.',
   'The indirect method converts profit to cash: add non-cash items, remove non-operating items, adjust working capital.',
   'IFRS and U.S. GAAP differences in inventory, revaluation and development costs block direct comparison until adjusted.',
   'The notes are part of the statements: without them the policies, estimates and risks are invisible.']},
]

en['mcq'] = [
 {'q':'Sales are 1,200,000, cost of sales 720,000 and operating expenses 180,000. What is the gross margin?',
  'opts':['25%','40%','18%','60%'],'a':1,
  'why':'Gross profit = 480,000, margin = 480,000 ÷ 1,200,000 = 40%. Including operating expenses gives 25%, which is the operating margin.'},
 {'q':'Net income 216,000; depreciation 40,000; gain on disposal 15,000; receivables up 60,000; inventory down 25,000; payables up 30,000; accruals up 10,000. Operating cash flow is:',
  'opts':['156,000','246,000','221,000','191,000'],'a':1,
  'why':'216,000 + 40,000 − 15,000 − 60,000 + 25,000 + 30,000 + 10,000 = 246,000. Adding the gain instead of deducting it gives 276,000, a common error.'},
 {'q':'Which item is added back to net income in the indirect method?',
  'opts':['Gain on disposal of equipment','Increase in receivables','Depreciation expense','Repayment of long-term debt'],'a':2,
  'why':'Depreciation reduced profit without using cash, so it is added back. The gain is deducted, receivables are deducted, and debt repayment belongs to financing.'},
 {'q':'Opening retained earnings 400,000; net income 216,000; dividends declared 60,000 of which 45,000 paid. Closing retained earnings are:',
  'opts':['556,000','571,000','616,000','541,000'],'a':0,
  'why':'Declared dividends reduce retained earnings in full when declared, so 400,000 + 216,000 − 60,000 = 556,000. Only the 45,000 paid appears in financing.'},
 {'q':'Which statement about inventory costing is correct?',
  'opts':['LIFO is allowed under IFRS and prohibited under U.S. GAAP','LIFO is prohibited under IFRS and allowed under U.S. GAAP','Both prohibit LIFO','Both allow LIFO'],'a':1,
  'why':'IAS 2 prohibits LIFO while U.S. GAAP permits it, so comparability requires an adjustment before analysis.'},
 {'q':'Equipment costing 90,000 with accumulated depreciation of 55,000 was sold for 50,000, and equipment of 300,000 was bought. Investing cash flow is:',
  'opts':['(250,000)','(300,000)','(235,000)','(265,000)'],'a':0,
  'why':'Proceeds of 50,000 less purchases of 300,000 = (250,000). The 15,000 gain is a profit or loss figure and is removed from operating, not added to investing.'},
]

en['essay'] = [
 {'q':'Explain why net income differs from operating cash flow and how the indirect method reconciles them.',
  'a':['Profit is accrual based: revenue is recognised when control passes and expenses are matched to the same period regardless of cash movement, so profit can exist without cash and cash can arrive without profit.',
      'The indirect method starts from net income and reverses that: non-cash items such as depreciation are added back, non-operating items such as a disposal gain are removed, and working capital movements are adjusted — receivables increases deducted, inventory decreases added, payables and accruals added.',
      'The result measures cash actually generated by operations, which is what tests earnings quality and the ability to service obligations without outside funding.']},
 {'q':'Using the worked example, compute operating cash flow and comment on earnings quality if the receivables increase came from credit sales.',
  'a':['Operating cash flow = 216,000 + 40,000 − 15,000 − 60,000 + 25,000 + 30,000 + 10,000 = 246,000.',
      'Quality looks acceptable: cash flow exceeds net income by about 14%, so profit is cash-backed rather than pure accrual.',
      'Two cautions: the receivables increase is 5% of sales and, if it keeps growing faster than sales, collection is weakening; and 25,000 of the inflow came from running down inventory, which does not repeat, so sustainable operating cash flow is closer to 221,000.']},
]

en['formulas'] = [
 {'n':'Balance sheet equation','f':'Assets = liabilities + equity','note':'Use it to find a missing figure'},
 {'n':'Gross profit','f':'Sales − cost of sales','note':'Basis of the gross margin'},
 {'n':'Operating profit','f':'Gross profit − selling and administrative costs','note':'Before interest and tax'},
 {'n':'Total comprehensive income','f':'Profit or loss + OCI','note':'This total moves equity'},
 {'n':'Retained earnings','f':'Opening + profit − dividends declared','note':'Prior period errors adjust the opening balance'},
 {'n':'Operating cash flow (indirect)','f':'Net income ± non-cash items ± working capital change','note':'Asset increase deducts, liability increase adds'},
 {'n':'Basic EPS','f':'(Net income − preference dividends) ÷ weighted average shares','note':'Weight shares issued during the year'},
 {'n':'Gross margin','f':'Gross profit ÷ sales','note':'Measures pricing power and production cost'},
]

data = {
 'slug':'p1-01',
 'crumb_ar':'الجزء الأول · القسم أ · الموضوع ١',
 'crumb_en':'Part 1 · Section A · Topic 1',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p1-01.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
