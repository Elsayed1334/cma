# -*- coding: utf-8 -*-
p = '/downloads/cma/build.py'
s = open(p, encoding='utf-8').read()
reps = [
 ('<a href="index.html"><span class="ar">الرئيسية</span><span class="en">Home</span></a>',
  '<a href="index.html"><span class="ar">إتقان CMA</span><span class="en">Itqan CMA</span></a>'),
 ('<span class="ar">من إعداد شبكة إتقان — المحاسب',
  '<span class="ar">من إعداد <a href="index.html" style="color:inherit;text-decoration:underline">إتقان CMA</a> — المحاسب'),
 ('<span class="en">Prepared by Itqan Network — Accountant',
  '<span class="en">Prepared by <a href="index.html" style="color:inherit;text-decoration:underline">Itqan CMA</a> — Accountant'),
]
for a, b in reps:
    n = s.count(a)
    print(n, a[:50])
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s)
import ast
ast.parse(s)
print('ok')
