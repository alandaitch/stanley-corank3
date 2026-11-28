"""Comprueba concatenación de pilas con articulación en cualquier bloque de la primera fila."""
from itertools import permutations,accumulate,product
from functools import cache
from random import Random
from collections import Counter
from nbc import href
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'geometria'))
from geometry import complete


def busca(P,L,w,e=None,evitar=None):
    @cache
    def f(R,old):
        for p in sorted(R):
            if p==e or (evitar==p and not old):continue
            S=R-{p}
            grupos=tuple(tuple(sorted(q&S)) for q in L if p in q and q&S)
            for orden in permutations(grupos):
                cs=tuple(accumulate(sum(w[t] for t in g) for g in orden))[:-1]
                if old and any(not any(t<=j<=t+w[p] for j in old) for t in cs):continue
                if any(S<=q for q in L):return [(p,orden)],S
                u=f(S,cs)
                if u:return [(p,orden)]+u[0],u[1]
        return None
    return f(frozenset(P),())


def prueba(rng,st):
    n,m=rng.randint(4,7),rng.randint(4,7);shared=rng.choice((True,False))
    A=set(range(n));B=set(range(n-int(shared),n+m-int(shared)));e=(A&B).pop() if shared else None
    big=[]
    for pts in (A,B):
        for _ in range(11):
            q=set(rng.sample(sorted(pts),3))
            if all(len(s&q)<=1 for s in big):big.append(q)
    L=complete(big,A|B);w=[rng.randint(1,7) for _ in A|B]
    La=complete([q for q in big if q<=A],A);Lb=complete([q for q in big if q<=B],B)
    a=busca(A,La,w,e=e);b=busca(B,Lb,w,evitar=e)
    if a is None or b is None:return
    (y,os)=b[0][0];linear=[y]+[v for g in os for v in g]
    if shared:
        i=linear.index(e);xs=linear[:i];ys=linear[i+1:]
    else:xs=[];ys=linear
    Act=set(A|B)
    pila=[]
    for p,grupos in a[0]:
        ord2=[[v] for v in xs]+list(grupos)+[[v] for v in ys]
        pila.append((p,ord2));Act.remove(p)
    for p in sorted(a[1]-({e} if e is not None else set())):
        Act.remove(p)
        grupo=list(Act&A)
        ord2=[[v] for v in xs]+([grupo] if grupo else [])+[[v] for v in ys]
        pila.append((p,ord2))
    pila+=b[0]
    z=0;G=set();prev=None;act=set(A|B)
    for p,gr in pila:
        act.remove(p)
        assert {frozenset(q) for q in gr}=={q&act for q in L if p in q and q&act}
        cut=list(accumulate(sum(w[j] for j in q) for q in gr));W=cut[-1]
        E={(x,y) for c in cut[:-1] for x in range(W-c) for y in range(c)}
        if prev is not None:assert E<=prev
        G.update((x,y,j) for x,y in E for j in range(z,z+w[p]));prev=E;z+=w[p]
    H=Counter(map(sum,G))
    assert [H[k] for k in range(sum(w)-2)]==href(L,w)
    st['articulado' if shared else 'disjunto']+=1;st['monomios']+=len(G)
if __name__=='__main__':
    r=Random(283477);stats=Counter()
    for _ in range(55):prueba(r,stats)
    print(dict(stats))
