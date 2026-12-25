# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'التحليل الحدّي والقرارات'
ar['sub'] = 'الجزء الثاني · القسم ج — التكاليف ذات الصلة والتكاليف الغارقة، وقرارات الطلب الخاص والاستمرار أو السحب، والبيع أو التصنيع الإضافي، واستبدال الأصول، والمورد النادر، مع أمثلة رقمية محلولة.'

ar['tree'] = [
 {'t':'التكلفة ذات الصلة','kids':[
   'تتغير بالقرار وتختلف بين البدائل','التكلفة الغارقة لا تدخل',
   'التكلفة الفرصية تدخل دائمًا']},
 {'t':'قرارات متكررة','kids':[
   'طلب خاص بسعر أقل','الاستمرار أو سحب منتج',
   'البيع أو التصنيع الإضافي']},
 {'t':'الأصول والمورد النادر','kids':[
   'استبدال أصل: الغارق لا يُسترد','ترتيب المنتجات بساعة القيد',
   'التكلفة الفرصية للطاقة']},
 {'t':'أخطاء شائعة','kids':[
   'توزيع الثابت على كل قرار','اعتبار التكلفة الكاملة حدًا أدنى',
   'إهمال أثر القرار على المبيعات الأخرى']},
 {'t':'الإطار','kids':[
   'ما يتغير؟ وبكم؟ وهل هناك بديل أفضل؟','القرار قصير أم طويل الأجل',
   'الأثر على العملاء والموردين']},
]

s1 = [
 {'type':'p','t':'التحليل الحدّي هو تحليل ما يتغير فعلًا إذا اتُّخذ القرار، وما لا يتغير يُستبعد. وهو أنفع أدوات القرار الإداري وأكثرها تعرضًا للخطأ، لأن الأرقام الجاهزة في التقارير مصممة لتوزيع التكلفة الكاملة على المنتجات، لا للإجابة عن سؤال «ماذا يحدث لو؟». ومن يستخدم التكلفة الكاملة في قرار قصير الأجل يرفض قرارات مربحة ويقبل قرارات خاسرة.'},
 {'type':'p','t':'الفكرة التي يقوم عليها الفصل: التكلفة ذات الصلة ثلاثة شروط مجتمعة: أن تكون مستقبلية، وأن تختلف بين البدائل، وأن تكون نقدية أو ذات أثر اقتصادي. والتكلفة الغارقة لا تحقق الشرط الأول ولا الثاني، لأنها دُفعت ولا تتغير بأي قرار. والتكلفة الثابتة الموزعة قد تكون مستقبلية لكنها لا تختلف بين البدائل، فتُستبعد من المقارنة.'},
 {'type':'p','t':'والتكلفة الفرصية هي البند الذي يُنسى أكثر من غيره: إذا استُخدمت طاقة أو أصل في قرار، فالقرار يتحمل قيمة أفضل بديل كان يمكن أن يُستخدم فيه. والطاقة ليست مجانية لأنها موجودة؛ هي مجانية فقط إذا كانت لا تُستخدم في أي شيء آخر. وإهمال التكلفة الفرصية يجعل كل قرار يبدو مربحًا لأن الربح يُقاس مقابل صفر بدلًا من مقابل البديل.'},
 {'type':'note','t':'القاعدة الحاكمة: اسأل ثلاثة أسئلة قبل أي قرار: ما الذي يتغير؟ وبكم؟ وما البديل الذي نتنازل عنه؟ فإن لم تتغير التكلفة بالقرار فهي ليست ذات صلة، وإن لم تُذكر التكلفة الفرصية فالمقارنة ناقصة.'},
]

