# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'التكلفة وقياسات الانحراف'
ar['sub'] = 'الجزء الأول · القسم ج — الموازنة المرنة وتحليل الانحرافات: المواد والعمالة والتكاليف الصناعية المتغيرة والثابتة، مع مثال رقمي كامل يحسب كل انحراف ويشرح سببه ومسؤوليته.'

ar['tree'] = [
 {'t':'أساس التحليل','kids':[
   'التكلفة المعيارية للوحدة','الموازنة المرنة','مقارنة الفعلي بالمخطط']},
 {'t':'انحرافات المواد','kids':[
   'انحراف السعر = (السعر الفعلي − المعياري) × الكمية المشتراة',
   'انحراف الكمية = (الكمية الفعلية − المعيارية) × السعر المعياري']},
 {'t':'انحرافات العمالة','kids':[
   'انحراف المعدل = (المعدل الفعلي − المعياري) × الساعات الفعلية',
   'انحراف الكفاءة = (الساعات الفعلية − المعيارية) × المعدل المعياري']},
 {'t':'التكاليف الصناعية','kids':[
   'المتغيرة: انحراف الإنفاق وانحراف الكفاءة',
   'الثابتة: انحراف الإنفاق وانحراف الطاقة']},
 {'t':'الإدارة بالاستثناء','kids':[
   'حدود الأهمية','تفسير الانحراف قبل التصرف','المسؤولية عن كل انحراف']},
]

s1 = [
 {'type':'p','t':'الانحراف هو الفرق بين ما حدث وما كان يجب أن يحدث عند الحجم الفعلي. والمفتاح في العبارة الأخيرة: «عند الحجم الفعلي». المقارنة بالموازنة الثابتة المصممة لحجم آخر تُنتج انحرافات مضللة، ولهذا تبدأ كل مقارنة جدية بموازنة مرنة تُعاد على الحجم الفعلي.'},
 {'type':'p','t':'الانحرافات ليست أرقامًا للعقاب بل أسئلة: لماذا ارتفع سعر المادة؟ هل بسبب السوق أم بسبب الشراء الطارئ؟ ولماذا زادت الساعات؟ هل بسبب عمالة أقل مهارة أم تغيير في طريقة الإنتاج؟ الرقم يحدد أين تنظر، والسبب هو ما يُبنى عليه القرار.'},
 {'type':'p','t':'قاعدة الإشارات تحدد المعنى: الانحراف غير المؤاتي (U) يزيد التكلفة أو يخفض الإيراد، والمؤاتي (F) يفعل العكس. ويُحسب كل انحراف بالمعادلة: (الفعلي − المعياري) × العامل السعري. وإذا كان الناتج سالبًا فهو مؤاتٍ لأن الفعلي أقل تكلفة.'},
 {'type':'note','t':'قاعدة الحل: اكتب دائمًا ثلاثة أرقام قبل أي انحراف: الكمية المعيارية للحجم الفعلي، والساعات المعيارية للحجم الفعلي، والمعدل المعياري. أي انحراف يُبنى على أحد هذه الثلاثة، ونسيانها هو مصدر معظم الأخطاء.'},
]

s2 = [
 {'type':'h','t':'١) المعيار والموازنة المرنة'},
 {'type':'p','t':'التكلفة المعيارية للوحدة تُبنى من: كمية مادة معيارية × سعر معياري، وساعات عمل معيارية × معدل معياري، ومعدل تكاليف صناعية متغيرة، ونصيب من الثابتة. والموازنة المرنة تُحسب عند الحجم الفعلي: الكمية المعيارية = الإنتاج الفعلي × الكمية المعيارية للوحدة، والساعات المعيارية = الإنتاج الفعلي × الساعات المعيارية للوحدة.'},
 {'type':'p','t':'الفرق بين الموازنة الثابتة والمرنة هو الأساس: الثابتة تقارن الفعلي بحجم مخطط، والمرنة تقارن الفعلي بما كان يجب أن يُنفق على الحجم الفعلي. الفرق بينهما هو انحراف الحجم، وما يتبقى بعد المرنة هو انحرافات الكفاءة والإنفاق.'},
 {'type':'h','t':'٢) انحرافات المواد المباشرة'},
 {'type':'p','t':'انحراف السعر = (السعر الفعلي − السعر المعياري) × الكمية المشتراة. وانحراف الكمية (الاستخدام) = (الكمية المستخدمة − الكمية المعيارية للحجم الفعلي) × السعر المعياري. لاحظ أن السعر يُضرب في الكمية المشتراة عند تحليل الشراء، وفي الكمية المستخدمة عند تحليل الإنتاج؛ والاختيار يعتمد على سؤال المسؤولية: مدير الشراء مسؤول عن السعر، ومدير الإنتاج عن الكمية.'},
 {'type':'p','t':'المسؤولية ليست مطلقة: قد يكون انحراف السعر غير مؤاتٍ بسبب شراء عاجل طلبه الإنتاج، فينتقل جزء من المسؤولية. وقد يكون انحراف الكمية مؤاتيًا بسبب شراء مادة أعلى جودة وأغلى، فيكون الانحرافان مرتبطين ويجب قراءتهما معًا.'},
 {'type':'h','t':'٣) انحرافات العمالة المباشرة'},
 {'type':'p','t':'انحراف المعدل = (المعدل الفعلي − المعدل المعياري) × الساعات الفعلية. وانحراف الكفاءة = (الساعات الفعلية − الساعات المعيارية للحجم الفعلي) × المعدل المعياري. واستخدام عمالة أقل مهارة يخفض المعدل (انحراف مؤاتٍ) لكنه يزيد الساعات (انحراف كفاءة غير مؤاتٍ)، والقراءة الصحيحة هي صافي الأثر.'},
 {'type':'h','t':'٤) التكاليف الصناعية المتغيرة'},
 {'type':'p','t':'تُحلل إلى انحراف إنفاق = التكلفة الفعلية − (المعدل المعياري × الساعات الفعلية)، وانحراف كفاءة = (الساعات الفعلية − الساعات المعيارية) × المعدل المعياري. لاحظ أن انحراف الكفاءة هنا يعكس كفاءة العمالة أو الآلة، لأنه يقاس بالساعات.'},
 {'type':'h','t':'٥) التكاليف الصناعية الثابتة'},
 {'type':'p','t':'انحراف الإنفاق = التكلفة الفعلية − الموازنة الثابتة. وانحراف الطاقة (الحجم) = (الساعات المعيارية للحجم الفعلي − الساعات المعيارية للطاقة العادية) × المعدل الثابت. وهو انحراف غير مؤاتٍ عند العمل بأقل من الطاقة، لأنه يعني تحميل تكلفة ثابتة على إنتاج أقل.'},
 {'type':'p','t':'انحراف الطاقة لا يعني إسرافًا: التكلفة الثابتة الفعلية قد تكون مطابقة للموازنة تمامًا، ومع ذلك يظهر انحراف طاقة لأن الطاقة لم تُستخدم بالكامل. ولهذا يُقرأ منفصلًا عن انحراف الإنفاق ولا يُحمّل لمدير الإنتاج وحده.'},
 {'type':'h','t':'٦) الإدارة بالاستثناء'},
 {'type':'p','t':'لا تُراجع كل الانحرافات: تُحدد حدود أهمية (نسبة أو مبلغ) ويُراجع ما تجاوزها فقط، مع مراعاة الاتجاه والتكرار. والانحراف الصغير المتكرر في نفس الاتجاه أهم من انحراف كبير لمرة واحدة، لأنه مؤشر على مشكلة هيكلية لا حادثة.'},
]

