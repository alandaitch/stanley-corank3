"""Número de índices del lema de reposición, por inclusión y exclusión.
19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.
Sin lectura de archivos, generación de las listas j ni búsqueda de testigos.
"""
from itertools import product
from functools import lru_cache
from math import comb

@lru_cache(None)
def tier_counts(x):
    n = len(x)
    u = x.count(0)
    s = u + x.count(1)
    assert u
    counts=[1] + [0]*3
    for l in range(1,n):
        t = l if n==s else l-1
        for w in range(1,s+1):
            choices = comb(s,w)-comb(s-u,w)
            extensions = sum((-1)**r*comb(t,r)*(l-r)**(s-w) for r in range(t+1))
            counts[l]+=choices*extensions
    return counts

def terminal(x, p, z):
    if max(x)<2:
        return 4
    def survivors(cost):
        top=max(v+cost[i] for i,v in enumerate(x) if v>=2)
        low=max(v+cost[i] for i,v in enumerate(x) if v<=1)
        return min(2,max(0,top-low))
    return 4-survivors(p)*survivors(z)

def distinctcounts(x):
    good=tier_counts(x).copy()
    for i,j in [(1,2),(1,3),(2,3)]:
        if x[i]==x[j]:
            overlap=tier_counts(x[:j]+x[j+1:])
            good=[n-m for n,m in zip(good,overlap)]
    if x[1]==x[2]==x[3]:
        good=[n+2*m for n,m in zip(good,tier_counts(x[:2]))]
    return good

cores=[x for x in product(range(5),repeat=4) if 0 in x]
print("Vectores con algún cero",len(cores))
P=[0]*4
E=[0]*4
D=[0]*4
for x in cores:
    weight = 0
    for q,r,s in product("AYZ",repeat=3):
        letters = ["",q+r,q+s,r+s]
        costB = [int(i==0)+w.count("Y") for i,w in enumerate(letters)]
        costC = [w.count("Z") for w in letters]
        weight += terminal(x,costB,costC)
    weightE = terminal(x,[1,0,0,0],[0]*4)
    for l,n in enumerate(tier_counts(x)):
        P[l]+=weight*n
        E[l]+=weightE*n
    for l,n in enumerate(distinctcounts(x)):
        D[l]+=weightE*n
assert all(n%3==0 for n in D)
M=[n//3 for n in D]
print("Máximo nivel","0","1","2","3","Total")
for label, line in [("27 perfiles sin E",P),("E antes de la excepción",E),("E con los tres valores distintos",D),("E con f estrictamente en medio",M),("Casos a comprobar",[p+m for p,m in zip(P,M)])]:
    print(label,*line,sum(line))