s2 = [
 {'type':'h','t':'١) التكاليف ذات الصلة والغارقة'},
 {'type':'p','t':'التكلفة الغارقة مثالها الكلاسيكي البحث والتطوير المنفق على منتج، أو سعر أصل مشترى. ومن الخطأ أن يُقال «لا يمكننا التوقف وقد أنفقنا مليونًا»، لأن المليون دُفع في الحالتين، والقرار يجب أن يُبنى على التدفقات المستقبلية فقط. والاستمرار في مشروع فاشل بسبب ما أُنفق عليه يسمى خطأ التكلفة الغارقة، وهو من أكثر الأخطاء تكلفة في الإدارة.'},
 {'type':'p','t':'والتكلفة الملتزم بها تختلف عن الغارقة: هي تكلفة مستقبلية لا يمكن تجنبها لأنها ناتجة عن التزام سابق، مثل إيجار موقع بعقد لا يُلغى. وهي ليست ذات صلة بقرار قصير الأجل لأنها تُدفع في كل البدائل، لكنها تصبح ذات صلة في قرار طويل الأجل كإغلاق الموقع عند انتهاء العقد.'},
 {'type':'h','t':'٢) الطلب الخاص بسعر أقل'},
 {'type':'p','t':'القاعدة: يُقبل الطلب الخاص إذا كان سعره أعلى من التكلفة المتغيرة الإضافية، وكانت هناك طاقة فائضة، ولم يؤثر في السعر العادي. والتكاليف الثابتة لا تدخل لأنها مدفوعة أصلًا، والزيادة في المساهمة تساهم في تغطيتها. والشرط الثاني والثالث هما ما يغيب عن التحليل الحسابي: طلب يستهلك طاقة مستخدمة لمنتج أعلى مساهمة خاسر، وطلب بسعر منخفض قد يفتح بابًا لمطالبات مماثلة من عملاء آخرين.'},
 {'type':'p','t':'وفي الطلب الخاص تظهر تكاليف إضافية يجب ألا تُنسى: تجهيز خاص، وشحن، وعمولات، وتمويل إضافي للمدينين، واحتمال إرجاع. والطلب الذي يبدو مساهمًا بـ٢٠٪ قد يصبح خاسرًا إذا أضفت تكلفة التجهيز والتوريد السريع. والقاعدة أن تُجمع كل التكاليف المتغيرة الإضافية المباشرة، لا التكلفة المتغيرة للوحدة وحدها.'},
 {'type':'h','t':'٣) الاستمرار أو سحب منتج'},
 {'type':'p','t':'القرار يُبنى على المساهمة قبل توزيع التكاليف الثابتة المشتركة، لأن التكاليف المشتركة لا تُلغى بسحب منتج، بل تُعاد توزيعها على الباقي فيزداد عبؤه. والخطأ الشائع أن يُسحب منتج يظهر بخسارة بعد التوزيع، فتنخفض أرباح الشركة لأن المساهمة التي كان يقدمها اختفت والتكاليف المشتركة بقيت.'},
 {'type':'p','t':'والقرار الصحيح يحتاج أيضًا تقدير أثر السحب على مبيعات المنتجات الأخرى: منتج مكمل يسحب مبيعاته معه عند إلغائه، ومنتج منفصل لا يؤثر. وهذا الأثر غير المرئي في التقارير هو ما يقلب القرار، ولهذا تُفحص بيانات المبيعات المشتركة والعملاء الذين يشترون المنتجين معًا.'},
 {'type':'h','t':'٤) البيع أو التصنيع الإضافي'},
 {'type':'p','t':'في المنتجات المشتركة، التكلفة المشتركة قبل نقطة الانفصال غارقة بالنسبة لقرار المعالجة الإضافية، لأنها تُدفع سواء بيع المنتج كما هو أو صُنّع إضافيًا. والقرار يُبنى على مقارنة الإيراد الإضافي بالتكلفة الإضافية للمعالجة، أي مقارنة صافي القيمة عند الانفصال بالقيمة بعد المعالجة.'},
 {'type':'p','t':'والقاعدة: يُصنّع إضافيًا إذا كان الإيراد الإضافي أكبر من التكلفة الإضافية، بصرف النظر عن ربحية المنتج قبل الانفصال. والخطأ الشائع أن تُخصم التكلفة المشتركة من المنتج فتصبح بعض المنتجات خاسرة، فيُقال إن بيعها كما هي أفضل، وهو استنتاج مبني على تكلفة لا تتغير بالقرار.'},
 {'type':'h','t':'٥) استبدال الأصول والمورد النادر'},
 {'type':'p','t':'في قرار استبدال أصل، القيمة الدفترية للأصل القديم لا تدخل لأنها تكلفة غارقة، وما يدخل هو ثمن الشراء الجديد ناقص حصيلة بيع القديم، والوفر في التشغيل، والوفر الضريبي للإهلاك. والقرار قد يكون «لا تستبدل» حتى لو كان الأصل القديم قديماً، إذا كان الوفر في التشغيل أقل من صافي تكلفة الاستبدال.'},
 {'type':'p','t':'وعند وجود مورد نادر، يُرتّب المنتجات بهامش المساهمة لكل وحدة من المورد النادر لا لكل وحدة منتج. ثم يُخصّص المورد للأعلى ترتيبًا، ويُقارن بالطلب المتوقع: إن كان الطلب على الأعلى ترتيبًا أقل من الطاقة، يُنتقل إلى التالي، وتُحسب التكلفة الفرصية لكل قرار يستهلك المورد النادر.'},
]

s3 = [
 {'type':'p','t':'أثر هذه القرارات على القوائم يظهر في تكلفة المبيعات وفي استغلال الطاقة وفي تقدير المخزون. وقرار سحب منتج يغيّر تكوين المخزون وقد يستدعي تخفيض قيمة مواد خاصة لا تُستخدم في منتج آخر، وهي تكلفة تُهمل غالبًا: المواد الخاصة بمنتج مسحوب قد لا تصلح لغيره، فتتحول إلى خسارة كاملة.'},
 {'type':'p','t':'وفي الإفصاح، يهم ذكر أثر أي قرار جوهري على النشاط، وأي خسارة انخفاض قيمة ناتجة عن سحب منتج أو إغلاق خط، وأي التزامات متبقية بعد الإغلاق كتعويضات أو عقود إيجار. والقارئ يفترض أن الإغلاق يوقف التكلفة، والحقيقة أن بعض التكاليف تستمر بعد الإغلاق.'},
 {'type':'p','t':'وفي التطبيق الإداري، يُبنى التحليل على نموذج بسيط: قائمة البدائل في أعمدة، والتكاليف ذات الصلة في صفوف، والفرق في صف أخير. والقاعدة أن تُترك الصفوف غير ذات الصلة خارج الجدول لا بصفر، لأن إدخالها بصفر يوحي بأنها مُقاسة ومُستبعدة بعد تفكير، بينما هي غير مؤثرة أصلًا. والجدول الذي يعرض التكلفة الكاملة بجانب ذات الصلة يكون أنفع للقارئ من جدول يعرض ذات الصلة فقط، لأنه يوضح سبب الاستبعاد.'},
]

