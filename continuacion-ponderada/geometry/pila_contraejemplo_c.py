"""Pila ordinaria independiente para el matroide señalado por la obstrucción C."""
from itertools import permutations,accumulate,combinations
from functools import cache
from collections import Counter
from nbc import href

w=[1]*7+[8*(1<<i) for i in range(7)]
main=frozenset(range(7,14))
flats=[main]+[frozenset((i,(i+1)%7,(i+3)%7,i+7)) for i in range(7)]
for pair in combinations(range(14),2):
    if not any(set(pair)<=L for L in flats):flats.append(frozenset(pair))

@cache
def ordenar(rest,p):
    gr=[L&rest for L in flats if p in L and L&rest]
    parts=[sum(w[j] for j in g) for g in gr]
    return {tuple(accumulate(seq))[:-1]:seq for seq in set(permutations(parts))}

@cache
def solve(points,prev):
    for p in sorted(points,key=lambda j:-w[j]):
        rest=points-{p}
        for row,seq in ordenar(rest,p).items():
            if prev and any(not any(c<=o<=c+w[p] for o in prev) for c in row):continue
            out=((p,seq),)
            if any(rest<=L for L in flats):return out
            rem=solve(rest,row)
            if rem:return out+rem
    return ()

if __name__=='__main__':
    stack=solve(frozenset(range(14)),())
    assert stack
    print('peso total',sum(w),'filas',stack,flush=True)
    H=[0]*(sum(w)-2);z=0
    # Cada piso es unión disjunta de rectángulos. Se suma su histograma exactamente.
    for p,g in stack:
        T=sum(g);off=0
        for d in g[:-1]:
            X=T-off-d
            # h se obtiene por tres sumas consecutivas de ocho impulsos.
            delta=Counter({0:1})
            for a in (X,d,w[p]):
                for b,n in list(delta.items()):delta[a+b]-=n
            for j in range(z+off,len(H)):
                n=j-z-off
                H[j]+=sum(v*((n-k+2)*(n-k+1)//2) for k,v in delta.items() if k<=n)
            off+=d
        z+=w[p]
    assert H==href(flats,w)
    print('coeficientes verificados',len(H),'monomios',sum(H),'generadores',H[-1])
