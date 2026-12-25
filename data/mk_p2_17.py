# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'أخلاقيات الأعمال وأنواع الاحتيال'
ar['sub'] = 'الجزء الثاني · القسم و — معنى الأخلاق في العمل، وأصحاب المصلحة، ومثلث الاحتيال، وأنواع الاحتيال الثلاثة، وأعلامه الحمراء، والكشف والتحقيق، مع أمثلة رقمية محلولة.'

ar['tree'] = [
 {'t':'لماذا الأخلاق','kids':[
   'الثقة تخفض تكلفة التعامل','القانون حد أدنى والأخلاق أعلى',
   'القرار الأخلاقي قرار طويل الأجل']},
 {'t':'مثلث الاحتيال','kids':[
   'ضغط وفرصة وتبرير','الفرصة تُغلق بالضوابط',
   'الضغط لا يُدار بالرقابة وحدها']},
 {'t':'أنواع الاحتيال','kids':[
   'اختلاس أصول وتقارير مزيفة','فساد ورشاوى',
   'كل نوع له مؤشراته']},
 {'t':'الأعلام الحمراء','kids':[
   'أنماط لا أدلة','تجميع المؤشرات لا فردها',
   'الإبلاغ عن الشك واجب']},
 {'t':'الكشف والتحقيق','kids':[
   'خط ساخن ومراجعة داخلية','الحفاظ على الأدلة والتسلسل',
   'الدرس يُغلق الثغرة']},
]

s1 = [
 {'type':'p','t':'الأخلاق في العمل ليست زينة تُضاف إلى الإدارة، بل هي ما يجعل التعامل ممكنًا. كل عقد وكل صفقة وكل تقرير يقوم على افتراض أن الطرف الآخر يقول ما يعرفه ويفي بما وعد. وحين تضعف الثقة ترتفع تكلفة كل معاملة: تحقّق أطول، وضمانات أكثر، وسعر أعلى، ووقت أضيع. والسلوك الأخلاقي يخفض هذه التكلفة قبل أن يكون فضيلة.'},
 {'type':'p','t':'والفكرة التي يقوم عليها الفصل: القانون يحدد الحد الأدنى، والأخلاق تحدد ما هو مقبول. كثير من الأفعال قانوني تمامًا وغير أخلاقي: بيع منتج بخصائص مضللة بلا مخالفة نص، أو استغلال ثغرة في عقد، أو ضغط على مورّد بما لا يُلزم به القانون. والمنشأة التي تعمل عند الحد القانوني فقط تعمل في منطقة خطر دائم لأن الحد يتغير والسمعة لا تعود.'},
 {'type':'p','t':'والاحتيال هو الحالة القصوى لهذا الضعف، وهو خداع متعمد لتحقيق منفعة. وليس خطأً ولا إهمالًا ولا تقديرًا خاطئًا: فيه نية وقرار وتغطية. والتمييز مهم لأن العلاج مختلف: الخطأ يُعالج بالتدريب، والاحتيال يُعالج بالضوابط والكشف والمساءلة.'},
 {'type':'note','t':'القاعدة الحاكمة: الاحتيال يحدث حين يجتمع ضغط وفرصة وتبرير. والضوابط تُغلق الفرصة، والثقافة تخفض التبرير، والضغط يُدار بالعدالة في المعاملة وبقنوات آمنة. وإغلاق عنصر واحد من الثلاثة يمنع الحادثة قبل أن تبدأ.'},
]

