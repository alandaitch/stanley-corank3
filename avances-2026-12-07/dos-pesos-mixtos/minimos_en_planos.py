"""MIPLX1–2. Controles independientes de las implicaciones a mano."""
from collections import Counter
from itertools import combinations, product


def menor(p,q):
    return p[0] <= q[0] and p[1] <= q[1]


def minimos(p,q):
    return min(p[0],q[0]), min(p[1],q[1])


def maximos(P):
    return sorted(p for p in P if not any(p != q and menor(p,q) for q in P))


def perfil(P,n,datos):
    """Expande (3)–(4) y comprueba cada descomposición positiva."""
    negativas, positivas = [], []
    descomp = []
    for x,z in sorted(P):
        pred = maximos({q for q in P if q != (x,z) and menor(q,(x,z))})
        u = [x] + [x-a for a,b in pred]
        v = [z-b for a,b in pred] + [z]
        if v[0]:
            negativas.append(x)
        if u[-1]:
            negativas.append(z)
        cercanas = [x-a+z-b for a,b in pred]
        negativas.extend(cercanas)
        for j,(a,b) in enumerate(zip(u,v)):
            if a == 0 or b == 0:
                datos['bordes cancelados'] += 1
                continue
            positivas.append(a+b)
            if not pred:
                descomp.append([x,z])
            elif not j:
                descomp.append([cercanas[0]] + pasos(P,(0,pred[0][1]),pred[0]))
            else:
                inicio = (pred[j-1][0], pred[j][1] if j < len(pred) else 0)
                descomp.append([cercanas[j-1]] + pasos(P,inicio,pred[j-1]))
        datos['diagonales'] += sum(a < x and b < z for a,b in pred)
    altas = maximos(P)
    negativas.extend(n-x-z for x,z in altas)
    positivas.append(n-altas[0][1])
    descomp.append([n-sum(altas[0])] + pasos(P,(0,altas[0][1]),altas[0]))
    for j,(x,z) in enumerate(altas):
        abajo = altas[j+1][1] if j+1 < len(altas) else 0
        positivas.append(n-x-abajo)
        descomp.append([n-x-z] + pasos(P,(x,abajo),(x,z)))
    assert len(positivas) == len(descomp)
    for objetivo, lista in zip(positivas,descomp):
        assert sum(lista) == objetivo
        assert len(lista) >= 2 and all(0 < v < objetivo and v in negativas for v in lista)
    datos['positivas'] += len(positivas)
    datos['negativas'] += len(negativas)
    r = Counter({0:len(P), n:-1})
    r.update(positivas)
    r.subtract(negativas)
    return r


def pasos(P,p,q):
    assert menor(p,q) and p != q and q in P
    assert min(p) == 0 or p in P
    assert p[0] == q[0] or p[1] == q[1]
    sub = sorted({p} | {t for t in P if menor(p,t) and menor(t,q)})
    return [sum(v)-sum(u) for u,v in zip(sub,sub[1:])]


def barrido(P,n):
    # Cuenta las capas desde el grado superior, celda por celda en xz.
    r = Counter()
    for a in range(1, max(x for x,z in P)+1):
        for b in range(1, max(z for x,z in P)+1):
            y = max([0]+[n-x-z for x,z in P if x >= a and z >= b])
            if y:
                for k,c in enumerate([1,-2,1]):
                    r[n-a-b-y+k] += c
                    r[n-a-b+k] -= c
    return r


def muestras():
    puntos = list(product((1,4,9),(2,6,13)))
    datos = Counter()
    for h in range(1,10):
        for a in combinations(puntos,h):
            P = set(a)
            if not all(minimos(p,q) in P for p,q in combinations(P,2)):
                continue
            datos['conjuntos'] += 1
            assert perfil(P,31,datos) == barrido(P,31)
    print('Retícula 3 por 3', sorted(datos.items()))


