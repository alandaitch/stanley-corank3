"""Ensaya órdenes diferentes para las coordenadas exteriores de un ideal uniforme."""
from itertools import permutations,combinations,accumulate,product
from collections import Counter
w=(2,2,3,3,4,4);es=((4,7,7),(5,5,8),(6,6,6));W=sum(w)
WS=[[c for g in set(permutations(e)) if (c:=tuple(accumulate(g))[:-1])] for e in es]
def modelo(pi,tau,weights):
    p={i:t for t,i in enumerate(pi)};q={i:t for t,i in enumerate(tau)}
    A=dict(zip(pi,accumulate(weights[i] for i in pi)))
    B=dict(zip(tau,accumulate(weights[i] for i in tau)));total=sum(weights)
    return [(A[i],B[j]-weights[j]-A[i],total-B[j]+weights[j]) for i in pi for j in tau
            if p[i]<p[j] and q[i]<q[j] and B[j]-weights[j]>A[i]]
def conjuncion(weights,log=False):
    n=len(weights);I=tuple(range(n));orders=[t for t in permutations(I) if all(sum(t.index(v)<t.index(u) for v in I[u+1:])<=1 for u in I)]
    for packed in sorted(set(permutations(weights))):
        for tau in orders:
            boxes=modelo(I,tau,packed);can=[]
            for x,y in ((0,1),(1,2),(0,2)):
                can.append([next((cs for cs in wall if all(any(g[x]<=c and g[y]<=W-c for c in cs) for g in boxes)),None) for wall in WS])
            for sh in permutations(range(3)):
                if all(tab[k] is not None for k,tab in zip(sh,can)):
                    if log:print('hallado',packed,tau,sh,[tab[k] for tab,k in zip(can,sh)],boxes)
                    return True
    return False
if __name__=='__main__':print(conjuncion(w,True))
