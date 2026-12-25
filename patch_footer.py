# -*- coding: utf-8 -*-
p = '/downloads/cma/build.py'
s = open(p, encoding='utf-8').read()
marker = 'مواقع إتقان:'
i = s.find(marker)
if i == -1:
    print('marker not found')
else:
    start = s.rfind('<p ', 0, i)
    end = s.find('</p>', i)
    new = ('<p style="margin:0 0 10px;display:flex;gap:14px;flex-wrap:wrap">'
           '<a href="index.html"><span class="ar">الرئيسية</span><span class="en">Home</span></a>'
           '<a href="part1.html"><span class="ar">الجزء الأول</span><span class="en">Part 1</span></a>'
           '<a href="part2.html"><span class="ar">الجزء الثاني</span><span class="en">Part 2</span></a>'
           '<a href="plan.html"><span class="ar">خطة المذاكرة</span><span class="en">Study plan</span></a>'
           '<a href="exams.html"><span class="ar">الامتحان</span><span class="en">Exam</span></a></p>')
    s = s[:start] + new + s[end + 4:]
    open(p, 'w', encoding='utf-8').write(s)
    import ast
    ast.parse(s)
    print('patched footer, remaining external links:', s.count('zomala'), s.count('mizan'), s.count('sites.itqan'))