s3 = [
 {'type':'h','t':'الإفصاح والعرض'},
 {'type':'p','t':'الانحرافات داخلية، لكن أثرها يظهر في تقييم المخزون عندما تُقاس بالتكلفة المعيارية: انحرافات المواد والعمالة المتغيرة تُحمّل على تكلفة المبيعات، وانحرافات الطاقة الثابتة الكبيرة قد تُحمّل على الفترة لا على المخزون. وأي شطب لانحرافات جوهرية يجب أن يُفصح عنه لأنه يغيّر الربح.'},
 {'type':'h','t':'كيف يستخدمه المحاسب الإداري'},
 {'type':'p','t':'يستخدم الانحرافات لتحديد أولويات التحقيق لا لتوزيع اللوم: انحراف سعر مواد كبير يستدعي مراجعة الشراء والسوق، وانحراف كفاءة عمالة يستدعي مراجعة التدريب وطريقة العمل. ويحسب الأثر المالي لكل انحراف لتحديد ما يستحق الوقت. ويقارن الانحرافات بين الفترات لكشف الاتجاه بدل النظر إلى شهر واحد.'},
 {'type':'h','t':'أخطاء في التطبيق'},
 {'type':'p','t':'استخدام الحجم المخطط بدل الفعلي في حساب الكميات المعيارية، والخلط بين الكمية المشتراة والمستخدمة في انحراف السعر، وإغفال إشارة الانحراف، وتحميل مدير الإنتاج انحراف الطاقة، وقراءة انحراف المعدل وحده دون انحراف الكفاءة المرتبط به، ومراجعة كل انحراف بدل الإدارة بالاستثناء.'},
]

