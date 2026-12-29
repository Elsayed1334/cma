# -*- coding: utf-8 -*-
import json, glob, re, ast

AR='٠١٢٣٤٥٦٧٨٩'
def norm(s):
    for i,c in enumerate(AR): s=s.replace(c,str(i))
    for ch in ('٬',',','_'): s=s.replace(ch,'')
    s=s.replace('٫','.').replace('×','*').replace('÷','/')
    for ch in ('−','–','—'): s=s.replace(ch,'-')
    s=s.replace('٪','%')
    s=re.sub(r'(?<=[0-9)\s])[xX](?=[\s0-9(])','*',s)
    return s

NUM=r'[0-9]+(?:\.[0-9]+)?'
TOK=rf'{NUM}%?'
GRP=rf'\({TOK}(?:\s*[+\-*/]\s*{TOK})*\)'
EXPR=rf'(?:{GRP}|{TOK})(?:\s*[+\-*/]\s*(?:{GRP}|{TOK}))*'
CHAIN=re.compile(rf'({EXPR})(?:\s*=\s*({EXPR}))+')

def ev(expr):
    outs=[]
    for mode in ('unit','frac'):
        e=expr if mode=='unit' else re.sub(r'(\d+(?:\.\d+)?)%', r'(\1/100)', expr)
        e=re.sub(r'\s+','',e.replace('%',''))
        if not re.fullmatch(r'[0-9.+\-*/()]+',e): continue
        try: outs.append(eval(compile(ast.parse(e,mode='eval'),'<x>','eval'),{'__builtins__':{}},{}))
        except Exception: pass
    return outs or None

def walk(x):
    if isinstance(x,str): yield x
    elif isinstance(x,dict):
        for v in x.values(): yield from walk(v)
    elif isinstance(x,list):
        for v in x: yield from walk(v)

fails=[]; checked=0; chains=0
for f in sorted(glob.glob('data/p1-*.json'))+sorted(glob.glob('data/p2-*.json')):
    d=json.load(open(f,encoding='utf-8'))
    for txt0 in walk(d):
        if '=' not in txt0: continue
        txt=norm(txt0)
        for m in CHAIN.finditer(txt):
            parts=[p.strip() for p in m.group(0).split('=')]
            if not any(re.search(r'[+\-*/]',p) for p in parts): continue
            vals=[ev(p) for p in parts]
            if any(v is None for v in vals): continue
            chains+=1
            for i in range(len(vals)-1):
                A,B=vals[i],vals[i+1]
                ok=False
                for a in A:
                    for b in B:
                        if abs(abs(a)-abs(b)) <= max(1.0, 0.01*abs(a)): ok=True
                checked+=1
                if not ok:
                    fails.append((f.split('/')[-1][:-5],m.group(0),A,B,txt0[:150]))
print('chains:',chains,'relations:',checked,'mismatches:',len(fails))
seen=set()
for x in fails:
    k=(x[0],x[1])
    if k in seen: continue
    seen.add(k); print(x)