s4 = [
 {'type':'h','t':'المثال ١: الطلب الخاص'},
 {'type':'p','t':'الطاقة ٥٠٬٠٠٠ وحدة والمستخدم ٤٢٬٠٠٠. السعر العادي ١٠٠، والتكلفة المتغيرة ٦٠، والثابت ١٬٢٠٠٬٠٠٠. عرض عميل بكمية ٦٬٠٠٠ وحدة بسعر ٦٨ مع تكلفة تجهيز ١٨٬٠٠٠.'},
 {'type':'calc','title':'التحليل','lines':[
   ['المساهمة للوحدة = ٦٨ − ٦٠','٨'],
   ['المساهمة الإجمالية = ٦٬٠٠٠ × ٨','٤٨٬٠٠٠'],
   ['ناقص تكلفة التجهيز','١٨٬٠٠٠'],
   ['صافي المساهمة الإضافية','٣٠٬٠٠٠'],
   ['الطاقة تكفي؟','نعم، ٤٢٬٠٠٠ + ٦٬٠٠٠ = ٤٨٬٠٠٠']]},
 {'type':'p','t':'القرار قبول، لأن الطلب يضيف ٣٠٬٠٠٠ إلى تغطية الثابت. لكن لو كان السعر ٦٢ لكانت المساهمة ٢ للوحدة أي ١٢٬٠٠٠، أقل من تكلفة التجهيز ١٨٬٠٠٠، فيكون القرار رفضًا. ولو كان الطلب ٩٬٠٠٠ وحدة لاستهلك طاقة كانت ستُستخدم في البيع العادي، فيدخل في الحساب أثر التكلفة الفرصية.'},
 {'type':'h','t':'المثال ٢: الاستمرار أو السحب'},
 {'type':'p','t':'ثلاثة منتجات. المنتج (ج): إيراد ٤٠٠٬٠٠٠، متغير ٣١٠٬٠٠٠، حصة من الثابت المشترك ١٢٠٬٠٠٠، فيظهر بخسارة ٣٠٬٠٠٠. والثابت المشترك ٤٠٠٬٠٠٠ لا يُلغى بسحب المنتج.'},
 {'type':'calc','title':'التحليل','lines':[
   ['المساهمة قبل التوزيع = ٤٠٠٬٠٠٠ − ٣١٠٬٠٠٠','٩٠٬٠٠٠'],
   ['النتيجة بعد التوزيع','−٣٠٬٠٠٠'],
   ['أثر السحب على ربح الشركة','−٩٠٬٠٠٠'],
   ['والثابت يُعاد توزيعه على المنتجين الآخرين','بزيادة ١٢٠٬٠٠٠ عليهما']]},
 {'type':'p','t':'سحب المنتج يخفض ربح الشركة ٩٠٬٠٠٠ لا يرفعه ٣٠٬٠٠٠، لأن المساهمة تختفي والتكاليف المشتركة تبقى. والقرار قد يتغير إذا كان المنتج يستهلك طاقة يمكن استخدامها في منتج آخر بمساهمة أعلى، فهنا تدخل التكلفة الفرصية وتُقارن بالـ٩٠٬٠٠٠.'},
 {'type':'h','t':'المثال ٣: البيع أو التصنيع الإضافي'},
 {'type':'p','t':'منتج مشترك تكلفته حتى نقطة الانفصال ٢٠٠٬٠٠٠ لـ١٠٬٠٠٠ وحدة. يُباع كما هو بـ٣٠ للوحدة، أو يُصنّع إضافيًا بتكلفة ٨ للوحدة ويُباع بـ٣٦.'},
 {'type':'calc','title':'التحليل','lines':[
   ['الإيراد عند الانفصال = ١٠٬٠٠٠ × ٣٠','٣٠٠٬٠٠٠'],
   ['الإيراد بعد المعالجة = ١٠٬٠٠٠ × ٣٦','٣٦٠٬٠٠٠'],
   ['الإيراد الإضافي','٦٠٬٠٠٠'],
   ['التكلفة الإضافية = ١٠٬٠٠٠ × ٨','٨٠٬٠٠٠'],
   ['صافي الأثر','−٢٠٬٠٠٠']]},
 {'type':'p','t':'المعالجة الإضافية تخفض النتيجة ٢٠٬٠٠٠، فالقرار البيع عند الانفصال. لاحظ أن التكلفة المشتركة ٢٠٠٬٠٠٠ لم تدخل في الحساب، لأنها تُدفع في الحالتين. ولو دخلت لكانت النتيجة ١٠٠٬٠٠٠ ربح عند الانفصال و٨٠٬٠٠٠ بعده، وهو الفرق نفسه، لكن الطريقة الثانية تُشوش القرار لأنها تُظهر رقمًا مطلقًا بدلًا من الفرق.'},
 {'type':'h','t':'المثال ٤: استبدال أصل'},
 {'type':'p','t':'آلة قديمة قيمتها الدفترية ٨٠٬٠٠٠ ويمكن بيعها بـ٣٠٬٠٠٠. آلة جديدة بـ٢٤٠٬٠٠٠، توفّر ٦٠٬٠٠٠ سنويًا في التشغيل، وعمرها ٥ سنوات، والضريبة ٢٥٪.'},
 {'type':'calc','title':'التحليل','lines':[
   ['صافي تكلفة الاستبدال = ٢٤٠٬٠٠٠ − ٣٠٬٠٠٠','٢١٠٬٠٠٠'],
   ['الوفر السنوي في التشغيل','٦٠٬٠٠٠'],
   ['الوفر بعد الضريبة = ٦٠٬٠٠٠ × ٧٥٪','٤٥٬٠٠٠'],
   ['الوفر على ٥ سنوات','٢٢٥٬٠٠٠'],
   ['القيمة الدفترية ٨٠٬٠٠٠','لا تدخل: غارقة']]},
 {'type':'p','t':'الاستبدال مجدٍ لأن الوفر بعد الضريبة ٢٢٥٬٠٠٠ يتجاوز صافي التكلفة ٢١٠٬٠٠٠، وقبل احتساب الوفر الضريبي للإهلاك الذي يزيد الجدوى. والقيمة الدفترية ٨٠٬٠٠٠ لا تدخل، وهي أكثر ما يوقف القرارات في الواقع لأن الإدارة تشعر بأنها «ستخسر» الرقم، والحقيقة أن الخسارة تحققت بالفعل.'},
]

