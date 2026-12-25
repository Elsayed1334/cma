# -*- coding: utf-8 -*-
p = '/downloads/cma/gen_pages.py'
s = open(p, encoding='utf-8').read()
old = '<a class="chip" href="part1.html"><span class="ar">ابدأ الجزء الأول</span><span class="en">Start Part 1</span></a>'
if old not in s:
    print('chip anchor not found')
else:
    new = (old +
           '\'<a class="chip" href="part2.html"><span class="ar">ابدأ الجزء الثاني</span><span class="en">Start Part 2</span></a>\'')
    # the source line is a concatenation of string literals; append another literal
    idx = s.find(old)
    end = s.find("'", idx + len(old))
    s = s[:end] + "'" + '\n                ' + new[len(old):] + s[end + 1:]
    open(p, 'w', encoding='utf-8').write(s)
    import ast
    ast.parse(s)
    print('patched home chips')
