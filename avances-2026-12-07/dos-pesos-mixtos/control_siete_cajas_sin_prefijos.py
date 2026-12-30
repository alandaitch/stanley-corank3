"""Cálculo auxiliar para Siete cajas sin prefijos. Python 3."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product

def comprobar(B):
    c, g, k, d = [[v*B**12 + B**(3*r+j) for j, v in enumerate(fila)]
                  for r, fila in enumerate(((80, 240, 50), (100, 30, 40),
                                           (20, 10, 10), (20, 20, 33)))]
    n = sum(c)
    cajas = [((0, 0, 0), tuple(c))]
    lados = [tuple(c)]
    pos, neg = [], []
    for i in range(3):
        j, h = (i+1) % 3, (i+2) % 3
        a, w, s = g[i]+k[i], c[h]+k[i], c[h]-d[i]
        l = c[j]-a
        pos += [l+w, l+g[i], a+d[i], a+s]
        for origen, t in [((c[i], 0, 0), (g[i], l, w)),
                          ((c[i], l, 0), (d[i], a, s))]:
            b = origen[-i:]+origen[:-i]
            q = tuple(x+y for x, y in zip(b, t[-i:]+t[:-i]))
            cajas.append((b, q))
            assert sum(q) == n and min(t) > 0
            lados.append(t)
            neg.extend(t)
    assert len(set(neg+pos)) == 30
    # Los vértices superiores de las caras inferiores desplazadas
    # deben estar cubiertos. Comprobamos también la disjunción.
    for i, (b, p) in enumerate(cajas):
        for a, q in cajas[:i]:
            assert any(u >= v or w >= z for u, v, w, z in zip(a, p, b, q))
        for r in range(3):
            if b[r] == 0:
                continue
            v = tuple((b[j] if j == r else p[j])-1 for j in range(3))
            assert any(all(x <= y < z for x, y, z in zip(a, v, q)) for a, q in cajas)

    # Numerador por inclusión y exclusión de las cajas completas desde cero.
    num = Counter()
    for m in range(1, 128):
        vs = [p for i, (_, p) in enumerate(cajas) if (m >> i) & 1]
        e = tuple(map(min, zip(*vs)))
        for a in product(range(2), repeat=3):
            num[n-sum(x*y for x, y in zip(a, e))] += (-1)**(len(vs)+sum(a))
    objetivo = Counter(pos+[0]*7)
    objetivo.subtract(neg+[n])
    assert num == objetivo
    # Cualquier escritura de un objetivo como suma de lados de la
    # lista usa menos de 34 sumandos. Para esta base, una igualdad
    # numérica corta obliga a igualdad en cada parámetro.
    def graduacion(x):
        # Suma con acarreo firmado. Se divide después de extraer cada dígito.
        total = 0
        for w in (2, 2, 2, 1, 1, 1, 0, 0, 0, 1, 1, 1):
            v = (x+B//2) % B-B//2
            total += w*v
            x = (x-v)//B
        return total
    assert min(neg) > 9*B**12 and max(neg+pos) < 300*B**12
    assert min(map(graduacion, neg)) == 1 and max(map(graduacion, neg+pos)) == 3
    veces = Counter()
    for j in range(1, 4):
        for v in combinations_with_replacement(neg, j):
            if sum(v) in objetivo:
                veces[sum(v)] += 1
    assert all(veces[y] == 1 for y in pos+neg)

    # Recorrido de prefijos. Una caja nueva debe cubrir un ausente
    # mínimo distinto y tener las caras inferiores apoyadas.
    cuentas = Counter()

    @lru_cache(None)
    def rec(sitios, pendientes):
        cuentas[len(sitios)] += 1
        if not pendientes:
            return True
        vals = [set([0, *v]) for v in zip(*sitios)]
        for t in pendientes:
            for x, y in product(*vals[:2]):
                z = n-sum(lados[t])-x-y
                if z not in vals[2]:
                    continue
                b = (x, y, z)
                if any(all(i < j for i, j in zip(b, p)) for p in sitios):
                    continue
                for f in permutations(lados[t]):
                    q = tuple(i+j for i, j in zip(b, f))
                    for i in range(3):
                        if b[i] and not any(p[i] == b[i] and
                                            all(p[j] >= q[j] for j in range(3) if i != j)
                                            for p in sitios):
                            break
                    else:
                        if rec(tuple(sorted(sitios+(q,))), pendientes-{t}):
                            return True
        return False

    assert not rec((tuple(c),), frozenset(range(1, 7)))
    print('B', B, 'n', n, 'cajas', len(cajas), 'etiquetas', len(neg+pos))
    print('Prefijos por longitud', *(cuentas[j] for j in range(1, 8)))

for base in (1000, 1001, 16384):
    comprobar(base)