s4 = [
 {'type':'p','t':'شركة «الميزان» أنتجت ٥٬٠٠٠ وحدة. المعيار للوحدة: مواد ٣ كجم بسعر ٥، عمالة ساعتان بمعدل ١٢، تكاليف صناعية متغيرة ٣ لكل ساعة عمل، وثابتة مخططة ٦٠٬٠٠٠ للفترة على طاقة عادية ١٢٬٠٠٠ ساعة. الفعلي: مواد مشتراة ومستخدمة ١٥٬٦٠٠ كجم بتكلفة ٨١٬١٢٠، عمالة ٩٬٨٠٠ ساعة بتكلفة ١٢٢٬٥٠٠، تكاليف صناعية متغيرة ٣٠٬٠٠٠، وثابتة ٦١٬٠٠٠.'},
 {'type':'h','t':'الخطوة ١ — الأرقام المعيارية للحجم الفعلي'},
 {'type':'calc','title':'المعيار عند ٥٬٠٠٠ وحدة','lines':[
   ['الكمية المعيارية للمواد = ٥٬٠٠٠ × ٣','١٥٬٠٠٠ كجم'],
   ['الساعات المعيارية = ٥٬٠٠٠ × ٢','١٠٬٠٠٠ ساعة'],
   ['السعر الفعلي للمواد = ٨١٬١٢٠ ÷ ١٥٬٦٠٠','٥٫٢'],
   ['المعدل الفعلي للعمالة = ١٢٢٬٥٠٠ ÷ ٩٬٨٠٠','١٢٫٥']]},
 {'type':'h','t':'الخطوة ٢ — انحرافات المواد'},
 {'type':'calc','title':'المواد','lines':[
   ['انحراف السعر = (٥٫٢ − ٥) × ١٥٬٦٠٠','٣٬١٢٠ غير مؤاتٍ'],
   ['انحراف الكمية = (١٥٬٦٠٠ − ١٥٬٠٠٠) × ٥','٣٬٠٠٠ غير مؤاتٍ'],
   ['إجمالي انحراف المواد','٦٬١٢٠ غير مؤاتٍ']]},
 {'type':'p','t':'التفسير: الشركة دفعت ٠٫٢ أكثر لكل كجم، واستخدمت ٦٠٠ كجم أكثر من المعيار. الاحتمال المرجح أن الشراء كان بجودة أعلى أو من مورد أغلى، وأن الاستخدام الزائد يرجع إلى هدر أو إعادة تشغيل. المسؤولية: الشراء عن السعر، والإنتاج عن الكمية، مع مراجعة العلاقة بينهما.'},
 {'type':'h','t':'الخطوة ٣ — انحرافات العمالة'},
 {'type':'calc','title':'العمالة','lines':[
   ['انحراف المعدل = (١٢٫٥ − ١٢) × ٩٬٨٠٠','٤٬٩٠٠ غير مؤاتٍ'],
   ['انحراف الكفاءة = (٩٬٨٠٠ − ١٠٬٠٠٠) × ١٢','(٢٬٤٠٠) مؤاتٍ'],
   ['إجمالي انحراف العمالة','٢٬٥٠٠ غير مؤاتٍ']]},
 {'type':'p','t':'التفسير: المعدل ارتفع ٠٫٥ للساعة، والكفاءة تحسنت بـ٢٠٠ ساعة أقل من المعيار. قد يكون السبب عمالة أعلى مهارة: أجر أعلى مقابل ساعات أقل. صافي الأثر ما زال غير مؤاتٍ بـ٢٬٥٠٠، فالقرار يعتمد على جودة الإنتاج لا على الرقم وحده.'},
 {'type':'h','t':'الخطوة ٤ — التكاليف الصناعية المتغيرة'},
 {'type':'calc','title':'المتغيرة (المعدل المعياري ٣ للساعة)','lines':[
   ['انحراف الإنفاق = ٣٠٬٠٠٠ − (٣ × ٩٬٨٠٠ = ٢٩٬٤٠٠)','٦٠٠ غير مؤاتٍ'],
   ['انحراف الكفاءة = (٩٬٨٠٠ − ١٠٬٠٠٠) × ٣','(٦٠٠) مؤاتٍ'],
   ['إجمالي انحراف المتغيرة','صفر']]},
 {'type':'h','t':'الخطوة ٥ — التكاليف الصناعية الثابتة'},
 {'type':'calc','title':'الثابتة (المعدل ٦٠٬٠٠٠ ÷ ١٢٬٠٠٠ = ٥ للساعة)','lines':[
   ['انحراف الإنفاق = ٦١٬٠٠٠ − ٦٠٬٠٠٠','١٬٠٠٠ غير مؤاتٍ'],
   ['انحراف الطاقة = (١٠٬٠٠٠ − ١٢٬٠٠٠) × ٥','(١٠٬٠٠٠) غير مؤاتٍ'],
   ['إجمالي انحراف الثابتة','١١٬٠٠٠ غير مؤاتٍ']]},
 {'type':'note','t':'انحراف الطاقة ١٠٬٠٠٠ هو الأكبر في المثال، وليس سببه إسرافًا: الشركة عملت ١٠٬٠٠٠ ساعة معيارية بدل طاقة ١٢٬٠٠٠، فامتص الإنتاج أقل من التكلفة الثابتة. علاجه زيادة الإنتاج أو رفع السعر أو تخفيض الطاقة المتعاقد عليها، لا محاسبة مدير الإنتاج.'},
 {'type':'h','t':'الخطوة ٦ — الملخص'},
 {'type':'table','title':'لوحة الانحرافات','head':['الانحراف','المبلغ','الاتجاه','المسؤولية'],'rows':[
   ['سعر المواد','٣٬١٢٠','غير مؤاتٍ','الشراء'],
   ['كمية المواد','٣٬٠٠٠','غير مؤاتٍ','الإنتاج'],
   ['معدل العمالة','٤٬٩٠٠','غير مؤاتٍ','الموارد البشرية/الإنتاج'],
   ['كفاءة العمالة','(٢٬٤٠٠)','مؤاتٍ','الإنتاج'],
   ['إنفاق المتغيرة','٦٠٠','غير مؤاتٍ','الإنتاج'],
   ['كفاءة المتغيرة','(٦٠٠)','مؤاتٍ','الإنتاج'],
   ['إنفاق الثابتة','١٬٠٠٠','غير مؤاتٍ','الإدارة'],
   ['طاقة الثابتة','١٠٬٠٠٠','غير مؤاتٍ','قرار الطاقة/المبيعات'],
   ['الإجمالي','٢١٬٦٢٠','غير مؤاتٍ','—']]},
]

s5 = [
 {'type':'h','t':'نقاط للحفظ'},
 {'type':'ul','items':[
   'الانحراف يُقاس دائمًا عن الحجم الفعلي لا المخطط.',
   'انحراف السعر = (الفعلي − المعياري) × الكمية، والكمية = (الفعلية − المعيارية) × السعر المعياري.',
   'السعر مسؤولية الشراء، والكمية مسؤولية الإنتاج.',
   'استخدام عمالة أقل مهارة يخفض المعدل ويزيد الساعات.',
   'انحراف إنفاق المتغيرة = الفعلي − (المعدل × الساعات الفعلية).',
   'انحراف طاقة الثابتة = (الساعات المعيارية − الطاقة العادية) × المعدل الثابت.',
   'انحراف الطاقة لا يعني إسرافًا بل طاقة غير مستغلة.',
   'الإدارة بالاستثناء تركز على ما تجاوز حدود الأهمية.']},
 {'type':'h','t':'أخطاء شائعة'},
 {'type':'ul','items':[
   'استخدام الحجم المخطط في الكمية المعيارية.',
   'الخلط بين الكمية المشتراة والمستخدمة.',
   'إغفال إشارة الانحراف في الجمع.',
   'تحميل مدير الإنتاج انحراف الطاقة.',
   'قراءة انحراف المعدل دون الكفاءة.',
   'مقارنة الفعلي بالموازنة الثابتة عند اختلاف الحجم.',
   'معالجة كل انحراف بالتحقيق نفسه.',
   'الخلط بين معدل التكاليف المتغيرة ومعدل الثابتة.']},
]

