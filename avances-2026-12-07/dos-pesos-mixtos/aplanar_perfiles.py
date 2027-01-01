"""APLEX1–4. Python 3.12, sin dependencias externas y con aserciones."""
from collections import Counter
from itertools import accumulate
from math import lcm
from random import Random
from cota_uniforme_de_duplicaciones import formar
from ternas_y_lineas import estructura, comprobar

registro = Counter()


def perfil(x):
    return list(accumulate(x, initial=0))


def amplitud(x):
    return max(x)-min(x)


def redondeo(x, b):
    activos = [(u, u) for u in sorted(x, reverse=True)]
    y = []
    assert len(x) == len(b) and sum(x) == sum(b)
    for u in b:
        k = next(i for i, (v, _) in enumerate(activos) if v <= u)
        a, p = activos.pop(k)
        if a == u:
            y.append(p)
        else:
            assert k
            c, t = activos[k-1]
            assert c > u > a and p <= t
            activos[k-1] = (a+c-u, p)
            y.append(t)
    assert sorted(x) == sorted(y)
    assert all(0 <= j-i <= amplitud(x) for i, j in zip(perfil(b), perfil(y)))
    registro["redondeos"] += 1
    return y


def extremo(x, bloques, b, c):
    # b surge promediando x en los grupos de posiciones indicados.
    # Por nivel se agregan primero los pesos de 0 y 1 de todas las palabras.
    # Cada entrada aparece con frecuencia relativa uniforme en su grupo.
    U, B = perfil(sorted(x, reverse=True)), perfil(b)
    n = len(x)
    d = [min(c, u-v) for u, v in zip(U, B)]
    assert min(d) >= 0
    if max(d) < c:
        return sorted(x, reverse=True)
    intervalos = []
    niveles = sorted(set(x))
    for z, w in zip(niveles, niveles[1:]):
        k = sum(v >= w for v in x)
        masa = [0]*n
        for A in bloques:
            v, resto = divmod((w-z)*sum(x[i] >= w for i in A), len(A))
            assert not resto
            for i in A:
                masa[i] = v
        ofrecen = [[i, masa[i]] for i in range(k, n) if masa[i]]
        for i in range(k):
            t = w-z-masa[i]
            while t:
                j, r = ofrecen.pop()
                a = min(r, t)
                intervalos.append((i, j, a))
                t -= a
                if a < r:
                    ofrecen.append([j, r-a])
        assert not ofrecen
    cub = [0]*(n+1)
    for i, j, a in intervalos:
        for l in range(i+1, j+1):
            cub[l] += a
    assert cub == [u-v for u, v in zip(U, B)]
    for i, j, a in intervalos:
        z = min(a, min(cub[l]-d[l] for l in range(i+1, j+1)))
        for l in range(i+1, j+1):
            cub[l] -= z
    assert all(r <= p <= 2*c for p, r in zip(cub, d))
    y = [v+t-s for v, s, t in zip(b, cub, cub[1:])]
    assert all(u >= v for u, v in zip(U, perfil(sorted(y, reverse=True))))
    f = redondeo(x, y)
    assert all(min(u, v+c) <= p <= v+2*c+amplitud(x)
               for p, v, u in zip(perfil(f), B, U))
    registro["coberturas"] += 1
    return f


def empalme(x, b, D, U, V):
    n = len(x)
    q = n//2
    B = perfil(b)
    z = sorted(x, reverse=True)
    rot = z[q:]+z[:q]
    W = [u-v for u, v in zip(U, V)]
    if W[q] < D or not D:
        return rot
    l = next(i for i, w in enumerate(W) if w >= D)
    r = next(i for i, w in enumerate(W[::-1]) if w >= D)
    i, j = l-1, n-r+1
    assert i < q < j
    registro["empalmes"] += 1
    usados = Counter(rot[:i]+rot[j:])
    g = redondeo(x, b)
    libres = Counter(x)-usados
    faltan = []
    for k in range(i, j):
        v = g[k]
        if libres[v]:
            libres[v] -= 1
        else:
            faltan.append(k)
    t = sum(rot[:i])-sum(g[:i])
    g[:i], g[j:] = rot[:i], rot[j:]
    if faltan:
        registro["huecos"] += len(faltan)
        lst = list(libres.elements())
        lst.sort()
        for k in faltan:
            v = lst.pop(0 if t >= 0 else -1)
            t += v-g[k]
            g[k] = v
            assert -3*D <= t <= 2*D
    assert sorted(g) == sorted(x)
    Z = perfil(g)
    assert all(abs(p-t) <= 3*D for p, t in zip(Z, B))
    while True:
        for k in range(1, n):
            a = g[k-1]-g[k]
            if (Z[k] > U[k] and a > 0) or (Z[k] < V[k] and a < 0):
                assert W[k] >= D
                g[k-1], g[k] = g[k], g[k-1]
                Z[k] -= a
                registro["intercambios"] += 1
                break
        else:
            break
    assert all(v <= p <= u and abs(p-t) <= 3*D for p, u, v, t in zip(Z, U, V, B))
    return g


