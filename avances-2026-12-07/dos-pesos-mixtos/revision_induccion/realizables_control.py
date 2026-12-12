"""Control propio de vA y vB, las dos configuraciones de segmentos/realizables_m11.py.

Lee las listas de rectas mixtas de ese archivo con ast, sin ejecutar su código.
No usa funciones de segmentos/.

Modo 'configuraciones': para cada una controla
  - espacio lineal: cada par de puntos en una sola recta, con las rectas de dos puntos;
  - rango tres del total, de Q y de T: ningún conjunto cabe en una recta;
  - tipos de las rectas con puntos de Q y de T; vector; H3 >= 1 y C >= 1;
  - Q pavimento: ninguna recta tiene más de tres puntos de Q; L3 de Q;
  - por punto: las cotas del Lema 7 en cada q y las del Lema 1, (f), en cada t.
Modo 'ideal testigos.gz': toma el eje partido del archivo para vA y vB y arma el ideal
  3D de TRES_MAS_UNO, §1.2: caja central, dos cuadrículas, G_Q y G_T. G_Q^0 sale del caso 1
  del Lema 3 de TRES_MAS_UNO (Dos Caras), escrito desde su prueba. G_T^0 es el símplice
  si T es uniforme. Controla G_Q^0 y G_T^0, y el ideal para varios pares (w, a):
  ideal de orden, puro y con la serie del dual de la expansión ponderada.

Uso:
  python3 realizables_control.py configuraciones
  python3 realizables_control.py ideal testigos_m11.gz
"""
import ast
import gzip
import os
import sys
import time
from itertools import combinations

import nucleo as nu

ARCHIVO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'segmentos', 'realizables_m11.py')
PARES = [(1, 1), (2, 1), (3, 1), (2, 2), (3, 2), (4, 3)]


def datos():
    """Constantes V_A, V_B, MIXTAS_A y MIXTAS_B del archivo del autor, por ast."""
    arbol = ast.parse(open(ARCHIVO, encoding='utf-8').read())
    c = {}
    for nodo in arbol.body:
        if isinstance(nodo, ast.Assign) and len(nodo.targets) == 1 and isinstance(nodo.targets[0], ast.Name):
            nombre = nodo.targets[0].id
            if nombre in ('V_A', 'V_B', 'MIXTAS_A', 'MIXTAS_B'):
                c[nombre] = ast.literal_eval(nodo.value)
    return [(c['V_A'], c['MIXTAS_A']), (c['V_B'], c['MIXTAS_B'])]


def armar(n, m, mixtas):
    """Puntos 0..n-1 de Q y n..n+m-1 de T. Completa con rectas de dos puntos."""
    Q, T = set(range(n)), set(range(n, n + m))
    rectas = [frozenset(A) | frozenset(n + t for t in B) for A, B in mixtas]
    pares = set()
    for L in rectas:
        for p in combinations(sorted(L), 2):
            assert p not in pares, ('par en dos rectas', p)
            pares.add(p)
    rectas += [frozenset(p) for p in combinations(range(n + m), 2) if p not in pares]
    nu.es_espacio_lineal(Q | T, rectas)
    return Q, T, rectas


def rango3(X, rectas):
    return len(X) >= 3 and not any(X <= L for L in rectas)


def modo_configuraciones():
    for v, mixtas in datos():
        n, m = v[0], v[1]
        Q, T, rectas = armar(n, m, mixtas)
        for L1, L2 in combinations(rectas, 2):
            assert len(L1 & L2) <= 1
        assert rango3(Q | T, rectas) and rango3(Q, rectas) and rango3(T, rectas)
        tipo = {L: (len(L & Q), len(L & T)) for L in rectas}
        mixtas_tipos = {t for t in tipo.values() if t[0] >= 1 and t[1] >= 1}
        assert mixtas_tipos <= {(3, 1), (2, 2), (2, 1), (1, 2), (1, 1)}, mixtas_tipos
        cuenta = {t: sum(1 for x in tipo.values() if x == t) for t in set(tipo.values())}
        w = (n, m, cuenta.get((3, 1), 0), cuenta.get((2, 2), 0), cuenta.get((2, 1), 0), cuenta.get((1, 2), 0))
        assert w == tuple(v), (w, v)
        assert v[2] >= 1 and v[3] >= 1
        assert max(len(L & Q) for L in rectas) <= 3
        L3 = sum(1 for L in rectas if len(L & Q) == 3)
        maxT = max(len(L & T) for L in rectas)
        # Lema 7 en cada q y Lema 1, (f), en cada t
        for q in Q:
            por = [tipo[L] for L in rectas if q in L]
            d, e = por.count((2, 2)), por.count((3, 1))
            h, vv = por.count((2, 1)), por.count((1, 2))
            assert 2 * d + e + h + 2 * vv <= m and d + 2 * e + h <= n - 1, ('Lema 7', q)
        for t in T:
            por = [tipo[L] for L in rectas if t in L]
            h3, c = por.count((3, 1)), por.count((2, 2))
            h, vv = por.count((2, 1)), por.count((1, 2))
            assert 3 * h3 + 2 * c + 2 * h + vv <= n and c + vv <= m - 1, ('Lema 1 (f)', t)
        print(f'{tuple(v)}: espacio lineal de rango tres con {n + m} puntos y {len(rectas)} rectas; '
              f'Q y T de rango tres', flush=True)
        print(f'  tipos (puntos de Q, puntos de T): {dict(sorted(cuenta.items()))}', flush=True)
        print(f'  vector correcto; Q pavimento con L3 = {L3}; las rectas de T tienen a lo sumo '
              f'{maxT} puntos de T; cotas por punto del Lema 7 y del Lema 1, (f), cumplidas', flush=True)