s2 = [
 {'type':'h','t':'١) الأخلاق وأصحاب المصلحة'},
 {'type':'p','t':'المنشأة مسؤولة أمام جماعات متعددة: المالكون، والعاملون، والعملاء، والموردون، والمجتمع، والجهات التنظيمية. ولا توجد مصلحة واحدة تُرجَّح دائمًا على غيرها، بل موازنة تُفسَّر وتُعلن. والموازنة التي تُخفى تُنتج قرارات تُبرَّر لاحقًا، وهي أخطر من قرار سيئ مُعلن.'},
 {'type':'p','t':'ومعايير الحكم على القرار الأخلاقي ثلاثة: هل يضر أحدًا؟ وهل يحترم حقوق الآخرين ووعودهم؟ وهل يمكن تعميمه، أي هل يقبله الجميع لو فعله الكل؟ والسؤال الثالث أقوى اختبار عملي، لأن كثيرًا من الممارسات تُبرَّر فرديًا وتنهار حين يتصورها الجميع سلوكًا عامًا.'},
 {'type':'p','t':'والثقافة أهم من الوثائق: منشأة لديها مدونة أخلاقيات ولا أحد يقرأها أسوأ حالًا من منشأة بلا مدونة، لأن الوثيقة تُنشئ وهمًا. والثقافة تُبنى بما يكافئ وبما يعاقب: إذا كوفئ من حقق الرقم بأي طريقة، تعلّم الجميع أن الرقم هو القيمة الوحيدة، وأن المدونة نص للعرض.'},
 {'type':'h','t':'٢) مثلث الاحتيال'},
 {'type':'p','t':'الضغط هو الدافع: التزام مالي شخصي، أو خسارة، أو ضغط لتحقيق هدف أداء. والفرصة هي القدرة على التنفيذ: صلاحية غير مقيدة، أو غياب فصل المهام، أو ضابط غير مُختبر. والتبرير هو الحوار الداخلي: «سأعيدها»، أو «الشركة تدين لي»، أو «الجميع يفعلها».'},
 {'type':'p','t':'والضوابط تستهدف الفرصة لأنها الجزء الذي تستطيع المنشأة التحكم فيه، لكن الاعتماد عليها وحدها يُخفق حين يكون الضغط شديدًا والتبرير متاحًا. ولذلك يُضاف إلى الضوابط عنصران: العدالة في الأجور والمعاملة تُخفف الضغط، والقدوة من الإدارة العليا تُضعف التبرير.'},
 {'type':'p','t':'والفرصة تكبر حين يجمع شخص بين التسجيل والاعتماد والصيانة: من يُدخل القيد ويعتمده ويطابق الحساب يستطيع تغطية أثره. وهذا سبب قاعدة فصل المهام، وقاعدة أخرى: لا أحد يعتمد صرفًا لنفسه، ولا أحد يعدّل بيانات ثم يغلق فرقها.'},
 {'type':'h','t':'٣) أنواع الاحتيال'},
 {'type':'p','t':'النوع الأول اختلاس الأصول: سرقة نقد أو مخزون أو معدات، أو دفع لمورّد وهمي، أو مصاريف شخصية تُقدَّم كتكاليف عمل. وهو الأكثر شيوعًا في الشركات الصغيرة لأنه يحتاج فرصة لا تعقيدًا، وأثره محدود عادة لكنه متكرر.'},
 {'type':'p','t':'والنوع الثاني التقارير المالية المزيفة: تضخيم الإيراد، أو تأخير المصروفات، أو تقييم أصول بأعلى من قيمتها، أو إخفاء التزامات. وهو الأخطر لأنه يخدع كل مستخدمي القوائم: المستثمر والمقرض والموظف، ولأنه غالبًا يبدأ بتقديرات متساهلة ثم يصبح نمطًا يحتاج تغطية أكبر كل سنة.'},
 {'type':'p','t':'والنوع الثالث الفساد: الرشوة، والعمولات السرية، وتضارب المصالح غير المعلن، والتلاعب في العطاءات. وهو الأصعب في الكشف لأنه قد يحدث بموافقة الطرفين ولا يترك أثرًا في الدفاتر إلا في شكل سعر أعلى أو تكلفة غير مبررة.'},
 {'type':'p','t':'وفي كل نوع يكون مرتكبه عادة موظفًا موثوقًا لديه صلاحية ومعرفة، لا شخصًا خارجيًا. وهذا ما يجعل الثقة وحدها ضابطًا ضعيفًا: الاحتيال يأتي من داخل دائرة الثقة، ولذلك يُبنى النظام على افتراض أن الضابط يلزم حتى للأمين.'},
 {'type':'h','t':'٤) الأعلام الحمراء'},
 {'type':'p','t':'العلامة الحمراء نمط يستدعي السؤال لا دليل إدانة: موظف يرفض إجازة، أو يعمل ساعات متأخرة بلا ضرورة، أو يعترض على تدوير المهام، أو يتعامل مع مورد واحد لا يقبله غيره. وأي علامة منفردة لها تفسير بريء، لكن تجمّعها في شخص واحد أو فترة واحدة يستحق فحصًا.'},
 {'type':'p','t':'وفي الأرقام: فروق متكررة صغيرة تُسوّى بقيود، أو نمو إيراد لا يقابله نمو نقد، أو هوامش أعلى من القطاع بلا تفسير، أو تغيّر مفاجئ في المحاسب أو المدقق، أو معاملات قرب نهاية الفترة تُعكس في بدايتها. والنمط أهم من الرقم، لأن الاحتيال يترك نمطًا لا حدثًا.'},
 {'type':'p','t':'والإبلاغ عن الشك واجب مهني، ويُبلَّغ للجهة المحددة في السياسة لا لأي شخص. والقناة الآمنة ضرورية لأن الخوف من الانتقام هو ما يُسكت المبلّغ، والمنشأة التي لا تحمي مبلّغها تفقد أهم وسيلة كشف لديها.'},
 {'type':'h','t':'٥) الكشف والتحقيق'},
 {'type':'p','t':'الكشف يأتي من ثلاث جهات: ضوابط تكشف الشذوذ آليًا، ومراجعة داخلية تختبر عينات، ومبلّغون. والتحقيق يُدار بمنهج محدد: جمع الأدلة أولًا بلا إشعار المشتبه به، والحفاظ على التسلسل والتاريخ، والفصل بين من يحقق ومن يشرف على المشتبه به.'},
 {'type':'p','t':'والخطأ الشائع أن يُستجوب المشتبه به قبل تأمين الأدلة، فيُحذف ملف أو يُعدّل قيد. والترتيب الصحيح: تأمين البيانات والصلاحيات، ثم التحليل، ثم المقابلة. والتحقيق ليس محاكمة، بل جمع وقائع تُسلَّم إلى الجهة المختصة.'},
 {'type':'p','t':'وبعد الحادثة يُغلق الدرس الثغرة: أي ضابط فشل؟ وأي صلاحية كانت واسعة؟ وهل كان الإشراف موجودًا؟ والمنشأة التي تكتفي بمعاقبة الفاعل ولا تُصلح الثغرة تستقبل الحالة نفسها من شخص آخر بعد أشهر، لأن الفرصة ما زالت مفتوحة.'},
]

