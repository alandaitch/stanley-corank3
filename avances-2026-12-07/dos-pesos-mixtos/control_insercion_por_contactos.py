"""Controle inserciones por cortes, distancias y ternas de incidencia. Python 3.10+."""
from collections import Counter, defaultdict
from heapq import heappush, heappop
from itertools import product


def marca(E, h, M):
    a, b, u, v, d = E[h]
    c = len(M)
    M.append(d)
    E[h] = a, c, u, v, d
    E.append((c, b, u, v, d))
    return c


def separe(E, V, u, a, b):
    # Enlace de a a b por el intervalo antihorario de aristas.
    # Para una raíz, a es el arco y b la cara.
    orden = {}
    for h, (i, j, s, t, _) in enumerate(E):
        if u == s:
            orden[j] = (i, h)
        elif u == t:
            orden[i] = (j, h)
    x = a
    if a < 0:
        x, = [i for i in orden if i < 0]
    elegidas = set()
    while True:
        x, h = orden[x]
        assert h not in elegidas and x >= 0
        elegidas.add(h)
        if x == b:
            break
    v = len(V)
    V.append(V[u])
    for h in elegidas:
        i, j, s, t, d = E[h]
        E[h] = (i, j, v if s == u else s, v if t == u else t, d)
    # El cero indica peso variable f.
    E.append((b, a, u, v, 0))


def topologia(E, V, M):
    sucesor = defaultdict(dict)
    for i, j, s, t, d in E:
        assert s != t and i != j and i >= 0
        for a, u, v in ((i, s, t), (max(j, -1), t, s)):
            assert u not in sucesor[a]
            sucesor[a][u] = v
    assert len(sucesor) == len(M) + 1
    assert len(M) + len(V) == len(E) + 1
    for ciclo in sucesor.values():
        assert len(ciclo) >= 3
        inicio = next(iter(ciclo))
        h = ciclo[inicio]
        cuenta = 1
        while h != inicio:
            h = ciclo[h]
            cuenta += 1
            assert cuenta <= len(ciclo)
        assert cuenta == len(ciclo)
    c = {t: -j for i, j, s, t, d in E if j < 0}
    cambios = Counter((c[v], c[u]) for u, v in sucesor[-1].items() if c[v] != c[u])
    assert cambios == Counter([(1, 2), (2, 3), (3, 1)])


