# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'التمويل طويل الأجل وتكلفة رأس المال'
ar['sub'] = 'الجزء الثاني · القسم ب — الدين وحقوق الملكية وخياراتهما، وتكلفة كل مكوّن، والمتوسط المرجح للتكلفة والحدية، والوفر الضريبي للدين، وهيكل رأس المال وسياسة التوزيع، وقرار الإيجار أو الشراء، مع أمثلة رقمية محلولة.'

ar['tree'] = [
 {'t':'مصادر التمويل','kids':[
   'دين وحقوق ملكية وخيارات بينهما','الدين أرخص قبل المخاطرة وألزم سدادًا',
   'الحقوق أبدية ومشاركة في الربح']},
 {'t':'تكلفة كل مكوّن','kids':[
   'الدين بعد الضريبة','الحقوق بنموذج الأرباح أو نموذج تسعير الأصول',
   'الأسهم الممتازة والأرباح المحتجزة']},
 {'t':'المتوسط المرجح','kids':[
   'أوزان بحسب القيمة السوقية','المتوسط والتكلفة الحدية',
   'استخدامه معدل خصم للقرارات']},
 {'t':'هيكل رأس المال','kids':[
   'الوفر الضريبي مقابل مخاطرة التعثر',
   'نقطة توازن لا نسبة سحرية','الأثر على تكلفة الحقوق']},
 {'t':'قرارات تمويلية','kids':[
   'إيجار أم شراء','توزيع أرباح أم احتفاظ',
   'المرونة والمواعيد والقيود']},
]

s1 = [
 {'type':'p','t':'التمويل طويل الأجل هو قرار من يموّل الأصول الدائمة: المالكون أم الدائنون، وبأي مزيج. والقرار ليس اختيار أرخص مصدر في اللحظة، بل اختيار المزيج الذي يخفض تكلفة رأس المال الكلية مع إبقاء المخاطرة في حدود يتحملها النشاط. فالدين أرخص من حقوق الملكية قبل احتساب المخاطرة، لأنه أقل خطرًا على حامله وله ميزة ضريبية، لكن زيادته ترفع مخاطرة الشركة وترفع معها تكلفة حقوق الملكية.'},
 {'type':'p','t':'الفكرة التي يقوم عليها الفصل: لكل ريال مستثمر في الشركة تكلفة، سواء كان دينًا بفوائد أو حقوقًا بعائد مطلوب. والشركة التي تربح ٨٪ وتكلفة رأس مالها ١٠٪ تخسر اقتصاديًا ولو أظهرت ربحًا محاسبيًا. وتكلفة رأس المال هي المعيار الذي يُقاس به كل قرار استثماري: مشروع عائده أعلى من التكلفة يضيف قيمة، وأقل منها يستهلكها.'},
 {'type':'p','t':'والمتوسط المرجح للتكلفة يجمع تكلفة كل مصدر بأوزانه بحسب القيمة السوقية لا الدفترية، لأن القرار الاستثماري الجديد يُموّل بمزيج من القيم السوقية الحالية. واستخدام الأوزان الدفترية خطأ شائع يُخفض أو يرفع المعدل بلا مبرر، وقد يقود إلى قبول مشروعات لا تستحق.'},
 {'type':'note','t':'القاعدة الحاكمة: معدل الخصم لمشروع يعكس مخاطرة المشروع، لا مخاطرة الشركة ككل إذا اختلفت. فمشروع في قطاع جديد يجب أن يُخصم بمعدل يعكس مخاطرة القطاع الجديد، وإلا قُبل مشروع عالي المخاطرة بعائد متوسط.'},
]

