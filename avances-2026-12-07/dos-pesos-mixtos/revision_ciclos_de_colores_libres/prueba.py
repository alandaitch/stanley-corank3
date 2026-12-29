"""Comprobación geométrica de Ciclos sobre un núcleo con colores y pesos libres."""
from itertools import combinations, product
from collections import Counter
from random import Random

total = Counter()


def comienzo(vs, w, color):
    n = len(vs)
    i = min(range(n), key=lambda j: w[vs[j]])
    vecino = min(((i+1) % n, (i-1) % n), key=lambda j: w[vs[j]])
    # Dos sentidos en el mínimo. Si fallan, arranque en su vecino menor.
    for j, paso in ((i, 1), (i, -1), (vecino, 1 if (vecino-1) % n == i else -1)):
        v = [vs[(j+k*paso) % n] for k in range(n)]
        c = [color[v[k], v[(k+1) % n]] for k in range(n)]
        if w[v[-2]] < w[v[0]]:
            continue
        signo = 1 if c[0] < c[-1] else -1
        for k in range(1, n-1):
            if signo*(c[k]-c[0]) <= 0 and w[v[k]] >= w[v[0]]:
                total["sentido reflejado"] += signo < 0
                total["cambio de vértice"] += j != i
                total["movimiento antes del cierre"] += k < n-2
                return v, c, k, signo
    assert False


def prueba(base, componentes, internos=(), completo=True):
    w = list(base)
    pal = []
    largas = [frozenset(L) for L in internos]
    color, privados, comp = {}, {}, []
    for ciclo, pesos, colores, extras in componentes:
        vs = list(range(len(w), len(w)+len(pesos)))
        w += pesos
        comp.append((ciclo, vs))
        assert len(colores) == len(vs) - (not ciclo) == len(extras)
        for i, (c, e) in enumerate(zip(colores, extras)):
            u, v = vs[i], vs[(i+1) % len(vs)]
            assert not ciclo or not e or not extras[i-1]
            p = list(range(len(w), len(w)+len(e)))
            total["privados"] += len(p)
            w += e
            color[u, v] = color[v, u] = c
            privados[u, v] = privados[v, u] = p
            largas.append(frozenset([u, v, c] + p))
    n = len(w)
    masa = sum(w)
    por_par = {}
    for L in largas:
        for a, b in combinations(sorted(L), 2):
            assert (a, b) not in por_par
            por_par[a, b] = L
    for a, b in combinations(range(n), 2):
        por_par.setdefault((a, b), frozenset([a, b]))
    lineas = set(por_par.values())
    assert max(map(len, lineas)) < n
    maximos, cortes, leidos = set(), [], set()
    previo = None

    def fila(p):
        nonlocal previo, maximos, cortes
        total["filas"] += 1
        assert len(pal) == len(leidos) and set(pal) == leidos and p not in leidos
        rayos = [por_par[min(p, u), max(p, u)] for u in pal]
        prefijo, parciales, usados = 0, [], set()
        for i, rayo in enumerate(rayos):
            if not i or rayos[i-1] != rayo:
                assert rayo not in usados
                usados.add(rayo)
                if i:
                    parciales.append(prefijo)
            prefijo += w[pal[i]]
        for t in cortes:
            assert any(t <= z <= t+w[previo] for z in parciales)
            total["ventanas"] += 1
        if completo:
            maximos = {(x, y, z+w[p]) for x, y, z in maximos}
            for t in parciales:
                maximos.add((t-1, prefijo-t-1, w[p]-1))
            assert all(sum(x) == prefijo+w[p]-3 for x in maximos)
        cortes, previo = parciales, p
        leidos.add(p)

    for p in range(len(base)):
        fila(p)
        pal.append(p)
    for ciclo, vs in comp:
        if not ciclo:
            fila(vs[0])
            for u, v in zip(vs, vs[1:]):
                for p in privados[u, v]+[v]:
                    pal.insert(pal.index(color[u, v]), previo)
                    fila(p)
            pal.append(previo)
            continue
        total["ciclos"] += 1
        v, c, j, signo = comienzo(vs, w, color)
        fila(v[0])
        h, B = v[0], c[-1]
        mover_detras = signo*(c[-2]-B) > 0
        assert j != len(v)-2 or not mover_detras

        def fusion(p, C, mover=False):
            if signo < 0:
                pal.reverse()
            if mover:
                old = pal.index(h)
                pal.remove(h)
                q = pal.index(B) + mover_detras
                assert q >= old
                pal.insert(q, h)
            # No separar h de su color de destino mientras espera.
            detras = previo == h or (C == B and not mover_detras)
            pal.insert(pal.index(C) + detras, previo)
            if signo < 0:
                pal.reverse()
            fila(p)

        for i in range(len(v)-1):
            seq = privados[v[i], v[i+1]] if i < len(v)-2 else []
            for z, p in enumerate(seq+[v[i+1]]):
                fusion(p, c[i], i == j and z == 0)
        for i in (-2, -1):
            for p in privados[v[i], v[i+1]]:
                fusion(p, c[i])
        pal.append(previo)
    assert set(pal) == set(range(n))
    total["geometrías"] += 1
    if not completo:
        return
    # Sustraer los complementos que no generan rango tres en la geometría.
    num = [0]*(masa+1)
    num[0] = 1
    num[masa] = -1
    for a in w:
        num[masa-a] -= 1
        num[masa] += 1
    for L in lineas:
        num[masa-sum(w[i] for i in L)] -= 1
        num[masa] += 1-len(L)
        for i in L:
            num[masa-w[i]] += 1
    for _ in range(3):
        for i in range(1, len(num)):
            num[i] += num[i-1]
    assert num[-3:] == [0]*3
    total["ideales"] += 1
    total["maximales"] += len(maximos)
    for d in range(masa-3, -1, -1):
        assert num[d] == len(maximos)
        total["coeficientes"] += 1
        ant = set()
        for x, y, z in maximos:
            if x:
                ant.add((x-1, y, z))
            if y:
                ant.add((x, y-1, z))
            if z:
                ant.add((x, y, z-1))
        maximos = ant


