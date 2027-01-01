"""Comprobaciones auxiliares de CPR1, CPR4 y CPR5 sobre cuerpos primos."""
from itertools import combinations, permutations, product


def caso(q, k, rojos):
    # El rayo del infinito aporta la dirección de pendiente cero.
    # En cada vertical de C se colorean las mismas ordenadas.
    r = len(rojos)
    valores = []
    d = [0] * (q - k + 1)
    suma = [0] * len(d)
    mono = [0] * len(d)
    for u in range(len(d)):
        for y in range(q):
            clase = []
            for a in range(q):
                m, b = (a, (y - a * (k + u - 1)) % q) if u else (y, a)
                x = [q * int((b + m * i) % q in rojos) - r for i in range(k)]
                t = (sum(x) + k * r) // q
                clase.append((t, x[0] * sum(x[1:])))
            pares = sum(t * (k - t) for t, _ in clase)
            assert q * pares <= k * k * r * (q - r)
            suma[u] += pares
            if pares == 0:
                d[u] += 1
                assert sum(f for _, f in clase) == q * (k - 1) * r * (q - r)
                mono[u] = y
            if not u:
                valores.extend(f for _, f in clase)
    assert all(s == k * (k - 1) * r * (q - r) for s in suma)
    assert d[0] == 1 and max(d) <= min(q // k, r)
    assert sum(valores) == 0
    norma = sum(f*f for f in valores)
    den = (q * (k-1) * r * (q-r))**2
    assert (q-1) * norma >= den * sum(d)
    assert norma * (k-1)*(q-r) <= den * ((k-1)*(q-r) - (k-2)*r)
    assert sum(d) <= len(d)
    if sum(d) == len(d) and k >= 3 and len(d) >= 2:
        assert r == 1 and set(mono[1:]) == rojos
    return sum(d) == len(d)


def orden(n):
    # Seleccione una orientación por pareja de grupos.
    pares = list(combinations(range(n), 2))
    buenos = 0
    for bits in product([0, 1], repeat=len(pares)):
        e = {(i, j) if b else (j, i) for (i, j), b in zip(pares, bits)}
        if any((i, j) in e and (j, k) in e and (k, i) in e
               for i, j, k in permutations(range(n), 3)):
            continue
        pos = sorted(sum((i, j) in e for j in range(n)) for i in range(n))
        assert pos == list(range(n))
        buenos += 1
    return buenos


for q in (2, 3, 5, 7, 11):
    n = e = 0
    for k in range(2, q + 1):
        for r in range(1, q//2 + 1):
            for rojo in combinations(range(q), r):
                if 0 not in rojo or (q == 11 and r > 2):
                    continue
                e += caso(q, k, set(rojo))
                n += 1
    print('Orden, coloraciones, igualdades', q, n, e)

for n in range(3, 7):
    print('Grupos, orientaciones transitivas', n, orden(n))