s3 = [
 {'type':'p','t':'في القوائم، يظهر الاحتيال في صورة أرقام مشروعة: إيراد مؤجل أُعلن مبكرًا، أو مصروف رأسمالي بدل تشغيلي، أو مخصص ناقص، أو مخزون مقيّم بأعلى من قيمته. ولذلك لا يُكشف بالقراءة السطحية بل بمقارنة النقد بالأرباح، ودوران المخزون، ونسبة المخصصات إلى المبيعات عبر سنوات.'},
 {'type':'p','t':'وفي الإفصاح، تُعلن مدونة السلوك وسياسة تضارب المصالح وقنوات الإبلاغ، وتُذكر أي مخالفات جوهرية أو غرامات. وتُفصح المنشأة عن إجراءاتها في حال وجود شك في احتيال جوهري، وعن نتائج التحقيق إذا كانت مؤثرة في القوائم. وإخفاء حادثة احتيال صغيرة يُنتج شكًا في كل الأرقام بعدها.'},
 {'type':'p','t':'وفي التطبيق الإداري، يُدار برنامج مكافحة الاحتيال بأربعة عناصر: تقييم مخاطر الاحتيال، وضوابط وقائية، وكشف بمؤشرات، وتحقيق بمنهج. ويُضاف إليها عنصر خامس هو الثقافة، لأن البرنامج الذي يعمل في بيئة تكافئ النتائج بأي ثمن يبقى وثيقة على رف.'},
]

s4 = [
 {'type':'h','t':'المثال ١: تحليل اختلاس نقدي بسيط'},
 {'type':'p','t':'أمين صندوق يتقاضى مبيعات نقدية يومية ٢٠٬٠٠٠، ويُودع ١٨٬٥٠٠ فقط، ويُسجّل الفرق في حساب «مصاريف متنوعة». استمر النمط ٦٠ يوم عمل.'},
 {'type':'calc','title':'حجم الخسارة','lines':[['الفرق اليومي','٢٠٬٠٠٠ − ١٨٬٥٠٠ = ١٬٥٠٠'],['عدد الأيام','٦٠'],['الخسارة الكلية','١٬٥٠٠ × ٦٠ = ٩٠٬٠٠٠'],['نسبة الفرق','١٬٥٠٠ ÷ ٢٠٬٠٠٠ = ٧٫٥٪']]},
 {'type':'p','t':'القراءة: الحساب يكشف الحجم، والكشف جاء من نمط لا من رقم: بند «مصاريف متنوعة» متكرر بنفس المقدار تقريبًا. والضابط المفقود هو مطابقة الإيداع بالمبيعات يوميًا، والضابط المساعد تدوير المهام حتى لا يبقى شخص واحد على النقدية طويلًا.'},
 {'type':'h','t':'المثال ٢: تضخيم إيراد في نهاية الفترة'},
 {'type':'p','t':'شركة أعلنت إيرادًا ٥٬٠٠٠٬٠٠٠ في السنة الرابعة، منها ٦٠٠٬٠٠٠ شُحنت في الأسبوع الأخير بشرط حق الإرجاع وبلا تحصيل.'},
 {'type':'calc','title':'أثر التصحيح','lines':[['الإيراد المعلن','٥٬٠٠٠٬٠٠٠'],['الإيراد غير المستحق','٦٠٠٬٠٠٠'],['الإيراد المصحح','٤٬٤٠٠٬٠٠٠'],['نسبة التضخيم','٦٠٠٬٠٠٠ ÷ ٤٬٤٠٠٬٠٠٠ = ١٣٫٦٪'],['أثر الضريبة ٢٥٪','الربح ينخفض ٤٥٠٬٠٠٠ بعد الضريبة']]},
 {'type':'p','t':'القراءة: تضخيم ١٣٫٦٪ ليس هامشيًا، وأثره في الربح بعد الضريبة ٤٥٠٬٠٠٠. والعلامة الحمراء كانت في المقارنة: نمو إيراد ٣٠٪ مع نمو نقد من العملاء ٥٪ وارتفاع المدينين ٤٠٪. الإيراد ينمو والنقد لا يلحق به، وهذا أول ما يُفحص.'},
 {'type':'h','t':'المثال ٣: تقييم فرصة الاحتيال بالضوابط'},
 {'type':'p','t':'ثلاث وظائف شراء: الأولى تُعتمد فيها الطلبات ويُدفع للمورّد من نفس الشخص، والثانية تُعتمد الطلبات ويُدفع من الخزانة، والثالثة تُضاف مطابقة المورد بقائمة معتمدة.'},
 {'type':'table','title':'تقدير أثر الضوابط','head':['الترتيب','الضوابط الفعّالة','احتمال الاحتيال','الأثر المتوقع'],'rows':[
   ['الأول','لا فصل مهام','٣٥٪','١٢٠٬٠٠٠'],
   ['الثاني','فصل بين الاعتماد والدفع','١٢٪','٤١٬٠٠٠'],
   ['الثالث','فصل + قائمة موردين معتمدة','٤٪','١٣٬٧٠٠']]},
 {'type':'p','t':'القراءة: إضافة الضوابط خفّضت الأثر المتوقع من ١٢٠٬٠٠٠ إلى ١٣٬٧٠٠، أي بوفورات متوقعة ١٠٦٬٣٠٠. وتكلفة الضابط تُقارن بهذا الرقم لا بالأثر الكامل، لأن الضابط يخفض الاحتمال ولا يزيله. وهذا هو التقييم الاقتصادي للضوابط الوقائية.'},
]