s6 = [
 {'type':'h','t':'أسئلة اختيار من متعدد'},
 {'type':'p','t':'اختر إجابة واحدة. الإجابة والتفسير يظهران عند فتح السؤال.'},
]

ar['mcq'] = [
 {'q':'مواد مشتراة ومستخدمة ١٥٬٦٠٠ كجم بسعر فعلي ٥٫٢ والسعر المعياري ٥. ما انحراف السعر؟',
  'opts':['٣٬١٢٠ غير مؤاتٍ','٣٬٠٠٠ غير مؤاتٍ','٣٬١٢٠ مؤاتٍ','٦٬١٢٠ غير مؤاتٍ'],'a':0,
  'why':'(٥٫٢ − ٥) × ١٥٬٦٠٠ = ٣٬١٢٠ غير مؤاتٍ. الخطأ الشائع استخدام الكمية المعيارية ١٥٬٠٠٠ بدل الفعلية.'},
 {'q':'الإنتاج ٥٬٠٠٠ وحدة والكمية المعيارية ٣ كجم للوحدة، والمستخدم فعليًا ١٥٬٦٠٠ كجم بسعر معياري ٥. ما انحراف الكمية؟',
  'opts':['٣٬٠٠٠ غير مؤاتٍ','٣٬١٢٠ غير مؤاتٍ','٣٬٠٠٠ مؤاتٍ','صفر'],'a':0,
  'why':'الكمية المعيارية ١٥٬٠٠٠، والفرق ٦٠٠ كجم × ٥ = ٣٬٠٠٠ غير مؤاتٍ.'},
 {'q':'ساعات فعلية ٩٬٨٠٠ وساعات معيارية ١٠٬٠٠٠ بمعدل معياري ١٢. ما انحراف الكفاءة؟',
  'opts':['٢٬٤٠٠ مؤاتٍ','٢٬٤٠٠ غير مؤاتٍ','٤٬٩٠٠ غير مؤاتٍ','صفر'],'a':0,
  'why':'(٩٬٨٠٠ − ١٠٬٠٠٠) × ١٢ = −٢٬٤٠٠، أي مؤاتٍ لأن الساعات الفعلية أقل من المعيارية.'},
 {'q':'تكاليف صناعية ثابتة مخططة ٦٠٬٠٠٠ على طاقة ١٢٬٠٠٠ ساعة، والساعات المعيارية للحجم الفعلي ١٠٬٠٠٠. ما انحراف الطاقة؟',
  'opts':['١٠٬٠٠٠ غير مؤاتٍ','٢٬٠٠٠ غير مؤاتٍ','١٠٬٠٠٠ مؤاتٍ','صفر'],'a':0,
  'why':'المعدل الثابت ٥ للساعة، وانحراف الطاقة = (١٠٬٠٠٠ − ١٢٬٠٠٠) × ٥ = −١٠٬٠٠٠ أي غير مؤاتٍ بسبب طاقة غير مستغلة.'},
 {'q':'أي انحراف يكون مدير الشراء مسؤولًا عنه أساسًا؟',
  'opts':['انحراف كمية المواد','انحراف سعر المواد','انحراف كفاءة العمالة','انحراف طاقة الثابتة'],'a':1,
  'why':'السعر مسؤولية الشراء، والكمية مسؤولية الإنتاج، مع مراعاة التداخل بينهما عند شراء جودة أعلى.'},
 {'q':'استخدام عمالة أقل مهارة يؤدي عادةً إلى:',
  'opts':['انحراف معدل مؤاتٍ وانحراف كفاءة غير مؤاتٍ','انحراف معدل غير مؤاتٍ وانحراف كفاءة مؤاتٍ','انحرافين مؤاتيين','لا أثر'],'a':0,
  'why':'الأجر الأقل يخفض المعدل (مؤاتٍ) لكن الوقت اللازم يزيد (كفاءة غير مؤاتية)، والقراءة الصحيحة لصافي الأثر.'},
 {'q':'لماذا لا تُقارن التكلفة الفعلية بالموازنة الثابتة عند اختلاف الحجم؟',
  'opts':['لأن الموازنة الثابتة غير معتمدة','لأن الفرق يشمل أثر الحجم فلا يعكس الكفاءة','لأن الحجم لا يؤثر','لأن الموازنة الثابتة لا تحتوي تكاليف متغيرة'],'a':1,
  'why':'الموازنة الثابتة محسوبة على حجم مخطط، فالمقارنة تخلط أثر الحجم بالكفاءة. الموازنة المرنة تُعيد الحساب على الحجم الفعلي وتعزل الكفاءة.'},
 {'q':'الإدارة بالاستثناء تعني:',
  'opts':['مراجعة كل الانحرافات','التركيز على الانحرافات التي تجاوزت حدود الأهمية أو تكررت','إلغاء الانحرافات الصغيرة','التحقيق مع المسؤولين'],'a':1,
  'why':'تُحدد حدود أهمية ويُراجع ما تجاوزها أو تكرر في نفس الاتجاه، لأن الوقت محدود والانحراف المتكرر أهم من حادثة كبيرة.'},
]

