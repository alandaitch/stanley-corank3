"""Dos pesos. Realiza las cajas en filas pareadas y contrasta el ideal con la geometría."""
from collections import Counter
from functools import lru_cache
from itertools import combinations,product,accumulate
from math import comb
from random import Random


def lineas_completas(n,grandes):
    p=set(combinations(range(n),2));L=[]
    for ln in grandes:
        pairs=set(combinations(sorted(ln),2));assert pairs<=p
        L.append(frozenset(ln));p-=pairs
    return L+[frozenset(v) for v in p]


def hgeo(L,w):
    n=sum(w);d=n-3;num=Counter({0:1})
    for v in L:num[n-sum(w[i] for i in v)]-=1
    for i,a in enumerate(w):num[n-a]+=sum(i in s for s in L)-1
    return [sum(num[k]*comb(j-k+2,2) for k in range(j+1)) for j in range(d+1)]


@lru_cache(None)
def interno(m,hs):
    if not hs:return set()
    X=list(combinations(range(m-1),2))
    tops=[(i,j-i-1,m-j-2) for i,j in X]
    cells=[(x,y,z) for x in range(m-2) for y in range(m-2-x) for z in range(m-2-x-y)]
    blocks=[sum(1<<k for k,v in enumerate(cells) if all(i<=j for i,j in zip(v,u))) for u in tops]
    caps=[sum(1<<k for k,v in enumerate(cells) if sum(v)==j) for j in range(m-2)]
    h=sum(hs)
    for keep in combinations(range(len(X)),hs[-1]):
        union=0
        for k in keep:union|=blocks[k]
        if union.bit_count()==h and tuple((union&C).bit_count() for C in caps)==hs:
            return {X[k] for k in keep}
    raise AssertionError(('sin testigo interno',m,hs))


def restriccion(L,indices):
    base=sorted(indices);k=len(base)
    ls=[{base.index(i) for i in s&indices} for s in L if len(s&indices)>=2]
    if k<3 or any(len(s)==k for s in ls):return set()
    return interno(k,tuple(hgeo(ls,[1]*k)))


def patron(h,l,t1,t2):
    g=h//2
    d=[int(i<min(g,t2)) for i in range(g)]
    r=t2-sum(d)
    for i in range(g):
        extra=min(l-d[i],r);d[i]+=extra;r-=extra
    assert r==0
    dobles=set();disponibles=[]
    for p,c in enumerate(d):
        i=2*p
        if c:
            dobles.update((i,j) for j in range(h-1,h-1+c))
            for k,j in enumerate(range(h-1+c,h-1+l)):
                disponibles.append((i+(k%2==0),j))
        else:
            for a in (i,i+1):
                disponibles.extend((a,j) for j in range(h,h+l-1,2))
    if h%2:disponibles.extend((h-1,j) for j in range(h,h+l-1,2))
    assert len(dobles)==t2 and len(disponibles)>=t1
    return dobles,set(disponibles[:t1])


def verifica(L,h,l,A,b):
    H=set(range(h));M=set(range(h,h+l));w=[A]*h+[b]*l;n=sum(w)
    mt=[v for v in L if v&H and v&M and len(v)>=3]
    assert all(len(v)==3 for v in mt)
    t1=sum(len(v&H)==1 for v in mt);t2=len(mt)-t1
    de,si=patron(h,l,t1,t2)
    Ih=restriccion(L,H);Im=restriccion(L,M)
    cuts=list(accumulate(w))[:-1];total=0;hh=Counter();maxs=set()
    good=set()
    for i,j in combinations(range(h+l-1),2):
        if j<h-1:
            keep=(i,j) in Ih
        elif i>=h:
            keep=(i-h,j-h) in Im
        else:
            keep=(i,j) not in (de|si)
        if keep:
            good.add((i,j));maxs.add((cuts[i]-1,cuts[j]-cuts[i]-1,n-cuts[j]-1))
    # Recalcular las alturas en todas las celdas, sin asumir el criterio local.
    for i,j in combinations(range(h+l-1),2):
        q=cuts[j]-cuts[i]-max([0]+[cuts[d]-cuts[c] for c,d in good if i<=c<d<=j])
        if (i,j) in si:assert q==b
        if (i,j) in de:assert q==A
    I=set().union(*(set(product(*(range(c+1) for c in a))) for a in maxs))
    got=Counter(map(sum,I));ref=hgeo(L,w)
    assert all(got[j]==v for j,v in enumerate(ref)) and set(map(sum,maxs))=={n-3}
    return len(I),t1,t2


def main():
    rng=Random(27659);stats=Counter()
    for rep in range(230):
        h=rng.randint(2,7);l=rng.randint(2,7);A,b=sorted(rng.sample(range(1,7),2),reverse=True)
        n=h+l;used=set();big=[]
        for block in (list(range(h)),list(range(h,n))):
            if rng.random()<.4:
                k=rng.randint(2,len(block));s=sorted(rng.sample(block,k));pairs=set(combinations(s,2))
                big.append(s);used|=pairs
        cands=list(combinations(range(n),3));rng.shuffle(cands)
        for t in cands:
            pairs=set(combinations(t,2))
            if pairs.isdisjoint(used) and rng.randrange(3):
                big.append(t);used|=pairs
        L=lineas_completas(n,big)
        v,t1,t2=verifica(L,h,l,A,b)
        stats.update(casos=1,monomios=v,triples_con_un_pesado=t1,triples_con_dos_pesados=t2)
        if t1 and t2:stats['ambos_tipos']+=1
    print(dict(stats))
    F=[frozenset((k,(k+1)%7,(k+3)%7)) for k in range(7)]
    for heavy in combinations(range(7),3):
        order=list(heavy)+[x for x in range(7) if x not in heavy]
        L=[frozenset(order.index(x) for x in z) for z in F]
        verifica(L,3,4,5,2)
    print('Fano: las 35 ubicaciones de tres pesos cinco, restantes pesos dos')


if __name__=='__main__':main()
