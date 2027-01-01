"""Control independiente de los tres testigos de INDUCCION, §5.

Codex, 13 de diciembre de 2026. Ningún humano revisó este texto.
Solo biblioteca estándar. Lee las listas de rectas como datos, sin ejecutarlas.
Uso desde dos-pesos-mixtos: python3 segmentos/verifica_m13.py
"""
import ast
import re
import sys
from collections import Counter
from itertools import combinations, product
from math import comb
from pathlib import Path

BASE = Path(__file__).resolve().parent
# n, H3, C, rectas opcionales en T (índices locales de 0 a 12).
CASOS = ((12, 9, 32, (4, 7, 9, 10, 12), (0, 3, 5)),
         (14, 10, 38, (0, 8, 9, 11), (1, 5, 10)),
         (16, 12, 43, (4, 7, 10, 11), (0, 7, 9)))
PESOS = ((1, 1), (2, 1), (2, 2), (3, 2), (5, 1))


def grilla(filas, n, h3, c):
    """Las formas lineales se comparan sobre los rayos (1,0) y (1,1)."""
    assert len(filas) == 13 and all(len(f) == n for f in filas)
    assert Counter(''.join(filas)) == dict(zip('01234', (13*n-2*h3-3*c, c, h3+c, c, h3)))

    def altura(r, t):
        p, q = [(0, 0), (0, 1), (1, 1), (1, 2), (2, 2)][int(filas[r][t])]
        return n-1-t-p, n-1-t+12-r-q

    s, k, u = [], [], []
    for i, f in enumerate(filas):
        for j, d in enumerate(f):
            # Alturas en los dos rayos. R1 y R2 son monotonía.
            h = altura(i, j)
            vecinos = [altura(r, t) for r, t in ((i+1, j), (i, j+1)) if r < 13 and t < n]
            assert min(h) >= 0 and all(x <= h[0] and y <= h[1] for x, y in vecinos)
            if j == n-1:
                assert d in '01'
            if i == 12:
                assert d in '024'
                if d == '4':
                    assert j <= n-3
                    s.append(j)
            if d == '0' or h == (0, 0) or h in vecinos:
                continue
            # R3 no alcanza. Hace falta la unidad de R3′ o R3″.
            if i == 12 and d == '2' and j <= n-3:
                k.append(j)
            elif j == n-1 and d == '1' and i <= 10:
                u.append(i)
            else:
                raise ValueError((i, j, d, h))
    assert len(s) <= h3 and set(s).isdisjoint(k)
    print(f'n={n}  Q omite {s}, contiene {k}  T contiene {u}')
    return s, k, u


def geometria(mixtas, n, h3, c, extras):
    assert Counter((len(q), len(t)) for q, t in mixtas) == {(3, 1): h3, (2, 2): c}
    libres = set(combinations(range(n+13), 2))
    rectas = []
    for q, t in list(mixtas) + [((), r) for r in extras]:
        assert all(0 <= i < n for i in q) and all(0 <= i < 13 for i in t)
        linea = tuple(sorted((*q, *(n+i for i in t))))
        for par in combinations(linea, 2):
            libres.remove(par)  # Falla si el par se repite.
        rectas.append(linea)
    return rectas + sorted(libres)


def vector_h(rectas, pesos):
    """f_j del dual cuenta complementos que generan rango tres."""
    total = sum(pesos)
    r = total-3
    masas = Counter(sum(pesos[i] for i in linea) for linea in rectas)
    grados = Counter(i for linea in rectas for i in linea)
    h = [0]*(r+1)
    for j in range(r+1):
        t = total-j
        # Cada conjunto de rango dos está en una recta. Uno de rango
        # uno está en tantas como el grado de su único punto de soporte.
        f = comb(total, t) - sum(a*comb(b, t) for b, a in masas.items())
        f += sum((grados[i]-1)*comb(p, t) for i, p in enumerate(pesos))
        for i in range(j, r+1):
            h[i] += f * (-1)**(i-j) * comb(r-j, i-j)
    return h


def simple(d):
    return {p for p in product(range(d+1), repeat=3) if sum(p) <= d}


def ideal(filas, n, w, a, Q, T):
    g = set()
    for i, f in enumerate(filas):
        for j, d in enumerate(f):
            h = (n-1-j)*w + (12-i)*a - (0, a, w, w+a, 2*w)[int(d)]
            g.update(product(range(j*w, (j+1)*w), range(h), range(i*a, (i+1)*a)))
    for pieza, b, dx, dz in ((Q, w, 0, 13*a), (T, a, n*w, 0)):
        for x, y, z in pieza:
            g.update(product(range(dx+b*x, dx+b*(x+1)), range(b*y, b*(y+1)),
                             range(dz+b*z, dz+b*(z+1))))
    hist = [0]*(n*w+13*a-2)
    for x, y, z in g:
        assert not x or (x-1, y, z) in g
        assert not y or (x, y-1, z) in g
        assert not z or (x, y, z-1) in g
        assert (x+y+z == len(hist)-1 or (x+1, y, z) in g
                or (x, y+1, z) in g or (x, y, z+1) in g)
        hist[x+y+z] += 1
    return hist


def main():
    if not __debug__:
        sys.exit('Se requiere Python sin -O.')
    datos = ast.parse((BASE / 'realizables_m13.py').read_text(encoding='utf-8'))
    listas = {b.targets[0].id: ast.literal_eval(b.value) for b in datos.body
              if isinstance(b, ast.Assign) and b.targets[0].id.startswith('MIXTAS_')}
    log = (BASE / 'intentos_z3_m13.log').read_text(encoding='utf-8')
    tablas = re.findall(r'^ +([0-4;]+)$', log, re.M)
    assert len(tablas) == 3
    for letra, tabla, caso in zip('ABC', tablas, CASOS):
        n, h3, c, larga, terna = caso
        filas = tabla.split(';')
        s, k, u = grilla(filas, n, h3, c)
        # En Q solo hay h3 ternas. Las columnas de s no son consecutivas.
        Q = simple(n-3) - {(x, n-3-x, 0) for x in s}
        Q -= {(x, n-4-x, 1) for x in range(h3-len(s))}
        assert all((x, n-3-x, 0) in Q for x in k)
        for extras in ((), (larga, terna)):
            rectas = geometria(listas[f'MIXTAS_{letra}13'], n, h3, c, extras)
            T = simple(10)
            if extras:
                T = {p for p in T if p[0] < 13-len(larga)} - {(1, 9, 0)}
            assert all((0, 10-i, i) in T for i in u)
            for w, a in PESOS:
                assert ideal(filas, n, w, a, Q, T) == vector_h(rectas, [w]*n + [a]*13)
            print(f'  T adicional {extras}  {len(PESOS)} ideales correctos')


if __name__ == '__main__':
    main()
