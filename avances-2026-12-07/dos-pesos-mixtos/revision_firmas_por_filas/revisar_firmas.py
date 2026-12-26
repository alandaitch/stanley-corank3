"""Control independiente de firmas y del cálculo por filas consecutivas."""
from collections import Counter
from functools import cache
from itertools import combinations, product, permutations
from random import Random

I = (0,1,2)


@cache
def capa(d):
    return frozenset((x,y,d-x-y) for x in range(d+1) for y in range(d+1-x))


@cache
def mueve(v,i,n=1):
    t = list(v)
    t[i] += n
    return tuple(t)


@cache
def vecinos(v):
    return frozenset(mueve(v,i) for i in I)


def ordena(t,v,i):
    return all(t[j]<=v[j] for j in I if j!=i)


@cache
def caja(v):
    return frozenset(product(*(range(k+1) for k in v)))


def ideal(T):
    return frozenset().union(*(caja(v) for v in T))


def escalera(R):
    n = sum(R)
    puntos = set()
    x = 0
    for a in R[:-1]:
        x += a
        puntos.update(product(range(x),range(n-x)))
    return Counter(map(sum,puntos))


def firmas(d,C):
    V = sorted(capa(d)-C)
    s = {}
    def busca(k):
        if k==len(V):
            yield dict(s)
            return
        v = V[k]
        for i in I:
            if mueve(v,i) not in C and all(
                    i==j or not (ordena(t,v,i) or ordena(v,t,j)) for t,j in s.items()):
                s[v] = i
                yield from busca(k+1)
                del s[v]
    yield from busca(0)


def pesa(d,s,T,F,J,G,R):
    items = sorted(T)
    opciones = [tuple(i for i in I if all(s[mueve(t,j,-1)]==i
                  for j in I if j!=i and t[j])) for t in items]
    req = F&capa(d)&J
    pared = {}
    canon = {}
    for t,L in zip(items,opciones):
        soporte = tuple(i for i in I if t[i])
        if len(soporte)==1:
            canon[t] = s[mueve(t,soporte[0],-1)]
            assert canon[t] in L
        elif len(L)>1:
            assert L==soporte and soporte not in pared
            pared[soporte] = t
    assert len(pared)<=3
    hay_canon = False
    n = exactas = 0
    for eleccion in product(*opciones):
        n += 1
        tau = dict(zip(items,eleccion))
        for z in range(d+2):
            fila = [i for t,i in tau.items() if t[2]==z]
            assert fila==sorted(fila,key=(1,2,0).index)
        criterio = all(any(tau[t]==s[v] for t in vecinos(v)&T) for v in req)
        for k in (1,3):
            H = Counter(k+1+sum(v) for v in G)
            H.update({j:sum(R[g] for g in range(j-k,j+1)) for j in range(d+k+2)})
            X = ideal({mueve(t,i,k) for t,i in tau.items()})
            reales = Counter(map(sum,X))
            assert all(reales[j]<=H[j] for j in range(d+k+2))
            assert criterio==(reales==H)
        exactas += criterio
        if criterio and all(tau[t]==i for t,i in canon.items()):
            hay_canon = True
    assert hay_canon==bool(exactas)
    return n,exactas


def directo(d,C,G,R,S,ampliar):
    esperado = escalera(R)
    esperado.update(1+sum(u) for u in G)
    total = exactas = segundas = completas = 0
    F = set().union(*(capa(j) for j in range(d+1)))-C-G
    for s in S:
        if any(len({s[t] for t in vecinos(u)-C})!=1 for u in F&capa(d-1)):
            continue
        total += 1
        # Herencia por todos los múltiplos exteriores de grado d.
        color = {}
        for v in F:
            paleta = {i for t,i in s.items() if v in caja(t)}
            assert len(paleta)==1
            color[v], = paleta
            assert mueve(v,color[v]) not in C
        predichos = {mueve(v,i) for v,i in color.items()}
        assert len(predichos)==len(F)
        T = capa(d+1)-C-predichos
        J = ideal(T)
        reales = Counter(map(sum,J))
        nuevos = T-{mueve(t,s[t]) for t in G&capa(d)}
        for t in G&capa(d):
            i = s[t]
            assert mueve(t,i) in T
            assert not any(v[i]>t[i] and ordena(v,t,i) for v in nuevos)
        assert reales[d]<=esperado[d]
        assert (reales[d]==esperado[d])==(reales==esperado)
        if reales==esperado:
            exactas += 1
            assert J==set().union(*(capa(j) for j in range(d+2)))-C-predichos
            if ampliar:
                n,k = pesa(d,s,T,F,J,G,escalera(R))
                segundas += n
                completas += k
    return total,exactas,segundas,completas