s5 = [
 {'type':'ul','t':'نقاط للحفظ','items':[
   'القانون حد أدنى والأخلاق أعلى، والثقة تخفض تكلفة التعامل.',
   'مثلث الاحتيال: ضغط وفرصة وتبرير، والضوابط تُغلق الفرصة.',
   'أنواع الاحتيال: اختلاس أصول، تقارير مالية مزيفة، فساد.',
   'التقارير المزيفة أخطرها لأنها تخدع كل المستخدمين.',
   'العلامة الحمراء نمط يستدعي السؤال لا دليل إدانة.',
   'فصل المهام يمنع جمع التسجيل والاعتماد والصيانة.',
   'تأمين الأدلة قبل الاستجواب.',
   'إغلاق الثغرة بعد الحادثة أهم من معاقبة الفاعل.']},
 {'type':'h','t':'أخطاء شائعة'},
 {'type':'p','t':'الخطأ الأول: اعتبار الالتزام القانوني كافيًا. الثاني: الثقة كضابط وحيد. الثالث: الاعتماد على مدونة بلا ثقافة. الرابع: الاستجواب قبل تأمين الأدلة. الخامس: معاقبة الفاعل بلا إصلاح الثغرة. السادس: قراءة كل علامة حمراء منفردة فتُفسَّر براءة دائمًا.'},
 {'type':'p','t':'والخطأ السابع: الخلط بين الخطأ والاحتيال، فتُعاقب أخطاء تقدير كأنها خداع ويُتهاون في خداع حقيقي لأنه صغير. الثامن: إخفاء حادثة صغيرة عن الإدارة خشية السمعة، فيكبر الأثر ويصبح إخفاؤه هو المشكلة. التاسع: تركيز الضوابط على النقد وحده وإغفال المخزون والموردين، وهما مدخلان شائعان.'},
]

ar['summary'] = [
 {'type':'p','t':'الأخلاق تحفظ الثقة التي يقوم عليها التعامل، والقانون حدها الأدنى. والاحتيال خداع متعمد يحدث حين يجتمع ضغط وفرصة وتبرير، ويأخذ ثلاثة أشكال: اختلاس أصول، وتقارير مالية مزيفة، وفساد. والضوابط تُغلق الفرصة، والثقافة تخفض التبرير، والقنوات الآمنة تكشف ما لا تكشفه الأرقام. والكشف يعتمد على الأنماط لا الأحداث، والتحقيق يبدأ بتأمين الأدلة، وينتهي بإغلاق الثغرة لا بمعاقبة شخص.'},
]

ar['formulas'] = [
 {'n':'الخسارة من اختلاس متكرر','f':'الفرق اليومي × عدد الأيام','note':'يُستخدم لتقدير الحجم قبل التحقيق'},
 {'n':'نسبة تضخيم الإيراد','f':'الإيراد غير المستحق ÷ الإيراد المصحح','note':'أدق من نسبته إلى المعلن'},
 {'n':'الأثر المتوقع للاحتيال','f':'الخسارة المحتملة × احتمال الحدث','note':'يُقارن بتكلفة الضوابط'},
 {'n':'وفورات الضابط','f':'الأثر المتوقع قبل − بعد','note':'تُقارن بتكلفة الضابط'},
 {'n':'نسبة النقد إلى الإيراد','f':'التحصيلات النقدية ÷ الإيراد','note':'انخفاضها مع نمو الإيراد علامة حمراء'},
]

