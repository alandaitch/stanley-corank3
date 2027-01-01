"""Línea A: unidades de la cuadrícula (CONO.md, §2).

Modos:
  python3 unidades_teoria.py local M
      Recorre todo par de columnas vecinas con m <= M filas, en posición genérica
      y en las tres últimas posiciones. Controla los Lemas U1 a U4 de CONO.md.
      Busca pares que rompen la observación con (R3').
  python3 unidades_teoria.py contenidos M
      Calcula por programación dinámica el conjunto de contenidos de cada tipo de
      unidad estándar (N, P, T) con m <= M. Lo compara con la fórmula del Teorema U6.
      Compara también las unidades finales con las genéricas.
  python3 unidades_teoria.py estandar m
      Mochila de unidades estándar sobre el cono 4 <= n <= 2m + 3.
      Cuenta los vectores de R_m(n) con cuadrícula estándar (sin (R3')).

Tipos: 0 = 0, 1 = a, 2 = w, 3 = w + a, 4 = 2w. Fila 0 arriba, fila m - 1 abajo.
"""
import os as _os, sys as _sys  # los módulos de la mezcla están en ../segmentos
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'segmentos'))
import sys
import time
from functools import lru_cache
from itertools import product

import mezcla as mz
import induccion as ind

TIP, HOR, VER, resta = mz.TIP, mz.HOR, mz.VER, mz.resta
GEN = 1000
PES = {2, 3, 4}          # celdas pesadas: w, w + a, 2w
LIV = {0, 1}             # celdas livianas: 0, a


def pura(n, m, j, i, col, der, r3p):
    """Pureza de (j, i). der: columna derecha o None. r3p: admite (R3')."""
    t = col[i]
    if t == 0:
        return True
    hA, hB = n - 1 - j, m - 1 - i
    if (hA - TIP[t][0], hB - TIP[t][1]) == (0, 0):
        return True
    r = resta(t, 0, 1)
    if r is not None and i + 1 < m and col[i + 1] == r:
        return True
    r = resta(t, 1, 0)
    if r is not None and der is not None and der[i] == r:
        return True
    return r3p and i == m - 1 and t == 2 and j <= n - 3


def columna_pura_sola(n, m, j, col, r3p):
    """True si toda celda de col es pura sin mirar a la derecha."""
    return all(pura(n, m, j, i, col, None, r3p) for i in range(m))


def compat(n, m, j, c1, c2, r3p):
    """c1 en la columna j, c2 en la j + 1: (R1) y pureza de c1."""
    return (all((c1[i], c2[i]) in HOR for i in range(m))
            and all(pura(n, m, j, i, c1, c2, r3p) for i in range(m)))


def es_liviana(c):
    return all(t in LIV for t in c)


def sufijo(c, conj):
    """True si las celdas de conj forman un sufijo de la columna."""
    m = len(c)
    k = 0
    while k < m and c[m - 1 - k] in conj:
        k += 1
    return all(c[i] not in conj for i in range(m - k))


