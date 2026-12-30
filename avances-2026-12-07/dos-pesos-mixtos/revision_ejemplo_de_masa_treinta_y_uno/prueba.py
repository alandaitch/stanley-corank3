from itertools import combinations
from collections import Counter
from math import comb
from pathlib import Path
def bits(s):return sum(1<<i for i in s)
lines=[bits(range(5))]
for c,f,m in [(0,lambda i,j:i,3),(1,lambda i,j:j,4),(2,lambda i,j:(j-i)%4,4)]:
    for t in range(m):
        lines.append(bits([c]+[x+5 for x in range(12) if f(*divmod(x,4))==t]))
for i,j in combinations(range(17),2):
    p=bits((i,j))
    n=sum(p&x==p for x in lines)
    assert n<=1
    if not n:lines.append(p)
def mass(s):return 2*s.bit_count()-(s&7).bit_count()
print('Rectas',sorted(Counter(map(mass,lines)).items()))
f=Counter()
for s in range(1<<17):
    if any(s&x==s for x in lines):continue
    # Soporte del complemento de un independiente del dual
    a=(s>>3).bit_count()
    for i in range(a+1):f[31-mass(s)+i]+=comb(a,i)*2**i
h=[sum((-1)**(j-i)*comb(28-i,j-i)*f[i] for i in range(j+1)) for j in range(29)]
q=[tuple(map(int,x.split())) for x in Path('maximales_ejemplo_de_masa_treinta_y_uno.txt').read_text().splitlines()]
assert len(q)==len(set(q))==72 and all(len(r)==3 and min(r)>=0 and sum(r)==28 for r in q)
for j in range(29):
    n=sum(any(x<=a and y<=b and j-x-y<=c for a,b,c in q) for x in range(j+1) for y in range(j-x+1))
    assert n==h[j]
assert h==[comb(j+2,2) for j in range(22)]+[273,291,298,294,279,205,72]
print('Histograma',*h)
print('Divisores',sum(h))