ar['mcq'] = [
 {'q':'ما عناصر مثلث الاحتيال؟','opts':['ضغط وفرصة وتبرير','نية وخطأ وإهمال','رقم وصلاحية وتقرير','مدقق ومحاسب ومورد'],'a':0,'why':'اجتماع الثلاثة ينتج الحادثة، والضوابط تُغلق الفرصة.'},
 {'q':'أي نوع احتيال يعد الأخطر على مستخدمي القوائم؟','opts':['التقارير المالية المزيفة','اختلاس نقد بسيط','سرقة معدات','مصاريف سفر مبالغ فيها'],'a':0,'why':'لأنها تخدع كل مستخدمي القوائم وتتكرر سنويًا.'},
 {'q':'موظف يُدخل القيد ويعتمده ويطابق الحساب. أي ضابط مفقود؟','opts':['فصل المهام','التأمين على الأصول','تدوير المدقق الخارجي','الاعتماد المزدوج للدفع فقط'],'a':0,'why':'جمع التسجيل والاعتماد والمطابقة يسمح بتغطية الأثر.'},
 {'q':'ما الترتيب الصحيح عند الاشتباه في احتيال؟','opts':['تأمين الأدلة ثم التحليل ثم المقابلة','المقابلة ثم جمع الأدلة','إبلاغ المشتبه به أولًا','إبلاغ كل الفريق'],'a':0,'why':'الاستجواب أولًا يسمح بحذف الأدلة أو تعديل القيود.'},
 {'q':'علامة حمراء منفردة مثل رفض الموظف الإجازة تعني؟','opts':['نمطًا يستدعي السؤال لا دليل إدانة','إدانة مؤكدة','لا معنى لها إطلاقًا','خطأً محاسبيًا'],'a':0,'why':'لها تفسير بريء غالبًا، لكن تجمّع المؤشرات يستحق فحصًا.'},
 {'q':'نما الإيراد ٣٠٪ ونمت التحصيلات النقدية ٥٪. ما القراءة؟','opts':['علامة حمراء تستدعي فحص سياسة الإيراد والمدينين','نمو صحي','أثر تضخم فقط','خطأ في التصنيف'],'a':0,'why':'الإيراد ينمو والنقد لا يلحقه، وهو أول ما يُفحص.'},
 {'q':'أثر متوقع للاحتيال ١٢٠٬٠٠٠ خُفّض إلى ١٣٬٧٠٠ بضوابط تكلفتها ٣٠٬٠٠٠. صافي المنفعة؟','opts':['٧٦٬٣٠٠','١٠٦٬٣٠٠','١٣٬٧٠٠','١٢٠٬٠٠٠'],'a':0,'why':'الوفورات ١٠٦٬٣٠٠ ناقص التكلفة ٣٠٬٠٠٠ = ٧٦٬٣٠٠.'},
 {'q':'ما أهم خطوة بعد ثبوت حادثة احتيال؟','opts':['إغلاق الثغرة التي سمحت بها','معاقبة الفاعل فقط','إخفاء الحادثة لحماية السمعة','تغيير المدقق'],'a':0,'why':'معاقبة بلا إصلاح تُنتج الحالة نفسها من شخص آخر.'},
]

ar['essay'] = [
 {'q':'اشرح مثلث الاحتيال وكيف تتعامل المنشأة مع كل عنصر.','a':[
   'الضغط: دافع مالي أو ضغط أداء، ويُدار بالعدالة في المعاملة والأجور وبأهداف واقعية.',
   'الفرصة: صلاحية أو غياب فصل مهام، وتُغلق بالضوابط والاختبار والتدوير.',
   'التبرير: حوار داخلي يسمح بالفعل، ويُضعف بالقدوة والسياسة الواضحة والمساءلة المتسقة.',
   'الضوابط تستهدف الفرصة أساسًا لأنها ما تتحكم فيه المنشأة، لكنها لا تكفي وحدها.',
   'النتيجة أن العلاج يجمع ضوابط وثقافة وعدالة، لا عنصرًا واحدًا.']},
 {'q':'قارن بين أنواع الاحتيال الثلاثة من حيث الأثر وطرق الكشف.','a':[
   'اختلاس الأصول: الأكثر شيوعًا وأثره محدود ومتكرر، ويُكشف بمطابقة الإيداع والنقد والجرد.',
   'التقارير المزيفة: الأخطر لأنه يخدع كل المستخدمين، ويُكشف بمقارنة النقد بالأرباح ودوران الأصول والمخصصات.',
   'الفساد: الأصعب كشفًا لأنه بموافقة طرفين ولا يترك أثرًا إلا في سعر أو تكلفة، ويُكشف بمقارنة الأسعار وقائمة الموردين.',
   'في الأنواع الثلاثة يكون المرتكب عادة من داخل دائرة الثقة ولديه صلاحية ومعرفة.']},
 {'q':'كيف يُدار تحقيق في احتيال بما يحفظ الأدلة والعدالة؟','a':[
   'تأمين البيانات والصلاحيات والملفات قبل أي إشعار للمشتبه به.',
   'تحليل الوقائع وتحديد النطاق والمدة والأطراف.',
   'الفصل بين من يحقق ومن يشرف على المشتبه به لضمان الحياد.',
   'المقابلة بعد اكتمال الأدلة، وتسجيل الوقائع لا الأحكام.',
   'تسليم النتائج للجهة المختصة، ثم إغلاق الثغرة وتحديث الضوابط.']},
]

en = {}
en['title'] = 'Business ethics and types of fraud'
en['sub'] = 'Part 2 · Section F — what ethics means at work, stakeholders, the fraud triangle, the three types of fraud, red flags, detection and investigation, with worked examples.'

