"""Ensayos de TTRGX1 y TTRGX2. No intervienen en las pruebas."""
from collections import Counter
from itertools import combinations, product
from math import comb, prod
from pathlib import Path
import argparse
import ast


def partes(n):
    return (frozenset(s) for k in range(n+1) for s in combinations(range(n), k))


def formula(politopo):
    cuenta = Counter()
    for lados, multiplicidad in Counter(politopo).items():
        for u in product(*(range(a) for a in lados)):
            cuenta[u] += multiplicidad * prod(
                (-1)**(a - 1 - b) * comb(a - 1, b) for a, b in zip(lados, u))
    return {u: c for u, c in cuenta.items() if c}


def cajas(lados):
    return {u: 1 for lado in lados for u in product(*(range(a) for a in lado))}


def euler(dims):
    # Cada máscara indica los vértices disponibles en el complejo.
    v = list(product(*(range(a) for a in dims)))
    listas = list(product(*[list(partes(a))[1:] for a in dims]))
    mascaras = [sum(1 << v.index(b) for b in product(*c)) for c in listas]
    signos = [(-1)**(sum(map(len, c)) - len(c)) for c in listas]
    subcaras = [[i for i, m in enumerate(mascaras) if m & f == m] for f in mascaras]
    ok = 0
    for z in range(1 << len(v)):
        presentes = [f & z == f for f in mascaras]
        for m, s in zip(mascaras, subcaras):
            if m & z and sum(signos[i] for i in s if presentes[i]) != 1:
                break
        else:
            caras = [tuple(map(len, c)) for c, b in zip(listas, presentes) if b]
            assert formula(caras) == cajas(caras)
            ok += 1
    print('filas', dims, 'sistemas', 1 << len(v), 'con la propiedad', ok)


def ampliar(bases, familia, e, r, n):
    # Agregar n en serie con e. Las bases nuevas contienen n o e.
    g = {b | {n} for b in bases} | {b | {e} for b in bases if e not in b}
    f = {p+(r,) for p in familia}
    f |= {p[:e]+(r,)+p[e+1:]+(r,) for p in familia if p.count(p[e]) > 1}
    return g, f


def comparar(bases, f, n, r, pesos):
    h = Counter()
    t = 0
    caras = []
    for s in partes(n):
        if not any(b <= s for b in bases):
            continue
        t += (-1)**(len(s)-r)
        pol = Counter({sum(a for i, a in enumerate(pesos) if i not in s): 1})
        for i in s:
            for j, coef in list(pol.items()):
                pol[j+pesos[i]] -= coef
        h.update(pol)
        if max(pesos) == 1:
            listas = {tuple(p[i] for i in sorted(s)) for p in f}
            caras.extend(tuple(q.count(i) for i in range(r)) for q in listas
                         if len(set(q)) == r)
    assert t == len(f)
    sitios = {tuple(sum(a for a, i in zip(pesos, p) if i == j) for j in range(r))
              for p in f}
    assert len(sitios) == t
    cubos = cajas(sitios)
    if max(pesos) == 1:
        assert formula(caras) == cubos
    grados = Counter(map(sum, cubos))
    numerador = Counter()
    for j, coef in grados.items():
        for k in range(r+1):
            numerador[j+k] += coef * comb(r, k) * (-1)**k
    assert numerador == h
    return len(cubos)


def main(ruta):
    for d in [(3, 3), (2, 2, 2), (2, 2, 2, 2)]:
        euler(d)
    lineas = ruta.read_text().splitlines()
    datos = Counter()
    assert len(lineas) == 28
    for a, b in zip(lineas[::2], lineas[1::2]):
        rectas = list(map(set, ast.literal_eval(a.split(' certificados')[0].split(' ', 2)[2])))
        bases = {frozenset(s) for s in combinations(range(7), 3)
                 if not any(set(s) <= l for l in rectas)}
        f = {tuple('xyz'.index(c) for c in p) for p in b.split()[1:]}
        for r in range(3, 7):
            n = r+4
            for pesos in [[1]*n, [1+i % 3 for i in range(n)]]:
                datos[r] += comparar(bases, f, n, r, pesos)
            if r < 6:
                bases, f = ampliar(bases, f, r-3, r, n)
    for r in datos:
        print('rango', r, 'series', 28, 'divisores', datos[r])


if __name__ == '__main__':
    ruta = Path(__file__).resolve().parent.parent.parent
    ruta /= 'avances-2026-11-29/general/registros/universal_7.txt'
    parser = argparse.ArgumentParser()
    parser.add_argument('--registro', type=Path, default=ruta)
    main(parser.parse_args().registro)
