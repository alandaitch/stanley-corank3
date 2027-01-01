"""Control auxiliar de TELX. Python 3.10 o posterior, con aserciones."""

from collections import Counter
from itertools import accumulate, combinations
from random import Random


def perfiles(G):
    return list(accumulate(G, initial=0))


def ordenar_tres(datos):
    """Datos con claves distintas y listas de números de la misma suma."""
    n = len(next(iter(datos.values())))
    q = n//2
    dec = {x: sorted(row, reverse=True) for x, row in datos.items()}
    medio = min(dec, key=lambda x: sum(dec[x][:q]))
    primero, ultimo = [x for x in dec if x != medio]
    rotada = dec[medio][q:]+dec[medio][:q]
    filas = [(primero, dec[primero]), (medio, rotada), (ultimo, dec[ultimo][::-1])]
    assert all(f >= g >= h for f, g, h in zip(*(perfiles(v) for _, v in filas)))
    return filas


def probar_lema(rng):
    casos = 0
    for n in range(2, 36):
        for _ in range(120):
            X = {}
            for j in range(3):
                r = [rng.randint(-100, 100) for _ in range(n-1)]
                X[j] = r+[-sum(r)]
            ordenar_tres(X)
            casos += 1
    print("TELX2", casos, "ternas de listas")


def alto(w, pares):
    pares = list(pares)
    cantidad = len(pares)
    valores = [w[x]+w[y] for x, y in pares]
    total = sum(valores)
    pendientes = [(cantidad*v-total, par) for v, par in zip(valores, pares)]
    amplitud = cantidad*(max(valores)-min(valores))
    ret = []
    s = 0
    while pendientes:
        a, p = max(v for v in pendientes if 0 <= v[0]+s <= amplitud)
        ret.append(p)
        pendientes.remove((a, p))
        s += a
    assert s == 0
    return ret