def modo_local(M):
    for m in range(2, M + 1):
        t0 = time.time()
        malos_std, cuentas = 0, {}
        contra = []
        casos = [(GEN, 0)] + [(n, n - 3) for n in (6, 7)] + [(n, n - 2) for n in (6, 7)]
        for (n, j) in casos:
            C1 = ind.columnas(n, m, j)
            C2 = ind.columnas(n, m, j + 1)
            for c in C1:
                # Lema U1: pesadas y 2w forman sufijos.
                assert sufijo(c, PES) and sufijo(c, {4}), ('U1', m, c)
                # Lema U2: una columna liviana tiene 0 abajo. Es pura, en cualquier contexto,
                # si y solo si cada a tiene un 0 debajo.
                if es_liviana(c):
                    bajo0 = all(c[i + 1] == 0 for i in range(m - 1) if c[i] == 1)
                    assert c[m - 1] == 0 and columna_pura_sola(n, m, j, c, True) == bajo0, ('U2', c)
            for c1 in C1:
                for c2 in C2:
                    for r3p in (False, True):
                        if not compat(n, m, j, c1, c2, r3p):
                            continue
                        if c1[m - 1] == 4:
                            # Lema U3: tras un 2w abajo va una w abajo.
                            assert c2[m - 1] == 2, ('U3', m, c1, c2)
                        if c1[m - 1] == 2 and not es_liviana(c2):
                            if r3p:
                                cuentas[(n == GEN)] = cuentas.get((n == GEN), 0) + 1
                                if len(contra) < 3 and n == GEN:
                                    contra.append((c1, c2))
                            else:
                                malos_std += 1   # Lema U4 lo prohíbe
                        if not r3p and es_liviana(c1):
                            pass
        assert malos_std == 0, ('U4', m, malos_std)
        print(f'local m={m}: U1 a U4 valen en todo par (genérico y final); '
              f'con (R3\') hay {cuentas.get(True, 0)} pares genéricos con w abajo y columna siguiente pesada '
              f'({time.time() - t0:.1f} s)', flush=True)
        for c1, c2 in contra[:2]:
            print('   ejemplo:', ' / '.join(mz.NOM[t] for t in c1), '  |  ', ' / '.join(mz.NOM[t] for t in c2))


# ------------------------------------------------------------------ contenidos

def cuenta(cols):
    D = W = a = w = 0
    for c in cols:
        D += c.count(4)
        W += c.count(3)
        a += c.count(1)
        w += c.count(2)
    return (D, W, a - W, w - D - W)      # (ΔH3, ΔC, ΔV, ΔH)


def unidades_dp(n, m, j0, tipo):
    """Contenidos de las unidades del tipo dado, con primera columna j0, reglas estándar."""
    k = {'N': 1, 'P': 2, 'T': 3}[tipo]
    cols = [ind.columnas(n, m, j0 + x) for x in range(k)]
    out = set()
    lv = [c for c in cols[k - 1] if es_liviana(c)]
    if tipo == 'N':
        for c in lv:
            if columna_pura_sola(n, m, j0, c, False):
                out.add(cuenta([c]))
        return out
    if tipo == 'P':
        for c1 in cols[0]:
            if c1[m - 1] != 2:
                continue
            for c2 in lv:
                if compat(n, m, j0, c1, c2, False) and columna_pura_sola(n, m, j0 + 1, c2, False):
                    out.add(cuenta([c1, c2]))
        return out
    for c1 in cols[0]:
        if c1[m - 1] != 4:
            continue
        for c2 in cols[1]:
            if c2[m - 1] != 2 or not compat(n, m, j0, c1, c2, False):
                continue
            for c3 in lv:
                if compat(n, m, j0 + 1, c2, c3, False) and columna_pura_sola(n, m, j0 + 2, c3, False):
                    out.add(cuenta([c1, c2, c3]))
    return out