s2 = [
 {'type':'h','t':'١) الدين وحقوق الملكية'},
 {'type':'p','t':'الدين له أولوية في السداد ومبلغ وتاريخ محددان، وفائدته تُخصم قبل الضريبة، ولهذا تكلفته الفعلية أقل من سعره. وحقوق الملكية أبدية بلا التزام سداد، لكن حاملها يتحمل المخاطرة الأخيرة ويطلب عائدًا أعلى. والأسهم الممتازة بينهما: توزيعات ثابتة غالبًا وأولوية على العادي في التوزيع، لكنها ليست التزامًا تعاقديًا كالدين.'},
 {'type':'p','t':'والخيارات العملية أوسع من الثنائي: سندات قابلة للتحويل، وأسهم ممتازة قابلة للاستدعاء، وتمويل بالمشروع، وإيجار تمويلي، وتسجيل حقوق. ولكل منها أثر مختلف على التدفق وعلى القوائم وعلى المرونة. والقرار يوازن التكلفة بالمرونة: الدين يقيّد باتفاقيات ويستهلك قدرة الاقتراض المستقبلية، وحقوق الملكية تشارك في الملكية والتحكم.'},
 {'type':'h','t':'٢) تكلفة كل مكوّن'},
 {'type':'p','t':'تكلفة الدين بعد الضريبة = العائد المطلوب على الدين × (١ − معدل الضريبة)، لأن الفوائد تُخصم قبل الضريبة فيخفض الوفر الضريبي التكلفة الحقيقية. وتكلفة الأسهم الممتازة = التوزيع ÷ صافي حصيلة الإصدار. وتكلفة حقوق الملكية تُقدّر بطريقتين: نموذج نمو الأرباح (التوزيع المتوقع ÷ السعر + معدل النمو)، أو نموذج تسعير الأصول الرأسمالية.'},
 {'type':'p','t':'والأرباح المحتجزة ليست مجانية: تكلفتها هي تكلفة حقوق الملكية نفسها، لأنها توزيعات لم تُدفع للمالكين وكان يمكنهم استثمارها. والاعتقاد بأن الاحتفاظ بلا تكلفة خطأ يقود إلى تمويل مشروعات ضعيفة بأموال داخلية لأنها «متاحة»، وهو أحد أسوأ أشكال تبديد القيمة.'},
 {'type':'h','t':'٣) المتوسط المرجح والحدية'},
 {'type':'p','t':'المتوسط المرجح = مجموع (وزن كل مصدر × تكلفته بعد الضريبة). ويُستخدم معدل خصمًا في تقييم المشروعات وفي اختبار تخفيض القيمة، بشرط أن تكون مخاطرة المشروع مماثلة لمخاطرة الشركة. والتكلفة الحدية هي تكلفة الريال الإضافي: عندما تنفد الأرباح المحتجزة ويُطرح إصدار جديد، ترتفع التكلفة بسبب مصاريف الإصدار أو لأن السوق يطلب عائدًا أعلى للحجم الجديد.'},
 {'type':'p','t':'والتكلفة الحدية أهم من المتوسط في قرار الاستثمار: خطة استثمار كبيرة قد تُموّل بمزيج أغلى من المتوسط الحالي، فتُقبل مشروعات على أساس معدل قديم وهي لا تستحق. والقاعدة أن تُحسب التكلفة على أساس الأموال التي ستُجمع فعلًا لا على أساس الهيكل الحالي وحده.'},
 {'type':'h','t':'٤) هيكل رأس المال'},
 {'type':'p','t':'زيادة الدين ترفع الوفر الضريبي وتخفض المتوسط المرجح حتى نقطة، ثم تبدأ مخاطرة التعثر في الرفع: كلما زاد الدين ارتفع احتمال عدم السداد، ورفع الدائنون الفائدة، وطلب المالكون عائدًا أعلى، وظهرت تكاليف مباشرة وغير مباشرة للتعثر. والنتيجة أن المتوسط المرجح ينخفض ثم يستقر ثم يرتفع، والنقطة الدنيا تختلف بثبات التدفق وبالقطاع.'},
 {'type':'p','t':'والمقايضة إذن بين الوفر الضريبي وتكلفة المخاطرة، لا بين الدين والحقوق كخيار أخلاقي. والشركة ذات التدفق الثابت والأصول الملموسة تتحمل دينًا أكثر من شركة تقنية تدفقها متقلب وأصولها غير ملموسة. ولا توجد نسبة سحرية صالحة لكل شركة، ومن يعرض نسبة واحدة كقاعدة يتجاهل اختلاف المخاطرة.'},
 {'type':'h','t':'٥) قرارات تمويلية: الإيجار أم الشراء، والتوزيع'},
 {'type':'p','t':'الإيجار أو الشراء يُقارن بصافي القيمة الحالية للتكلفتين: تكلفة الشراء تشمل السعر والوفر الضريبي للإهلاك والفوائد إن اقترضت، وتكلفة الإيجار تشمل الأقساط والوفر الضريبي للأقساط. ويُخصم الجميع بمعدل يعكس تكلفة الدين بعد الضريبة، لأن القرار قرار تمويلي منخفض المخاطرة نسبيًا. والإيجار يفيد حين تكون المرونة أو تجنب الاستثمار الأولي أهم من الملكية.'},
 {'type':'p','t':'وسياسة التوزيع تُقرر بالتوازي: التوزيع يعيد النقد للمالكين ويخفض الأرباح المحتجزة المتاحة للنمو، والاحتفاظ يمول النمو بلا إصدار جديد. والقرار يُبنى على فرص الاستثمار المتاحة: شركة ناضجة بلا فرص تنموية تُوزع، وشركة في مرحلة نمو تحتفظ. والتوزيع غير المستدام الذي يُموّل بالاقتراض يُضعف الهيكل المالي ويُقرأ كإشارة سلبية.'},
]

s3 = [
 {'type':'p','t':'أثر قرارات التمويل على القوائم مباشرة: الدين يزيد الالتزامات والفوائد ويخفض الربح والضريبة، والإيجار التمويلي يظهر أصلًا والتزامًا في الميزانية بموجب المعايير الحالية، والإيجار التشغيلي القصير قد يُعالج مصروفًا. والفروق تغيّر النسب المالية، فالمقارنة بين شركتين إحداهما تُموّل بالملكية والأخرى بالإيجار تحتاج تعديلًا.'},
 {'type':'p','t':'وفي الإفصاح، يهم ذكر هيكل رأس المال، وشروط الدين واتفاقياته، وتواريخ الاستحقاق وأسعار الفائدة، وأي ضمانات، وسياسة التوزيع وقيودها. والاتفاقيات التي تُقيّد التوزيع أو تفرض نسبًا مالية تُذكر لأنها تحد من المرونة الفعلية، وهي معلومة لا تُستخرج من الأرقام وحدها.'},
 {'type':'p','t':'وفي التطبيق الإداري، تُستخدم تكلفة رأس المال في أربعة مواضع: معدل خصم للمشروعات، وحد أدنى للعائد في تقييم الأداء، ومعيار لقبول التمويل الجديد، وحد للمراجعة عند تغير الظروف. والقاعدة أن تُحدّث سنويًا أو عند تغير جوهري في أسعار الفائدة أو المخاطرة، لأن معدلًا قديمًا يُخفي أن مشروعًا لم يعد مجديًا.'},
]