s5 = [
 {'type':'ul','items':[
  'التكلفة ذات الصلة مستقبلية ومختلفة بين البدائل ونقدية.',
  'التكلفة الغارقة لا تدخل أي قرار.',
  'التكلفة الفرصية تدخل دائمًا ولو لم تُدفع.',
  'الطلب الخاص يُقبل إذا تجاوز السعر التكلفة المتغيرة الإضافية وتوفرت طاقة.',
  'سحب منتج يخفض الربح إذا كانت مساهمته موجبة والثابت مشتركًا.',
  'التكلفة المشتركة لا تدخل قرار المعالجة الإضافية.',
  'القيمة الدفترية لا تدخل قرار الاستبدال.',
  'الترتيب عند مورد نادر بساعة المورد لا بالوحدة.',
  'المواد الخاصة بمنتج مسحوب قد تكون خسارة كاملة.',
  'القرارات طويلة الأجل تحتاج التكلفة الكاملة لا الحدية فقط.'].copy(),
 },
 {'type':'note','t':'خطأ شائع: استخدام التكلفة الكاملة حدًا أدنى للسعر. التكلفة الكاملة تشمل ثابتًا مدفوعًا لا يتغير بالقرار، فتظهر الطلبات الإضافية خاسرة وهي مربحة. الصواب: التكلفة المتغيرة الإضافية مع التكلفة الفرصية.'},
 {'type':'note','t':'خطأ شائع آخر: الاستمرار في مشروع لأن مبلغًا كبيرًا أُنفق عليه. المبلغ غارق، والقرار يُبنى على التدفقات المستقبلية فقط.'},
]

ar['summary'] = [
 {'type':'ul','items':[
  'التحليل الحدّي يسأل ما يتغير بالقرار فقط.',
  'ثلاثة شروط للتكلفة ذات الصلة: مستقبلية، مختلفة، نقدية.',
  'الغارقة تُستبعد والفرصية تُضاف.',
  'الطلب الخاص يُقبل بشرطين: طاقة فائضة وسعر أعلى من المتغير الإضافي.',
  'سحب منتج يُقاس بمساهمته قبل التوزيع.',
  'المعالجة الإضافية تُقاس بالإيراد الإضافي مقابل التكلفة الإضافية.',
  'الاستبدال يُقاس بصافي تكلفة الاستبدال والوفر بعد الضريبة.',
  'المورد النادر يُخصص للأعلى مساهمة لكل ساعة.',
  'المواد الخاصة خسارة محتملة عند سحب منتج.',
  'القرارات الطويلة تحتاج التكلفة الكاملة.'],
 },
 {'type':'p','t':'الخلاصة: اعرض البدائل في جدول، وأدخل ما يتغير فقط، ولا تنسَ التكلفة الفرصية، وأعلن الأثر على المبيعات الأخرى قبل تنفيذ القرار.'},
]

ar['formulas'] = [
 {'n':'التكلفة ذات الصلة','f':'تكلفة مستقبلية تختلف بين البدائل','note':'نقدية أو ذات أثر'},
 {'n':'المساهمة الإضافية للطلب','f':'(السعر − المتغير الإضافي) × الكمية − تكاليف إضافية','note':'داخل الطاقة الفائضة'},
 {'n':'مساهمة المنتج','f':'الإيراد − التكاليف المتغيرة','note':'قبل توزيع المشترك'},
 {'n':'أثر سحب منتج','f':'− مساهمة المنتج ± أثر المبيعات المرتبطة','note':'الثابت المشترك يبقى'},
 {'n':'قرار المعالجة الإضافية','f':'الإيراد الإضافي − التكلفة الإضافية','note':'المشتركة تُستبعد'},
 {'n':'صافي تكلفة الاستبدال','f':'سعر الجديد − حصيلة بيع القديم','note':'القيمة الدفترية تُستبعد'},
 {'n':'المساهمة لكل ساعة مورد','f':'هامش المساهمة للوحدة ÷ ساعات المورد للوحدة','note':'أساس الترتيب'},
 {'n':'الوفر بعد الضريبة','f':'الوفر قبل الضريبة × (١ − الضريبة)','note':'يُضاف الوفر الضريبي للإهلاك'},
]