def filas(d,C,G,ampliar):
    # En este cálculo solo se impone monotonía sobre vecinos.
    F = (capa(d)|capa(d-1))-C-G
    V = capa(d)-C
    def local(s,z):
        for t in V:
            if t[2]!=z:
                continue
            i = s[t]
            for j in I:
                if j==i or not t[j]:
                    continue
                u = mueve(mueve(t,i),j,-1)
                if s[u]!=i:
                    return -1
        for u in F&capa(d-1):
            if u[2]==z and len({s[t] for t in vecinos(u)-C})!=1:
                return -1
        K = C|{mueve(v,i) for v,i in s.items() if v in F}
        for t in V:
            if t[2]==z and vecinos(t)<=K and mueve(t,s[t],-1) not in F:
                return 0
        return 1

    estados = {((),()):(1,1)}
    for z in range(d+2):
        fila = sorted(v for v in V if v[2]==z)
        opciones = list(product(*[tuple(i for i in I if mueve(v,i) not in C) for v in fila]))
        paso = {}
        for colores in opciones:
            actual = tuple(zip(fila,colores))
            for (a,b),(n,k) in estados.items():
                modo = local(dict(a+b+actual),z-1)
                if modo<0:
                    continue
                p,q = paso.get((b,actual),(0,0))
                paso[(b,actual)] = p+n,q+k*modo
        estados = paso
    cuenta = tuple(sum(par[j] for par in estados.values()) for j in (0,1))
    if not ampliar:
        return cuenta+(0,0)
    # En la fila superior decido los huecos antes de colorearla.
    estados = {((),(),()):(1,1)}
    for z in range(d+2):
        fila = sorted(v for v in V if v[2]==z)
        opciones = list(product(*[tuple(i for i in I if mueve(v,i) not in C) for v in fila]))
        paso = {}
        for colores in opciones:
            actual = tuple(zip(fila,colores))
            for (a,b,c),(n,k) in estados.items():
                mapa = dict(a+b+actual)
                if local(mapa,z-1)!=1:
                    continue
                K = C|{mueve(v,i) for v,i in mapa.items() if v in F}
                nueva = sorted(t for t in capa(d+1)-K if t[2]==z)
                for i in range(len(nueva)+1):
                    for j in range(i,len(nueva)+1):
                        tau = tuple(zip(nueva,[1]*i+[2]*(j-i)+[0]*(len(nueva)-j)))
                        if not all(mapa[mueve(t,r,-1)]==l for t,l in tau
                                   for r in I if t[r] and l!=r):
                            continue
                        cand = dict(c+tau)
                        ok = True
                        for t,l in b:
                            if t in F and any(v in cand for v in vecinos(t)):
                                if not any(cand.get(v)==l for v in vecinos(t)):
                                    ok = False
                        p,q = paso.get((b,actual,tau),(0,0))
                        paso[(b,actual,tau)] = p+n,q+k*ok
        estados = paso
    return cuenta+tuple(sum(par[j] for par in estados.values()) for j in (0,1))


def familias(d):
    candidatos = sorted(set().union(*(capa(k) for k in range(1,d+2))))
    N = d+3
    yield set(),[1]*N
    for l in range(1,N//2+1):
        for A in combinations(candidatos,l):
            R = [N-sum(a) for a in A]
            if sum(R)>N:
                continue
            if any(sum(map(max,zip(a,b)))<=d+1 for a,b in combinations(A,2)):
                continue
            C = {v for k in range(d+2) for v in capa(k) if any(a in caja(v) for a in A)}
            yield C,R+[1]*(N-sum(R))


def control(d):
    azar = Random(41+d)
    lista = list(familias(d))
    if d>2:
        lista = azar.sample(lista,30)
    positivos = libres = 0
    casos = firmas1 = firmas2 = firmas3 = ampliados = firmas4 = firmas5 = 0
    for C,R in lista:
        V = sorted(capa(d)-C)
        S = list(firmas(d,C))
        fin = 1<<len(V)
        mascaras = range(1,fin) if d<=2 else [1,fin-1,azar.randrange(1,fin)]
        for mask in mascaras:
            G = ideal({v for k,v in enumerate(V) if mask>>k&1})
            ampliar = d<=2 or mask==fin-1 or mask==1
            n,k,e,f = directo(d,C,G,R,S,ampliar)
            assert (n,k,e,f)==filas(d,C,G,ampliar)
            ampliados += ampliar
            firmas4 += e
            firmas5 += f
            casos += 1
            positivos += k>0
            libres += f>0
            firmas1 += len(S)
            firmas2 += n
            firmas3 += k
    print('decisiones positivas',positivos,libres)
    print('d',d,'centros',len(lista),'casos',casos,'firmas',firmas1,firmas2,firmas3, "ampliados",ampliados,"firmas",firmas4,firmas5)


def ejemplo():
    C = {t for d in range(10) for t in capa(d) if min(t)>=2}
    T = capa(8)-C-set(permutations((4,3,1)))-set(permutations((8,0,0)))
    G = ideal(T)
    assert [len(G&capa(j)) for j in range(9)]==[1,3,6,10,15,21,27,30,30]
    V = sorted(capa(8)-C)
    R = [5]+[1]*6
    regla = lambda v: int(v[0]<2)
    S = {v:regla(v) for v in V}
    F = capa(8)-C-G
    U = capa(9)-C-{mueve(v,S[v]) for v in F}
    for k in (0,1,2,7):
        N = ideal({mueve(t,regla(t),k) for t in U})
        H = Counter(sum(v)+k+1 for v in G)
        Q = escalera(R)
        for g,a in Q.items():
            for j in range(k+1):
                H[g+j] += a
        assert H==Counter(map(sum,N))
    for t in U:
        for i in I:
            if t[i] and i!=regla(t):
                assert S[mueve(t,i,-1)]==regla(t)
    for v in F&ideal(U):
        assert any(regla(t)==S[v] for t in U&vecinos(v))
    firmas = set()
    for c in product(range(10),repeat=3):
        if min(c):
            continue
        for p in permutations(I):
            firmas.add(tuple(max(p,key=lambda i:t[i]-c[i]) for t in V))
    sin_entrada = n = k = 0
    for f in firmas:
        s = dict(zip(V,f))
        if any(mueve(t,i) in C for t,i in s.items()):
            continue
        sin_entrada += 1
        a,b,e,r = directo(8,C,G,R,[s],True)
        assert not r
        n += a
        k += b
    print("ejemplo",len(firmas),sin_entrada,n,k,"con inflado",0)


if __name__=='__main__':
    assert __debug__
    for d in range(5):
        control(d)
    ejemplo()