s4 = [
 {'type':'h','t':'المثال ١: المتوسط المرجح للتكلفة'},
 {'type':'p','t':'الهيكل: دين ٤٠٪ بتكلفة ٧٪ قبل الضريبة، وحقوق ملكية ٦٠٪ بعائد مطلوب ١٢٪، ومعدل الضريبة ٢٥٪.'},
 {'type':'calc','title':'الحساب','lines':[
   ['تكلفة الدين بعد الضريبة = ٧٪ × (١ − ٢٥٪)','٥٫٢٥٪'],
   ['الوزن المرجح للدين = ٤٠٪ × ٥٫٢٥٪','٢٫١٪'],
   ['الوزن المرجح للحقوق = ٦٠٪ × ١٢٪','٧٫٢٪'],
   ['المتوسط المرجح','٩٫٣٪']]},
 {'type':'p','t':'مشروع بعائد ١٠٪ يُقبل لأنه أعلى من ٩٫٣٪، ومشروع بعائد ٨٫٥٪ يُرفض. والوفر الضريبي وحده خفّض تكلفة الدين من ٧٪ إلى ٥٫٢٥٪، أي أن الدولة تشارك في تكلفة الدين، وهذا سبب رئيسي في استخدام الدين.'},
 {'type':'h','t':'المثال ٢: تكلفة حقوق الملكية بطريقتين'},
 {'type':'p','t':'توزيع متوقع ٢٫٤ للسهم، وسعر السهم ٣٠، ومعدل نمو متوقع ٥٪. والعائد الخالي من المخاطرة ٤٪، وعائد السوق ١٠٪، وبيتا ١٫٢.'},
 {'type':'calc','title':'الحساب','lines':[
   ['نموذج النمو = (٢٫٤ ÷ ٣٠) + ٥٪','١٣٪'],
   ['نموذج تسعير الأصول = ٤٪ + ١٫٢ × ٦٪','١١٫٢٪'],
   ['المدى','١١٫٢٪ إلى ١٣٪'],
   ['الاستخدام في المتوسط المرجح','يُختار مدى ويُختبر أثره']]},
 {'type':'p','t':'الطريقتان تعطيان نتيجتين مختلفتين، وهذا طبيعي لأن لكل منهما افتراضاتها: الأولى تعتمد على توزيع ونمو متوقعين، والثانية على بيتا وعلاوة سوق. والعرض المهني يعرض مدى ويختبر حساسية القرار، لا يختار الرقم الأنسب للنتيجة المطلوبة.'},
 {'type':'h','t':'المثال ٣: أثر زيادة الدين على المتوسط'},
 {'type':'p','t':'بزيادة الدين إلى ٦٠٪، يرتفع العائد المطلوب على الدين إلى ٨٪، وترتفع تكلفة حقوق الملكية إلى ١٤٪ بسبب المخاطرة المالية، والضريبة ٢٥٪.'},
 {'type':'calc','title':'الحساب','lines':[
   ['تكلفة الدين بعد الضريبة = ٨٪ × ٧٥٪','٦٪'],
   ['الوزن المرجح للدين = ٦٠٪ × ٦٪','٣٫٦٪'],
   ['الوزن المرجح للحقوق = ٤٠٪ × ١٤٪','٥٫٦٪'],
   ['المتوسط الجديد','٩٫٢٪ مقابل ٩٫٣٪']]},
 {'type':'p','t':'الزيادة الكبيرة في الدين لم تخفض المتوسط إلا ٠٫١ نقطة، لأن الوفر الضريبي استُهلك بزيادة تكلفة الحقوق. ولو لم ترتفع تكلفة الحقوق لكان المتوسط ٨٫٤٪، وهذا هو الخطأ في التحليل الذي يفترض ثبات تكلفة الحقوق عند تغيير الهيكل.'},
 {'type':'h','t':'المثال ٤: الإيجار أم الشراء'},
 {'type':'p','t':'أصل سعره ٥٠٠٬٠٠٠، عمره ٥ سنوات بلا قيمة متبقية، وإهلاكه بالقسط الثابت. بديل الإيجار ١٢٠٬٠٠٠ سنويًا لمدة ٥ سنوات. الضريبة ٢٥٪، وتكلفة الدين بعد الضريبة ٦٪.'},
 {'type':'calc','title':'الشراء','lines':[
   ['الإهلاك السنوي = ٥٠٠٬٠٠٠ ÷ ٥','١٠٠٬٠٠٠'],
   ['الوفر الضريبي للإهلاك = ١٠٠٬٠٠٠ × ٢٥٪','٢٥٬٠٠٠ سنويًا'],
   ['التكلفة الصافية السنوية = ١٠٠٬٠٠٠ − ٢٥٬٠٠٠','٧٥٬٠٠٠'],
   ['القيمة الحالية بعامل ٤٫٢١٢','٣١٥٬٩٠٠']]},
 {'type':'calc','title':'الإيجار','lines':[
   ['القسط بعد الضريبة = ١٢٠٬٠٠٠ × ٧٥٪','٩٠٬٠٠٠'],
   ['القيمة الحالية = ٩٠٬٠٠٠ × ٤٫٢١٢','٣٧٩٬٠٨٠'],
   ['الفرق لصالح الشراء','٦٣٬١٨٠']]},
 {'type':'p','t':'الشراء أقل تكلفة هنا بمقدار ٦٣٬١٨٠، لكن القرار لا ينتهي عند الرقم: الإيجار ينقل مخاطرة التقادم ويحفظ المرونة ويجنب الدفعة الأولى. ولو كان الأصل سريع التقادم أو النشاط غير مستقر، لكانت المرونة تستحق الفرق. والعرض الصحيح يعرض الرقم مع العوامل التي لا يراها.'},
]