def dos_caras_caso1(n, L3, q1, q2):
    """G_Q^0 del caso 1 del Lema 3 de TRES_MAS_UNO, escrito desde su prueba (sigma = 0)."""
    d = n - 3
    Sz = {(3 * t, d - 3 * t, 0) for t in range(q1)}
    Sy = {(3 * u, 0, d - 3 * u) for u in range(q2)}
    assert not (Sz & Sy) and len(Sz | Sy) <= L3
    r = next(r for r in range(3) if r != d % 3 and r != (-d) % 3)
    delta = [(x, y, d - x - y) for x in range(d + 1) for y in range(d + 1 - x)]
    resto = [p for p in delta if (p[1] - p[2]) % 3 != r and p not in Sz | Sy]
    borrar = Sz | Sy | set(resto[:L3 - len(Sz | Sy)])
    assert len(borrar) == L3
    G = nu.simplice(d) - borrar
    assert not (G & (Sz | Sy))
    return G


def ideal_partido(n, m, m1, filas1, filas2, GQ0, GT0, w, a):
    """Las cinco piezas de Gamma(m1, m2), TRES_MAS_UNO, §1.2."""
    m2 = m - m1
    W, A1, A2 = n * w, m1 * a, m2 * a
    G = {(x, y, z) for x in range(W) for y in range(A2) for z in range(A1)}
    for i in range(m1):
        for j in range(n):
            al, be = filas1[i][j]
            h = (n - 1 - j) * w + (m1 - 1 - i) * a - (al * w + be * a)
            assert h >= 0
            G |= {(x, y, z) for x in range(j * w, (j + 1) * w) for z in range(i * a, (i + 1) * a)
                  for y in range(A2, A2 + h)}
    for k in range(m2):
        for j in range(n):
            al, be = filas2[k][j]
            h = (n - 1 - j) * w + (m2 - 1 - k) * a - (al * w + be * a)
            assert h >= 0
            G |= {(x, y, z) for x in range(j * w, (j + 1) * w) for y in range(k * a, (k + 1) * a)
                  for z in range(A1, A1 + h)}
    for (x0, y0, z0) in GQ0:
        G |= {(x0 * w + dx, y0 * w + dy + A2, z0 * w + dz + A1)
              for dx in range(w) for dy in range(w) for dz in range(w)}
    for (x0, y0, z0) in GT0:
        G |= {(x0 * a + dx + W, y0 * a + dy, z0 * a + dz)
              for dx in range(a) for dy in range(a) for dz in range(a)}
    return G


def modo_ideal(archivo):
    ejes = {}
    with gzip.open(archivo, 'rt') as f:
        for linea in f:
            if ';eje:' in linea:
                cab, eje, *filas = linea.strip().split(';')
                v = tuple(int(x) for x in cab.split(','))
                ejes[v] = (tuple(int(x) for x in eje[4:].split(',')),
                           [[nu.DE_ENTERO[int(c)] for c in fila] for fila in filas])
    for v, mixtas in datos():
        v = tuple(v)
        n, m = v[0], v[1]
        t0 = time.time()
        Q, T, rectas = armar(n, m, mixtas)
        (m1, q1, q2), grilla = ejes[v]
        S1, S2 = nu.verifica_partido(n, m, m1, q1, q2, grilla[:m1], grilla[m1:], v)
        L3 = sum(1 for L in rectas if len(L & Q) == 3)
        assert q1 + q2 <= L3
        lq = list({frozenset(L & Q) for L in rectas if len(L & Q) >= 2})
        GQ0 = dos_caras_caso1(n, L3, q1, q2)
        nu.controla_ideal(GQ0, n - 3, nu.serie_dual({p: 1 for p in Q}, [set(L) for L in lq]))
        assert all((j, n - 3 - j, 0) not in GQ0 for j in S1)
        assert all((j, 0, n - 3 - j) not in GQ0 for j in S2)
        lt = list({frozenset(L & T) for L in rectas if len(L & T) >= 2})
        hT = nu.serie_dual({t: 1 for t in T}, [set(L) for L in lt])
        GT0 = nu.simplice(m - 3)
        nu.controla_ideal(GT0, m - 3, hT)
        tam = []
        for w, a in PARES:
            pesos = {p: w for p in Q}
            pesos.update({t: a for t in T})
            h = nu.serie_dual(pesos, rectas)
            G = ideal_partido(n, m, m1, grilla[:m1], grilla[m1:], GQ0, GT0, w, a)
            nu.controla_ideal(G, sum(pesos.values()) - 3, h)
            tam.append(len(G))
        print(f'{v}: eje partido m1 = {m1}, q1 = {q1}, q2 = {q2}; 2w abajo en las columnas '
              f'{sorted(S1)} y {sorted(S2)}; L3 = {L3}', flush=True)
        print(f'  G_Q^0 del caso 1 de Dos Caras: puro, con la serie de Q, sin las unidades de (R5); '
              f'G_T^0 = símplice de grado {m - 3}: T es uniforme', flush=True)
        print(f'  ideal 3D con {len(PARES)} pares (w, a) {PARES}: ideal de orden, puro y con la serie '
              f'del dual de la expansión; hasta {max(tam)} monomios ({time.time() - t0:.0f} s)', flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'configuraciones':
        modo_configuraciones()
    elif sys.argv[1] == 'ideal':
        modo_ideal(sys.argv[2])
