# -*- coding: utf-8 -*-
p = '/downloads/cma/build.py'
s = open(p, encoding='utf-8').read()
old = ('<a href="exams.html"><span class="ar">الامتحان</span><span class="en">Exam</span></a></p>')
new = ('<a href="exams.html"><span class="ar">الامتحان</span><span class="en">Exam</span></a>'
       '<a href="https://www.itqan-ifrs.com/"><span class="ar">إتقان IFRS</span><span class="en">Itqan IFRS</span></a>'
       '<a href="https://zomala.itqan-ifrs.com/"><span class="ar">إتقان SOCPA</span><span class="en">Itqan SOCPA</span></a>'
       '<a href="https://mizan.itqan-ifrs.com/"><span class="ar">ميزان</span><span class="en">Mizan</span></a>'
       '<a href="https://sites.itqan-ifrs.com/"><span class="ar">شبكة إتقان</span><span class="en">Itqan network</span></a></p>')
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
import ast
ast.parse(s)
print('restored network links')