def ensayos():
    gen = Random(5884)
    for n in range(3, 6):
        for c in product(range(3), repeat=n):
            if any(x == c[i-1] for i, x in enumerate(c)):
                continue
            ok = [m for m in product(range(2), repeat=n)
                  if all(not x or not m[i-1] for i, x in enumerate(m))]
            pares = [(list(w), gen.choice(ok)) for w in product((1, 3), repeat=n)]
            pares.extend(([1]*n, m) for m in ok)
            for w, m in pares:
                e = [[1, 2][:gen.randint(1, 2)] if b else [] for b in m]
                prueba([2, 1, 3], [(True, w, c, e)])
    # Núcleos de rango dos y con una terna interna. Dos ciclos, camino y aislado.
    for n in range(40):
        bases = [[1, 3], [2, 1, 2], [1, 2, 1, 2]]
        k = n % 3
        base = bases[k]
        dentro = [] if k == 0 else [(0, 1, 2)]
        def peso():
            return gen.randint(1, 2 if n < 5 else 100)
        def lote(r):
            return [peso() for _ in range(r)]
        def anillo(m):
            return True, lote(m), [0, 1]*(m//2), [lote(2) if i % 2 else [] for i in range(m)]
        piezas = [anillo(4), (False, lote(4), [1, 0, 1], [lote(1), lote(2), lote(1)]),
                  (False, [peso()], [], []), anillo(4+n % 4*2)]
        prueba(base, piezas, dentro, n < 5)
    # Colores repetidos separados por intervalos que pueden pesar mucho.
    for n in range(3, 21):
        for _ in range(100):
            c = [0]
            for i in range(1, n):
                c.append(gen.choice([j for j in range(6) if j != c[-1] and (i < n-1 or j)]))
            e = [[] for _ in c]
            for i in gen.sample(range(n), n):
                if not e[i-1] and not e[(i+1) % n]:
                    e[i] = [gen.randint(1, 9) for _ in range(gen.randint(1, 4))]
            prueba([1, 500, 13, 59, 1, 11],
                   [(True, [gen.randint(1, 10) for _ in c], c, e)], completo=False)
    for k in sorted(total):
        print(k, total[k])


if __name__ == "__main__":
    ensayos()
