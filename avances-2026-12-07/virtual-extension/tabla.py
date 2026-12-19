"""Entrelazado con primera fila fija. Ningún humano revisó este código.
tabla(p, X) devuelve el orden de columnas, las filas en ese orden y
la cantidad de intercambios. Las columnas son los índices 0,...,len(p)-1.
"""
from itertools import combinations_with_replacement, accumulate
import random
import signal


def tabla(p, X):
    m = len(X)
    n = m-1
    X = set(X)
    assert len(X) == m >= 1 and X <= set(range(len(p)))
    assert sum(p) == m*n//2 and all(0 <= v <= m//2 for v in p)
    if m == 1:
        return list(range(len(p))), [[int(j in X) for j in range(len(p))]], 0
    x = sorted(X, key=lambda j:(p[j],j))
    grupos = [x[:2]]+[[j] for j in x[2:]]
    cargas = [sum(p[j] for j in g) for g in grupos]
    extra = [[] for i in range(n)]
    for j in range(len(p)):
        if j in X:
            continue
        k = min(range(n),key=cargas.__getitem__)
        cargas[k] += p[j]
        grupos[k].append(j)
        extra[k].append(j)
    assert max(cargas)-min(cargas) <= m//2
    orden = [x[0]]
    for i in range(n):
        orden.extend(extra[i])
        orden.append(x[i+1])
    return completar(p,X,orden,grupos)


def completar(p,X,orden,grupos):
    """Completa la tabla a partir de una distribución válida en huecos."""
    m = len(X)
    n = m-1
    cargas = [sum(p[j] for j in g) for g in grupos]
    # Havel-Hakimi bipartito. Entre los vecinos de un hueco se eligen
    # las filas con mayor demanda residual. Un intercambio 2x2 permite
    # sustituir una fila de demanda menor por una de demanda mayor.
    faltan = list(range(m,0,-1))
    filas = [[int(j in X) for j in range(len(p))]]
    filas.extend([[0]*len(p) for _ in range(n)])
    for i in sorted(range(n), key=cargas.__getitem__,reverse=True):
        cand = sorted(range(1,m),key=faltan.__getitem__,reverse=True)
        it = iter(cand)
        for j in grupos[i]:
            for _ in range(p[j]):
                r = next(it)
                assert faltan[r] >= 1
                filas[r][j] = 1
                faltan[r] -= 1
    assert not any(faltan[1:])
    filas = [[f[j] for j in orden] for f in filas]
    h = list(accumulate(filas[0]))
    cambios = 0
    while True:
        L = [list(accumulate(f)) for f in filas]
        assert all(all(a-i<=b<=a for a,b in zip(h,v)) for i,v in enumerate(L))
        for i in range(1,n):
            d = [a-b for a,b in zip(L[i],L[i+1])]
            j = next((j for j,u in enumerate(d) if u not in (0,1)),None)
            if j is None:
                continue
            k = next(t for t in range(j+1,len(d)) if d[t] in (0,1))
            for l in (j,k):
                filas[i][l],filas[i+1][l] = filas[i+1][l],filas[i][l]
            cambios += 1
            break
        else:
            return orden,filas,cambios


def verificar(p,X,orden,filas):
    m=len(X)
    assert sorted(orden)==list(range(len(p)))
    assert len(filas)==m
    assert all(len(f)==len(p) and set(f)<={0,1} for f in filas)
    assert {j for j,t in zip(orden,filas[0]) if t}==set(X)
    assert [sum(f) for f in filas]==list(range(m,0,-1))
    assert [sum(t) for t in zip(*filas[1:])]==([p[j] for j in orden] if m>1 else [])
    for f,g in zip(filas,filas[1:]):
        assert all(d in (0,1) for d in accumulate(x-y for x,y in zip(f,g)))


def particiones(v,lim):
    if v==0:
        yield ()
    for i in range(1,min(v,lim)+1):
        for q in particiones(v-i,i):
            yield (i,)+q


def casos():
    for m in range(1,8):
        for x in combinations_with_replacement(range(m//2+1),m):
            for y in particiones(m*(m-1)//2-sum(x),m//2):
                yield x+y,range(m)
    rng=random.Random(482)
    for m in range(8,31):
        for _ in range(3):
            p=[0]*(m+1)
            resto=m*(m-1)//2
            while resto:
                q=rng.randint(1,min(resto,m//2))
                p.append(q)
                resto-=q
            rng.shuffle(p)
            yield p,rng.sample(range(len(p)),m)


if __name__=='__main__':
    signal.alarm(60)
    num=total=mx=0
    for p,X in casos():
        orden,f,c=tabla(p,X)
        verificar(p,X,orden,f)
        num+=1
        total+=c
        mx=max(mx,c)
    print('Casos:',num,'intercambios:',total,'máximo por tabla:',mx)
