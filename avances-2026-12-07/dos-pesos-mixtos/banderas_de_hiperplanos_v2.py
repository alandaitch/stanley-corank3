"""Control auxiliar de BHEX y OBFX. Python 3.10 o posterior, con aserciones."""

from collections import Counter, defaultdict
from itertools import accumulate, combinations, product
from random import Random


def construir(w):
    """Numeración binaria. Cada V_j consta de los enteros 0,..,2^j-1."""
    r = (len(w)-1).bit_length()
    assert len(w) == 1 << r and w[0] == 0 and min(w[1:]) >= 0
    listas = [[]]
    amplitud = extra = 0

    def maximo(ini, n):
        return max(range(ini, ini+n), key=lambda x: (w[x], x))

    def lista(j, ini):
        if not j:
            return [w[ini]]
        n = 1 << (j-1)
        ini1 = ini + n*(maximo(ini, 2*n) >= ini+n)
        return [v for par in zip(lista(j-1, ini1 ^ n), lista(j-1, ini1)) for v in par]

    def insertar(j, ini):
        nonlocal amplitud, extra
        if j == 0:
            return [(ini, [])]
        n = 1 << (j-1)
        ell = maximo(n, n)
        nuevo = maximo(ini, 2*n)
        ini1 = ini+n*(nuevo >= ini+n)
        ini0 = ini1 ^ n
        lam = maximo(ini0, n)
        a = [w[lam ^ h] for h in range(n)]
        b = [w[ell ^ h] for h in range(n)]
        clases = defaultdict(set)
        for h in range(n):
            clases[h.bit_length(), w[h]].add((a[h], b[h]))
        simple = all(min(len(set(x)) for x in zip(*clase)) == 1
                   for clase in clases.values())
        conjunto = Counter(zip(b, a))
        for u in range(n):
            assert Counter((b[h], a[h ^ u]) for h in range(n)) == conjunto
        assert Counter(zip(lista(j-1, n), lista(j-1, ini0))) == conjunto
        extra += int(not simple)
        amplitud += int(len(set(a)) > 1 and len(set(b)) > 1)

        def coser(fila, externos):
            bloques = []
            for i, simple in enumerate(externos):
                bloques.append(simple)
                if i < len(fila):
                    bloques.append(fila[i])
            return bloques

        iz = insertar(j-1, ini0)
        de = insertar(j-1, ini1)
        assert iz[-1][0] == lam and de[-1][0] == nuevo
        beta = listas[j][::2]
        assert beta[-1] == ell
        filas = [(t, coser(fila, [(v,) for v in beta])) for t, fila in iz]
        orden = [p[0] for p in iz[-1][1]]+[0]
        destino = [(w[v], a[h]) for v, h in zip(beta, orden)]
        assert Counter(destino) == conjunto
        for t, fila in de:
            disponibles = defaultdict(list)
            for v in range(n, 2*n):
                disponibles[w[v], w[t ^ v]].append((v, t ^ v))
            pares = [disponibles[clave].pop() for clave in destino]
            filas.append((t, coser(fila, pares)))
        for t, fila in filas:
            assert [(p[0].bit_length(), w[p[0]]) for p in fila] == [
                (v.bit_length(), w[v]) for v in listas[j]]
        assert [w[p[1]] for p in filas[-1][1]]+[w[nuevo]] == lista(j, ini)
        return filas

    filas = []
    for j in range(r):
        tramo = insertar(j, 1 << j)
        filas.extend(tramo)
        ell, ultima = tramo[-1]
        listas.append([v for pareja in ultima for v in reversed(pareja)]+[ell])
    return filas, amplitud, extra


def verificar(w, filas):
    n = sum(w)
    sitios = []
    activos = [v for v in range(1, len(w)) if w[v]]
    assert len(activos) >= 4
    filas = [(t, [tuple(v for v in bloque if w[v]) for bloque in bloques
                  if any(w[v] for v in bloque)]) for t, bloques in filas if w[t]]
    previos = set()
    cortes_prev = []
    masa = 0
    ventanas = 0
    for t, bloques in filas:
        assert t not in previos
        assert sorted(v for bloque in bloques for v in bloque) == sorted(previos)
        assert all((len(bloque) == 1 and (t ^ bloque[0]) not in previos)
                   or (len(bloque) == 2 and bloque[0] ^ bloque[1] == t)
                   for bloque in bloques)
        cortes = list(accumulate(sum(w[v] for v in bloque) for bloque in bloques))
        if previos:
            for c in cortes_prev[:-1]:
                assert any(c <= q <= c+peso for q in cortes)
                ventanas += 1
        sitios.extend((n-masa, c, masa-c) for c in cortes[:-1])
        cortes_prev = cortes
        previos.add(t)
        masa += w[t]
        peso = w[t]
    assert set(activos) == previos and masa == n and len(sitios) == len(set(sitios))
    assert all(min(v) > 0 and sum(v) == n for v in sitios)
    # Secciones en x. Solo las alturas que aparecen en los sitios.
    regs = defaultdict(list)
    for x, y, z in sitios:
        regs[x].append((y, z))
    num = Counter()
    pares = []
    extremo = n
    for x in sorted(regs, reverse=True):
        pares.extend(regs[x])
        sig = max((a for a in regs if a < x), default=0)
        mayor = 0
        for y, z in sorted(pares, reverse=True):
            if z <= mayor:
                continue
            # Intervalo de espesores, anchura y, intervalo [mayor,z).
            for ex, sx in ((sig, 1), (x, -1)):
                for ey, sy in ((0, 1), (y, -1)):
                    num[ex+ey+mayor] += sx*sy
                    num[ex+ey+z] -= sx*sy
            mayor = z
        extremo = sig
    assert extremo == 0
    esperado = Counter({0: 1})
    lineas = set()
    for i, j in combinations(activos, 2):
        k = i ^ j
        lineas.add(frozenset([i, j, k] if w[k] else [i, j]))
    grados = Counter()
    for recta in lineas:
        esperado[n-sum(w[v] for v in recta)] -= 1
        grados.update(recta)
    for v in activos:
        esperado[n-w[v]] += grados[v]-1
    esperado[n] = -sum(esperado.values())
    assert esperado == num
    return ventanas, len(sitios)


