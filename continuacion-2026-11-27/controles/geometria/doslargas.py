"""Pega una clase arbitraria con hasta dos rectas largas incidentes."""
from collections import Counter
from itertools import combinations
from random import Random
from geometry import complete
from revision_simple import cadenas, ideal
from weights import tutte


def cert(pts,lines,p,stats,a):
    nucleo = pts-{p}
    W = len(nucleo)
    Q = [b-{p} for b in lines if len(b-{p})>=2]
    if any(b==nucleo for b in Q): return
    hs,k = cadenas(W,Q,stats)
    primera = sorted([1+len(c) for c in hs if c],reverse=True)
    primera += [1]*(W-1-sum(primera))
    max_y = W-1-primera[0]-1
    max_x = k-1
    grupos = sorted([len(b)-1 for b in lines if p in b],reverse=True)
    assert sum(v>2 for v in grupos)<=2
    exteriores = [grupos[0],*grupos[2:],grupos[1]]
    s=0
    hits=[]
    for v in exteriores[:-1]:
        s+=v; hits.append(s)
    for x in range(max_x+1):
        for y in range(min(W-3-x,max_y)+1):
            assert any(y<z<W-x for z in hits),(grupos,hits,x,y)
    base=ideal(W,k,sorted(hs,key=len,reverse=True),return_elements=True)
    plano={(u,v) for z in hits for u in range(W-z) for v in range(z)}
    # Base: vieja altura z al primer eje, viejo eje x al segundo.
    gamma={(z,x,a+y) for x,y,z in base}
    gamma.update((x,y,z) for x,y in plano for z in range(a))
    for u in gamma:
        ext=0
        for i in range(3):
            v=list(u)
            v[i]-=1
            assert u[i]==0 or tuple(v) in gamma
            v[i]+=2
            ext+=tuple(v) in gamma
        assert ext or sum(u)==W+a-3
    coef=Counter(map(sum,gamma))
    pesos=[a if i==p else 1 for i in range(W+1)]
    assert [coef[j] for j in range(W+a-2)] == tutte(pts,lines,pesos)
    stats['monomios']+=len(gamma)
    stats['pegados']+=1
    stats['incidencias_largas']+=sum(v>2 for v in grupos)


def main():
    rng=Random(78998)
    stats=Counter()
    for _ in range(120):
        m = rng.randint(10,32)
        pts=set(range(m))
        order=rng.sample(range(1,m),m-1)
        n1=rng.randint(3,m-5)
        n2=rng.randint(3,m-1-n1)
        big=[{0,*order[:n1]},{0,*order[n1:n1+n2]}]
        usados={pair for b in big for pair in combinations(sorted(b),2)}
        for _ in range(15):
            bloque={*rng.sample(range(1,m),rng.randint(3,min(8,m-1)))}
            ps=set(combinations(sorted(bloque),2))
            if not ps&usados:
                big.append(bloque); usados|=ps
        lines=complete(big,pts)
        cert(pts,lines,0,stats,rng.randint(2,7))
    print(dict(stats))


if __name__=='__main__':
    main()