en['tree'] = [
 {'t':'Why ethics','kids':[
   'Trust lowers the cost of dealing','Law is the floor, ethics above it',
   'An ethical decision is a long-term one']},
 {'t':'The fraud triangle','kids':[
   'Pressure, opportunity, rationalization','Controls close the opportunity',
   'Pressure is not fixed by controls alone']},
 {'t':'Types of fraud','kids':[
   'Asset misappropriation, false reporting','Corruption and bribery',
   'Each has its own indicators']},
 {'t':'Red flags','kids':[
   'Patterns, not proof','Read them together, not alone',
   'Reporting a suspicion is a duty']},
 {'t':'Detection and investigation','kids':[
   'Hotline and internal audit','Secure evidence and its chain',
   'The lesson closes the gap']},
]

e1 = [
 {'type':'p','t':'Ethics at work is not decoration added to management, it is what makes dealing possible. Every contract, deal and report rests on the assumption that the other side says what it knows and does what it promised. When trust weakens, every transaction costs more: longer checks, more guarantees, higher prices, wasted time. Ethical conduct lowers that cost before it is a virtue.'},
 {'type':'p','t':'The idea behind this chapter: law sets the floor, ethics set what is acceptable. Many acts are perfectly legal and unethical: selling a product with misleading features without breaking a rule, exploiting a contract gap, pressing a supplier in ways the law does not forbid. A company operating at the legal floor lives in permanent danger, because the floor moves and reputation does not come back.'},
 {'type':'p','t':'Fraud is the extreme case of that weakness: intentional deception for gain. It is not an error, a lapse or a wrong estimate; it has intent, decision and cover-up. The distinction matters because the remedy differs: errors are fixed by training, fraud by controls, detection and accountability.'},
 {'type':'note','t':'The governing rule: fraud happens where pressure, opportunity and rationalization meet. Controls close the opportunity, culture lowers the rationalization, and pressure is managed by fair treatment and safe channels. Closing one of the three prevents the act before it starts.'},
]

e2 = [
 {'type':'h','t':'1) Ethics and stakeholders'},
 {'type':'p','t':'A company answers to several groups: owners, employees, customers, suppliers, society and regulators. No single interest always prevails; there is a balance that must be explained and stated. A balance kept hidden produces decisions justified afterwards, which is worse than a bad decision openly made.'},
 {'type':'p','t':'Three tests judge an ethical decision: does it harm anyone? does it respect the rights and promises of others? can it be universalized, would everyone accept it if all did it? The third is the strongest practical test, because many practices survive individual justification and collapse when everyone imagines doing them.'},
 {'type':'p','t':'Culture matters more than documents: a company with a code nobody reads is worse off than one with no code, because the document creates an illusion. Culture is built by what is rewarded and punished: reward whoever hits the number by any means and everyone learns the number is the only value and the code is for display.'},
 {'type':'h','t':'2) The fraud triangle'},
 {'type':'p','t':'Pressure is the motive: personal debt, a loss, a performance target. Opportunity is the ability to act: unlimited authority, no segregation of duties, an untested control. Rationalization is the inner argument: I will pay it back, the company owes me, everyone does it.'},
 {'type':'p','t':'Controls target opportunity because it is the part the company can control, but controls alone fail where pressure is severe and rationalization is available. That is why two more elements are added: fair pay and treatment reduce pressure, and visible leadership conduct weakens rationalization.'},
 {'type':'p','t':'Opportunity grows where one person records, approves and reconciles: whoever enters an entry, approves it and reconciles the account can cover its effect. Hence segregation of duties, and a second rule: nobody approves a payment to themselves, and nobody changes data then clears the resulting difference.'},
 {'type':'h','t':'3) Types of fraud'},
 {'type':'p','t':'The first is asset misappropriation: stealing cash, inventory or equipment, paying a fictitious supplier, or presenting personal expenses as business cost. It is the most common in small companies because it needs opportunity rather than sophistication, and its effect is usually limited but repeated.'},
 {'type':'p','t':'The second is fraudulent financial reporting: inflating revenue, deferring expenses, overvaluing assets, hiding liabilities. It is the most dangerous because it deceives every user of the statements, investor, lender and employee, and because it usually starts with lenient estimates then becomes a pattern needing more cover each year.'},
 {'type':'p','t':'The third is corruption: bribery, secret commissions, undisclosed conflicts of interest, bid rigging. It is the hardest to detect because it may happen with both parties consenting and leaves no trace in the books beyond a higher price or an unexplained cost.'},
 {'type':'p','t':'In every type the perpetrator is usually a trusted employee with authority and knowledge, not an outsider. That is what makes trust a weak control: fraud comes from inside the circle of trust, so the system is built on the assumption that controls apply even to the honest.'},
 {'type':'h','t':'4) Red flags'},
 {'type':'p','t':'A red flag is a pattern that invites a question, not proof of guilt: an employee refusing leave, working late without need, resisting rotation, or dealing with a single supplier nobody else accepts. Any one flag has an innocent explanation, but several together in one person or one period deserve examination.'},
 {'type':'p','t':'In the numbers: small repeated differences cleared by journals, revenue growth with no matching cash growth, margins above the sector with no explanation, an abrupt change of accountant or auditor, or transactions near period end reversed at the start of the next. The pattern matters more than the figure, because fraud leaves a pattern rather than an event.'},
 {'type':'p','t':'Reporting a suspicion is a professional duty, to the party the policy names, not to anyone. A safe channel is essential because fear of retaliation is what silences a reporter, and a company that does not protect its reporter loses its most important detection tool.'},
 {'type':'h','t':'5) Detection and investigation'},
 {'type':'p','t':'Detection comes from three sources: controls that flag anomalies automatically, internal audit that tests samples, and people who report. An investigation follows a set order: gather evidence before notifying the suspect, preserve dates and chain of custody, and separate the investigator from anyone supervising the suspect.'},
 {'type':'p','t':'The common error is interviewing the suspect before securing evidence, so a file is deleted or an entry changed. The right order is to secure data and access, then analyse, then interview. An investigation is not a trial, it gathers facts for the proper authority.'},
 {'type':'p','t':'After the event, the lesson closes the gap: which control failed, which authority was too wide, was supervision present? A company that only punishes the person receives the same case from someone else months later, because the opportunity is still open.'},
]

