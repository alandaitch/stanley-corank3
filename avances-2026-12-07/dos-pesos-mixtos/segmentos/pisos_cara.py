"""Construcción de PISOS_CARA y control de ideales por intervalos.

Codex, 13 de diciembre de 2026. Ningún humano revisó este texto.
Solo biblioteca estándar. Usar Python sin -O.
"""
from collections import Counter
from itertools import accumulate
from math import comb


def cadenas(K, k, t):
    """D′ con demanda R_i igual a la suma de los t_c con c > i."""
    p = max((c-1 for c in t if t[c]), default=0)
    nu = [0] + [sum(t[c] for c in t if c > i) for i in range(1, p+1)]
    filas = [k]*K + list(range(k-1, 0, -1))
    lista = []
    while any(nu):
        assert p and len(filas) > p
        u = [min(k, filas[p]+p-i) for i in range(p+1)]
        q = 0
        while q < p and nu[q+1] >= u[q+1]:
            q += 1
        cad = u[1:q+1] + [n for n in nu[q+1:p+1] if n]
        assert all(x > y or x == y == k for x, y in zip(cad, cad[1:]))
        assert sum(nu[1:p+1]) > 0 and cad
        if q:
            del filas[:q+1]
        for i in range(1, q+1):
            nu[i] -= u[i]
        for i in range(q+1, p+1):
            if nu[i]:
                for _ in range(2 if i == 1 else 1):
                    j = max((j for j, f in enumerate(filas) if f >= nu[i]), default=-1)
                    assert j >= 0
                    filas.pop(j)
                nu[i] = 0
        lista.append(cad)
        p = q
    return lista


def finos(K, k, t):
    """Las cadenas se mantienen en el orden de las rondas."""
    cads = cadenas(K, k, t)
    bloques = [(1+len(c), frozenset(c)) for c in cads]
    uno = (1, frozenset())
    bloques += [uno]*(K+k-1-sum(w for w, _ in bloques))
    for s in range(1, k+1):
        assert sum(w for w, _ in bloques) == K+k-s
        yield 1, [w for w, _ in bloques]
        if s == k:
            break
        ult = max((j for j, (_, c) in enumerate(bloques) if s in c), default=-1)
        if ult < 0:
            bloques.remove(uno)
            continue
        nuevos = []
        for j, (w, cad) in enumerate(bloques):
            if s not in cad:
                nuevos.append((w, cad))
            else:
                nuevos.append((w-1, cad) if w > 2 else uno)
                if j < ult:
                    nuevos.append(uno)
        bloques = nuevos


def construye(v, perfil, espesores=(2, 4), doses=None):
    """Perfil es un Counter de tamaños >=3. Devuelve también la cara F."""
    K = max(perfil, default=2)
    t = Counter({c: sum(f for a, f in perfil.items() if a > c)-1
                 for c in range(2, K)})
    W = v-1
    yield 1, [1]*W
    for j, r in enumerate(espesores):
        W -= r
        h = W//2 if doses is None else doses[j]
        assert 0 <= 2*h <= W
        for c in range(2, r):
            t[c] -= 1
        t[r] -= W-h
        t[r+1] -= h
        yield r, [2]*h + [1]*(W-2*h)
    assert min(t.values(), default=0) >= 0 and W >= K
    yield from finos(K, W-K, t)


def controla(v, perfil, pisos):
    """Representación exacta. Por cada (x,z) se guarda el intervalo 0 <= y < altura."""
    d = v-3
    delta = [0]*(d+2)
    previo = None
    z = 0
    for r, partes in pisos:
        W = sum(partes)
        assert W == v-z-r and r > 0 and len(partes) >= 2 and min(partes) > 0
        alturas = [0]*(d+2)
        for x, y in zip([0]+list(accumulate(partes)), accumulate(partes)):
            if y < W:
                alturas[x:y] = [W-y]*(y-x)
        for _ in range(r):
            for x, h in enumerate(alturas):
                if h == 0:
                    break
                if z == 0:
                    assert h == d+1-x
                assert h >= alturas[x+1] and (previo is None or h <= previo[x])
                # Solo el techo de la última capa de cada piso puede ser maximal.
                assert x+z+h-1 <= d
                if _ == r-1 and h > alturas[x+1]:
                    assert x+z+h-1 == d
                delta[x+z] += 1
                delta[x+z+h] -= 1
            previo = alturas
            z += 1
    assert z == v-max(perfil, default=2)
    assert previo is not None
    hist = list(accumulate(delta))
    for i in range(d+1):
        esperado = comb(i+2, 2)-sum(f*comb(max(0, i+a-v+2), 2)
                                    for a, f in perfil.items())
        assert hist[i] == esperado
    assert hist[-1] == 0
    return sum(hist)


def ejemplos():
    # En los planos de orden primo se usan sus parámetros, sin listar cada recta.
    for q in (5, 7, 11, 31, 37, 41):
        for clase, v, perfil in (
            ('PG', q*q+q+1, Counter({q+1: q*q+q+1})),
            ('AG', q*q, Counter({q: q*q+q})),
            ('PG menos un punto', q*q+q, Counter({q: q+1, q+1: q*q})),
        ):
            if max(perfil) < 6:
                continue
            print(clase, q, 'v', v, 'monomios', controla(v, perfil, construye(v, perfil)))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Usar Python sin -O.')
    ejemplos()
