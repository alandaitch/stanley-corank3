"""La cara z = 0 de G_Q^0: control del Lema F y búsqueda para la Conjetura F′.

Lema F: si e no está en rectas con >= 3 puntos de Q, h_i(Q) = (i+1) + h_{i-1}(Q - e).
Conjetura F′: hay un ideal puro con la serie de Q que contiene toda la cara z = 0 de grado n - 3.

Uso:
  python3 cara.py lema SEMILLA            identidad del Lema F en espacios al azar
  python3 cara.py clasicos                Fano, AG(2,3), Pappus, 8_3 y Desargues
  python3 cara.py azar SEMILLA CANTIDAD   espacios al azar sin punto bueno
"""
import itertools
import random
import sys
from math import comb

import z3


def rango(A, largas):
    """Rango en el matroide de rango 3. largas: rectas con >= 3 puntos."""
    A = list(A)
    if len(A) <= 2:
        return len(A)
    return 2 if any(all(x in L for x in A) for L in largas) else 3


def h_fuerza_bruta(puntos, rectas):
    """h del dual de corrango 3: sum_i h_i y^{n-3-i} = sum_{A genera} (y-1)^{|A|-3}."""
    P = list(puntos)
    n = len(P)
    largas = [frozenset(L) & frozenset(P) for L in rectas]
    largas = [L for L in largas if len(L) >= 3]
    poli = [0] * (n - 2)
    for k in range(3, n + 1):
        cnt = sum(1 for A in itertools.combinations(P, k) if rango(A, largas) == 3)
        for d in range(k - 2):
            poli[d] += cnt * comb(k - 3, d) * (-1) ** (k - 3 - d)
    return [poli[n - 3 - i] for i in range(n - 2)]


def h_formula(n, tamanos):
    """h_i = C(i+2, 2) - sum_l C(i + s_l - n + 2, 2), para las rectas con s_l >= 3."""
    return [comb(i + 2, 2) - sum(comb(i + s - n + 2, 2) for s in tamanos if i + s - n + 2 >= 2)
            for i in range(n - 2)]


def espacio_azar(n, intentos, tamanos=(3, 3, 3, 4)):
    usados, rectas = set(), []
    for _ in range(intentos):
        k = random.choice(tamanos)
        if k > n - 1:
            continue
        L = random.sample(range(n), k)
        pares = {frozenset(p) for p in itertools.combinations(L, 2)}
        if pares & usados:
            continue
        usados |= pares
        rectas.append(frozenset(L))
    return rectas


def buscar(h, D, exigidos, tope=600):
    """Ideal puro de grado D en tres variables con vector h que contiene los monomios exigidos."""
    monos = [(a, b, d - a - b) for d in range(D + 1) for a in range(d + 1) for b in range(d + 1 - a)]
    X = {u: z3.Bool('g%d_%d_%d' % u) for u in monos}
    s = z3.Solver()
    s.set('timeout', tope * 1000)
    for u in monos:
        for i in range(3):
            if u[i] > 0:
                q = list(u); q[i] -= 1
                s.add(z3.Implies(X[u], X[tuple(q)]))
        if sum(u) < D:
            suc = []
            for i in range(3):
                q = list(u); q[i] += 1
                suc.append(X[tuple(q)])
            s.add(z3.Implies(X[u], z3.Or(suc)))
    for d in range(D + 1):
        s.add(z3.PbEq([(X[u], 1) for u in monos if sum(u) == d], h[d]))
    for u in exigidos:
        s.add(X[u])
    r = s.check()
    if r != z3.sat:
        return str(r)
    mo = s.model()
    G = [u for u in monos if z3.is_true(mo.eval(X[u]))]
    verificar_ideal(G, h, D, exigidos)
    return sorted(u for u in G if sum(u) == D)


