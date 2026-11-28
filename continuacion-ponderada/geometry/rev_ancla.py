"""Compara patrones cilíndricos con ideales truncados para tres exteriores fijos."""
from itertools import product,combinations
from collections import Counter
from nbc import href
from revision_estabiliza import resta_uno


def regiones(D):
    tri=sorted((x,y) for x in range(D+1) for y in range(D-x+1))
    for mask in range(1<<len(tri)):
        U=[v for i,v in enumerate(tri) if mask>>i&1]
        E=frozenset((s,t) for x,y in U for s in range(x+1) for t in range(y+1))
        perfil=Counter(min(x+y-s-t for x,y in U if x>=s and y>=t) for s,t in E)
        yield E,tuple(U),perfil


def prueba(w,rayos,externas,etiqueta):
    W=sum(w);p=len(w);D=W-2
    N=[set(g)|{p} for g in rayos]+list(map(set,externas))
    hP=Counter()
    gs=[sum(w[i] for i in g) for g in rayos]
    cut=0
    for c in gs[:-1]:
        cut+=c
        for x in range(W-cut):
            for y in range(cut-c,cut):hP[x+y]+=1
    hQ=href(externas+[set(g) for g in rayos if len(g)>=3],w)
    T=Counter(hP);T.subtract(resta_uno(dict(enumerate(hQ))))
    target=Counter({D-d:c for d,c in T.items() if c})
    patrones=list(regiones(D));A=131
    HM=resta_uno(dict(enumerate(href(N,w+[A]))))
    stats=Counter()
    # Permutar los ejes transforma signos y coordenadas transversales.
    for triples in product(patrones,repeat=3):
        if sum(len(E) for E,U,h in triples)!=sum(hP.values()):continue
        stats['probadas']+=1
        Elist=[t[0] for t in triples]
        def multiplicidad(m):
            return sum(tuple(m[j] for j in range(3) if j!=r) in Elist[r] for r in range(3))
        gamma=Counter()
        ok=True
        for d in range(D+1):
            cnt=0
            for x in range(d+1):
                for y in range(d-x+1):
                    c=multiplicidad((x,y,d-x-y))
                    if d==D and c>1:ok=False
                    cnt+=int(c>0)
            gamma[d]=cnt
        ok&=resta_uno(gamma.copy())[0]==hP[0]
        ok&=all(gamma[d]-gamma[d-1]==hP[d] for d in range(1,D+1))
        f=Counter()
        for E,U,hh in triples:f.update(hh)
        ok&=f==target
        union=set()
        for r,(E,U,hh) in enumerate(triples):
            for s,t in U:
                widths=[s+1,t+1];widths.insert(r,W+A-s-t-2)
                union.update(product(*(range(v) for v in widths)))
        valida=resta_uno(Counter(map(sum,union)))==HM
        assert ok==valida
        stats['validas']+=ok
    print(etiqueta,dict(stats),flush=True)


if __name__=='__main__':
    prueba([1,1,1],[[0],[1],[2]],[],'uniforme')
    prueba([1,1,1],[[0,1],[2]],[],'triple por p')
    prueba([2,1,1],[[0,1],[2]],[],'triple por p ponderado')
    prueba([1,1,1,1],[[0],[1],[2],[3]],[{0,1,2}],'triple exterior')
    prueba([1,1,1,1],[[0,1],[2,3]],[],'dos triples por p')
