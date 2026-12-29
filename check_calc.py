# -*- coding: utf-8 -*-
import json, glob, re, ast

AR='٠١٢٣٤٥٦٧٨٩'
def norm(s):
    for i,c in enumerate(AR): s=s.replace(c,str(i))
    for ch in ('٬',',','_'): s=s.replace(ch,'')
    s=s.replace('٫','.').replace('×','*').replace('÷','/')
    for ch in ('−','–','—'): s=s.replace(ch,'-')
    return s.replace('٪','%')

NUM=r'[0-9]+(?:\.[0-9]+)?'
TOK=rf'{NUM}%?'
GRP=rf'\({TOK}(?:\s*[+\-*/]\s*{TOK})*\)'
EXPR=rf'(?:{GRP}|{TOK})(?:\s*[+\-*/]\s*(?:{GRP}|{TOK}))*'
PAT=re.compile(rf'({EXPR})\s*=\s*\(?\s*({NUM})\s*(%?)\s*\)?')
PAT_OF=re.compile(rf'({NUM})\s*(?:%|من|of)\s*({NUM})\s*=\s*\(?\s*({NUM})\s*(%?)')
PAT_B=re.compile(rf'=\s*({EXPR})\s+({NUM})\s*(%?)')

def ev(expr):
    e=re.sub(r'(\d+(?:\.\d+)?)%', r'(\1/100)', expr)
    e=re.sub(r'\s+','',e)
    if not re.fullmatch(r'[0-9.+\-*/()]+',e): return None
    try: return eval(compile(ast.parse(e,mode='eval'),'<x>','eval'),{'__builtins__':{}},{})
    except Exception: return None

def close(stated,val):
    return abs(stated-val) <= max(0.5, 0.005*abs(stated))

fails=[]; checked=0; eq_lines=0
for f in sorted(glob.glob('data/p1-*.json'))+sorted(glob.glob('data/p2-*.json')):
    d=json.load(open(f,encoding='utf-8'))
    for s in d['sections']:
        for side in ('ar','en'):
            for it in s[side]:
                if it['type']!='calc': continue
                for line in it['lines']:
                    a,b=(line+['',''])[:2]
                    txt=norm(a)+' '+norm(b)
                    if '=' in txt: eq_lines+=1
                    hit=False
                    for m in PAT.finditer(txt):
                        if not re.search(r'[+\-*/]',m.group(1)): continue
                        val=ev(m.group(1))
                        if val is None: continue
                        stated=float(m.group(2))
                        if m.group(3)=='%': val=val*100
                        checked+=1; hit=True
                        if not close(stated,val):
                            fails.append((f.split('/')[-1][:-5],side,a,b,m.group(1),round(val,4),stated))
                    if hit: continue
                    for m in PAT_B.finditer(txt):
                        if not re.search(r'[+\-*/]',m.group(1)): continue
                        val=ev(m.group(1))
                        if val is None: continue
                        stated=float(m.group(2))
                        if m.group(3)=='%': val=val*100
                        checked+=1; hit=True
                        if not close(stated,val):
                            fails.append((f.split('/')[-1][:-5],side,a,b,m.group(1),round(val,4),stated))
                    if hit: continue
                    for m in PAT_OF.finditer(txt):
                        x,y,stated=float(m.group(1)),float(m.group(2)),float(m.group(3))
                        if y==0: continue
                        val=x/y*100
                        if m.group(4)!='%': val=x/y
                        checked+=1; hit=True
                        if not close(stated,val):
                            fails.append((f.split('/')[-1][:-5],side,a,b,'%s of %s'%(x,y),round(val,4),stated))
print('calc lines with "=":',eq_lines,'relations checked:',checked,'mismatches:',len(fails))
for x in fails: print(x)
