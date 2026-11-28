"""Plantilla universal de tres puntos arbitrarios para PG(2,3)."""
from itertools import permutations,product,combinations
from collections import Counter
from rev_pg_bandas import proj
from nbc import href
from random import Random

def genuina(n,q,d):
    if sum(q)>d:return False
    if any(all(a>=b for a,b in zip(q,u)) for u in n):return False
    return True

def prueba():
    L=proj()
    B=next(set(b) for b in combinations(range(13),3) if not any(set(b)<=l for l in L))
    Q=set(range(13))-B;W=len(Q);d=W-3
    rectas=[l&Q for l in L if len(l&Q)>=2]
    assert Counter(map(len,rectas))=={2:3,3:6,4:4}
    orig=list(sorted(Q));Qh=href([{orig.index(v) for v in l} for l in rectas],[1]*W)
    prof=set(permutations((6,0,0)))|{(2,2,2)}
    borde=set(permutations((0,5,2)))
    G={u for u in product(range(d+1),repeat=3) if genuina(prof|borde,u,d)}
    h=Counter(map(sum,G))
    assert [h[j] for j in range(d+1)]==Qh
    for u in G:
        assert sum(u)==d or any(tuple(x+(k==j) for k,x in enumerate(u)) in G for j in range(3))
    E={(x,y) for cut in (2,5,8) for x in range(W-cut) for y in range(cut)}
    assert all(tuple(x for j,x in enumerate(u) if j!=k) in E for u in G for k in range(3))
    r=Random(7112);mon=0
    for _ in range(25):
        especial=[r.randint(1,8) for _ in B];b=r.randint(1,3)
        N=b*W+sum(especial)
        ext=Counter()
        # Producto en cada ortante: confirma directamente la fórmula del polinomio.
        di=(range(especial[0]),range(especial[1]),range(especial[2]))
        def caja(poly,top):
            c=Counter()
            for z in poly:
                for j in range(top):c[z+j]+=poly[z]
            return c
        cub=[caja(caja(caja(Counter({sum(q)*b:1}),b),b),b) for q in G]
        for poly in cub:ext.update({j+sum(especial):v for j,v in poly.items()})
        for i in range(3):
            pol=Counter()
            for x,y in E:
                for s,t in product(range(b),repeat=2):pol[b*(x+y)+s+t]+=1
            cc=caja(pol,especial[i])
            ext.update({j+sum(especial)-especial[i]:v for j,v in cc.items()})
        for i,j in combinations(range(3),2):
            k=3-i-j
            pol=caja(caja(Counter({t:1 for t in range(8*b)}),especial[i]),especial[j])
            ext.update({u+especial[k]:v for u,v in pol.items()})
        ext.update(caja(caja(caja(Counter({0:1}),especial[0]),especial[1]),especial[2]))
        w=[];it=iter(especial)
        for v in range(13):w.append(next(it) if v in B else b)
        assert [ext[j] for j in range(N-2)]==href(L,w)
        mon+=sum(ext.values())
    print('base',sorted(B),'rectas del núcleo',dict(Counter(map(len,rectas))),'h',Qh,'instancias ponderadas',25,'monomios',mon)
if __name__=='__main__':prueba()
