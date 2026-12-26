"""Controles para las particiones por maximales y sus árboles."""
from itertools import combinations, product, chain
from collections import Counter
from functools import lru_cache


def puntos(p):
    return product(*(range(u) for u in p))


def arbol(cajas):
    por = dict(cajas)
    assert len(por) == len(cajas)
    assert (0, 0, 0) in por
    hijos = {}
    for b, p in cajas:
        for i in range(3):
            c = b[:i]+p[i:i+1]+b[i+1:]
            hijos.setdefault(c, []).append((b, i))
    activos = {}
    for b in por:
        if any(b):
            padre, i = min(hijos[b])
            activos[padre, i] = b
    hojas = []
    for c, origenes in hijos.items():
        for padre, i in origenes:
            if (padre, i) not in activos:
                hojas.append(c)
    assert len(hojas) == 2*len(cajas)+1
    return any(len(hijos[b]) > 1 for b in por if any(b))


def particiones(sitios):
    ideal = set(chain.from_iterable(map(puntos, sitios)))
    candidatos = {}
    for p in sitios:
        ops = []
        for i in range(3):
            ops.append([0]+[q[i] for q in sitios if q[i] < p[i] and
                            all(q[j] >= p[j] for j in range(3) if j != i)])
        candidatos[p] = []
        for b in sorted(set(product(*ops))):
            bloque = set(product(*(range(x, y) for x, y in zip(b, p))))
            candidatos[p].append((b, bloque))
    orden = sorted(sitios, key=lambda p: len(candidatos[p]))

    def recorrer(k, libres, usados):
        if k == len(sitios):
            if not libres:
                yield usados
            return
        p = orden[k]
        for b, bloque in candidatos[p]:
            if bloque <= libres:
                yield from recorrer(k+1, libres-bloque, usados+[(b, p)])
    yield from recorrer(0, ideal, [])


def cajas():
    for n in range(3, 8):
        todos = [(i, j, n-i-j) for i in range(1, n) for j in range(1, n-i)]
        casos = habiles = cantidad = sin_empates = mult = 0
        for k in range(1, min(6, len(todos))+1):
            for sitios in combinations(todos, k):
                casos += 1
                estricto = all(len(set(s)) == k for s in zip(*sitios))
                total = 0
                for lista in particiones(sitios):
                    total += 1
                    mult += arbol(lista)
                    if estricto:
                        for b, p in lista:
                            for i in range(3):
                                v = max([0]+[q[i] for q in sitios
                                             if all(q[j] > p[j] for j in range(3) if j != i)])
                                assert v == b[i]
                if estricto:
                    assert total <= 1
                    sin_empates += bool(total)
                habiles += bool(total)
                cantidad += total
        print('masa, ideales, particionables, particiones, sin empates, padres múltiples',
              n, casos, habiles, cantidad, sin_empates, mult)


def subs(s):
    t = s
    while t:
        yield t
        t = (t-1) & s


@lru_cache(None)
def arboles(s):
    opciones = [()]
    for a in subs(s):
        for b in subs(s ^ a):
            c = s ^ a ^ b
            if a < b < c:
                for hijos in product(*(arboles(s ^ q) for q in (a, b, c))):
                    opciones.append(((s, a, b, c),)+sum(hijos, ()))
    return opciones


def balances():
    for m in range(3, 6):
        e = (1 << m)-1
        validos = cuenta = 0
        for t in arboles(e)[1:]:
            cuenta += 1
            bal = Counter({e: 1})
            for s, a, b, c in t:
                bal[s] -= 1
                for d in (a, b, c):
                    bal[s ^ d] += 1
                    bal[d] -= 1
            valor = {}
            for u in subs(e):
                rec = sum((s & u) == u and all(u & d for d in (a, b, c))
                          for s, a, b, c in t)
                assert rec == 1-sum(v for x, v in bal.items() if u & x == u)
                valor[u] = rec
            lineas = set()
            for i, j in combinations(range(m), 2):
                par = (1 << i)+(1 << j)
                lineas.add(par+sum(1 << k for k in range(m) if k not in (i, j)
                                   and not valor[par+(1 << k)]))
            if e in lineas or any((x & y).bit_count() > 1 for x, y in combinations(lineas, 2)):
                continue
            objetivo = Counter(lineas)
            for i in range(m):
                p = 1 << i
                objetivo[p] -= sum(bool(x & p) for x in lineas)-1
            ok = all(valor[u] == (not any(u & x == u for x in lineas)) for u in subs(e))
            assert ok == (objetivo == bal)
            validos += ok
        print('puntos, árboles con raíz interna, con balance geométrico', m, cuenta, validos)


if __name__ == '__main__':
    cajas()
    balances()
