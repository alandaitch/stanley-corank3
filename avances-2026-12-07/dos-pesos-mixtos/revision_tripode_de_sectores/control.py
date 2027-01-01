"""Control del trípode. Para L pequeño se prescinde de las letras irrelevantes."""
from functools import cache
from collections import Counter
from itertools import combinations
from random import Random


@cache
def nivel(l):
    return frozenset((x,y,l-x-y) for x in range(l+1) for y in range(l-x+1))


def palabras(L):
    def aux(w,a,b,c):
        if min(a+b,a+c,b+c)>=L:
            yield w
        else:
            if a<L:
                yield from aux(w+(0,),a+1,b,c)
            if b<L:
                yield from aux(w+(1,),a,b+1,c)
            if c<L:
                yield from aux(w+(2,),a,b,c+1)
    yield from aux((),0,0,0)


def prueba(L,w,cache_firmas):
    ejes = range(3)
    orden = [[p for p,h in enumerate(w) if h==i] for i in ejes]
    # Una posición aún no leída gana frente a las leídas.
    def turno(v):
        opciones = [orden[i][a] if a<len(orden[i]) else len(w) for i,a in enumerate(v)]
        assert opciones.count(max(opciones))==1
        return opciones.index(max(opciones))
    S = {v:turno(v) for l in range(L) for v in nivel(l)}
    marca = (tuple(S.values()),tuple(w[:L]))
    b = tuple(w[:L].count(i) for i in ejes)
    brazos = []
    for i in ejes:
        camino = []
        t = list(b)
        for h in w[L:]:
            if t[i] and h!=i:
                t[i] -= 1
                t[h] += 1
                camino.append(tuple(t))
        assert len(camino)==b[i]
        brazos.append(camino)
    if marca in cache_firmas:
        assert cache_firmas[marca]==brazos
        return 0,0,0,0,0
    cache_firmas[marca] = brazos
    Y = [set(nivel(l)) for l in range(L+1)]
    for v,i in S.items():
        t = tuple(v[h]+int(h==i) for h in ejes)
        Y[sum(t)].remove(t)
    assert all(len(yl)==l+1 for l,yl in enumerate(Y))
    nodos = Y[-1]
    indice = {v:1<<j for j,v in enumerate(sorted(nodos))}
    assert nodos=={b}.union(*brazos)
    I = [dict() for _ in Y]
    for l,yl in enumerate(Y):
        for u in yl:
            alcance = [v for v in nodos if all(x<=y for x,y in zip(u,v))]
            assert len(alcance)==L-l+1 and tuple(map(min,zip(*alcance)))==u
            I[l][u] = sum(indice[v] for v in alcance)
    aristas = set(I[L-1].values()) if L else set()
    dadas = {indice[u]|indice[v] for B in brazos for u,v in zip([b]+B,B)}
    assert aristas==dadas and len(aristas)==L
    mascaras = {m for f in I for m in f.values()}
    for m in mascaras:
        assert sum((p&m)==p for p in aristas)==m.bit_count()-1
    for B in brazos:
        for u,v in combinations(range(len(B)+1),2):
            assert sum(indice[t] for t in B[u:v]) in mascaras

    extremos = sum(1<<j for j in range(L+1) if sum(bool(p & (1<<j)) for p in aristas)==1)
    todo = (1<<(L+1))-1
    ajustes = cancela = exceso = 0
    for V in range(1,todo+1):
        ausentes = todo ^ V
        histograma = [sum(not m&V for m in A.values()) for A in I]
        componentes = []
        while ausentes:
            m = ausentes & -ausentes
            while True:
                viejo = m
                for par in aristas:
                    if not par&V and par&m:
                        m |= par
                if m==viejo:
                    break
            componentes.append(m)
            ausentes ^= m
        masas = Counter()
        resta = 0
        for m in componentes:
            R = m.bit_count()+1
            if not m&indice[b]:
                masas[R] += 1
                continue
            alpha = tuple(map(min,zip(*(v for v,x in indice.items() if x&m))))
            assert R==L+2-sum(alpha)
            if alpha in Y[sum(alpha)]:
                masas[R] += 1
                continue
            ajustes += 1
            e, = (i for i in ejes if alpha[i] and S[tuple(a-(i==j)
                                        for j,a in enumerate(alpha))]==i)
            corte = orden[e][alpha[e]-1]
            u,v = [w[:corte].count(j)-alpha[j] for j in ejes if j!=e]
            assert min(u,v)>0 and R-u-v>=2
            masas[R-u] += 1
            masas[R-v] += 1
            resta = R-u-v
            masas[resta] -= 1
        if resta and masas[resta]>=0:
            cancela += 1
        pred = [sum(c*max(0,l-L-1+r) for r,c in masas.items()) for l in range(L+1)]
        assert pred==histograma
        unos = L+2-sum(r*c for r,c in masas.items())
        assert unos==V.bit_count()+1-len(componentes)
        sobre = all(b) and V&indice[b] and not V&extremos and all(p&V!=p for p in aristas)
        assert (unos<0)==bool(sobre) and unos>=-1
        exceso += unos<0
        assert sum(masas.values())+unos==V.bit_count()+1
    return 1,todo,ajustes,cancela,exceso


def muestras(L):
    rng = Random(31+L)
    base = list(range(3))*(L+1)
    for _ in range(12):
        rng.shuffle(base)
        yield tuple(base)


if __name__=='__main__':
    assert __debug__
    print("L palabras firmas_con_prefijo marcas correcciones cancelaciones exceso")
    for L in (*range(6),7,9,11):
        cache_firmas = {}
        rec = [0]*6
        for w in (palabras(L) if L<=5 else muestras(L)):
            resultado = prueba(L,w,cache_firmas)
            rec = [x+y for x,y in zip(rec,(1,)+resultado)]
        print(L,*rec,flush=True)