ar['mcq'] = [
 {'q':'عرض ٦٬٠٠٠ وحدة بسعر ٦٨ وتكلفة متغيرة ٦٠ وتجهيز ١٨٬٠٠٠. ما صافي المساهمة الإضافية؟','opts':['٣٠٬٠٠٠','٤٨٬٠٠٠','١٨٬٠٠٠','١٢٬٠٠٠'],'a':0,'why':'٦٬٠٠٠ × ٨ = ٤٨٬٠٠٠ ناقص ١٨٬٠٠٠ = ٣٠٬٠٠٠.'},
 {'q':'منتج مساهمته ٩٠٬٠٠٠ وحصته من الثابت المشترك ١٢٠٬٠٠٠. ما أثر سحبه على ربح الشركة؟','opts':['−٩٠٬٠٠٠','+٣٠٬٠٠٠','صفر','+١٢٠٬٠٠٠'],'a':0,'why':'المساهمة تختفي والثابت المشترك يبقى، فينخفض الربح ٩٠٬٠٠٠.'},
 {'q':'إيراد إضافي ٦٠٬٠٠٠ وتكلفة إضافية ٨٠٬٠٠٠ للمعالجة. ما القرار؟','opts':['البيع عند الانفصال','التصنيع الإضافي','متساويان','يعتمد على التكلفة المشتركة'],'a':0,'why':'التكلفة الإضافية أكبر من الإيراد الإضافي بـ٢٠٬٠٠٠، والمشتركة لا تدخل.'},
 {'q':'أي تكلفة لا تدخل قرار استبدال أصل؟','opts':['القيمة الدفترية للأصل القديم','سعر الأصل الجديد','حصيلة بيع القديم','الوفر في التشغيل'],'a':0,'why':'القيمة الدفترية غارقة ولا تتغير بالقرار.'},
 {'q':'ما شرطا قبول الطلب الخاص؟','opts':['طاقة فائضة وسعر أعلى من التكلفة المتغيرة الإضافية','موافقة المورد','سعر أعلى من التكلفة الكاملة','زيادة عدد العملاء'],'a':0,'why':'الثابت مدفوع أصلًا، والمساهمة الإضافية تكفي بشرط عدم استهلاك طاقة مستخدمة.'},
 {'q':'كيف تُرتّب المنتجات عند مورد نادر؟','opts':['بهامش المساهمة لكل ساعة من المورد','بهامش المساهمة للوحدة','بسعر البيع','بحجم المبيعات'],'a':0,'why':'المورد النادر يُخصص للأعلى مساهمة لكل وحدة منه.'},
 {'q':'لماذا لا تُستخدم التكلفة الكاملة حدًا أدنى في القرار قصير الأجل؟','opts':['لأنها تشمل ثابتًا مدفوعًا لا يتغير بالقرار','لأنها غير دقيقة','لأنها تُحسب سنويًا','لأنها تشمل الضريبة'],'a':0,'why':'استخدامها يجعل الطلبات المربحة تبدو خاسرة.'},
 {'q':'ما التكلفة الفرصية في قرار يستخدم طاقة فائضة؟','opts':['صفر إن لم يكن للطاقة استخدام بديل','تكلفة الطاقة الثابتة','تكلفة المواد','الضريبة'],'a':0,'why':'الطاقة غير المستخدمة ليس لها بديل، فتكلفتها الفرصية صفر.'},
]

ar['essay'] = [
 {'q':'اشرح شروط التكلفة ذات الصلة، والفرق بين الغارقة والفرصية والملتزم بها.','a':[
   'الشروط: مستقبلية، ومختلفة بين البدائل، ونقدية أو ذات أثر اقتصادي.',
   'الغارقة دُفعت ولا تتغير بأي قرار، فتُستبعد دائمًا.',
   'الفرصية لم تُدفع لكنها تُضاف لأن القرار يتنازل عن بديل.',
   'الملتزم بها مستقبلية لا تُتجنب بسبب التزام سابق، فتُستبعد من القرار قصير الأجل وتدخل في الطويل.']},
 {'q':'كيف يُقيّم قرار سحب منتج يظهر بخسارة بعد توزيع التكاليف المشتركة؟','a':[
   'تُحسب مساهمته قبل التوزيع، وهي الإيراد ناقص التكاليف المتغيرة.',
   'إن كانت المساهمة موجبة فالسحب يخفض ربح الشركة، لأن الثابت المشترك يبقى ويُعاد توزيعه.',
   'يُضاف أثر السحب على مبيعات المنتجات المرتبطة، فقد يسحب معه مبيعات أخرى.',
   'وتُضاف التكلفة الفرصية للطاقة المحررة، فإن كانت ستُستخدم في منتج أعلى مساهمة تغيّر القرار.']},
 {'q':'كيف يُقيّم قرار البيع أو التصنيع الإضافي، ولماذا لا تدخل التكلفة المشتركة؟','a':[
   'يُقارن الإيراد الإضافي بالتكلفة الإضافية للمعالجة.',
   'التكلفة المشتركة قبل نقطة الانفصال تُدفع في الحالتين، فلا تتغير بالقرار.',
   'إدخالها يجعل بعض المنتجات تبدو خاسرة ويقود إلى بيعها عند الانفصال بلا مبرر.',
   'القرار يعتمد على الفرق فقط، ويُعرض في جدول مقارنة بين البديلين.']},
]

en = {}
en['title'] = 'Marginal Analysis and Decisions'
en['sub'] = 'Part 2 · Section C — relevant and sunk costs, special order, keep-or-drop, sell-or-process-further, asset replacement and the scarce resource, with worked numeric examples.'