def truncar(x, b, D, medio=False):
    y = x[:]
    T = [p-q for p, q in zip(perfil(x), perfil(b))]
    c = D if medio else 2*D
    while True:
        for j in range(1, len(y)):
            if ((T[j] > c and y[j-1] > y[j]) or
                    (T[j] < -c and y[j-1] < y[j])):
                T[j] += y[j]-y[j-1]
                y[j], y[j-1] = y[j-1], y[j]
                registro["recortes"] += 1
                break
        else:
            assert max(map(abs, T)) <= c
            return y


def ordenar(datos, bloques, D, unico=False, bajo=False):
    n = len(next(iter(datos.values())))
    q = n//2
    m = lcm(*(len(A) for A in bloques))
    D *= m
    e = {u: [v*m for v in x] for u, x in datos.items()}
    b = [0]*n
    for A in bloques:
        w, = {sum(x[i] for i in A)//len(A) for x in e.values()}
        for i in A:
            b[i] = w
    assert all(amplitud(x) <= D for x in e.values())

    def alto(x):
        if unico:
            return truncar(sorted(x, reverse=True), b, D)
        return extremo(x, bloques, b, 3*D)

    def bajo_fila(x):
        if unico:
            return truncar(sorted(x), b, D)
        return [-v for v in extremo([-t for t in x], bloques, [-t for t in b], 3*D)]

    if len(e) == 1:
        u, = e
        filas = [(u, bajo_fila(e[u]) if bajo else alto(e[u]))]
    else:
        y = min(e, key=lambda t: sum(sorted(e[t], reverse=True)[:q]))
        a, c = [t for t in e if t != y]
        F = alto(e[a])
        H = bajo_fila(e[c])
        U, V = perfil(sorted(e[a], reverse=True)), perfil(sorted(e[c]))
        if unico:
            s = sorted(e[y], reverse=True)
            G = truncar(s[q:]+s[:q], b, D, True)
        else:
            G = empalme(e[y], b, D, U, V)
        assert F[0] == max(F) and H[-1] == max(H)
        assert all(f >= g >= h for f, g, h in zip(perfil(F), perfil(G), perfil(H)))
        filas = [(a, F), (y, G), (c, H)]
    for t, x in filas:
        assert sorted(x) == sorted(e[t])
        assert all(abs(p-z) <= (2 if unico else 7)*D for p, z in zip(perfil(x), perfil(b)))
    return [(t, [v//m for v in x]) for t, x in filas]


def entrada(w, capas, parejas, primero):
    p = {(i+1, t): A for i, M in enumerate(parejas) for t, A in enumerate(M)}
    d = len(capas)
    E = [max((amplitud([w[v] for v in A]) for A in capas[i:]), default=0)
         for i in range(d+1)]

    def masas(P):
        return [w[a]+w[b] for a, b in P]

    entrada = masas(formar(w, p, E, 0, primero, False, 1))
    filas = []
    for i, A in enumerate(capas, 1):
        x = max(A, key=w.__getitem__)
        s = len(A)//4
        F = formar(w, p, E, i-1, primero, False, 1)[::-1]
        U, V = [[v for B in Z for v in B] for Z in (F[:s], F[-s:])]
        if x in V:
            V.remove(x)
        else:
            U.remove(x)
            U.append(V.pop(0))
        orden = [V[-1-j//2] if j % 2 else U[j//2] for j in range(len(A)-1)]+[x]
        primero = orden[0]
        izq, der, tramo = [], [], []
        for j, t in enumerate(orden):
            Z = formar(w, p, E, i, t, j % 2, int(j == 0))
            C = perfil(izq+masas(Z)+der)
            tramo.append((t, [(y, C[-1]-y) for y in C[1:-1]]))
            if j % 2:
                izq.append(w[t])
            else:
                der.insert(0, w[t])
        filas = tramo+filas
    return filas, entrada


def grupos(tamanos):
    m = sum(tamanos)
    a = 0
    bloques = []
    for t in tamanos:
        k = t//2
        bloques.append(list(range(a, a+k))+list(range(m-a-k, m-a)))
        a += k
    return bloques


def centros(w, bloques, parejas, E, stats, ordenador=ordenar):
    # Se adapta el montaje de TELX1, con APLEX3 y APLEX4 para los órdenes.
    A = grupos([len(datos[0]) for datos in parejas])
    D = 2*amplitud(w)
    ext = {}
    for v in set().union(*bloques):
        z = [0]*len(E)
        for grupo, datos in zip(A, parejas):
            for i, (a, b) in zip(grupo, datos[v], strict=True):
                z[i] = w[a]+w[b]
        ext[v] = z

    def orden(v, bajo):
        return ordenador({v: ext[v]}, A, D, len(A) == 1, bajo)[0][1]

    L = sum(E)
    res = []
    izquierda, derecha = [], []
    reflejo = False
    preparada = True
    for i, bloque in enumerate(bloques):
        assert D == 2*amplitud(w)
        previo = [] if not i else sorted(bloque & bloques[i-1])
        nuevos = sorted(bloque-set(previo))
        pasos = []
        if preparada:
            t = nuevos.pop(0)
            pasos.append(("E", t, E if not i else orden(t, True)))
        nuevos.sort(key=lambda x: max(ext[x]))
        while len(nuevos) >= 3:
            grupo = nuevos[:3]
            del nuevos[:3]
            tres = ordenador({x: ext[x] for x in grupo}, A, D, len(A) == 1)
            pasos.extend((tipo, x, v) for tipo, (x, v) in zip("FGH", tres))
        if nuevos:
            pasos.append(("F", nuevos[0], orden(nuevos[0], False)))
        if len(nuevos) == 2:
            pasos.append(("G", nuevos[1], orden(nuevos[1], True)))

        def peso(X):
            return sum(w[y] for y in X)

        for tipo, v, masas in pasos:
            assert sum(masas) == L
            if tipo in ("E", "F"):
                eco = []
                activo = []
            elif tipo == "G":
                eco = activo[-1:]
            else:
                assert tipo == "H"
                eco = activo[-2:] if masas[-1] > peso(activo[-2:]) else []
                stats["H con doble" if eco else "H ordinaria"] += 1
            e = peso(eco)
            a = peso(previo)-e
            P, Q = peso(izquierda), peso(derecha)
            masa_fila = P+Q+L+e+a
            local = [(P+e+x, Q+L+a-x) for x in perfil(masas)[:-1]]
            if a:
                local.append((P+L, Q+a))
                if e:
                    stats["herencia"] += 1
            ini = [(z, masa_fila-z) for z in perfil([w[x] for x in izquierda])]
            fin = [(masa_fila-z, z) for z in perfil([w[x] for x in derecha[::-1]])]
            fila = sorted({(x, y) for x, y in ini+local+fin if x*y > 0})
            if reflejo:
                fila = [(y, x) for x, y in fila[::-1]]
            res.append((v, fila))
            previo.append(v)
            activo.append(v)
        assert set(previo) == bloque

        if i+1 == len(bloques):
            continue
        if tipo == "F":
            libres = [v]
            preparada = True
        else:
            libres = list(eco)
            preparada = False
        otros = [x for x in previo if x not in libres]
        comun = bloque & bloques[i+1]
        girar = False
        if comun:
            u, = comun
            if u in libres:
                libres.remove(u)
                girar = True
            else:
                otros.remove(u)
        izquierda += libres
        derecha = otros+derecha
        if girar:
            izquierda, derecha = derecha[::-1], izquierda[::-1]
            preparada = not preparada
            reflejo = not reflejo
            stats["reflexiones"] += 1
    return res


def ensayos():
    rng = Random(214)
    for k in [1, 4, 7, 12]:
        x = [1]*(2*k)+[0]*(2*k)+[2]*(2*k)+[1]*(2*k)
        F = extremo(x, [[i] for i in range(len(x))], x, 2*k)
        assert sum(F[:4*k])-sum(x[:4*k]) == 4*k
    for r in range(300):
        A = grupos([2*rng.randrange(1, 7) for _ in range(1+r % 4)])
        n = sum(map(len, A))
        b = [rng.randint(-10, 10) for _ in A]
        datos = {}
        for u in range(3):
            z = [0]*n
            for a, t in zip(A, b):
                L = []
                for _ in range(len(a)//2):
                    x = rng.randint(0, 20)
                    L.extend([t+x, t-x])
                rng.shuffle(L)
                for j, v in zip(a, L):
                    z[j] = v
            datos[u] = z
        ordenar(datos, A, max(map(amplitud, datos.values())), len(A) == 1)
    print("Listas", dict(sorted(registro.items())))
    registro.clear()
    stats = Counter()
    for d in (1, 2, 3):
        for r in range(9):
            bloques = [[set(range(12))], [{0, 1, 2}, {1, 3, 4, 5}, {5, 6, 7, 8, 9}],
                       [{0, 1, 2, 3, 4}, {1, 5, 6, 7}, {1, 8, 9}, {10}]][r % 3]
            n, capas, pares, lineas = estructura(bloques, d, rng)
            t = len(set().union(*bloques))
            m = (n-t)//2
            delta = 10
            M = (10 if d == 1 else 30)*delta
            w = [M+rng.randrange(delta+1) for _ in range(n)]
            if r < 6:
                w[:t] = [M+(r//3)*delta]*t
            w[-1], w[-2] = M, M+delta
            F, E = entrada(w, capas, pares, min(bloques[0]))
            F += centros(w, bloques, pares, E, stats)
            comprobar(w, F, lineas, stats)
            stats["sistemas"] += 1
            stats["fuera de TELX1"] += int(M < m*delta)
    print("Geometrías", dict(sorted(stats.items())))
    print("Operaciones", dict(sorted(registro.items())))


if __name__ == "__main__":
    ensayos()