def formula(m, tipo):
    """Contenidos (ΔH3, ΔC, ΔV, ΔH) según el Teorema U6 de CONO.md."""
    out = set()
    if tipo == 'N':
        return {(0, 0, k, 0) for k in range(m // 2 + 1)}
    if tipo == 'P':
        for h in range(1, m + 1):
            for c in range(0, (h - 1 + 1) // 2 + 1):          # c <= ceil((h - 1) / 2)
                # tope en w: la celda más alta de la cadena puede ser w si c <= floor((h - 1) / 2)
                amax = 0
                if c <= (h - 1) // 2:
                    amax = max(amax, m - h)
                if c >= 1:
                    amax = max(amax, 2 * ((m - h) // 2))
                for al in range(amax + 1):
                    out.add((0, c, al, h - 2 * c))
        return out
    for d in range(1, m + 1):
        for h in range(d, m + 1):
            L = h - d          # largo de la cadena sobre los 2w
            # T2: cadena en la columna j + 1 (puede ser vacía)
            for c in range(0, (L + 1) // 2 + 1):
                amax = -1
                if c <= L // 2:                    # celda más alta w (o cadena vacía)
                    amax = max(amax, (m - d) // 2 + (m - h) // 2 + (m - h + 1) // 2)
                if c >= 1:                         # celda más alta W
                    amax = max(amax, (m - d) // 2 + 2 * ((m - h) // 2))
                for al in range(amax + 1):
                    out.add((d, c, al, h - d - 2 * c))
            # T1: cadena en la columna j, la celda de abajo de la cadena es w
            if L >= 1:
                for c in range(0, L // 2 + 1):     # W en L - 1 lugares, no vecinas
                    amax = -1
                    if c <= (L - 1) // 2:
                        amax = max(amax, (m - h) // 2 + (m - h + 1) // 2 + (m - d + 1) // 2)
                    if c >= 1:
                        amax = max(amax, 2 * ((m - h) // 2) + (m - d + 1) // 2)
                    for al in range(amax + 1):
                        out.add((d, c, al, h - d - 2 * c))
    return out


def modo_contenidos(M):
    for m in range(1, M + 1):
        t0 = time.time()
        for tipo in 'NPT':
            g = unidades_dp(GEN, m, 0, tipo)
            f = formula(m, tipo)
            assert g == f, (m, tipo, sorted(g - f)[:5], sorted(f - g)[:5])
            k = {'N': 1, 'P': 2, 'T': 3}[tipo]
            for n in range(k, k + 3):
                if n < 4:
                    continue
                fin = unidades_dp(n, m, n - k, tipo)
                assert fin == g, ('final', m, tipo, n, sorted(fin ^ g)[:5])
            print(f'contenidos m={m} {tipo}: {len(g)} contenidos; DP = fórmula; final = genérica', flush=True)
        print(f'   ({time.time() - t0:.1f} s)', flush=True)


# ------------------------------------------------------------------ cobertura estándar

def modo_estandar(m):
    import numpy as np
    t0 = time.time()
    K = m * (m - 1) // 2
    nmax = 2 * m + 3
    U = {1: formula(m, 'N'), 2: formula(m, 'P'), 3: formula(m, 'T')}
    # dims: ΔH3, ΔC, ΔV, ΔH (ΔH puede ser negativo dentro de una unidad: usamos #w en su lugar)
    # pasamos a (#2w, #(w+a), #a, #w) para tener coordenadas >= 0
    conv = lambda t: (t[0], t[1], t[2] + t[1], t[3] + t[0] + t[1])
    # Las sumas parciales solo crecen: basta el tope de la región en cada coordenada.
    dims = (m * (nmax // 3) + 2, K + 1, K + 1, nmax * m // 2 + 2)
    lista = [(k, conv(t)) for k in U for t in U[k]]
    lista = [(k, c) for k, c in lista if all(c[x] < dims[x] for x in range(4))]
    alc = {0: np.zeros(dims, dtype=bool)}
    alc[0][0, 0, 0, 0] = True
    tot = con = 0
    for n in range(1, nmax + 1):
        alc[n] = np.zeros(dims, dtype=bool)
        for k, c in lista:
            if k > n:
                continue
            a0, a1, a2, a3 = c
            alc[n][a0:, a1:, a2:, a3:] |= alc[n - k][:dims[0] - a0, :dims[1] - a1, :dims[2] - a2, :dims[3] - a3]
        alc.pop(n - 4, None)
        if n < 4:
            continue
        R = ind.region(n, m)
        sin = [v for v in R if not alc[n][v[2], v[3], v[3] + v[5], v[2] + v[3] + v[4]]]
        tot += len(R)
        con += len(R) - len(sin)
        print(f'estándar m={m} n={n}: {len(R)} vectores, {len(R) - len(sin)} con cuadrícula estándar, '
              f'{len(sin)} sin ella; ejemplos {sin[:3]}', flush=True)
    print(f'estándar m={m}: {tot} vectores del cono, {con} con cuadrícula estándar '
          f'({time.time() - t0:.0f} s)', flush=True)


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'local':
        modo_local(int(sys.argv[2]))
    elif modo == 'contenidos':
        modo_contenidos(int(sys.argv[2]))
    elif modo == 'estandar':
        modo_estandar(int(sys.argv[2]))