en['tree'] = [
 {'t':'Relevant cost','kids':['Changes with the decision and differs between alternatives','Sunk cost is excluded','Opportunity cost is always included']},
 {'t':'Recurring decisions','kids':['A special order below normal price','Keep or drop a product','Sell or process further']},
 {'t':'Assets and the scarce resource','kids':['Replacement: sunk cost is not recovered','Rank products by constraint hours','Opportunity cost of capacity']},
 {'t':'Common errors','kids':['Allocating fixed cost to every decision','Treating full cost as a floor','Ignoring the effect on other sales']},
 {'t':'The framework','kids':['What changes, by how much, and what is the alternative','Short-term or long-term','Effect on customers and suppliers']},
]

e1 = [
 {'type':'p','t':'Marginal analysis examines what actually changes if the decision is taken, and excludes what does not. It is the most useful management decision tool and the most error-prone, because the ready numbers in reports are designed to spread full cost over products, not to answer "what happens if?". Using full cost in a short-term decision rejects profitable decisions and accepts loss-making ones.'},
 {'type':'p','t':'The idea this chapter rests on: relevant cost meets three conditions together: it is future, it differs between alternatives, and it is cash or has an economic effect. Sunk cost meets neither the first nor the second, because it has been paid and changes with no decision. An allocated fixed cost may be future but does not differ between alternatives, so it is excluded from the comparison.'},
 {'type':'p','t':'Opportunity cost is the item most often forgotten: if capacity or an asset is used in a decision, the decision carries the value of the best alternative use. Capacity is not free because it exists; it is free only if it has no other use. Ignoring opportunity cost makes every decision look profitable because profit is measured against zero rather than against the alternative.'},
 {'type':'note','t':'The governing rule: ask three questions before any decision: what changes? by how much? and what alternative do we give up? A cost that does not change with the decision is not relevant, and a comparison without opportunity cost is incomplete.'},
]

e2 = [
 {'type':'h','t':'1) Relevant and sunk costs'},
 {'type':'p','t':'The classic sunk cost is research and development already spent on a product, or the price already paid for an asset. It is wrong to say "we cannot stop now, we have spent a million", because the million is spent either way and the decision rests on future flows only. Continuing a failing project because of what was spent is the sunk cost error, one of the most expensive errors in management.'},
 {'type':'p','t':'A committed cost differs from a sunk one: it is future and cannot be avoided because it arises from a prior obligation, such as the rent of a site under a non-cancellable lease. It is not relevant to a short-term decision because it is paid under every alternative, but it becomes relevant in a long-term decision such as closing the site at lease end.'},
 {'type':'h','t':'2) A special order below normal price'},
 {'type':'p','t':'The rule: accept a special order if its price exceeds the incremental variable cost, there is spare capacity, and it does not affect the normal price. Fixed costs are excluded because they are already paid, and the extra contribution helps cover them. The second and third conditions are what arithmetic misses: an order that consumes capacity used by a higher-contribution product loses money, and a low price may open the door to similar claims from other customers.'},
 {'type':'p','t':'A special order also carries incremental costs that must not be forgotten: special setup, freight, commissions, extra financing of receivables and possible returns. An order that looks like a 20% contribution can turn loss-making once setup and expedited supply are added. The rule is to gather every incremental variable cost, not the unit variable cost alone.'},
 {'type':'h','t':'3) Keep or drop a product'},
 {'type':'p','t':'The decision rests on contribution before shared fixed costs, because shared costs are not eliminated by dropping a product; they are reallocated to the rest, whose burden then rises. The common error is to drop a product that shows a loss after allocation, which lowers company profit because the contribution it provided disappears while the shared costs remain.'},
 {'type':'p','t':'The decision also needs an estimate of the effect on other products: a complementary product takes its sales with it when discontinued, and an independent one does not. That effect, invisible in the reports, is what reverses the decision, so joint sales data and customers who buy both products are examined.'},
 {'type':'h','t':'4) Sell or process further'},
 {'type':'p','t':'For joint products, the joint cost before the split-off point is sunk for the processing decision, because it is paid whether the product is sold as is or processed further. The decision compares incremental revenue with the incremental processing cost, that is the net value at split-off against the value after processing.'},
 {'type':'p','t':'The rule: process further where incremental revenue exceeds incremental cost, regardless of the product\'s profitability before split-off. The common error is to deduct the joint cost, making some products appear loss-making and leading to the conclusion that selling them as is is better, a conclusion built on a cost that does not change with the decision.'},
 {'type':'h','t':'5) Asset replacement and the scarce resource'},
 {'type':'p','t':'In a replacement decision, the old asset\'s book value is excluded because it is sunk; what enters is the new purchase price less the proceeds of the old asset, the operating savings, and the depreciation tax saving. The decision may be "do not replace" even where the old asset is old, if the operating saving is below the net replacement cost.'},
 {'type':'p','t':'Where a resource is scarce, products are ranked by contribution per unit of the scarce resource rather than per unit of product. The scarce resource is then allocated to the highest rank and compared with expected demand: where demand for the top rank is below capacity, the next is taken, and opportunity cost is computed for any decision that consumes the scarce resource.'},
]

