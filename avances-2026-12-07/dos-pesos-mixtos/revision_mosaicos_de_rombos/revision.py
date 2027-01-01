"""Control independiente MHRX. Python 3.10 o posterior con -B y aserciones."""
from collections import Counter, defaultdict
from itertools import combinations, product, accumulate
from random import Random

I = range(3)
cuenta = Counter()
rng = Random(10012027)


def elemento(n):
    for i in range(n+1):
        for j in range(n-i+1):
            yield (i, j, n-i-j)


def agrupar(m):
    grupos = defaultdict(list)
    for sentido in (1, -1):
        for q in elemento(m-sentido):
            if sentido == -1 and not min(q):
                continue
            t = tuple(sorted(tuple(q[i]+sentido*(i == j) for i in I) for j in I))
            v, = [u for u in t if (u[0]-u[1]) % 3 == 0]
            grupos[v].append(t)
    assert sum(map(len, grupos.values())) == m*m
    return grupos


def exterior(v, m):
    # Invertir la interpolación en los tres tramos consecutivos del contorno.
    opciones = [m*i+v[(i+1)%3] for i in I if v[(i+2)%3] == 0]
    assert len({a % (3*m) for a in opciones}) == 1
    s = opciones[0]
    assert (s+m) % 3 == 0
    return ((s+m)//3) % m


def piezas(G, m, trap, hexag):
    for v, T in sorted(G.items()):
        if len(T) == 1:
            yield T, exterior(v, m)
        elif len(T) == 3:
            arriba = [t for t in T if sum(map(min, zip(*t))) == m-1]
            assert len(arriba) == 2
            fijo = arriba[next(trap)]
            yield [fijo], exterior(v, m)
            yield [t for t in T if t != fijo], None
        else:
            assert len(T) == 6
            regla = next(hexag)
            if not regla:
                yield T, v
                continue
            # Ciclo de seis sectores. Las dos elecciones se alternan.
            ciclo = T[:1]
            while len(ciclo) < 6:
                ciclo.append(next(t for t in T if t not in ciclo
                                  and len(set(t) & set(ciclo[-1])) == 2))
            for j in range(3):
                h = 2*j+regla-1
                yield [ciclo[h], ciclo[(h+1)%6]], None


def etiquetas(P, m):
    vecino = defaultdict(set)
    triangulo = {}
    grupos = []
    ady = defaultdict(list)
    for T, marca in P:
        aristas = Counter(e for t in T for e in combinations(t, 2))
        externas = [e for e, a in aristas.items() if a == 1]
        if len(T) == 1:
            assert len(externas) == 3 and marca not in triangulo
            triangulo[marca] = externas
        else:
            dirs = defaultdict(list)
            for e in externas:
                a, b = e
                i, = [j for j in I if a[j] == b[j]]
                dirs[i].append(e)
            assert len(dirs) == (2 if len(T) == 2 else 3)
            for a, b in dirs.values():
                vecino[a].add(b)
                vecino[b].add(a)
            grupos.append((dirs, marca))
    assert set(triangulo) == set(range(m))
    et = {}
    for p, A in triangulo.items():
        for actual in A:
            anterior = None
            while True:
                assert actual not in et
                et[actual] = p
                a, b = actual
                ady[a].append((b, p))
                ady[b].append((a, p))
                sig = vecino[actual]-{anterior}
                if not sig:
                    assert any(a[i] == b[i] == 0 for i in I)
                    break
                anterior, (actual,) = actual, sig
    lineas = set()
    pares = Counter()
    for dirs, v in grupos:
        valores = {}
        for i, (a, b) in dirs.items():
            assert et[a] == et[b]
            valores[i] = et[a]
            if v is not None:
                u = (i+1)*m+v[(i+1)%3]-v[(i+2)%3]
                assert u % 3 == 0 and (u//3) % m == et[a]
        L = tuple(sorted(valores.values()))
        assert len(set(L)) == len(L)
        pares.update(combinations(L, 2))
        if len(L) == 3:
            assert sum(L) % m == 0
            lineas.add(L)
    assert pares == Counter(combinations(range(m), 2))
    origen = (m, 0, 0)
    funciones = {origen: (0,)*m}
    cola = [origen]
    for a in cola:
        for b, p in ady[a]:
            A = list(funciones[a])
            i, = [j for j in I if a[j] > b[j]]
            k, = [j for j in I if a[j] < b[j]]
            assert A[p] == i
            A[p] = k
            if b not in funciones:
                funciones[b] = tuple(A)
                cola.append(b)
            assert funciones[b] == tuple(A)
    assert len(funciones) == len(ady)
    for p, f in funciones.items():
        assert tuple(f.count(i) for i in I) == p
    cuenta['mosaicos'] += 1
    return lineas, list(funciones.values())


def comprobar(L, F, w):
    n = sum(w)
    activos = [i for i, a in enumerate(w) if a]
    B = [t for t in L if all(w[i] for i in t)]
    m = len(activos)
    if m < 3 or (m == 3 and B):
        return
    S = set()
    for f in F:
        v = [0, 0, 0]
        for i in activos:
            v[f[i]] += w[i]
        if min(v):
            S.add(tuple(v))
    T = (m-1)*(m-2)//2-len(B)
    assert T == len(S)
    pares = set(combinations(activos, 2))
    for t in B:
        for par in combinations(t, 2):
            pares.remove(par)
    num = Counter({0: 1, n: -T})
    for p in activos:
        num[n-w[p]] -= 1
    for t in list(pares)+B:
        num[n-sum(w[i] for i in t)] -= 1
        for i in t:
            num[n-w[i]] += 1
    # Alturas de todos los pares de exponentes, con acumulación de los grados.
    M = [[0]*(n+1) for _ in range(n+1)]
    for x, y, z in S:
        M[x][y] = z
    delta = [0]*(n+1)
    for x in range(n-1, 0, -1):
        for y in range(n-x-1, 0, -1):
            z = M[x][y] = max(M[x][y], M[x+1][y], M[x][y+1])
            delta[x+y-2] += 1
            delta[x+y-2+z] -= 1
    h = list(accumulate(delta))
    for _ in I:
        h = [a-b for a, b in zip(h, [0]+h)]
    assert h == [num[i] for i in range(n+1)]
    cuenta['ensayos de serie'] += 1
    cuenta['con supresión'] += int(m < len(w))
    cuenta['maximales'] += T


def controles():
    for m in range(4, 41):
        G = agrupar(m)
        R = sum(len(T) == 3 for T in G.values())
        H = sum(len(T) == 6 for T in G.values())
        assert H == (m*(m-3))//6+1
        cero = {T for T in combinations(range(m), 3) if sum(T) % m == 0}
        assert H == len(cero)
        if m <= 6:
            elecciones = product(product(range(2), repeat=R), product(range(3), repeat=H))
        else:
            elecciones = [([rng.randrange(2) for _ in range(R)],
                           [rng.randrange(3) if j else 0 for _ in range(H)]) for j in range(8)]
        for t, h in elecciones:
            L, F = etiquetas(piezas(G, m, iter(t), iter(h)), m)
            assert L <= cero and len(L) == h.count(0)
            if m <= 6:
                for mask in product(range(2), repeat=m):
                    comprobar(L, F, [b*(i+1) for i, b in enumerate(mask)])
            else:
                comprobar(L, F, [rng.randint(1, 6) for _ in range(m)])
                comprobar(L, F, [rng.randint(0, 3) for _ in range(m)])
    for k in sorted(cuenta):
        print(k, cuenta[k])


if __name__ == '__main__':
    controles()
