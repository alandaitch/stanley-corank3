"""Fenómeno de independencia y testigo positivo para una recta duplicada."""
from itertools import combinations,product,accumulate
from collections import Counter
from nbc import href


def cajas(bits):
    w=[x+1 for x in bits];p=list(accumulate(w));n=sum(w)
    X=list(combinations(range(6),2))
    rect={u:set(product(range(p[u[0]]),range(p[u[1]]-p[u[0]]),range(n-p[u[1]]))) for u in X}
    return X,rect


def main():
    X=list(combinations(range(6),2))
    fan=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
    h=href(fan,[1+int(i in fan[0]) for i in range(7)])
    counts=Counter(len(l&fan[0]) for l in fan)
    assert [counts[i] for i in range(4)]==[0,6,0,1]
    cands=[p for p in combinations(X,7) if all(abs(x-i)+abs(y-j)>1 for (x,y),(i,j) in combinations(p,2))]
    maxima=[]
    for sec in combinations(range(7),3):
        b=[int(i in sec) for i in range(7)]
        kval=dict(((i,j),b[i]+b[j+1]+b[i+1]*b[j]) for i,j in X)
        def acierta(p):return Counter(kval[u] for u in p)=={1:6,3:1}
        assert not any(map(acierta,cands))
        if sec[-1]-sec[0]==2:
            uno=[u for u in X if kval[u]==1]
            mx=0
            for r in range(len(uno)+1):
                if any(all(abs(x-i)+abs(y-j)>1 for (x,y),(i,j) in combinations(p,2)) for p in combinations(uno,r)):mx=r
            maxima.append(mx)
    b=[1,1,1,0,0,0,0]
    X,B=cajas(b)
    fuera={(0,1),(0,3),(0,5),(1,3),(1,5),(2,3),(2,4)}
    G=set.union(*(B[u] for u in X if u not in fuera));full=set.union(*B.values())
    priv={u:B[u]-set.union(*(B[v] for v in X if u!=v)) for u in X}
    assert full-G==set.union(*(priv[u] for u in fuera))
    hh=Counter(map(sum,G));assert [hh[d] for d in range(8)]==h
    print('histograma',h,'apexes independientes',len(cands),'máximos tipo uno',maxima,'bajas privadas',len(full-G))
if __name__=='__main__':main()