e3 = [
 {'type':'p','t':'The effect of these decisions on the statements appears in cost of sales, in capacity utilisation and in inventory valuation. A decision to drop a product changes inventory composition and may require a write-down of materials specific to it that no other product uses, a cost often ignored: materials bought for a discontinued product may be unusable, becoming a total loss.'},
 {'type':'p','t':'On disclosure, the effect of any material decision on the activity matters, as does any impairment arising from discontinuing a product or closing a line, and any obligations remaining after closure such as compensation or lease commitments. The reader assumes closure stops the cost, when in fact some costs continue after it.'},
 {'type':'p','t':'In management use, the analysis rests on a simple model: alternatives in columns, relevant costs in rows, and the difference in a final row. The rule is to leave irrelevant rows out of the table rather than entering them as zero, because a zero suggests they were measured and excluded after thought when they are simply irrelevant. A table showing full cost beside relevant cost is more useful to the reader than one showing relevant cost alone, because it explains why the rest was excluded.'},
]

e4 = [
 {'type':'h','t':'Example 1: a special order'},
 {'type':'p','t':'Capacity is 50,000 units and 42,000 are used. Normal price is 100, variable cost 60, fixed cost 1,200,000. A customer offers 6,000 units at 68 with a setup cost of 18,000.'},
 {'type':'calc','title':'The analysis','lines':[
   ['Contribution per unit = 68 − 60','8'],
   ['Total contribution = 6,000 × 8','48,000'],
   ['Less setup cost','18,000'],
   ['Net incremental contribution','30,000'],
   ['Is capacity available?','Yes, 42,000 + 6,000 = 48,000']]},
 {'type':'p','t':'The decision is to accept, because the order adds 30,000 to covering fixed cost. Had the price been 62 the contribution would be 2 a unit, or 12,000, below the 18,000 setup, and the decision would be to reject. Had the order been 9,000 units it would consume capacity used by normal sales, and the opportunity cost would enter the calculation.'},
 {'type':'h','t':'Example 2: keep or drop'},
 {'type':'p','t':'Three products. Product C has revenue 400,000, variable cost 310,000, and a 120,000 share of shared fixed cost, showing a 30,000 loss. The shared fixed cost of 400,000 is not eliminated by dropping the product.'},
 {'type':'calc','title':'The analysis','lines':[
   ['Contribution before allocation = 400,000 − 310,000','90,000'],
   ['Result after allocation','−30,000'],
   ['Effect of dropping on company profit','−90,000'],
   ['And the fixed cost is reallocated to the other two','raising their burden by 120,000']]},
 {'type':'p','t':'Dropping the product lowers company profit by 90,000 rather than raising it by 30,000, because the contribution disappears and the shared costs remain. The decision could change if the product consumes capacity that could make a higher-contribution product, which is where opportunity cost enters against the 90,000.'},
 {'type':'h','t':'Example 3: sell or process further'},
 {'type':'p','t':'A joint product costs 200,000 up to split-off for 10,000 units. It sells as is at 30 a unit, or is processed further at 8 a unit and sold at 36.'},
 {'type':'calc','title':'The analysis','lines':[
   ['Revenue at split-off = 10,000 × 30','300,000'],
   ['Revenue after processing = 10,000 × 36','360,000'],
   ['Incremental revenue','60,000'],
   ['Incremental cost = 10,000 × 8','80,000'],
   ['Net effect','−20,000']]},
 {'type':'p','t':'Processing further lowers the result by 20,000, so the decision is to sell at split-off. Note that the 200,000 joint cost did not enter, because it is paid either way. Had it entered, the result would have been 100,000 profit at split-off and 80,000 after processing, the same difference, but the second method obscures the decision by showing an absolute figure rather than the difference.'},
 {'type':'h','t':'Example 4: asset replacement'},
 {'type':'p','t':'An old machine has a book value of 80,000 and can be sold for 30,000. A new machine costs 240,000, saves 60,000 a year in operation, has a five-year life, and the tax rate is 25%.'},
 {'type':'calc','title':'The analysis','lines':[
   ['Net replacement cost = 240,000 − 30,000','210,000'],
   ['Annual operating saving','60,000'],
   ['After tax = 60,000 × 75%','45,000'],
   ['Saving over five years','225,000'],
   ['The book value of 80,000','excluded as sunk']]},
 {'type':'p','t':'Replacement is worthwhile because the after-tax saving of 225,000 exceeds the net cost of 210,000, before adding the depreciation tax saving which improves it further. The book value of 80,000 is excluded, and it is what stops such decisions in practice because management feels it will "lose" the figure when in fact the loss has already occurred.'},
]

e5 = [
 {'type':'ul','items':[
  'Relevant cost is future, different between alternatives, and cash.',
  'Sunk cost enters no decision.',
  'Opportunity cost enters even when nothing is paid.',
  'A special order is accepted if the price beats incremental variable cost and capacity exists.',
  'Dropping a product lowers profit where its contribution is positive and fixed cost is shared.',
  'Joint cost does not enter the process-further decision.',
  'Book value does not enter the replacement decision.',
  'Rank by contribution per unit of the scarce resource, not per unit.',
  'Materials specific to a dropped product may be a total loss.',
  'Long-term decisions need full cost, not marginal alone.'],
 },
 {'type':'note','t':'Common mistake: using full cost as a price floor. Full cost includes fixed cost already paid that does not change with the decision, so extra orders look loss-making when they are profitable. Correct: incremental variable cost plus opportunity cost.'},
 {'type':'note','t':'Another common mistake: continuing a project because a large amount has been spent. The amount is sunk, and the decision rests on future flows only.'},
]