s5 = [
 {'type':'ul','items':[
  'الدين أرخص قبل المخاطرة وله وفر ضريبي، والحقوق أبدية وأعلى تكلفة.',
  'تكلفة الدين بعد الضريبة = العائد × (١ − الضريبة).',
  'الأرباح المحتجزة ليست مجانية؛ تكلفتها تكلفة حقوق الملكية.',
  'المتوسط المرجح يستخدم الأوزان السوقية لا الدفترية.',
  'التكلفة الحدية تهم قرار الاستثمار أكثر من المتوسط.',
  'معدل الخصم يعكس مخاطرة المشروع لا مخاطرة الشركة فقط.',
  'زيادة الدين ترفع تكلفة الحقوق فتحد من انخفاض المتوسط.',
  'لا توجد نسبة دين سحرية؛ النقطة الدنيا تختلف بثبات التدفق.',
  'الإيجار أو الشراء يُقارن بالقيمة الحالية بعد الضريبة.',
  'التوزيع غير المستدام الممول بالدين يُضعف الهيكل المالي.'],
 },
 {'type':'note','t':'خطأ شائع: حساب المتوسط المرجح بأوزان دفترية. القيم الدفترية لا تعكس التكلفة الحالية للأموال. الصواب: الأوزان بحسب القيمة السوقية للدين والحقوق.'},
 {'type':'note','t':'خطأ شائع آخر: استخدام معدل الشركة لخصم مشروع في قطاع مختلف المخاطرة. النتيجة قبول مشروعات عالية المخاطرة بعائد متوسط، وهو أحد أشهر أسباب تدمير القيمة.'},
]

ar['summary'] = [
 {'type':'ul','items':[
  'التمويل طويل الأجل يوازن التكلفة بالمخاطرة والمرونة.',
  'الدين له وفر ضريبي وأولوية سداد، والحقوق تتحمل المخاطرة الأخيرة.',
  'تكلفة كل مكوّن تُحسب بعد الضريبة وبالقيمة السوقية.',
  'حقوق الملكية تُقدّر بنموذج النمو أو نموذج تسعير الأصول.',
  'المتوسط المرجح هو معدل الخصم الأساسي للقرارات.',
  'التكلفة الحدية ترتفع عند إصدار جديد وتهم القرار.',
  'هيكل رأس المال مقايضة بين وفر ضريبي ومخاطرة تعثر.',
  'الإيجار والشراء يُقارنان بصافي القيمة الحالية.',
  'سياسة التوزيع تتبع فرص الاستثمار المتاحة.'],
 },
 {'type':'p','t':'الخلاصة: احسب تكلفة كل مصدر بعد الضريبة، ورجّح بالقيمة السوقية، واستخدم معدلًا يعكس مخاطرة المشروع، ووازن الوفر الضريبي للدين بمخاطرة التعثر.'},
]

ar['formulas'] = [
 {'n':'تكلفة الدين بعد الضريبة','f':'العائد على الدين × (١ − معدل الضريبة)','note':'الوفر الضريبي'},
 {'n':'تكلفة الأسهم الممتازة','f':'التوزيع ÷ صافي حصيلة الإصدار','note':'بلا وفر ضريبي'},
 {'n':'تكلفة الحقوق بنموذج النمو','f':'(التوزيع المتوقع ÷ السعر) + معدل النمو','note':'نموذج جوردون'},
 {'n':'تكلفة الحقوق بنموذج الأصول','f':'الخالي من المخاطرة + بيتا × علاوة السوق','note':'يُعرض كمدى'},
 {'n':'المتوسط المرجح','f':'مجموع (الوزن السوقي × التكلفة بعد الضريبة)','note':'معدل الخصم'},
 {'n':'التكلفة الحدية','f':'تكلفة الأموال الإضافية التالية','note':'تختلف عن المتوسط'},
 {'n':'القيمة الحالية للإيجار','f':'القسط بعد الضريبة × معامل القيمة الحالية','note':'يُقارن بالشراء'},
 {'n':'القيمة الحالية للشراء','f':'السعر − القيمة الحالية للوفر الضريبي للإهلاك','note':'مع الفوائد إن اقترضت'},
]