def cotas(E, M, H):
    topes = []
    for i, j, s, t, d in E:
        if not d and j >= 0:
            for a in (i, j):
                if a not in H:
                    topes.append(M[a]-1)
    estrictas = min(topes, default=None)
    for mask in range(1, 1 << len(M)):
        U = {a for a in range(len(M)) if mask >> a & 1}
        fijo = sum(M[a] for a in U)
        pendiente = len(H & U)
        borde = [0]*3
        raices = [0]*3
        for i, j, _, _, d in E:
            if i in U:
                if j in U:
                    fijo -= d
                    pendiente -= int(not d)
                elif j < 0:
                    borde[-j-1] += d
                    raices[-j-1] += int(not d)
        for k in range(3):
            holgura = fijo - borde[k]
            assert holgura >= 0
            coef = raices[k]-pendiente
            if coef > 0:
                topes.append(holgura // coef)
    return min(topes, default=None), estrictas


def ternas(E, V, M, H, n, f):
    vecinos = defaultdict(list)
    extremos = defaultdict(set)
    totales = Counter()
    for i, j, u, v, d in E:
        w = d or f
        vecinos[u].append((v, w))
        vecinos[v].append((u, w))
        if j < 0:
            extremos[j].update((u, v))
            totales[j] += w
    D = []
    for a in (-2, -3, -1):
        assert totales[a] == n + f
        heap = []
        for s in extremos[a]:
            heappush(heap, (0, s))
        dist = {}
        while heap:
            d, u = heappop(heap)
            if u in dist:
                continue
            dist[u] = d
            for v, w in vecinos[u]:
                heappush(heap, (d+w, v))
        D.append(dist)
    puntos = [tuple(d[u] for d in D) for u in range(len(V))]
    mov = []
    for u, (x, y) in enumerate(V):
        delta = tuple(a-b for a, b in zip(puntos[u], (x, y, n-x-y)))
        assert sorted(delta) == [0, 0, f]
        mov.append(delta.index(f))
    if f:
        assert len(set(puntos)) == len(V)
    q = {}
    suma = [[0]*3 for _ in M]
    for h, (i, j, u, v, d) in enumerate(E):
        w = d or f
        dx, dy, _ = [b-a for a, b in zip(puntos[u], puntos[v])]
        x = max(0, -dx, dy)
        r = (x, x-dy, x+dx)
        assert min(r) == 0 and max(r) == w
        if j < 0:
            assert r[-j-1] == w and sum(r) == w
        for a, R in ((i, r), (j, tuple(w-y for y in r))):
            if a < 0:
                continue
            q[h, a] = R
            for k in range(3):
                suma[a][k] += R[k]
    for i, m in enumerate(M):
        assert suma[i] == [m+f*(i in H)]*3
    return q, mov


def verifique(E, V, M, H, rayos, perfil, tope=None):
    n = sum(rayos)
    assert sorted(M[h] for h in H) == sorted(rayos)
    assert sum(not d for i, j, u, v, d in E) == len(H)+2
    topologia(E, V, M)
    cota, estricta = cotas(E, M, H)
    assert cota == tope
    q0, _ = ternas(E, V, M, H, n, 0)
    q1, mov = ternas(E, V, M, H, n, 1)
    descensos = []
    for h, a in q0:
        if E[h][-1]:
            par = list(zip(q0[h, a], q1[h, a]))
            assert sum(abs(x-y) for x, y in par) <= 1
            descensos.extend(x for x, y in par if x > y)
    if estricta is not None:
        descensos.append(estricta)
    assert min(descensos, default=None) == tope
    for f in sorted({1, n, n+1, 7*n+2} if tope is None else {1, tope}):
        qf, mf = ternas(E, V, M, H, n, f)
        assert mf == mov
        for k in qf:
            assert qf[k] == tuple(x+f*(y-x) for x, y in zip(q0[k], q1[k]))
        obtenido = Counter(m+f*(i in H) for i, m in enumerate(M))
        obtenido.subtract(d or f for i, j, u, v, d in E if j >= 0)
        esperado = perfil.copy()
        esperado.update(g+f for g in rayos)
        esperado.subtract(rayos)
        esperado[f] -= len(H)-1
        assert obtenido == esperado
    return q0, q1


def estrella(x, y, z, modo):
    n = x+y+z
    M = [y+z, x+z, x+y]
    perfil = Counter(M)
    perfil.subtract([x, y, z])
    V = [(n, 0), (0, n), (0, 0), (0, x+y), (x, 0), (x+z, y), (x, y)]
    E = [(2, 1, 6, 3, x), (0, 2, 6, 4, y), (1, 0, 6, 5, z),
         (0, -1, 0, 5, y), (1, -1, 5, 1, x+z),
         (1, -2, 1, 3, z), (2, -2, 3, 2, x+y),
         (2, -3, 2, 4, x), (0, -3, 4, 0, y+z)]
    if modo == 0:
        rayos = [x, y, z]
        H = {marca(E, k, M) for k in (0, 1, 2)}
        pasos = [(6, 3, 4), (6, 4, 5), (5, -1, 5), (3, -2, 3), (4, -3, 4)]
    elif modo == 1:
        rayos = [x+y, z]
        H = {2, marca(E, 2, M)}
        pasos = [(6, 2, 3), (5, -1, 3), (3, -2, 2), (4, -3, 2)]
    else:
        rayos = [x, y, z]
        V.append((z, x+y))
        E[4] = (1, -1, 5, 7, x)
        E.append((1, -1, 7, 1, z))
        H = {marca(E, k, M) for k in (3, 4, 9)}
        pasos = [(5, 4, 3), (7, 5, 4), (5, -1, 4), (1, -2, 5), (0, -3, 3)]
    for paso in pasos:
        separe(E, V, *paso)
    verifique(E, V, M, H, rayos, perfil)


def uniforme(c):
    V = [(i*c, j*c) for i in range(5) for j in range(5-i)]
    def vert(i, j):
        return V.index((i*c, j*c))
    M = [2*c]*6
    E = []
    def lado(a, b, i, j, k, l):
        E.append((a, b, vert(i, j), vert(k, l), c))
    lado(0, 1, 1, 1, 0, 1)
    lado(1, 2, 1, 2, 0, 2)
    lado(0, 3, 1, 0, 1, 1)
    lado(1, 4, 1, 1, 1, 2)
    lado(3, 4, 2, 1, 1, 1)
    lado(4, 2, 2, 2, 1, 2)
    lado(3, 5, 2, 0, 2, 1)
    lado(5, 4, 3, 1, 2, 1)
    for k in range(4):
        lado((5, 4, 2, 2)[k], -1, 4-k, k, 3-k, k+1)
        lado((2, 2, 1, 0)[k], -2, 0, 4-k, 0, 3-k)
        lado((0, 3, 5, 5)[k], -3, k, 0, k+1, 0)
    H = {2, marca(E, 3, M), marca(E, 18, M)}
    separe(E, V, vert(0, 1), 7, 1)
    separe(E, V, vert(1, 2), 2, 6)
    separe(E, V, vert(1, 3), -1, 2)
    separe(E, V, vert(0, 2), -2, 1)
    separe(E, V, vert(0, 0), -3, 7)
    perfil = Counter({2*c: 6, c: -8})
    q0, q1 = verifique(E, V, M, H, [2*c, c, c], perfil, c)
    if c == 1:
        tabla = [(0, 0), (1, 1), (2, 0), (3, 1), (20, 6), (4, 3),
                 (5, 4), (6, 3), (7, 5), (18, 0), (22, 1), (23, 2)]
        print("Auxiliar y final por incidencia")
        for q in (q0, q1):
            print(" ".join("".join(map(str, q[h, a])) for h, a in tabla))


if __name__ == "__main__":
    for modo in range(3):
        total = 0
        for x, y, z in product(range(1, 6), repeat=3):
            estrella(x, y, z, modo)
            total += 1
        print("Estrella", modo, total, "umbrales infinitos")
    for c in range(1, 33):
        uniforme(c)
    print("Uniforme con marcas disconexas, máximos iguales al factor de 1 a 32")
