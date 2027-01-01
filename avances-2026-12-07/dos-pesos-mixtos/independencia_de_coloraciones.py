"""Controles de ICOLX. Usar --registro con una ruta alternativa."""
import argparse
import ast
from itertools import combinations, product
from pathlib import Path


def compatibles(p, q):
    arcos = {(x, y) for x, y in zip(p, q) if x != y}
    while arcos:
        fuentes = {x for x, _ in arcos} - {y for _, y in arcos}
        if not fuentes:
            return False
        arcos = {(x, y) for x, y in arcos if x not in fuentes}
    return True


def menor(p, b):
    a = [p[i] for i in b]
    if len(set(a)) < len(b):
        return 0
    return (-1) ** sum(x > y for x, y in combinations(a, 2))


def determinante(m):
    # Eliminación entera de Bareiss.
    d = signo = 1
    if not m:
        return 1
    for i in range(len(m) - 1):
        k = next(k for k in range(i, len(m)) if m[k][i])
        if k != i:
            signo *= -1
            m[i], m[k] = m[k], m[i]
        a = m[i][i]
        for v in m[i + 1:]:
            for j in range(i + 1, len(m)):
                t = v[j] * a - v[i] * m[i][j]
                assert t % d == 0
                v[j] = t // d
        d = a
    return signo * m[-1][-1]


def nbc(b, s, bases):
    # Detectar el mínimo en cada circuito fundamental.
    for i in s.difference(b):
        if all(j > i or (frozenset(b) - {j}) | {i} not in bases for j in b):
            return False
    return True


def todas(n, r):
    for k in range(r, n + 1):
        yield from combinations(range(n), k)


def control(f, n, r, bases, cierre=False):
    assert len(f) == len(set(f))
    assert all(set(p) == set(range(r)) for p in f)
    assert all(compatibles(p, q) for p, q in combinations(f, 2))
    for b in combinations(range(n), r):
        assert any(menor(p, b) for p in f) == (frozenset(b) in bases)
    cuenta = 0
    for s in todas(n, r):
        b0 = sorted(tuple(sorted(b)) for b in bases if b <= set(s))
        if not b0:
            continue
        cols = [b for b in b0 if nbc(b, set(s), bases)]
        listas = {}
        for p in f:
            palabra = tuple(p[i] for i in s)
            if len(set(palabra)) == r:
                listas[palabra] = p
        assert len(listas) == len(cols)
        a = [[menor(p, b) for b in cols] for p in listas.values()]
        assert abs(determinante(a)) == 1
        cuenta += 1
        if cierre:
            permitidas = {b: {tuple(p[i] for i in b) for p in listas.values()
                               if menor(p, b)} for b in combinations(s, r)}
            for u in product(range(r), repeat=len(s)):
                if len(set(u)) != r or u in listas:
                    continue
                d = dict(zip(s, u))
                assert any(len(set(v := tuple(d[i] for i in b))) == r
                           and v not in modos for b, modos in permitidas.items())
    return cuenta


def main(path):
    lineas = path.read_text().splitlines()
    assert len(lineas) == 28
    total = 0
    for encabezado, caras in zip(lineas[::2], lineas[1::2]):
        n, indice, largas = encabezado.split(' certificados')[0].split(' ', 2)
        assert n == '7'
        rectas = list(map(set, ast.literal_eval(largas)))
        bases = {frozenset(b) for b in combinations(range(7), 3)
                 if not any(set(b) <= l for l in rectas)}
        f = [tuple('xyz'.index(x) for x in p) for p in caras.split()[1:]]
        c = control(f, 7, 3, bases, True)
        total += c
        print('lista', indice, 'bases', len(bases), 'colores ordenados', len(f),
              'restricciones plenas', c)
    print('Total en las catorce listas', total)
    for r in range(1, 9):
        n = r + 3
        bases = set(map(frozenset, combinations(range(n), r)))
        f = [tuple(sum(t <= i for t in cortes) for i in range(n))
             for cortes in combinations(range(1, n), r - 1)]
        c = control(f, n, r, bases)
        print('uniforme', r, n, 'listas', len(f), 'restricciones plenas', c)


if __name__ == '__main__':
    ruta = Path(__file__).resolve().parent.parent.parent
    ruta /= 'avances-2026-11-29/general/registros/universal_7.txt'
    parser = argparse.ArgumentParser()
    parser.add_argument('--registro', type=Path, default=ruta)
    main(parser.parse_args().registro)