def ejemplos():
    rng = Random(973)
    for r in range(3, 8):
        for mixto in range(1+(r >= 4)):
            total = [0, 0, 0]
            repeticiones = 10 if r <= 6 else 2
            for _ in range(repeticiones):
                w = [0]
                for j in range(1, r-mixto):
                    w.extend([rng.randint(1, 13)]*(1 << (j-1)))
                if mixto:
                    lado = 1 << (r-3)
                    w.extend([3]*lado+[2]*lado)
                    w.extend([7]+[1]*(lado-1))
                    w.extend([7]+[1]*(lado-1))
                    w.extend(rng.randint(1, 12) for _ in range(2*lado-1))
                    w.append(13)
                else:
                    w.extend(rng.randint(1, 29) for _ in range(1 << (r-1)))
                filas, amplio, extra = construir(w)
                assert not extra
                assert bool(amplio) == bool(mixto)
                ventanas, sitios = verificar(w, filas)
                total[0] += amplio
                total[1] += ventanas
                total[2] += sitios
            print("r", r, "ejemplos", repeticiones, "divisiones con dos funciones",
                  total[0], "ventanas", total[1], "sitios", total[2])


def ejemplos_extra():
    rng = Random(2027)
    for r in range(5, 8):
        total = [0, 0, 0, 0]
        for i in range(12):
            w = [0]
            for j in range(1, r-1):
                w.extend([rng.randint(0, 9)]*(1 << (j-1)))
            lado = 1 << (r-2)
            primero = (rng.randrange(lado//4) << 2) | 1
            segundo = (lado-1) ^ primero
            for mask in (primero, segundo):
                f = [rng.randint(0, 10) for _ in range(lado)]
                f[0] = 0
                f[mask & -mask] = 1
                w.extend(f[h & mask] for h in range(lado))
            w.extend(rng.randint(0, 9) for _ in range(lado-1))
            w.append(11)
            filas, amplio, extra = construir(w)
            assert amplio == 1
            ventanas, sitios = verificar(w, filas)
            total[0] += extra
            total[1] += ventanas
            total[2] += sitios
            total[3] += len(w)-w.count(0)
        print("r", r, "ejemplos", 12, "fallan en condición 2", total[0],
              "ventanas", total[1], "sitios", total[2], "puntos retenidos", total[3])
        assert total[0] > 0


def obstruccion():
    # Fano. Todas las restricciones y coloraciones, con sus órdenes de las clases.
    from itertools import permutations
    maxcolor = maxraiz = 0
    for v in product(range(4), repeat=7):
        activos = [i+1 for i, c in enumerate(v) if c < 3]
        f = dict(zip(range(1, 8), v))
        if len({f[p] for p in activos}) < 2:
            continue
        lineas = [(a, b, a ^ b) for a, b in combinations(activos, 2)
                  if a ^ b in activos and a ^ b > b]
        if any(sum(f[p] for p in t) % 3 for t in lineas):
            continue
        maxcolor = max(maxcolor, len(activos))
        triples = [sorted(t, key=f.get) for t in lineas if len({f[p] for p in t}) == 3]
        candidatos = [permutations(p for p in activos if f[p] == c) for c in range(3)]
        for ordenes in product(*candidatos):
            ind = {p: q for orden in ordenes for q, p in enumerate(orden)}
            if all({ind[x] < ind[y] for x, y in zip(t, u) if x != y} == {False, True}
                   for t, u in combinations(triples, 2)):
                maxraiz = max(maxraiz, len(activos))
                break
    assert (maxcolor, maxraiz) == (6, 5)
    print("OBFX en Fano", maxcolor, maxraiz)


if __name__ == "__main__":
    ejemplos()
    ejemplos_extra()
    obstruccion()