ar['mcq'] = [
 {'q':'دين ٤٠٪ بتكلفة ٧٪ وحقوق ٦٠٪ بعائد ١٢٪ وضريبة ٢٥٪. ما المتوسط المرجح؟','opts':['٩٫٣٪','١٠٪','٨٫٨٪','١١٪'],'a':0,'why':'(٤٠٪ × ٥٫٢٥٪) + (٦٠٪ × ١٢٪) = ٢٫١ + ٧٫٢ = ٩٫٣٪.'},
 {'q':'توزيع متوقع ٢٫٤ وسعر ٣٠ ونمو ٥٪. ما تكلفة الحقوق بنموذج النمو؟','opts':['١٣٪','٨٪','١٢٪','١٠٪'],'a':0,'why':'(٢٫٤ ÷ ٣٠) + ٥٪ = ٨٪ + ٥٪ = ١٣٪.'},
 {'q':'لماذا تُستخدم الأوزان السوقية لا الدفترية في المتوسط المرجح؟','opts':['لأنها تعكس التكلفة الحالية للأموال','لأنها أسهل في الحساب','لأن الدفترية غير متاحة','لأن الضريبة تُحسب عليها'],'a':0,'why':'القرار الاستثماري الجديد يُموّل بقيم السوق الحالية.'},
 {'q':'هل الأرباح المحتجزة بلا تكلفة؟','opts':['لا، تكلفتها تكلفة حقوق الملكية','نعم، لأنها لا تُوزع','نعم، لأنها داخلية','لا، تكلفتها تكلفة الدين'],'a':0,'why':'كان يمكن توزيعها للمالكين واستثمارها، فلها تكلفة فرصة.'},
 {'q':'زيادة الدين ترفع تكلفة الحقوق. ما أثر ذلك على المتوسط المرجح؟','opts':['يحد من انخفاضه وقد يرفعه','يخفضه دائمًا','لا يؤثر','يرفع الوفر الضريبي فقط'],'a':0,'why':'الوفر الضريبي يُوازن بزيادة المخاطرة المالية على حامل السهم.'},
 {'q':'ما معدل الخصم الصحيح لمشروع في قطاع مختلف المخاطرة؟','opts':['معدل يعكس مخاطرة المشروع','متوسط تكلفة الشركة','تكلفة الدين','العائد الخالي من المخاطرة'],'a':0,'why':'استخدام معدل الشركة يقبل مشروعات عالية المخاطرة بعائد متوسط.'},
 {'q':'في مقارنة الإيجار بالشراء، بأي معدل تُخصم التدفقات؟','opts':['تكلفة الدين بعد الضريبة','تكلفة حقوق الملكية','المتوسط المرجح','العائد الخالي من المخاطرة'],'a':0,'why':'القرار تمويلي منخفض المخاطرة نسبيًا، فيُخصم بتكلفة الدين بعد الضريبة.'},
 {'q':'ما المخاطرة الرئيسية في زيادة الدين فوق حد معين؟','opts':['ارتفاع احتمال التعثر وتكلفة المخاطرة','ارتفاع الوفر الضريبي','انخفاض الفوائد','زيادة التوزيعات'],'a':0,'why':'تكلفة التعثر المباشرة وغير المباشرة ترفع التكلفة الكلية بعد نقطة معينة.'},
]

ar['essay'] = [
 {'q':'اشرح كيف تُحسب تكلفة كل مصدر تمويل وكيف تُجمع في متوسط مرجح.','a':[
   'الدين: العائد × (١ − الضريبة) لأن الفوائد تُخصم قبل الضريبة.',
   'الأسهم الممتازة: التوزيع ÷ صافي الحصيلة، بلا وفر ضريبي.',
   'الحقوق: نموذج النمو (توزيع متوقع ÷ سعر + نمو) أو نموذج تسعير الأصول، وتُعرض كمدى.',
   'تُجمع بأوزان القيمة السوقية في متوسط مرجح يُستخدم معدل خصم للقرارات.']},
 {'q':'اشرح المقايضة في هيكل رأس المال، ولماذا لا توجد نسبة مثالية واحدة.','a':[
   'الدين يعطي وفرًا ضريبيًا يخفض المتوسط المرجح في البداية.',
   'بعد نقطة معينة ترتفع مخاطرة التعثر فترفع الدائنون الفائدة ويطلب المالكون عائدًا أعلى.',
   'المتوسط ينخفض ثم يستقر ثم يرتفع، والنقطة الدنيا تعتمد على ثبات التدفق وطبيعة الأصول.',
   'شركة بتدفق ثابت وأصول ملموسة تتحمل دينًا أكثر من شركة تقنية، فلا نسبة واحدة تصلح للجميع.']},
 {'q':'كيف يُقيّم قرار الإيجار أو الشراء، وما العوامل التي لا تظهر في الرقم؟','a':[
   'يُقارن صافي القيمة الحالية لتكلفة الشراء (السعر − القيمة الحالية للوفر الضريبي للإهلاك) بتكلفة الإيجار بعد الضريبة.',
   'الخصم بتكلفة الدين بعد الضريبة لأن القرار تمويلي.',
   'العوامل غير الرقمية: نقل مخاطرة التقادم، المرونة عند تغير الحاجة، تجنب الدفعة الأولى، وأثر الاتفاقيات على قدرة الاقتراض.',
   'العرض الصحيح يعرض الرقم مع هذه العوامل ويترك القرار لمن يتحمل المخاطرة.']},
]

en = {}
en['title'] = 'Long-Term Finance and the Cost of Capital'
en['sub'] = 'Part 2 · Section B — debt and equity and their variants, the cost of each component, the weighted average and marginal cost, the tax shield of debt, capital structure and distribution policy, and the lease-or-buy decision, with worked numeric examples.'

