"""Comparaciones de la entrada de paridades distintas. Codex, 19/12/2026.
Ningún humano revisó este texto. No hay prueba general.
"""
from pathlib import Path
import re

def prefix(word):
    x, y = 0, 0
    for c in word:
        x += {'L':2,'S':0,'B':1,'C':0,'X':1}[c]
        y += {'L':0,'S':2,'B':0,'C':1,'X':1}[c]
        yield x, y

def check(a,b,I):
    p,q=list(prefix(a)),list(prefix(b))
    assert p[-1][0] == q[-1][0]+1 and p[-1][1] == q[-1][1]
    test=''.join(str(next(k for k,(x,y) in enumerate(p,1)
                          if 0 <= x-i <= 1 and 0 <= x+y-i-j <= 1))
                 for i,j in q)
    if test != I:
        raise ValueError((a,b,I,test))
    return len(q)

count = cuts = 0
for line in Path(__file__).with_name('ENTRADA_DESIGUAL.md').read_text().splitlines():
    if not line.startswith('|'):
        continue
    for a,b,idx in re.findall(r' ([LSXBC]+)/([LSXBC]+) ([0-9]+) ',line):
        cuts+=check(a,b,idx)
        count+=1
    for a,b,one,two in re.findall(r' ([LSXBCY]+)/([LSXBCY ]+) \| ([0-9]+) \| ([0-9]+) ',line):
        for t,idx in enumerate((one,two),1):
            cuts+=check(a.replace('Y','X'*t),b.replace('Y','X'*t).replace(' ',''),idx)
            count+=1
print('Casillas desarrolladas',count,'cortes',cuts)
assert (count,cuts) == (58,297)