e3 = [
 {'type':'p','t':'In the statements fraud appears as legitimate-looking numbers: revenue recognized early, a cost capitalized instead of expensed, a short allowance, inventory valued above its worth. It is therefore not found by surface reading but by comparing cash with profit, inventory turnover, and allowances as a share of sales across years.'},
 {'type':'p','t':'Disclosure covers the code of conduct, the conflict of interest policy and reporting channels, and any material violations or fines. A company discloses its response to a suspected material fraud and the outcome where it affects the statements. Hiding a small fraud makes every number afterwards suspect.'},
 {'type':'p','t':'In management use, an anti-fraud programme has four elements: a fraud risk assessment, preventive controls, detection indicators, and investigation method. A fifth is culture, because a programme operating where results are rewarded at any cost stays a document on a shelf.'},
]

e4 = [
 {'type':'h','t':'Example 1: analysing simple cash theft'},
 {'type':'p','t':'A cashier takes daily sales of 20,000, deposits only 18,500, and records the difference in a miscellaneous expense account. The pattern ran for 60 working days.'},
 {'type':'calc','title':'Size of the loss','lines':[['Daily difference','20,000 − 18,500 = 1,500'],['Number of days','60'],['Total loss','1,500 × 60 = 90,000'],['Difference as a share','1,500 ÷ 20,000 = 7.5%']],
 },
 {'type':'p','t':'Reading: the arithmetic measures the size, and detection came from a pattern rather than a number: a miscellaneous line repeating at almost the same amount. The missing control is daily matching of deposit to sales, and the supporting control is rotation so one person does not hold the cash for long.'},
 {'type':'h','t':'Example 2: inflating revenue at period end'},
 {'type':'p','t':'A company reported revenue of 5,000,000 in year four, of which 600,000 was shipped in the last week on returnable terms and uncollected.'},
 {'type':'calc','title':'Effect of the correction','lines':[['Reported revenue','5,000,000'],['Revenue not earned','600,000'],['Corrected revenue','4,400,000'],['Inflation as a share','600,000 ÷ 4,400,000 = 13.6%'],['Effect at 25% tax','Profit falls 450,000 after tax']]},
 {'type':'p','t':'Reading: inflating revenue by 13.6% is not marginal, and its after-tax profit effect is 450,000. The red flag was comparative: revenue up 30% while cash collected from customers rose 5% and receivables rose 40%. Revenue grows and cash does not follow, which is the first thing to examine.'},
 {'type':'h','t':'Example 3: assessing fraud opportunity through controls'},
 {'type':'p','t':'Three purchasing arrangements: the first has one person approving orders and paying suppliers; the second separates approval from payment by the treasury; the third adds supplier matching to an approved list.'},
 {'type':'table','title':'Estimated effect of controls','head':['Arrangement','Effective controls','Fraud probability','Expected effect'],'rows':[
   ['First','No segregation','35%','120,000'],
   ['Second','Approval separated from payment','12%','41,000'],
   ['Third','Separation plus approved supplier list','4%','13,700']]},
 {'type':'p','t':'Reading: adding controls cut the expected effect from 120,000 to 13,700, an expected saving of 106,300. The cost of the control is compared with that saving rather than the full loss, because a control lowers probability and does not remove it. That is the economic test of a preventive control.'},
]

e5 = [
 {'type':'ul','t':'Memory points','items':[
   'Law is the floor and ethics sit above it; trust lowers the cost of dealing.',
   'The fraud triangle: pressure, opportunity, rationalization, and controls close opportunity.',
   'Three types: asset misappropriation, fraudulent reporting, corruption.',
   'Fraudulent reporting is the most dangerous because it deceives all users.',
   'A red flag invites a question, it is not proof.',
   'Segregation prevents recording, approving and reconciling in one hand.',
   'Secure evidence before interviewing.',
   'Closing the gap matters more than punishing the person.']},
 {'type':'h','t':'Common mistakes'},
 {'type':'p','t':'Treating legal compliance as sufficient. Trust as the only control. A code with no culture. Interviewing before securing evidence. Punishing without fixing the gap. Reading each red flag alone so every one is explained innocently.'},
 {'type':'p','t':'Also: confusing an error with fraud, so estimation mistakes are punished as deception while real deception is tolerated because it is small. Hiding a small incident from management to protect reputation, so the effect grows and the hiding becomes the problem. Focusing controls on cash alone and neglecting inventory and suppliers, two common entry points.'},
]

