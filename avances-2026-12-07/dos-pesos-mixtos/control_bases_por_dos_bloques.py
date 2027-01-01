"""Controles finitos de BASES_POR_DOS_BLOQUES. Python 3, sin dependencias."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
from math import isqrt
from random import Random

P = 1000003
assert all(P % i for i in range(2, isqrt(P) + 1))
rng = Random(26122026)
cuenta = Counter()


@lru_cache(None)
def monomios(n, d):
    if d < 0:
        return ()
    if n == 1:
        return ((d,),)
    return tuple((i,) + x for i in range(d + 1) for x in monomios(n - 1, d - i))


def cambiar(x, i, h):
    return x[:i] + (x[i] + h,) + x[i + 1:]


def producto(n, factores):
    pol = {(0,) * n: 1}
    for f in factores:
        q = Counter()
        for x, a in pol.items():
            for i, b in enumerate(f):
                q[cambiar(x, i, 1)] += a * b
        pol = {x: a % P for x, a in q.items() if a % P}
    return pol


def escalonar(base, v):
    while v:
        i = min(v)
        a = v[i]
        if i not in base:
            b = pow(a, -1, P)
            base[i] = {j: b * c % P for j, c in v.items()}
            return
        for j, b in base[i].items():
            c = (v.get(j, 0) - a * b) % P
            if c:
                v[j] = c
            else:
                v.pop(j, None)


def es_base(n, generadores, listas, tope):
    listas = tuple(listas)
    assert all(all(sum(x) < tope for x in lista) for lista in listas)
    generadores = [(sum(next(iter(f))), f.items()) for f in generadores]
    for d in range(tope + 1):
        base = {}
        for e, f in generadores:
            for q in monomios(n, d - e):
                escalonar(base, {tuple(a + b for a, b in zip(q, x)): v for x, v in f})
        full = len(monomios(n, d))
        for lista in listas:
            copia = base.copy()
            cols = [x for x in lista if sum(x) == d]
            assert len(base) + len(cols) == full, (d, full, len(base), len(cols))
            for x in cols:
                escalonar(copia, {x: 1})
            assert len(copia) == full, (n, d, full, len(copia))
            cuenta['grados'] += 1


def alturas(pesos):
    restan = sum(pesos)
    for g in pesos:
        restan -= g
        yield from [restan] * g


def escalera(pesos):
    return {(i, j) for i, h in enumerate(alturas(pesos)) for j in range(h)}


def binario(pesos):
    r = len(pesos)
    todas = [escalera(a) for a in sorted(set(permutations(pesos)))]
    for explicita in (True, False):
        c = [pow(2, 2 * (r - m - 1), P) if explicita else rng.randrange(1, P)
             for m in range(r)]
        assert len(set(c)) == r
        gs = [producto(2, ((1, -c[i]) for i, g in enumerate(pesos) if i != m
                          for _ in range(g))) for m in range(r)]
        listas = [escalera(pesos)] if explicita else todas
        es_base(2, gs, listas, sum(pesos) - 1)
        cuenta['explícitas' if explicita else 'simultáneas'] += len(listas)


def verificar_phi():
    # Orden mínimo de cada coeficiente por programación dinámica tropical.
    for largo in range(1, 6):
        for pesos in product((1, 2, 3), repeat=largo):
            letras = [i for i, g in enumerate(pesos) for _ in range(g)]
            b = [2 * (largo - m - 1) for m in letras]
            phi = [0]
            for j in range(len(b) - 1):
                phi.append(phi[-1] + (b[j] + b[j + 1]) // 2)
            for i, m in enumerate(letras):
                val = {i - sum(pesos[:m]): 0}
                for l, a in zip(letras, b):
                    if l == m:
                        continue
                    v = {j: h + a for j, h in val.items()}
                    for j, h in val.items():
                        v[j + 1] = min(h, v.get(j + 1, h))
                    val = v
                ordenes = {j: h + phi[j] for j, h in val.items()}
                assert all(h > ordenes[i] for j, h in ordenes.items() if j != i)
                cuenta['filas Phi'] += 1


def puro(gamma, n):
    for x in gamma:
        assert all(not x[i] or cambiar(x, i, -1) in gamma for i in range(3))
        if all(cambiar(x, i, 1) not in gamma for i in range(3)):
            assert sum(x) == n - 3


def trasladar(lista, i, a):
    return {cambiar(v, i, a) for v in lista}


def uniformes(pesos):
    gamma = set()
    for i in range(2, len(pesos)):
        anteriores = escalera(pesos[:i])
        gamma = trasladar(gamma, 2, pesos[i])
        gamma |= {(x, y, z) for y, x in anteriores for z in range(pesos[i])}
    return gamma


def rectas(T, largas):
    if len(T) < 2:
        return {T}
    lineas = set()
    for par in combinations(T, 2):
        par = frozenset(par)
        candidatas = [L for L in largas if par <= L]
        assert len(candidatas) <= 1
        lineas.add(candidatas[0] & T if candidatas else par)
    return lineas


def probar(nombre, A, B, S, largas, LA, LB, GS):
    G, H, c = sum(A), sum(B), sum(S)
    n = G + H + c
    pesos = A + B + S
    tot = frozenset(range(len(pesos)))
    a = frozenset(range(len(A)))
    b = frozenset(range(len(A), len(A) + len(B)))
    s = tot - a - b
    largas = [frozenset(L) for L in largas if len(L) >= 3]
    lineas = rectas(tot, largas)
    assert all(len(L & a) == 1 and not L & s for L in lineas if L & a and L & b)
    palabras = []
    for p in sorted(a):
        grupos = sorted((L & b for L in lineas if p in L and L & b), key=min)
        palabras.append(tuple(sum(pesos[q] for q in grupo) for grupo in grupos))
    for p in range(len(A) - 1):
        v, w = palabras[p:p+2]
        cortes = [sum(v[:h]) for h in range(len(v) + 1)]
        for i in range(len(w) + 1):
            l = sum(w[:i])
            assert any(l <= j <= l + A[p+1] for j in cortes)
    al = tuple(alturas(A))
    be = [tuple(alturas(w)) for w in palabras]
    assert all(z < G and x < c + al[z] for x, y, z in LA)
    assert all(y < H and x < c + be[-1][y] for x, y, z in LB)
    puro(LA | trasladar(GS, 2, G), G + c)
    puro(LB | trasladar(GS, 1, H), H + c)
    puro(GS, c)
    indices = [i for i, g in enumerate(A) for _ in range(g)]
    centro = {(x, y, z) for z in range(G) for y in range(H)
              for x in range(c + al[z] + be[indices[z]][y])}
    gamma = (centro | trasladar(LA, 1, H) | trasladar(LB, 2, G)
             | trasladar(trasladar(GS, 1, H), 2, G))
    puro(gamma, n)
    # Numerador del vector h, obtenido por inclusión y exclusión de las rectas.
    h = [0] * (n - 2)
    for d in range(n - 2):
        def t(j):
            return (j + 1) * (j + 2) // 2 if j >= 0 else 0
        h[d] = t(d) - sum(t(d - n + sum(pesos[p] for p in L)) for L in lineas)
        h[d] += sum((sum(p in L for L in lineas) - 1) * t(d - n + pesos[p])
                    for p in tot)
    assert Counter(map(sum, gamma)) == Counter(dict(enumerate(h)))
    formas = {p: [(1, rng.randrange(1, P), rng.randrange(1, P))
                  for _ in range(pesos[p])] for p in tot}

    def comprobar(T, lista, anular=None, extra=None):
        def F(pts):
            return producto(3, (cambiar(f, anular, -f[anular]) if p in s and
                                anular is not None else f
                                for p in pts for f in formas[p]))
        relaciones = [F(T - L) for L in rectas(T, largas)]
        if extra is not None:
            relaciones.append(F(extra))
        es_base(3, relaciones, [lista], max(0, sum(pesos[p] for p in T) - 2))

    comprobar(tot, gamma)
    if len(S) == 1:
        formas[next(iter(s))] = [(1, 0, 0)] * c
    comprobar(s, GS)
    comprobar(a | s, LA, 2, a)
    comprobar(b | s, LB, 1, b)
    cuenta[nombre] += 1
    cuenta['controles de rango tres'] += 1


def familias():
    vacio = set()
    for A in ((1, 2), (2, 1, 2), (1, 3, 1, 2)):
        for B in ((1,), (2, 1), (1, 1, 2), (2, 1, 1, 1), (1, 2, 1, 1, 2)):
            k = len(A)
            probar('exteriores', A, B, (), [range(k)], vacio, uniformes(B), vacio)
            if len(B) < 2:
                continue
            largas = [range(k), range(k, k + len(B))]
            probar('dos rectas', A, B, (), largas, vacio, vacio, vacio)
            if sum(A + B) > 10:
                continue
            for c in (1, 2):
                LA = {(x, y, z) for x in range(c) for z, y in escalera(A)}
                LB = {(x, y, z) for x in range(c) for y, z in escalera(B)}
                probar('punto común', A, B, (c,), largas, LA, LB, vacio)
    for m, g in ((3, 1), (4, 1), (5, 1), (3, 2), (4, 2)):
        S = (g,) * m
        GS = {(x, y, z) for x, y, z in product(range(m * g), repeat=3)
              if x // g + y // g + z // g <= m - 3}
        for a, b in ((1, 1), (2, 1), (2, 3)):
            for mixtas in (False, True):
                if mixtas and m < 4:
                    continue
                w = (2 * g,) + (g,) * (m - 2) if mixtas else S
                largas = [(0, 2, 3), (1, 4, 5)] if mixtas else []
                LA = {(x, y, z) for z in range(a) for y, x in escalera(w)}
                LB = {(x, y, z) for y in range(b) for z, x in escalera(w)}
                probar('núcleo de rango tres', (a,), (b,), S, largas, LA, LB, GS)
    for S in ((1, 1, 1), (1, 1, 1, 1)):
        for A, B in (((1, 2), (2, 1)), ((2, 1, 2), (1, 1)),
                     ((3, 1), (1, 2, 1)), ((2, 2), (1, 1, 1))):
            GS = uniformes(S)
            LA = {v for v in uniformes(S + A[::-1]) if v[2] < sum(A)}
            LB = {(x, z, y) for x, y, z in uniformes(S + B[::-1]) if z < sum(B)}
            probar('dos pilas sobre núcleo', A, B, S, [], LA, LB, GS)
    for A in ((1, 1, 1), (2, 1, 2), (2, 2, 2), (3, 2, 1)):
        for g in (1, 2):
            if min(A[1:]) < g:
                continue
            B = (g,) * 4
            largas = [(0, 1, 2), (0, 3, 4), (1, 4, 5), (2, 5, 6)]
            probar('particiones variables', A, B, (), largas, vacio, uniformes(B), vacio)


if __name__ == '__main__':
    for pesos in ((1, 2, 1), (2, 1, 3, 4), (7, 6, 5, 4), (12, 11, 10, 9, 8)):
        binario(pesos)
    verificar_phi()
    familias()
    for nombre, n in sorted(cuenta.items()):
        print(nombre, n)
    print('OK')