en['tree'] = [
 {'t':'Sources of finance','kids':['Debt, equity and the options between','Debt is cheaper before risk and mandatory to repay','Equity is perpetual and shares profit']},
 {'t':'Cost of each component','kids':['Debt after tax','Equity by dividend growth or asset pricing','Preference shares and retained earnings']},
 {'t':'The weighted average','kids':['Market value weights','Average against marginal cost','Used as the discount rate']},
 {'t':'Capital structure','kids':['Tax shield against distress cost','A balance point, not a magic ratio','The effect on the cost of equity']},
 {'t':'Financing decisions','kids':['Lease or buy','Distribute or retain','Flexibility, maturities and covenants']},
]

e1 = [
 {'type':'p','t':'Long-term finance is the decision about who funds the permanent assets: owners or creditors, and in what mix. The decision is not to pick the cheapest source at the moment but the mix that lowers the overall cost of capital while keeping risk within what the business can bear. Debt is cheaper than equity before risk is counted, because it is safer for its holder and carries a tax benefit, but raising it increases the company\'s risk and with it the cost of equity.'},
 {'type':'p','t':'The idea this chapter rests on: every riyal invested in the company has a cost, whether debt with interest or equity with a required return. A company earning 8% with a cost of capital of 10% loses economically even while showing an accounting profit. The cost of capital is the benchmark against which every investment decision is measured: a project above it adds value, and one below it consumes value.'},
 {'type':'p','t':'The weighted average combines the cost of each source at its weights by market value rather than book value, because a new investment is funded at current market proportions. Using book weights is a common error that moves the rate with no justification and can lead to accepting projects that do not deserve it.'},
 {'type':'note','t':'The governing rule: the discount rate for a project reflects the risk of the project, not only the risk of the company. A project in a new sector must be discounted at a rate reflecting that sector\'s risk, or a high-risk project gets accepted at an average return.'},
]

e2 = [
 {'type':'h','t':'1) Debt and equity'},
 {'type':'p','t':'Debt has priority in repayment with a defined amount and date, its interest is deducted before tax, and its effective cost is therefore below its price. Equity is perpetual with no repayment obligation, but its holder bears the last risk and demands a higher return. Preference shares sit between: usually a fixed distribution with priority over ordinary shares, but not a contractual obligation like debt.'},
 {'type':'p','t':'The practical options are wider than the pair: convertible bonds, callable preference shares, project finance, finance leases and rights issues. Each has a different effect on cash flow, on the statements and on flexibility. The decision balances cost against flexibility: debt restricts through covenants and consumes future borrowing capacity, while equity shares ownership and control.'},
 {'type':'h','t':'2) The cost of each component'},
 {'type':'p','t':'The after-tax cost of debt is the required return on debt × (1 − tax rate), because interest is deducted before tax and the tax saving lowers the real cost. The cost of preference shares is the distribution divided by net issue proceeds. The cost of equity is estimated two ways: the dividend growth model (expected distribution ÷ price + growth rate) or the capital asset pricing model.'},
 {'type':'p','t':'Retained earnings are not free: their cost is the cost of equity, because they are distributions not paid to owners that those owners could have invested. Believing retention is costless is an error that leads to funding weak projects with internal money because it is "available", one of the worst forms of value destruction.'},
 {'type':'h','t':'3) Weighted and marginal cost'},
 {'type':'p','t':'The weighted average is the sum of (each source weight × its after-tax cost). It is used as a discount rate in project appraisal and impairment testing, provided the project\'s risk matches the company\'s. The marginal cost is the cost of the next riyal: when retained earnings run out and a new issue is made, the cost rises because of issue costs or because the market demands a higher return for the new size.'},
 {'type':'p','t':'Marginal cost matters more than average in an investment decision: a large investment programme may be funded at a mix more expensive than the current average, so projects get accepted on an old rate when they do not deserve it. The rule is to compute the cost on the funds actually to be raised, not on the current structure alone.'},
 {'type':'h','t':'4) Capital structure'},
 {'type':'p','t':'More debt raises the tax shield and lowers the weighted average cost to a point, after which distress risk takes over: the more debt, the higher the probability of default, the higher the rate creditors demand, the higher the return owners require, and the larger the direct and indirect costs of distress. The result is that the weighted average falls, then flattens, then rises, and the minimum differs with cash flow stability and sector.'},
 {'type':'p','t':'The trade-off is therefore between tax shield and risk cost, not a moral choice between debt and equity. A company with stable cash flow and tangible assets carries more debt than a technology company with volatile flow and intangible assets. There is no magic ratio valid for every company, and presenting one ratio as a rule ignores differences in risk.'},
 {'type':'h','t':'5) Financing decisions: lease or buy, and distribution'},
 {'type':'p','t':'Lease or buy compares the net present value of the two costs: buying includes the price and the tax saving on depreciation and on interest if borrowed, and leasing includes the rentals and their tax saving. Both are discounted at a rate reflecting the after-tax cost of debt, because the decision is a relatively low-risk financing one. Leasing helps where flexibility or avoiding the initial outlay matters more than ownership.'},
 {'type':'p','t':'Distribution policy is decided alongside: a distribution returns cash to owners and lowers retained earnings available for growth, while retention funds growth without a new issue. The decision rests on available investment opportunities: a mature company without growth opportunities distributes, and a growing company retains. An unsustainable distribution funded by borrowing weakens the structure and is read as a negative signal.'},
]