ar['essay'] = [
 {'q':'اشرح كيف تُحسب انحرافات المواد والعمالة، ولماذا يُقرأ انحرافا السعر والكمية معًا.',
  'a':['انحراف السعر = (السعر الفعلي − المعياري) × الكمية، وانحراف الكمية = (الكمية الفعلية − المعيارية) × السعر المعياري، وكذلك انحراف المعدل والكفاءة للعمالة.',
      'يُقرآن معًا لأن شراء مادة أعلى جودة يرفع السعر (غير مؤاتٍ) ويقلل الهدر (مؤاتٍ)، واستخدام عمالة أقل مهارة يخفض المعدل ويزيد الساعات. الحكم على أحدهما وحده يعطي قرارًا خاطئًا.',
      'المسؤولية: الشراء عن السعر والإنتاج عن الكمية، مع مراجعة التداخل، والأهم تفسير السبب قبل التصرف.']},
 {'q':'باستخدام أرقام الميزان، احسب انحرافات المواد والعمالة والتكاليف المتغيرة، وحدد أكبر بند يحتاج تدخلًا.',
  'a':['المواد: سعر ٣٬١٢٠ غير مؤاتٍ وكمية ٣٬٠٠٠ غير مؤاتٍ، بإجمالي ٦٬١٢٠. العمالة: معدل ٤٬٩٠٠ غير مؤاتٍ وكفاءة ٢٬٤٠٠ مؤاتٍ، بإجمالي ٢٬٥٠٠. المتغيرة: إنفاق ٦٠٠ غير مؤاتٍ وكفاءة ٦٠٠ مؤاتٍ، بصافي صفر.',
      'إجمالي الانحرافات الثابتة ١١٬٠٠٠ غير مؤاتٍ، منها ١٠٬٠٠٠ انحراف طاقة و١٬٠٠٠ إنفاق.',
      'أكبر بند هو انحراف الطاقة، لكنه لا يعني إسرافًا بل طاقة غير مستغلة، فالتدخل في الطاقة أو المبيعات لا في تكاليف الإنتاج. أما انحراف السعر فيحتاج مراجعة الشراء والسوق.']},
 {'q':'اشرح انحراف الطاقة الثابتة، ولماذا لا يُحمّل لمدير الإنتاج.',
  'a':['انحراف الطاقة = (الساعات المعيارية للحجم الفعلي − ساعات الطاقة العادية) × المعدل الثابت، ويظهر عندما يعمل المصنع بأقل من طاقته.',
      'سببه قرار الطاقة وقدرة المبيعات، لا كفاءة الإنتاج: التكلفة الثابتة الفعلية قد تكون مطابقة للموازنة تمامًا ومع ذلك يظهر الانحراف.',
      'المعالجة: زيادة الإنتاج أو المبيعات، أو إعادة النظر في الطاقة المتعاقد عليها، أو تعديل التسعير لتغطية الثابتة على حجم أقل.']},
]

ar['summary'] = [
 {'type':'ul','items':[
   'كل انحراف يُقاس عن الحجم الفعلي لا المخطط.',
   'انحراف السعر والكمية للمواد، والمعدل والكفاءة للعمالة.',
   'المتغيرة: انحراف إنفاق وانحراف كفاءة.',
   'الثابتة: انحراف إنفاق وانحراف طاقة.',
   'انحراف الطاقة يعني طاقة غير مستغلة لا إسرافًا.',
   'المسؤولية تتبع السبب لا الرقم.',
   'الانحرافات المتكررة أهم من حادثة كبيرة لمرة واحدة.',
   'الإدارة بالاستثناء تحدد أولويات التحقيق.']},
]

ar['formulas'] = [
 {'n':'الكمية المعيارية','f':'الإنتاج الفعلي × الكمية المعيارية للوحدة','note':'أساس انحراف الكمية'},
 {'n':'انحراف سعر المواد','f':'(السعر الفعلي − السعر المعياري) × الكمية','note':'الشراء مسؤول'},
 {'n':'انحراف كمية المواد','f':'(الكمية الفعلية − الكمية المعيارية) × السعر المعياري','note':'الإنتاج مسؤول'},
 {'n':'انحراف معدل العمالة','f':'(المعدل الفعلي − المعياري) × الساعات الفعلية','note':'الموارد البشرية/الإنتاج'},
 {'n':'انحراف كفاءة العمالة','f':'(الساعات الفعلية − المعيارية) × المعدل المعياري','note':'الإنتاج مسؤول'},
 {'n':'انحراف إنفاق المتغيرة','f':'الفعلي − (المعدل المعياري × الساعات الفعلية)','note':'—'},
 {'n':'انحراف كفاءة المتغيرة','f':'(الساعات الفعلية − المعيارية) × المعدل المعياري','note':'—'},
 {'n':'انحراف طاقة الثابتة','f':'(الساعات المعيارية للحجم الفعلي − ساعات الطاقة العادية) × المعدل الثابت','note':'غير مؤاتٍ عند نقص الاستغلال'},
]