en['summary'] = [
 {'type':'p','t':'Ethics preserves the trust that dealing rests on, and law is its floor. Fraud is intentional deception where pressure, opportunity and rationalization meet, and it takes three forms: asset misappropriation, fraudulent reporting and corruption. Controls close opportunity, culture lowers rationalization, and safe channels reveal what numbers cannot. Detection relies on patterns rather than events, and investigation starts by securing evidence and ends by closing the gap, not by punishing one person.'},
]

en['formulas'] = [
 {'n':'Loss from repeated theft','f':'Daily difference × number of days','note':'Sizes the loss before investigation'},
 {'n':'Revenue inflation ratio','f':'Unearned revenue ÷ corrected revenue','note':'More accurate than against reported revenue'},
 {'n':'Expected fraud effect','f':'Potential loss × probability','note':'Compared with control cost'},
 {'n':'Saving from a control','f':'Expected effect before − after','note':'Compared with the cost of the control'},
 {'n':'Cash to revenue ratio','f':'Cash collected ÷ revenue','note':'Falling while revenue grows is a red flag'},
]

en['mcq'] = [
 {'q':'What are the elements of the fraud triangle?','opts':['Pressure, opportunity and rationalization','Intent, error and negligence','Number, authority and report','Auditor, accountant and supplier'],'a':0,'why':'All three together produce the act, and controls close opportunity.'},
 {'q':'Which fraud type is most dangerous to users of the statements?','opts':['Fraudulent financial reporting','Simple cash theft','Equipment theft','Inflated travel expenses'],'a':0,'why':'It deceives every user and tends to repeat each year.'},
 {'q':'An employee records, approves and reconciles the same account. Which control is missing?','opts':['Segregation of duties','Asset insurance','External auditor rotation','Dual approval of payments only'],'a':0,'why':'Recording, approving and reconciling in one hand allows covering the effect.'},
 {'q':'What is the right order on a suspected fraud?','opts':['Secure evidence, analyse, then interview','Interview, then gather evidence','Tell the suspect first','Tell the whole team'],'a':0,'why':'Interviewing first lets evidence be deleted or entries changed.'},
 {'q':'A single red flag such as refusing leave means what?','opts':['A pattern inviting a question, not proof','Certain guilt','Nothing at all','An accounting error'],'a':0,'why':'It usually has an innocent explanation, but clustered flags deserve review.'},
 {'q':'Revenue grew 30% while cash collected grew 5%. How is that read?','opts':['A red flag to examine revenue policy and receivables','Healthy growth','Only inflation','A classification error'],'a':0,'why':'Revenue grows and cash does not follow, the first thing to examine.'},
 {'q':'Expected fraud effect of 120,000 cut to 13,700 by controls costing 30,000. Net benefit?','opts':['76,300','106,300','13,700','120,000'],'a':0,'why':'Saving of 106,300 less 30,000 cost = 76,300.'},
 {'q':'What matters most after a proven fraud?','opts':['Closing the gap that allowed it','Punishing the person only','Hiding it to protect reputation','Changing the auditor'],'a':0,'why':'Punishment without repair brings the same case from someone else.'},
]

en['essay'] = [
 {'q':'Explain the fraud triangle and how a company deals with each element.','a':[
   'Pressure: a financial motive or performance pressure, managed by fair pay and realistic targets.',
   'Opportunity: authority or absent segregation, closed by controls, testing and rotation.',
   'Rationalization: the inner argument permitting the act, weakened by leadership example, clear policy and consistent accountability.',
   'Controls mainly target opportunity because it is what the company controls, but they are not enough alone.',
   'The remedy therefore combines controls, culture and fairness rather than one element.']},
 {'q':'Compare the three types of fraud by effect and detection.','a':[
   'Asset misappropriation: most common, limited but repeated effect, detected by matching deposits, cash counts and inventory counts.',
   'Fraudulent reporting: most dangerous because it deceives all users, detected by comparing cash with profit, asset turnover and allowances.',
   'Corruption: hardest to detect because both parties consent and it leaves no trace beyond a price or cost, detected by price comparison and supplier lists.',
   'In all three the perpetrator is usually inside the circle of trust with authority and knowledge.']},
 {'q':'How is a fraud investigation run to preserve evidence and fairness?','a':[
   'Secure data, access and files before notifying the suspect.',
   'Analyse the facts and define scope, period and parties.',
   'Separate the investigator from anyone supervising the suspect to keep independence.',
   'Interview once evidence is complete, recording facts rather than conclusions.',
   'Hand findings to the proper authority, then close the gap and update controls.']},
]

data = {
 'slug':'p2-17',
 'crumb_ar':'الجزء الثاني · القسم و · الموضوع ١٧',
 'crumb_en':'Part 2 · Section F · Topic 17',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p2-17.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