e3 = [
 {'type':'p','t':'The effect of financing decisions on the statements is direct: debt raises liabilities and interest and lowers profit and tax, and a finance lease shows an asset and a liability on the balance sheet under current standards, while a short operating lease may be treated as an expense. The differences move the ratios, so comparing a company funded by ownership with one funded by leases needs adjustment.'},
 {'type':'p','t':'On disclosure, the capital structure matters, as do debt terms and covenants, maturities and interest rates, any security given, and the distribution policy and its restrictions. Covenants that restrict distribution or impose financial ratios are disclosed because they limit real flexibility, information the numbers alone do not reveal.'},
 {'type':'p','t':'In management use, the cost of capital serves four purposes: a discount rate for projects, a minimum return in performance evaluation, a test for accepting new finance, and a trigger for review when conditions change. The rule is to update it annually or on a material change in rates or risk, because an old rate hides that a project is no longer worthwhile.'},
]

e4 = [
 {'type':'h','t':'Example 1: the weighted average cost of capital'},
 {'type':'p','t':'Structure: 40% debt at 7% before tax, 60% equity with a required return of 12%, and a 25% tax rate.'},
 {'type':'calc','title':'The calculation','lines':[
   ['After-tax cost of debt = 7% × (1 − 25%)','5.25%'],
   ['Weighted debt = 40% × 5.25%','2.1%'],
   ['Weighted equity = 60% × 12%','7.2%'],
   ['Weighted average cost','9.3%']]},
 {'type':'p','t':'A project yielding 10% is accepted because it exceeds 9.3%, and one yielding 8.5% is rejected. The tax shield alone lowered the cost of debt from 7% to 5.25%, meaning the state shares in the cost of debt, which is a main reason debt is used.'},
 {'type':'h','t':'Example 2: cost of equity by two methods'},
 {'type':'p','t':'Expected distribution 2.4 per share, price 30, expected growth 5%. Risk-free rate 4%, market return 10%, beta 1.2.'},
 {'type':'calc','title':'The calculation','lines':[
   ['Growth model = (2.4 ÷ 30) + 5%','13%'],
   ['Asset pricing model = 4% + 1.2 × 6%','11.2%'],
   ['The range','11.2% to 13%'],
   ['Use in the weighted average','Choose a range and test the effect']]},
 {'type':'p','t':'The two methods give different results, which is normal because each has its assumptions: the first depends on expected distribution and growth, the second on beta and the market premium. Professional presentation shows a range and tests the sensitivity of the decision rather than picking the number that suits the answer.'},
 {'type':'h','t':'Example 3: the effect of more debt on the average'},
 {'type':'p','t':'With debt raised to 60%, the required return on debt rises to 8% and the cost of equity to 14% because of financial risk, with a 25% tax rate.'},
 {'type':'calc','title':'The calculation','lines':[
   ['After-tax cost of debt = 8% × 75%','6%'],
   ['Weighted debt = 60% × 6%','3.6%'],
   ['Weighted equity = 40% × 14%','5.6%'],
   ['New average','9.2% against 9.3%']]},
 {'type':'p','t':'A large increase in debt lowered the average by only 0.1 point, because the tax shield was consumed by the rise in the cost of equity. Had the cost of equity not risen, the average would have been 8.4%, which is the error in analysis that assumes a fixed cost of equity when the structure changes.'},
 {'type':'h','t':'Example 4: lease or buy'},
 {'type':'p','t':'An asset costs 500,000, has a five-year life with no residual value and is depreciated straight line. Leasing costs 120,000 a year for five years. Tax is 25% and the after-tax cost of debt is 6%.'},
 {'type':'calc','title':'Buying','lines':[
   ['Annual depreciation = 500,000 ÷ 5','100,000'],
   ['Tax saving on depreciation = 100,000 × 25%','25,000 a year'],
   ['Net annual cost = 100,000 − 25,000','75,000'],
   ['Present value at a factor of 4.212','315,900']]},
 {'type':'calc','title':'Leasing','lines':[
   ['After-tax rental = 120,000 × 75%','90,000'],
   ['Present value = 90,000 × 4.212','379,080'],
   ['Difference in favour of buying','63,180']]},
 {'type':'p','t':'Buying is cheaper here by 63,180, but the decision does not end at the number: leasing transfers obsolescence risk, preserves flexibility and avoids the initial outlay. Had the asset become obsolete quickly or the business been unstable, the flexibility could be worth the difference. Good presentation shows the number with the factors it cannot see.'},
]

e5 = [
 {'type':'ul','items':[
  'Debt is cheaper before risk and has a tax shield; equity is perpetual and dearer.',
  'After-tax cost of debt = return × (1 − tax rate).',
  'Retained earnings are not free; their cost is the cost of equity.',
  'The weighted average uses market weights, not book weights.',
  'Marginal cost matters more than the average for an investment decision.',
  'The discount rate reflects project risk, not only company risk.',
  'More debt raises the cost of equity and limits the fall in the average.',
  'No magic debt ratio exists; the minimum varies with cash flow stability.',
  'Lease or buy is compared on after-tax present value.',
  'A distribution funded by debt weakens the financial structure.'],
 },
 {'type':'note','t':'Common mistake: computing the weighted average on book weights. Book values do not reflect the current cost of funds. Correct: weights by the market value of debt and equity.'},
 {'type':'note','t':'Another common mistake: using the company rate to discount a project in a different risk sector. The result is accepting high-risk projects at an average return, one of the best-known ways to destroy value.'},
]