# ---------- English ----------
en = {}
en['title'] = 'Cost and Variance Measures'
en['sub'] = 'Part 1 · Section C — flexible budgets and variance analysis for materials, labour, variable and fixed overhead, with a full numeric example computing each variance, its cause and its owner.'
en['tree'] = [
 {'t':'The basis','kids':['Standard cost per unit','Flexible budget','Actual against planned at actual volume']},
 {'t':'Materials variances','kids':['Price = (actual − standard price) × quantity','Usage = (actual − standard quantity) × standard price']},
 {'t':'Labour variances','kids':['Rate = (actual − standard rate) × actual hours','Efficiency = (actual − standard hours) × standard rate']},
 {'t':'Overhead','kids':['Variable: spending and efficiency','Fixed: spending and volume']},
 {'t':'Management by exception','kids':['Materiality thresholds','Explain before acting','Ownership of each variance']},
]
e1 = [
 {'type':'p','t':'A variance is the difference between what happened and what should have happened at the actual volume. The key phrase is the last one: at the actual volume. Comparing with a fixed budget built for a different volume produces misleading variances, which is why every serious comparison starts from a flexible budget restated at actual volume.'},
 {'type':'p','t':'Variances are questions, not punishments: why did the material price rise, is it the market or an emergency purchase, and why did hours increase, is it lower-skilled labour or a change in method? The number tells you where to look; the cause is what decisions are built on.'},
 {'type':'p','t':'Sign conventions set the meaning: an adverse (A) variance raises cost or cuts revenue, a favourable (F) one does the opposite. Each variance is (actual − standard) × the price factor, so a negative result is favourable because actual is cheaper.'},
 {'type':'note','t':'A solving rule: write three numbers before any variance — the standard quantity for actual output, the standard hours for actual output, and the standard rate. Every variance is built from one of them, and forgetting them is the main source of error.'},
]
e2 = [
 {'type':'h','t':'1) Standards and the flexible budget'},
 {'type':'p','t':'The standard unit cost is built from a standard quantity × standard price, standard hours × standard rate, a variable overhead rate and a share of fixed cost. The flexible budget is computed at actual volume: standard quantity = actual output × standard quantity per unit, and standard hours = actual output × standard hours per unit.'},
 {'type':'p','t':'The difference between fixed and flexible budgets is the foundation: the fixed budget compares actual with planned volume, the flexible budget compares actual with what should have been spent at actual volume. The gap between them is the volume variance; what remains is spending and efficiency.'},
 {'type':'h','t':'2) Direct material variances'},
 {'type':'p','t':'Price variance = (actual price − standard price) × quantity purchased. Usage variance = (quantity used − standard quantity for actual output) × standard price. Price is multiplied by quantity purchased for a purchasing analysis and by quantity used for a production analysis; the choice depends on the responsibility question, since purchasing owns price and production owns quantity.'},
 {'type':'p','t':'Ownership is not absolute: an adverse price variance may come from an urgent purchase requested by production, and a favourable usage variance may come from buying higher quality at a higher price. The two must be read together.'},
 {'type':'h','t':'3) Direct labour variances'},
 {'type':'p','t':'Rate variance = (actual rate − standard rate) × actual hours. Efficiency variance = (actual hours − standard hours for actual output) × standard rate. Using lower-skilled labour lowers the rate (favourable) but raises hours (adverse), and only the net effect should drive the decision.'},
 {'type':'h','t':'4) Variable overhead'},
 {'type':'p','t':'Spending variance = actual cost − (standard rate × actual hours). Efficiency variance = (actual hours − standard hours) × standard rate. The efficiency variance here reflects labour or machine efficiency because it is measured in hours.'},
 {'type':'h','t':'5) Fixed overhead'},
 {'type':'p','t':'Spending variance = actual cost − fixed budget. Volume variance = (standard hours for actual output − budgeted capacity hours) × standard fixed rate. It is adverse when output is below capacity, because less fixed cost is absorbed by production.'},
 {'type':'p','t':'A volume variance is not overspending: the actual fixed cost may equal the budget exactly and the variance still appears because capacity was not used. It is read separately from spending and is not charged to the production manager alone.'},
 {'type':'h','t':'6) Management by exception'},
 {'type':'p','t':'Not every variance is investigated: materiality thresholds are set in money or percentage terms and only breaches are reviewed, weighted by direction and repetition. A small adverse variance that repeats is more important than a large one-off, because it signals a structural problem rather than an incident.'},
]
e3 = [
 {'type':'h','t':'Disclosure and presentation'},
 {'type':'p','t':'Variances are internal, but they affect inventory valuation under standard costing: material and variable labour variances are usually charged to cost of sales, while large fixed volume variances may be charged to the period rather than to inventory. Writing off material variances changes profit and must be disclosed.'},
 {'type':'h','t':'How a management accountant uses it'},
 {'type':'p','t':'Variances prioritise investigation rather than allocate blame: a large material price variance points to purchasing and the market, a labour efficiency variance to training and method. Each is translated into money to decide what deserves the time, and trends across periods matter more than a single month.'},
 {'type':'h','t':'Application errors'},
 {'type':'p','t':'Using planned rather than actual volume for standard quantities, mixing quantity purchased with quantity used in the price variance, dropping the sign, charging the volume variance to production, reading the rate variance without efficiency, and investigating every variance instead of managing by exception.'},
]
e4 = [
 {'type':'p','t':'Al-Mizan produced 5,000 units. Standard per unit: 3 kg of material at 5, two labour hours at 12, variable overhead 3 per labour hour, and fixed overhead budgeted at 60,000 for the period on a normal capacity of 12,000 hours. Actual: 15,600 kg purchased and used at a cost of 81,120, labour of 9,800 hours at 122,500, variable overhead 30,000 and fixed overhead 61,000.'},
 {'type':'h','t':'Step 1 — Standards at actual volume'},
 {'type':'calc','title':'Standards at 5,000 units','lines':[
   ['Standard material quantity = 5,000 × 3','15,000 kg'],
   ['Standard hours = 5,000 × 2','10,000 hours'],
   ['Actual material price = 81,120 ÷ 15,600','5.2'],
   ['Actual labour rate = 122,500 ÷ 9,800','12.5']]},
 {'type':'h','t':'Step 2 — Material variances'},
 {'type':'calc','title':'Materials','lines':[
   ['Price = (5.2 − 5) × 15,600','3,120 adverse'],
   ['Usage = (15,600 − 15,000) × 5','3,000 adverse'],
   ['Total material variance','6,120 adverse']]},
 {'type':'p','t':'The company paid 0.2 more per kg and used 600 kg above standard. The likely cause is a higher-grade or dearer source, with waste or rework behind the excess usage. Purchasing owns the price and production the quantity, and the link between them is reviewed.'},
 {'type':'h','t':'Step 3 — Labour variances'},
 {'type':'calc','title':'Labour','lines':[
   ['Rate = (12.5 − 12) × 9,800','4,900 adverse'],
   ['Efficiency = (9,800 − 10,000) × 12','(2,400) favourable'],
   ['Total labour variance','2,500 adverse']]},
 {'type':'p','t':'The rate rose by 0.5 an hour while efficiency improved by 200 hours. Higher-skilled labour at a higher rate is a plausible explanation, and the net is still adverse at 2,500, so the decision depends on output quality rather than on the number alone.'},
 {'type':'h','t':'Step 4 — Variable overhead'},
 {'type':'calc','title':'Variable overhead (standard rate 3 per hour)','lines':[
   ['Spending = 30,000 − (3 × 9,800 = 29,400)','600 adverse'],
   ['Efficiency = (9,800 − 10,000) × 3','(600) favourable'],
   ['Total variable overhead variance','nil']]},
 {'type':'h','t':'Step 5 — Fixed overhead'},
 {'type':'calc','title':'Fixed overhead (standard rate 60,000 ÷ 12,000 = 5 per hour)','lines':[
   ['Spending = 61,000 − 60,000','1,000 adverse'],
   ['Volume = (10,000 − 12,000) × 5','(10,000) adverse'],
   ['Total fixed overhead variance','11,000 adverse']]},
 {'type':'note','t':'The 10,000 volume variance is the largest item and is not overspending: the plant worked 10,000 standard hours against a capacity of 12,000, so production absorbed less fixed cost. The remedy is more output or sales, a different price, or renegotiated capacity, not action against the production manager.'},
 {'type':'h','t':'Step 6 — Summary'},
 {'type':'table','title':'Variance dashboard','head':['Variance','Amount','Direction','Owner'],'rows':[
   ['Material price','3,120','Adverse','Purchasing'],
   ['Material usage','3,000','Adverse','Production'],
   ['Labour rate','4,900','Adverse','HR / production'],
   ['Labour efficiency','(2,400)','Favourable','Production'],
   ['Variable spending','600','Adverse','Production'],
   ['Variable efficiency','(600)','Favourable','Production'],
   ['Fixed spending','1,000','Adverse','Management'],
   ['Fixed volume','10,000','Adverse','Capacity / sales decision'],
   ['Total','21,620','Adverse','—']]},
]
e5 = [
 {'type':'h','t':'Memory points'},
 {'type':'ul','items':['Variances are measured against actual volume.','Price variance uses quantity; usage variance uses standard price.','Purchasing owns price and production owns quantity.','Lower-skilled labour lowers the rate and raises hours.','Variable spending = actual − (rate × actual hours).','Fixed volume = (standard hours − capacity hours) × fixed rate.','A volume variance is unused capacity, not overspending.','Management by exception focuses on material or repeated variances.']},
 {'type':'h','t':'Common mistakes'},
 {'type':'ul','items':['Using planned volume for standard quantity.','Mixing purchased and used quantities.','Dropping the sign when summing.','Charging the volume variance to production.','Reading the rate variance without efficiency.','Comparing with a fixed budget at a different volume.','Investigating every variance equally.','Confusing variable and fixed overhead rates.']},
]
en['summary'] = [
 {'type':'ul','items':[
   'Every variance is measured at actual volume.',
   'Materials have price and usage variances; labour has rate and efficiency.',
   'Variable overhead has spending and efficiency; fixed has spending and volume.',
   'A volume variance is unused capacity, not overspending.',
   'Ownership follows the cause, not the number.',
   'Repeated variances matter more than one large event.',
   'Management by exception sets the investigation priorities.',
   'Only the net of related variances supports a decision.']},
]
en['mcq'] = [
 {'q':'Material purchased and used is 15,600 kg at an actual price of 5.2 against a standard of 5. The price variance is:',
  'opts':['3,120 adverse','3,000 adverse','3,120 favourable','6,120 adverse'],'a':0,
  'why':'(5.2 − 5) × 15,600 = 3,120 adverse. Using the standard quantity of 15,000 is the common error.'},
 {'q':'Output is 5,000 units, standard quantity 3 kg per unit and actual usage 15,600 kg at a standard price of 5. The usage variance is:',
  'opts':['3,000 adverse','3,120 adverse','3,000 favourable','nil'],'a':0,
  'why':'Standard quantity is 15,000 kg, so 600 kg × 5 = 3,000 adverse.'},
 {'q':'Actual hours 9,800, standard hours 10,000 and standard rate 12. The efficiency variance is:',
  'opts':['2,400 favourable','2,400 adverse','4,900 adverse','nil'],'a':0,
  'why':'(9,800 − 10,000) × 12 = −2,400, favourable because fewer hours were used than standard.'},
 {'q':'Fixed overhead budget is 60,000 on 12,000 hours and standard hours for actual output are 10,000. The volume variance is:',
  'opts':['10,000 adverse','2,000 adverse','10,000 favourable','nil'],'a':0,
  'why':'The fixed rate is 5 an hour and (10,000 − 12,000) × 5 = −10,000, adverse because capacity was under-used.'},
 {'q':'Which variance is primarily the purchasing manager’s responsibility?',
  'opts':['Material usage','Material price','Labour efficiency','Fixed volume'],'a':1,
  'why':'Price belongs to purchasing and quantity to production, subject to the overlap when higher quality is bought.'},
 {'q':'Using lower-skilled labour usually produces:',
  'opts':['A favourable rate variance and an adverse efficiency variance','An adverse rate and a favourable efficiency','Two favourable variances','No effect'],'a':0,
  'why':'A lower wage lowers the rate (favourable) but more hours are needed (adverse), so only the net effect should drive the decision.'},
 {'q':'Why is a fixed budget not used to judge cost at a different volume?',
  'opts':['Because it is not approved','Because the difference includes the volume effect and hides efficiency','Because volume does not matter','Because fixed budgets contain no variable costs'],'a':1,
  'why':'The fixed budget is set at planned volume, so comparing with it mixes volume with efficiency. A flexible budget restates at actual volume.'},
 {'q':'Management by exception means:',
  'opts':['Investigating every variance','Focusing on variances beyond materiality or that repeat','Ignoring small variances','Disciplining managers'],'a':1,
  'why':'Thresholds are set and breaches or repeated patterns are reviewed, because time is limited and a repeated small variance signals a structural issue.'},
]
en['essay'] = [
 {'q':'Explain how material and labour variances are computed and why price and usage are read together.',
  'a':['Price variance = (actual − standard price) × quantity, usage variance = (actual − standard quantity) × standard price, with the same logic for rate and efficiency.',
      'They are read together because buying higher quality raises price (adverse) and cuts waste (favourable), and lower-skilled labour lowers the rate while raising hours. Judging one alone leads to the wrong decision.',
      'Ownership follows cause: purchasing for price, production for quantity, with the overlap reviewed and the reason explained before action.']},
 {'q':'Using the Al-Mizan data, compute material, labour and variable overhead variances and identify the item needing most attention.',
  'a':['Materials: price 3,120 adverse and usage 3,000 adverse, 6,120 in total. Labour: rate 4,900 adverse and efficiency 2,400 favourable, 2,500 adverse. Variable overhead: spending 600 adverse and efficiency 600 favourable, nil net.',
      'Fixed overhead totals 11,000 adverse, of which 10,000 is volume and 1,000 spending.',
      'The volume variance is the largest but means unused capacity, so the intervention is output, sales or capacity rather than production cost control. The price variance needs a purchasing and market review.']},
 {'q':'Explain the fixed overhead volume variance and why it is not charged to the production manager.',
  'a':['Volume variance = (standard hours for actual output − capacity hours) × standard fixed rate, and it appears when the plant runs below capacity.',
      'Its cause is the capacity decision and sales capability, not production efficiency: actual fixed cost may equal budget exactly and the variance still appears.',
      'The remedy is more output or sales, renegotiated capacity, or pricing that recovers fixed cost on a lower volume.']},
]
en['formulas'] = [
 {'n':'Standard quantity','f':'Actual output × standard quantity per unit','note':'Usage variance base'},
 {'n':'Material price variance','f':'(Actual price − standard price) × quantity','note':'Purchasing owns it'},
 {'n':'Material usage variance','f':'(Actual quantity − standard quantity) × standard price','note':'Production owns it'},
 {'n':'Labour rate variance','f':'(Actual rate − standard rate) × actual hours','note':'HR / production'},
 {'n':'Labour efficiency variance','f':'(Actual hours − standard hours) × standard rate','note':'Production owns it'},
 {'n':'Variable overhead spending','f':'Actual − (standard rate × actual hours)','note':'—'},
 {'n':'Variable overhead efficiency','f':'(Actual hours − standard hours) × standard rate','note':'—'},
 {'n':'Fixed overhead volume','f':'(Standard hours for output − capacity hours) × fixed rate','note':'Adverse when capacity is unused'},
]