en['summary'] = [
 {'type':'ul','items':[
  'Marginal analysis asks only what changes with the decision.',
  'Three conditions for relevant cost: future, different, cash.',
  'Sunk cost is excluded and opportunity cost is added.',
  'A special order needs spare capacity and a price above incremental variable cost.',
  'Dropping a product is measured by its contribution before allocation.',
  'Processing further is measured by incremental revenue against incremental cost.',
  'Replacement is measured by net replacement cost against after-tax savings.',
  'The scarce resource is allocated to the highest contribution per hour.',
  'Materials specific to a dropped product are a potential total loss.',
  'Long-term decisions need full cost.'],
 },
 {'type':'p','t':'The conclusion: lay the alternatives in a table, include only what changes, never forget opportunity cost, and state the effect on other sales before executing the decision.'},
]

en['formulas'] = [
 {'n':'Relevant cost','f':'A future cost that differs between alternatives','note':'Cash or economic effect'},
 {'n':'Incremental contribution','f':'(Price − incremental variable cost) × quantity − extra costs','note':'Within spare capacity'},
 {'n':'Product contribution','f':'Revenue − variable costs','note':'Before shared cost allocation'},
 {'n':'Effect of dropping','f':'− product contribution ± effect on related sales','note':'Shared fixed cost remains'},
 {'n':'Process-further decision','f':'Incremental revenue − incremental cost','note':'Joint cost excluded'},
 {'n':'Net replacement cost','f':'New price − proceeds of the old asset','note':'Book value excluded'},
 {'n':'Contribution per resource hour','f':'Contribution per unit ÷ resource hours per unit','note':'Ranking basis'},
 {'n':'After-tax saving','f':'Saving before tax × (1 − tax rate)','note':'Plus the depreciation tax saving'},
]

en['mcq'] = [
 {'q':'An offer of 6,000 units at 68, variable cost 60 and setup 18,000. What is the net incremental contribution?','opts':['30,000','48,000','18,000','12,000'],'a':0,'why':'6,000 × 8 = 48,000 less 18,000 = 30,000.'},
 {'q':'A product contributes 90,000 and carries 120,000 of shared fixed cost. What is the effect of dropping it on company profit?','opts':['−90,000','+30,000','Zero','+120,000'],'a':0,'why':'The contribution disappears and the shared cost remains, so profit falls by 90,000.'},
 {'q':'Incremental revenue 60,000 and incremental cost 80,000 for further processing. What is the decision?','opts':['Sell at split-off','Process further','They are equal','It depends on the joint cost'],'a':0,'why':'Incremental cost exceeds revenue by 20,000, and the joint cost is irrelevant.'},
 {'q':'Which cost is excluded from a replacement decision?','opts':['The book value of the old asset','The new asset price','Proceeds of the old asset','Operating savings'],'a':0,'why':'Book value is sunk and does not change with the decision.'},
 {'q':'What are the two conditions for accepting a special order?','opts':['Spare capacity and a price above incremental variable cost','Supplier approval','A price above full cost','More customers'],'a':0,'why':'Fixed cost is already paid, and the contribution suffices provided capacity is not diverted.'},
 {'q':'How are products ranked when a resource is scarce?','opts':['By contribution per hour of the scarce resource','By contribution per unit','By selling price','By sales volume'],'a':0,'why':'The scarce resource is allocated to the highest contribution per unit of it.'},
 {'q':'Why is full cost not a price floor in a short-term decision?','opts':['Because it includes fixed cost already paid that does not change','Because it is inaccurate','Because it is annual','Because it includes tax'],'a':0,'why':'Using it makes profitable orders look loss-making.'},
 {'q':'What is the opportunity cost of capacity that has no alternative use?','opts':['Zero','The fixed cost of the capacity','The material cost','The tax'],'a':0,'why':'Unused capacity has no alternative, so its opportunity cost is zero.'},
]

en['essay'] = [
 {'q':'Explain the conditions for relevant cost and the difference between sunk, opportunity and committed cost.','a':[
   'Conditions: future, different between alternatives, and cash or with an economic effect.',
   'Sunk cost has been paid and changes with no decision, so it is always excluded.',
   'Opportunity cost is not paid but is added because the decision gives up an alternative.',
   'Committed cost is future and unavoidable because of a prior obligation, so it is excluded from a short-term decision and included in a long-term one.']},
 {'q':'How is a decision to drop a product showing a loss after shared cost allocation assessed?','a':[
   'Compute its contribution before allocation, which is revenue less variable costs.',
   'If the contribution is positive, dropping lowers company profit because the shared fixed cost remains and is reallocated.',
   'Add the effect of dropping on sales of related products, which may take their sales with them.',
   'Add the opportunity cost of released capacity, which can change the decision if it can make a higher-contribution product.']},
 {'q':'How is a sell-or-process-further decision assessed, and why is the joint cost excluded?','a':[
   'Compare incremental revenue with the incremental cost of processing.',
   'The joint cost before split-off is paid under both alternatives, so it does not change with the decision.',
   'Including it makes some products look loss-making and leads to selling at split-off without justification.',
   'The decision rests on the difference, presented in a table comparing the two alternatives.']},
]

data = {
 'slug':'p2-12',
 'crumb_ar':'الجزء الثاني · القسم ج · الموضوع ١٢',
 'crumb_en':'Part 2 · Section C · Topic 12',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p2-12.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
