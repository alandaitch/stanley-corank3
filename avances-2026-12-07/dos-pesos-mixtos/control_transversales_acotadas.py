"""Control de TACT1. Python 3.12 con aserciones activas."""
from itertools import combinations, permutations, product, accumulate
from collections import Counter
from math import comb


def datos(m, bloques):
    pares = set(combinations(range(m), 2))
    for l in bloques:
        for par in combinations(sorted(l), 2):
            pares.remove(par)
    return list(map(set, bloques))+list(map(set, sorted(pares)))


def directo(w, rectas):
    """Enumerar complementos que generan rango tres."""
    n = sum(w)
    r = n-3
    fin = list(accumulate(w))
    grupos = [(2**v-1) << (u-v) for u, v in zip(fin, w)]
    exteriores = [(2**n-1) ^ sum(grupos[i] for i in l) for l in rectas]
    f = Counter(n-b.bit_count() for b in range(2**n)
                if all(b & mascara for mascara in exteriores))
    return [sum((-1)**(j-i)*comb(r-i, j-i)*f[i]
                for i in range(j+1)) for j in range(r+1)]


def objetivo(w, trans):
    q = Counter()
    for l in trans:
        for i, x in enumerate(sorted(l)):
            for u in range(w[x]):
                for v in range(sum(w[y] for y in sorted(l)[i+1:])):
                    q[u+v] += 1
    return q


def marcar(w, rayos, trans):
    for orden in permutations(rayos):
        opciones = {(): []}
        x = 0
        for i, rayo in enumerate(orden[:-1]):
            resto = set.union(*orden[i+1:])
            for p in sorted(rayo):
                partes = [sum(w[y] for y in l & resto) for l in trans
                          if p in l and l & resto]
                siguientes = {}
                for lista in set(permutations(partes)):
                    cortes = tuple(accumulate(lista))
                    for prev, marcas in opciones.items():
                        if not prev or all(any(s <= t <= s+w[p] for t in prev)
                                           for s in cortes):
                            siguientes[cortes] = marcas+[
                                (x+w[p]-1, y-1) for y in cortes]
                            break
                opciones = siguientes
                x += w[p]
            if not opciones:
                break
        if opciones:
            return next(iter(opciones.values()))
    return None


def verificar(w, rectas):
    n = sum(w)
    h = directo(w, rectas)
    con_marcas = dif = 0
    for p, a in enumerate(w):
        trans = [l for l in rectas if p not in l]
        rayos = [l-{p} for l in rectas if p in l]
        q = objetivo(w, trans)
        for k in range(2, min(a-1, n-2)):
            s = k+2
            j = n-3-k
            exceso = sum(max(0, sum(min(w[x], s) for x in l)-s) for l in trans)
            assert h[j]-(h[j-1] if j else 0) == -exceso
            dif += 1
        marcas = marcar(w, rayos, trans)
        if not marcas:
            continue
        divisores = set()
        alturas = {}
        for x, y in marcas:
            for u, v in product(range(x+1), range(y+1)):
                edad = x+y-u-v
                alturas[u, v] = min(edad, alturas.get((u, v), n))
                for z in range(n-2-x-y):
                    divisores.add((u, v, z))
        assert Counter(alturas.values()) == q
        assert Counter(map(sum, divisores)) == Counter(dict(enumerate(h)))
        con_marcas += 1
    return con_marcas, dif


def control():
    casos = [
        (3, []), (4, [(0, 1, 2)]), (5, []),
        (6, [(0, 1, 2, 3), (0, 4, 5)]),
        (7, [(i, (i+1) % 7, (i+3) % 7) for i in range(7)]),
        (9, [(0, 1, 2), (3, 4, 5), (0, 4, 6), (1, 3, 6),
             (0, 5, 7), (2, 3, 7), (1, 5, 8), (2, 4, 8)])]
    n = d = c = marcados = 0
    for m, bloques in casos:
        rectas = datos(m, bloques)
        for i in range(m):
            for h in (1, 4, 6):
                w = [1]*m
                w[i] = h
                w[(i+1) % m] = 2
                if h == 1:
                    w[(i+2) % m] = 3
                b, f = verificar(w, rectas)
                d += f
                c += 1
                n += m
                marcados += b
    print("Geometrías con pesos", c)
    print("Puntos probados", n)
    print("Diferencias con un punto pesado", d)
    print("Contactos y series de divisores comprobados", marcados)


if __name__ == "__main__":
    control()