def intervalos(m, rectas):
    # Familias de rectas largas consecutivas que a lo sumo comparten un punto.
    E = set(range(m))
    lineas = [set(range(a,b+1)) for a,b in rectas]
    h = (m-1)*(m-2)//2 - sum((len(l)-1)*(len(l)-2)//2 for l in lineas)
    base = (4*(h+1))**((h+2)**2) + 1
    pesos = [base**i for i in range(m)]
    def masa(s):
        return sum(pesos[i] for i in s)
    datos = Counter()
    trozos = {}
    for a,b in combinations(range(m),2):
        if b <= a+1 or any({a,b} <= l for l in lineas):
            continue
        x,y,z = set(range(a+1)), set(range(a+1,b)), set(range(b,m))
        trozos[masa(x),masa(z)] = (x,y,z)
    P = set(trozos)
    assert all(minimos(p,q) in P for p,q in combinations(P,2))
    lineas += [set(p) for p in combinations(E,2) if not any(set(p) <= l for l in lineas)]
    meta = Counter({0:1-m+sum(len(l)-1 for l in lineas), masa(E):-1})
    meta.update(masa(l) for l in lineas)
    for i in range(m):
        meta[pesos[i]] -= sum(i in l for l in lineas)-1
    assert perfil(P,masa(E),datos) == meta
    cobertura = Counter()
    for i in E:
        extremos = maximos({p for p in P if i in trozos[p][1]})
        pares = {tuple(sorted((a,i,b))) for p in extremos
                 for a in trozos[p][0] for b in trozos[p][2]}
        cobertura.update(pares)
    bases = [b for b in combinations(range(m),3) if not any(set(b) <= l for l in lineas)]
    assert cobertura == Counter(bases)
    print('Intervalos', m, rectas, 'sitios', len(P), 'bases', len(bases))


def plano(q):
    m = q*q+q+1
    E = frozenset(range(m))
    L = [frozenset(range(q*q,m))]
    for i in range(q):
        L.append(frozenset(range(i*q,i*q+q)) | {m-1})
        for j in range(q):
            L.append(frozenset(x*q + (i*x+j)%q for x in range(q)) | {q*q+i})
    por = [[j for j,l in enumerate(L) if e in l] for e in range(m)]
    usados = [[0]*3 for l in L]

    def listas(p):
        e = len(p)
        if e == m:
            if len(set(p)) == 3:
                yield tuple(frozenset(i for i,x in enumerate(p) if x == j) for j in range(3))
            return
        for c in range(3):
            if any(usados[j][(c+1)%3] and usados[j][(c+2)%3] for j in por[e]):
                continue
            for j in por[e]:
                usados[j][c] += 1
            yield from listas(p+(c,))
            for j in por[e]:
                usados[j][c] -= 1

    F = list(listas(()))
    arcos = [[j for j,(u,v,w) in enumerate(F) if x < u and w < z] for x,y,z in F]
    cadenas = completas = 0
    metas = {e:{frozenset((a,b)) for a,b in combinations(E-{e},2)
                 if not any({a,e,b} <= l for l in L)} for e in E}

    def explorar(camino, pares):
        nonlocal cadenas, completas
        j = camino[-1]
        x,y,z = F[j]
        nuevos = pares | {frozenset((a,b)) for a in x for b in z}
        comun = E - x - F[camino[0]][2]
        assert comun
        cadenas += 1
        if all(nuevos == metas[e] for e in comun):
            assert len(comun) == 1 and len(camino) == q
            e = next(iter(comun))
            completas += 1
            for i,jj in zip(camino,camino[1:]):
                x = F[i][0]
                z = F[jj][2]
                raya = E - x - z
                assert raya in L and e in raya
                for f in raya - {e}:
                    assert any(f in l and x & l and z & l for l in L)
        for k in arcos[j]:
            explorar(camino + [k], nuevos)

    for i in range(len(F)):
        explorar([i],set())
    print('Plano', q, 'coloraciones', len(F), 'cadenas', cadenas, 'con cobertura', completas)


if __name__ == '__main__':
    muestras()
    intervalos(7,[])
    intervalos(8,[(0,2),(2,5),(5,7)])
    intervalos(12,[(1,6),(7,10)])
    for q in (2,3):
        plano(q)