data = {
 'slug':'p1-09',
 'crumb_ar':'الجزء الأول · القسم ج · الموضوع ٩',
 'crumb_en':'Part 1 · Section C · Topic 9',
 'chips':[('الفكرة ببساطة','The idea'),('التفاصيل','Detail'),('الإفصاح والتطبيق','Disclosure'),('مثال رقمي','Worked example'),('حفظ وأخطاء','Memory'),('ملخص','Summary'),('المعادلات','Formulas'),('أسئلة','Questions')],
 'sections':[
  {'h_ar':'١) الفكرة ببساطة','h_en':'1) The idea in plain words','ar':s1,'en':e1},
  {'h_ar':'٢) التفاصيل بند بند','h_en':'2) Detail by detail','ar':s2,'en':e2},
  {'h_ar':'٣) الإفصاح والعرض والتطبيق الإداري','h_en':'3) Disclosure, presentation and management use','ar':s3,'en':e3},
  {'h_ar':'٤) مثال رقمي موسّع','h_en':'4) Full worked example','ar':s4,'en':e4},
  {'h_ar':'٥) نقاط للحفظ وأخطاء شائعة','h_en':'5) Memory points and common mistakes','ar':s5,'en':e5},
  {'h_ar':'٦) ملخص الفصل','h_en':'6) Chapter summary','ar':ar['summary'],'en':en['summary']},
  {'h_ar':'٧) المعادلات والقوانين','h_en':'7) Formulas and rules','ar':[{'type':'table','head':['القانون','الصيغة','ملاحظة'],'rows':[[f['n'],f['f'],f['note']] for f in ar['formulas']]}],
   'en':[{'type':'table','head':['Formula','Expression','Note'],'rows':[[f['n'],f['f'],f['note']] for f in en['formulas']]}]},
 ],
 'ar':{'title':ar['title'],'sub':ar['sub'],'tree':ar['tree'],'mcq':ar['mcq'],'essay':ar['essay']},
 'en':{'title':en['title'],'sub':en['sub'],'tree':en['tree'],'mcq':en['mcq'],'essay':en['essay']},
}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p1-09.json')
json.dump(data, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
