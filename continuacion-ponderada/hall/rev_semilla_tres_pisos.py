"""Numeradores bivariados exactos en las masas a,b; contrasta por soportes generadores."""
from collections import Counter
from itertools import combinations,accumulate

def prod(F,G):
    H=Counter()
    for (x,y),v in F.items():
        for (z,t),u in G.items():H[x+z,y+t]+=v*u
    return H

def geometria(m,ext,central):
    n=7+int(central);sq=set(range(4));lines=[sq|({7} if central else set())]
    triples=([{4,5,6}] if ext else [{0,4,5},{1,4,6},{2,5,6}][:m]);lines+=triples
    assert len(triples)==m
    lines+= [set(p) for p in combinations(range(n),2) if not any(set(p)<=s for s in lines)]
    H=Counter()
    for S in range(1<<n):
        used={i for i in range(n) if S>>i&1}
        if any(used<=l for l in lines):continue
        term={(0,0):1}
        for i in range(n):
            d=(int(i==7),int(i!=7))
            term=prod(term,{(0,0):1,d:-1} if i in used else {d:1})
        H.update(term)
    return {e:v for e,v in H.items() if v}

def prueba(m,ext,central):
    w=(int(central),7);F=Counter();old=[]
    for s in (1,2,3):
        d=1+int(s<=m);parts=[(0,d)]+([(1,0)] if central else [])+[(0,1)]*(7-s-d)
        cuts=list(accumulate(parts,lambda a,b:(a[0]+b[0],a[1]+b[1])))[:-1]
        if s>=2:
            assert all(any(i==j and b-a in (0,1) for j,b in old) for i,a in cuts)
        old=cuts
        for i,a in cuts:
            # Se comprueban simultáneamente para todas las masas positivas.
            assert any(s<=c<=7-a for c in (1,3,5))
            assert any(s<=c<=s+a for c in (1,2,4))
        rank2=Counter({(0,0):1,(w[0],7-s):len(parts)-1})
        for i,j in parts:rank2[w[0]-i,7-s-j]-=1
        F.update(prod(rank2,{(0,s-1):1,(0,s):-1}))
    assert {e:v for e,v in F.items() if v}==geometria(m,ext,central)
    return sum(abs(e) for e in F.values())

def main():
    n=g=0
    for m in (1,2,3):
        for ext in ((False,True) if m==1 else (False,)):
            for central in (False,True):
                g+=prueba(m,ext,central);n+=1
    print(n,'geometrías. Numeradores en Z[A,B], tres pisos y ambas paredes para todos los pesos. Coeficientes absolutos',g)
if __name__=='__main__':main()
