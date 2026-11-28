"""Testigo racional de diez puntos con tres pesos relacionados linealmente."""
from collections import Counter
from itertools import accumulate,permutations
from sonda_costuras_afines import lines
from costuras_por_partes import graph,solve
from recta_y_centro import check_h

pts=[(0,1,1),(2,2,1),(4,2,1),(1,1,1),(3,1,1),
     (1,0,0),(0,1,0),(1,1,0),(1,-1,0),(2,1,0)]
rows=[(1,3,1,1,1,2),(1,2,1,1,1,2),(1,2,1,1,1,1),(2,1,1,1,1),(2,1,1,1)]
marks=(5,6,8);A=tuple(range(5,10));full=lines(pts)
order=(0,2,1)
paths=((2,3,4),(2,3,5),(1,2,5),(0,1,4),(0,1,3))
target=[Counter(s for g in full if p in g and g!=A for s in range(1,len(g))) for p in marks]
actual=[Counter() for p in marks]
for i,(r,t) in enumerate(zip(rows,paths)):
    for p,j in zip(order,t):actual[p][r[j]]+=1
    if i<len(rows)-1:
        E=graph(r,rows[i+1])
        assert all(b in E[a] for a,b in zip(t,paths[i+1]))
assert not any(solve(rows,t,False) for t in permutations(target))
# Los coeficientes de a y b identifican monomios formales de dos variables.
sig=Counter()
for (u,v),T,P in zip([(1,0),(1,1),(0,2)],actual,target):
    for j in sorted(T.keys()|P.keys()):
        h=T[j]-P[j];sig[u,v+j-1]+=h;sig[0,j]-=h
assert all(e==0 for e in sig.values())
vol=0
for a,b in [(1,4),(1,1),(5,3),(8,3),(33,2),(21,5)]:
    weights=[b]*len(pts)
    for p,w in zip(marks,[a,a+b,2*b]):weights[p]=w
    boxes=[]
    for i,(r,t) in enumerate(zip(rows,paths),start=1):
        v=[b*x for x in r]
        for p,j in zip(order,t):v[j]+=weights[marks[p]]-b
        boxes.extend((x,sum(v)-x,i*b) for x in list(accumulate(v))[:-1])
    vol+=check_h(boxes,len(pts),[g for g in full if len(g)>=3],weights)
print('Cuotas geométricas',target,'cuotas realizadas',actual)
print('Tres diferencias simbólicas no nulas; suma ponderada cero; seis permutaciones nominales imposibles.')
print('Volumen total contrastado',vol,'en seis evaluaciones.')
