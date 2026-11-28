"""Comprueba las tres proyecciones de la rejilla y cuenta los monomios por columnas."""
from collections import Counter
from itertools import accumulate, combinations, permutations
from math import comb
from random import Random


def cortes(partes):
    return tuple(accumulate(partes))[:-1]


def rejilla(a,b,c):
    X,Y=sum(a),sum(b)
    return [(x,y,c+X-x+Y-y) for x in accumulate(a) for y in accumulate(b)
            if c+X-x+Y-y>0]


def histograma(cajas):
    altas={}
    for x,y,z in cajas:
        for i in range(x):
            for j in range(y):
                altas[i,j]=max(altas.get((i,j),0),z)
    dif=Counter()
    for (i,j),h in altas.items():
        dif[i+j]+=1
        dif[i+j+h]-=1
    return tuple(accumulate(dif[d] for d in range(sum(cajas[0])-2)))


def verificar(a,b,c,P,rng):
    # Los pares i del mismo índice están en una recta por p.
    A=[(0,i) for i,x in enumerate(a) if x]
    B=[(1,i) for i,x in enumerate(b) if x]
    Z=(2,0);p=(3,0);w={v:a[v[1]] for v in A}|{v:b[v[1]] for v in B}|{p:P}
    if c:w[Z]=c
    X,Y=sum(a),sum(b);W=X+Y+c
    pts=list(w);ab={Z} if c else set()
    lineas=[set(A)|ab,set(B)|ab]+[{x,y,p} for x in A for y in B if x[1]==y[1]]
    for x,y in combinations(pts,2):
        n=sum(x in l and y in l for l in lineas)
        assert n<=1
        if not n:lineas.append({x,y})
    g=[sum(w[v] for v in l if v!=p) for l in lineas if p in l]
    assert sorted(g)==sorted([x+y for x,y in zip(a,b)]+([c] if c else []))
    AA=[w[v] for v in A];BB=[w[v] for v in B]
    rng.shuffle(AA);rng.shuffle(BB);rng.shuffle(g)
    R=rejilla(AA,BB,c);cuts=cortes(g)
    n=W+P;cont=Counter({0:1})
    for l in lineas:cont[n-sum(w[v] for v in l)]-=1
    for v in pts:cont[n-w[v]]+=sum(v in l for l in lineas)-1
    meta=tuple(sum(s*comb(d-i+2,2) for i,s in cont.items() if i<=d) for d in range(n-2))
    fac=[((0,1,2),[(Y,Y+c)] if c else [(Y-BB[-1],Y),(Y,Y+AA[-1])]),
         ((1,2,0),[(k,k+AA[0]) for k in accumulate(BB)]),
         ((0,2,1),[(k,k+BB[0]) for k in accumulate(AA)])]
    val=[]
    for ax,intervalos in fac:
        pred=all(any(l<=q<=u for q in cuts) for l,u in intervalos)
        if ax==(0,1,2):
            pares=[(r[0],r[1],r[2]) for r in R]
        else:
            pares=[(r[ax[1]],r[ax[0]],r[ax[2]]) for r in R]
        directo=all(any(y<=q<=W-x for q in cuts) for x,y,z in pares)
        assert pred==directo,(ax,c,AA,BB,cuts,pred,directo)
        if not pred:continue
        C=[(W-q,q,P) for q in cuts]+[(x,y,z+P) for x,y,z in pares]
        assert all(x+y+z==n and min(x,y,z)>0 for x,y,z in C)
        assert histograma(C)==meta
        val.append((ax[-1],sum(meta)))
    return val


def main():
    rng=Random(80271);stats=Counter()
    for n in range(3,10):
        for rep in range(42):
            a=[rng.randint(1,7) for i in range(n)]
            b=[rng.randint(1,7) for i in range(n)]
            if rep%3==0:a[1]=0;b[2]=0
            c=0 if rep%2 else rng.randint(1,12)
            for k,v in verificar(a,b,c,rng.randint(1,15),rng):
                stats['intersección' if c else 'disjuntas',k]+=1;stats['monomios']+=v
    print(sorted(stats.items(),key=str))
    # Fórmula lateral con una geometría que tampoco admite los dos órdenes anteriores.
    a=(16,1,1,2,64,8);b=(4,2,1,32,64,1);g=tuple(x+y for x,y in zip(a,b))
    X,Y=sum(a),sum(b);A,B=max(a),max(b)
    patterns={cortes(orden) for orden in permutations(g)}
    assert not any(any(Y-B<=q<=Y for q in ps) and any(Y<=q<=Y+A for q in ps) for ps in patterns)
    ps=(3,12,140,160,194);assert ps in patterns
    orden=next(seq for seq in permutations(a) if all(any(v<=q<=v+B for q in ps) for v in accumulate(seq)))
    print('13 puntos, pesos',a,b,'cortes',ps,'orden lateral',orden)
    for a,b in [((23,23,23,1),(30,30,30,2)),((18,18,18,1,1),(13,13,13,13,2))]:
        X,Y=sum(a),sum(b);A,B=max(a),max(b)
        g=tuple(x+y for x,y in zip(a,b))
        def lateral(side,slack,ps):
            return any(all(any(v<=q<=v+slack for q in ps) for v in accumulate(o)) for o in set(permutations(side)))
        many=0
        for ps in {cortes(o) for o in permutations(g)}:
            assert not (any(Y-B<=q<=Y for q in ps) and any(Y<=q<=Y+A for q in ps))
            assert not lateral(a,B,ps) and not lateral(b,A,ps)
            many+=1
        print('tres proyecciones imposibles',a,b,'órdenes diferentes',many)


if __name__=='__main__':main()