def verificar_ideal(G, h, D, exigidos):
    S = set(G)
    for u in S:
        for i in range(3):
            if u[i] > 0:
                q = list(u); q[i] -= 1
                assert tuple(q) in S, ('no es ideal', u)
        if sum(u) < D:
            assert any(tuple(u[j] + (j == i) for j in range(3)) in S for i in range(3)), ('no es puro', u)
    assert [sum(1 for u in S if sum(u) == d) for d in range(D + 1)] == list(h), 'vector'
    assert all(u in S for u in exigidos), 'faltan unidades'


def cara(n):
    return [(j, n - 3 - j, 0) for j in range(n - 2)]


def lema(semilla):
    random.seed(semilla)
    espacios = buenos = 0
    for _ in range(400):
        n = random.randint(4, 9)
        rectas = espacio_azar(n, random.randint(0, 30))
        if any(len(L) == n for L in rectas):
            continue
        h = h_fuerza_bruta(range(n), rectas)
        assert h == h_formula(n, [len(L) for L in rectas]), 'fórmula'
        for e in range(n):
            if any(e in L for L in rectas):
                continue
            buenos += 1
            resto = [x for x in range(n) if x != e]
            if any(set(resto) <= set(L) for L in rectas):
                esperado = [i + 1 for i in range(n - 2)]
            else:
                h2 = h_fuerza_bruta(resto, rectas)
                esperado = [(i + 1) + (h2[i - 1] if i >= 1 else 0) for i in range(n - 2)]
            assert h == esperado, (n, rectas, e)
        espacios += 1
    print('espacios', espacios, 'puntos buenos', buenos, 'identidad del Lema F: ok')


CLASICOS = {
    'Fano': (7, [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]),
    'AG(2,3)': (9, [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8),
                    (1, 5, 6), (2, 3, 7), (0, 5, 7), (1, 3, 8), (2, 4, 6)]),
    'Pappus': (9, [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 4, 8), (0, 5, 7), (1, 3, 8), (1, 5, 6),
                   (2, 3, 7), (2, 4, 6)]),
    'Moebius-Kantor 8_3': (8, [(0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 7), (5, 6, 0),
                               (6, 7, 1), (7, 0, 2)]),
    'Desargues': (10, [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 7), (1, 5, 8), (3, 5, 9), (2, 4, 7),
                       (2, 6, 8), (4, 6, 9), (7, 8, 9)]),
}


def clasicos():
    for nom, (n, rectas) in CLASICOS.items():
        pares = [frozenset(p) for L in rectas for p in itertools.combinations(L, 2)]
        assert len(pares) == len(set(pares)), 'par repetido'
        assert all(any(e in L for L in rectas) for e in range(n)), 'hay punto bueno'
        h = h_fuerza_bruta(range(n), rectas)
        r = buscar(h, n - 3, cara(n))
        print(nom, 'n =', n, 'h =', h, 'cara completa:', 'sí' if isinstance(r, list) else r, flush=True)
    r = buscar([1, 3, 6, 3], 3, cara(6))
    print('control negativo, h = (1,3,6,3) con cuatro unidades:', r)
    assert r == 'unsat'


def azar(semilla, cantidad):
    random.seed(semilla)
    vistos, probados, si = set(), 0, 0
    while probados < cantidad:
        n = random.randint(6, 11)
        rectas = espacio_azar(n, random.randint(5, 60), (3, 3, 3, 4, 4, 5))
        if any(not any(e in L for L in rectas) for e in range(n)):
            continue
        tam = tuple(sorted(len(L) for L in rectas))
        if (n, tam) in vistos:
            continue
        vistos.add((n, tam))
        h = h_formula(n, tam)
        r = buscar(h, n - 3, cara(n), tope=300)
        probados += 1
        si += isinstance(r, list)
        print(n, tam, h, 'cara completa:', 'sí' if isinstance(r, list) else r, flush=True)
    print('espacios sin punto bueno', probados, 'con cara completa', si)


if __name__ == '__main__':
    if sys.argv[1] == 'lema':
        lema(int(sys.argv[2]))
    elif sys.argv[1] == 'clasicos':
        clasicos()
    else:
        azar(int(sys.argv[2]), int(sys.argv[3]))