en['summary'] = [
 {'type':'ul','items':[
  'Long-term finance balances cost against risk and flexibility.',
  'Debt has a tax shield and priority in repayment; equity bears the last risk.',
  'Each component cost is computed after tax and at market value.',
  'The cost of equity is estimated by the growth model or asset pricing.',
  'The weighted average is the basic discount rate for decisions.',
  'Marginal cost rises on a new issue and matters for the decision.',
  'Capital structure trades a tax shield against distress risk.',
  'Lease and buy are compared on net present value.',
  'Distribution policy follows available investment opportunities.'],
 },
 {'type':'p','t':'The conclusion: compute each source cost after tax, weight by market value, use a rate that reflects project risk, and balance the tax shield of debt against distress risk.'},
]

en['formulas'] = [
 {'n':'After-tax cost of debt','f':'Return on debt × (1 − tax rate)','note':'The tax shield'},
 {'n':'Cost of preference shares','f':'Distribution ÷ net issue proceeds','note':'No tax shield'},
 {'n':'Cost of equity, growth model','f':'(Expected distribution ÷ price) + growth','note':'Gordon model'},
 {'n':'Cost of equity, asset pricing','f':'Risk-free + beta × market premium','note':'Presented as a range'},
 {'n':'Weighted average cost','f':'Sum of (market weight × after-tax cost)','note':'The discount rate'},
 {'n':'Marginal cost','f':'The cost of the next funds raised','note':'Differs from the average'},
 {'n':'Present value of leasing','f':'After-tax rental × present value factor','note':'Compared with buying'},
 {'n':'Present value of buying','f':'Price − present value of the depreciation tax saving','note':'Including interest if borrowed'},
]

en['mcq'] = [
 {'q':'Debt 40% at 7%, equity 60% at 12%, tax 25%. What is the weighted average cost?','opts':['9.3%','10%','8.8%','11%'],'a':0,'why':'(40% × 5.25%) + (60% × 12%) = 2.1 + 7.2 = 9.3%.'},
 {'q':'Expected distribution 2.4, price 30, growth 5%. What is the cost of equity by the growth model?','opts':['13%','8%','12%','10%'],'a':0,'why':'(2.4 ÷ 30) + 5% = 8% + 5% = 13%.'},
 {'q':'Why are market weights used in the weighted average?','opts':['Because they reflect the current cost of funds','Because they are easier to compute','Because book values are unavailable','Because tax is computed on them'],'a':0,'why':'A new investment is funded at current market proportions.'},
 {'q':'Are retained earnings free of cost?','opts':['No, their cost is the cost of equity','Yes, because they are not distributed','Yes, because they are internal','No, their cost is the cost of debt'],'a':0,'why':'They could have been distributed and invested, so they carry an opportunity cost.'},
 {'q':'More debt raises the cost of equity. What is the effect on the weighted average?','opts':['It limits the fall and may raise it','It always lowers it','No effect','It only raises the tax shield'],'a':0,'why':'The tax shield is offset by the higher financial risk borne by shareholders.'},
 {'q':'What is the right discount rate for a project in a different risk sector?','opts':['A rate reflecting the project\'s risk','The company weighted average','The cost of debt','The risk-free rate'],'a':0,'why':'Using the company rate accepts high-risk projects at an average return.'},
 {'q':'In a lease-or-buy comparison, at what rate are cash flows discounted?','opts':['The after-tax cost of debt','The cost of equity','The weighted average','The risk-free rate'],'a':0,'why':'The decision is a relatively low-risk financing one, discounted at the after-tax cost of debt.'},
 {'q':'What is the main risk of raising debt beyond a point?','opts':['Higher probability of distress and its cost','A larger tax shield','Lower interest rates','Higher distributions'],'a':0,'why':'Direct and indirect distress costs raise the total cost after a point.'},
]

en['essay'] = [
 {'q':'Explain how each source cost is computed and combined into a weighted average.','a':[
   'Debt: return × (1 − tax rate), because interest is deducted before tax.',
   'Preference shares: distribution ÷ net proceeds, with no tax shield.',
   'Equity: the growth model (expected distribution ÷ price + growth) or asset pricing, presented as a range.',
   'They are combined at market value weights into a weighted average used as the discount rate.']},
 {'q':'Explain the capital structure trade-off and why no single optimal ratio exists.','a':[
   'Debt gives a tax shield that lowers the weighted average cost at first.',
   'Beyond a point, distress risk rises, creditors demand more and owners require a higher return.',
   'The average falls, then flattens, then rises, and the minimum depends on cash flow stability and asset type.',
   'A stable company with tangible assets carries more debt than a technology company, so no one ratio fits all.']},
 {'q':'How is a lease-or-buy decision assessed, and what factors does the number not show?','a':[
   'Compare the net present value of buying (price less the present value of the depreciation tax saving) with the after-tax cost of leasing.',
   'Discount at the after-tax cost of debt because the decision is financing in nature.',
   'Non-financial factors: transfer of obsolescence risk, flexibility if needs change, avoiding the initial outlay, and the effect of covenants on borrowing capacity.',
   'Good presentation shows the number with those factors and leaves the decision to whoever bears the risk.']},
]

data = {
 'slug':'p2-06',
 'crumb_ar':'الجزء الثاني · القسم ب · الموضوع ٦',
 'crumb_en':'Part 2 · Section B · Topic 6',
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
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p2-06.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
