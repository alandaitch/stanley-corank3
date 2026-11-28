"""Comprobación independiente de sombras y una recta exterior arbitraria."""
from collections import Counter
from itertools import product, combinations
from random import Random
from nbc import href


def sucesores(R,E):
    return {(x+dx,y+dy) for x,y in R for dx,dy in ((0,1),(1,0)) if (x+dx,y+dy) in E}


def probar(K,k,rng,res):
    W=K+k; D=W-2
    L=set(range(K))
    grupos=[[x] for x in L]
    for x in range(K,W):
        if rng.random()<.1:grupos.append([x])
        else:rng.choice(grupos).append(x)
    N=[set(v)|{W} for v in grupos]+[L]
    obvias=[set(x) for x in combinations(range(W),3)]
    rng.shuffle(obvias);T=0
    for u in obvias:
        if all(len(u&v)<=1 for v in N) and rng.random()<.5:
            N.append(u);T+=1
    rng.shuffle(grupos)
    E=set();cut=0
    for c in grupos[:-1]:
        cut+=len(c)
        E.update(product(range(W-cut),range(cut)))
    ds=[{s for s in E if sum(s)==D-j} for j in range(D+1)]
    etiquetas=[0]*(k)+list(range(K-1))
    for j in max(([j for j in range(1,k) if j%2==par] for par in (0,1)),key=lambda a:sum(len(ds[h]) for h in a)):etiquetas[j]=1
    F=Counter({j:K-1-j for j in range(1,K-1)})
    F[1]+=T
    marcadas=set(E);ult=set()
    for j in reversed(range(1,K-1)):
        disp=set().union(*(ds[i] for i,h in enumerate(etiquetas) if h==j))
        oblig=sucesores(ult,E)
        assert oblig<=disp and len(oblig)<=F[j]<=len(disp)
        ult=oblig|set(rng.sample(sorted(disp-oblig),F[j]-len(oblig)))
        marcadas-=ult
    # Distancias por programación sobre el grado descendente.
    dp={}
    for dsj in ds:
        for u in dsj:
            dp[u]=0 if u in marcadas else 1+min(dp[v] for v in sucesores({u},E))
    assert Counter(dp.values())==Counter({**F,0:len(E)-sum(F.values())})
    A=rng.randint(1,6)
    hh=Counter()
    for (x,y),dist in dp.items():
        for z in range(A+D-x-y-dist):hh[x+y+z]+=1
    assert [hh[d] for d in range(W+A-2)]==href(N,[1]*W+[A])
    # Variante de hall: un único triángulo pleno, y fuera huecos aislados.
    triangulo={u for u in E if sum(u)<=K-2}
    assert len(triangulo)==K*(K-1)//2
    no_esquinas=sorted(u for u in E-triangulo if sucesores({u},E))
    candidatos=max(([u for u in no_esquinas if sum(u)%2==par] for par in (0,1)),key=len)
    assert len(candidatos)>=T
    estado=rng.getstate()
    huecos=set(rng.sample(candidatos,T))|{u for u in triangulo if sum(u)<K-2}
    rng.setstate(estado)
    dp2={}
    for dsj in ds:
        for u in dsj:
            dp2[u]=0 if u not in huecos else 1+min(dp2[v] for v in sucesores({u},E))
    assert Counter(dp.values())==Counter(dp2.values())
    res['casos']+=1
    res['triples_sobreviven']+=bool(T)
    res['monomios']+=sum(hh.values())


if __name__=='__main__':
    azar=Random(292778);res=Counter()
    for K in range(5,12):
        for k in range(1,12):
            probar(K,k,azar,res)
    print(dict(res))