def estructura(bloques, d, rng):
    T = set().union(*bloques)
    assert T == set(range(len(T)))
    n = len(T)
    capas, parejas = [], []
    lineas = [frozenset(C) for C in bloques if len(C) >= 3]
    for _ in range(d):
        m = 4*(n//4+1)
        nueva = list(range(n, n+m))
        rng.shuffle(nueva)
        capas.append(nueva)
        datos = []
        for i in rng.sample(range(m-1), n):
            pares = [(nueva[-1], nueva[i])]
            pares.extend((nueva[(i+j) % (m-1)], nueva[(i-j) % (m-1)])
                         for j in range(1, m//2))
            datos.append(pares)
            lineas.extend(frozenset((len(datos)-1, a, b)) for a, b in pares)
        parejas.append(datos)
        n += m
    vistas = set()
    for C in lineas:
        for par in combinations(sorted(C), 2):
            assert par not in vistas
            vistas.add(par)
    lineas.extend(frozenset(par) for par in combinations(range(n), 2) if par not in vistas)
    return n, capas, parejas, lineas


def entradas(w, capas, parejas, primero):
    """Filas de DANX desde las capas exteriores. También devuelve la preparatoria baja."""
    def fuera(j, v, es_alta):
        if j == len(capas):
            return []
        ps = alto(w, parejas[j][v])
        if not es_alta:
            ps.reverse()
        h = len(ps)//2
        return ps[:h]+fuera(j+1, v, es_alta)+ps[h:]

    def peso(fila):
        return [sum(w[x] for x in par) for par in fila]

    E = peso(fuera(0, primero, False))
    filas = []
    target = primero
    for j, C in enumerate(capas):
        x = max(C, key=w.__getitem__)
        ps = alto(w, parejas[j][target])
        s = len(ps)//2
        U = [i for par in ps[:s] for i in par]
        V = [i for par in ps[s:] for i in par]
        if x in V:
            V.remove(x)
        else:
            U.remove(x)
            U.append(V.pop(0))
        izq, der = [], []
        orden = [V[::-1][i//2] if i % 2 else U[i//2] for i in range(len(C)-1)]+[x]
        tramo = []
        for i, v in enumerate(orden):
            if i == len(C)-1:
                assert izq == V[::-1] and der == U[::-1]
            hoja = [w[y] for y in izq]+peso(fuera(j+1, v, i % 2))+[w[y] for y in der]
            S = perfiles(hoja)
            tramo.append((v, [(y, S[-1]-y) for y in S[1:-1]]))
            if i % 2:
                izq.append(v)
            else:
                der.insert(0, v)
        filas = tramo+filas
        target = orden[0]
    return filas, E


def centros(w, bloques, parejas, E, stats):
    ext = {v: [w[a]+w[b] for datos in parejas for a, b in datos[v]]
           for v in set().union(*bloques)}
    L = sum(E)
    res = []
    izquierda, derecha = [], []
    reflejo = False
    preparada = True
    for i, bloque in enumerate(bloques):
        previo = [] if not i else sorted(bloque & bloques[i-1])
        nuevos = sorted(bloque-set(previo))
        pasos = []
        if preparada:
            t = nuevos.pop(0)
            pasos.append(("E", t, E if not i else sorted(ext[t])))
        nuevos.sort(key=lambda x: max(ext[x]))
        while len(nuevos) >= 3:
            grupo = nuevos[:3]
            del nuevos[:3]
            tres = ordenar_tres({x: ext[x] for x in grupo})
            pasos.extend((tipo, x, v) for tipo, (x, v) in zip("FGH", tres))
        if nuevos:
            pasos.append(("F", nuevos[0], sorted(ext[nuevos[0]], reverse=True)))
        if len(nuevos) == 2:
            pasos.append(("G", nuevos[1], sorted(ext[nuevos[1]])))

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
            D = P+Q+L+e+a
            local = [(P+e+x, Q+L+a-x) for x in perfiles(masas)[:-1]]
            if a:
                local.append((P+L, Q+a))
                if e:
                    stats["herencia"] += 1
            ini = [(z, D-z) for z in perfiles([w[x] for x in izquierda])]
            fin = [(D-z, z) for z in perfiles([w[x] for x in derecha[::-1]])]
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


def comprobar(w, filas, lineas, stats):
    N = sum(w)
    assert sorted(x for x, _ in filas) == list(range(len(w)))
    D = 0
    old = []
    G = []
    for v, nueva in filas:
        assert all(any(x <= X and y <= Y for X, Y in nueva) for x, y in old)
        assert all(x < X and y > Y for (x, y), (X, Y) in zip(nueva, nueva[1:]))
        for x, y in nueva:
            assert x+y == D or (x+y < D and (x, y) in old)
            if x+y == D:
                G.append((N-D, x, y))
        stats["inclusiones"] += len(old)
        old = nueva
        D += w[v]
    assert len(set(G)) == len(G)
    stats["maximales"] += len(G)

    num = Counter()
    var = sorted({x for x, _, _ in G}, reverse=True)+[0]
    for x, prox in zip(var, var[1:]):
        alto = 0
        for y, z in sorted(((y, z) for a, y, z in G if a >= x), reverse=True):
            if z > alto:
                for u, signo in ((prox, 1), (x, -1)):
                    num[u+alto] += signo
                    num[u+y+alto] -= signo
                    num[u+z] -= signo
                    num[u+y+z] += signo
                alto = z
    esperado = Counter({0: 1})
    deg = Counter()
    for C in lineas:
        esperado[N-sum(w[v] for v in C)] -= 1
        deg.update(C)
    for v, peso in enumerate(w):
        esperado[N-peso] += deg[v]-1
    esperado[N] = -sum(esperado.values())
    assert num == esperado


def ejemplos(rng):
    datos = [
        [{0}], [{0, 1, 2}], [set(range(4))], [set(range(10))],
        [{0, 1, 2}, {3, 4, 5, 6}, {7}],
        [{0, 1, 2, 3}, {0, 4, 5}, {0, 6, 7, 8}],
        [{0}, {0, 1, 2, 3}, {1, 4, 5, 6}, {4, 7, 8}],
        [{0}, {1}, {2}, {3}, {3, 4, 5, 6, 7}, {5, 8, 9}],
    ]
    total = Counter()
    for i, bloques in enumerate(datos):
        casos = 0
        stats = Counter()
        for rep in range(18):
            n, capas, parejas, lineas = estructura(bloques, 1+rep % 2, rng)
            t = len(set().union(*bloques))
            m = (n-t)//2
            delta = 40
            w = [m*delta+rng.randint(0, delta) for _ in range(n)]
            if rep % 3 == 0:
                for j in range(t):
                    w[j] = m*delta
            if rep % 3 == 1:
                for j in range(t):
                    w[j] = (m+1)*delta
            primero = min(bloques[0])
            F, E = entradas(w, capas, parejas, primero)
            F += centros(w, bloques, parejas, E, stats)
            comprobar(w, F, lineas, stats)
            casos += 1
        total.update(stats)
        print("T", i+1, "casos", casos, dict(sorted(stats.items())))
    print("Total", dict(sorted(total.items())))


if __name__ == "__main__":
    rng = Random(74123)
    probar_lema(rng)
    ejemplos(rng)
