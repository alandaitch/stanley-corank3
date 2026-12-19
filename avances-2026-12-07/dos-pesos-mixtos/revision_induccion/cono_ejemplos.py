"""Ronda 7: ejemplos y cotas de CONO.md con código propio de la revisión.

Usa solo nucleo.py. No usa el código de cono/ ni de segmentos/.

Modos:
  python3 cono_ejemplos.py u7
      El patrón del Lema U7 con n en {8, 12, 16, 20} y m en {2, 3, 4}: verificador,
      columnas de corte y conteos. El bloque y el final de la Proposición U8.
      La unidad T1 de la §2.7: sola con una columna nula, y repetida.
  python3 cono_ejemplos.py bloques mmax
      Bloques genéricos relajados de ancho k <= 4, por enumeración exacta de columnas:
      máximo de 2 #2w + #w (contenido (d)) y máximo de #2w, para cada k.
      Con m = 2, la Proposición U8: ninguna suma de bloques de ancho <= 3 da (3, 0, 0, 0).
  python3 cono_ejemplos.py extra
      La cuadrícula de z3 de (12, 9, 8, 21, 0, 0), dos bloques chicos con (R3′) dentro
      y un contraejemplo del Lema C2 con n = 6.
  python3 cono_ejemplos.py familia
      Los testigos de F_m de la §3.4: región, (d), carga y la cota (*), con las cotas por
      ancho 1, m + 2, 3m + 1 y 3m + 3. También el vector de eje1.
"""
import sys
import time
from itertools import product
from math import comb

import nucleo as nu

CERO, A_, W_, WA, DW = nu.CERO, nu.A_, nu.W_, nu.WA, nu.DW
NOM = {'0': CERO, 'a': A_, 'w': W_, 'wa': WA, '2w': DW}


def encaja(n, m, j, col, der):
    """(R1) con la columna derecha y pureza relajada de col. der es None si col es la última."""
    return nu.encaja(n, m, j, col, der)


def de_columnas(cols):
    """cols: lista de columnas, cada una de arriba abajo. Devuelve filas[i][j]."""
    m = len(cols[0])
    return [[cols[j][i] for j in range(len(cols))] for i in range(m)]


def cuentas(filas):
    t = [d for f in filas for d in f]
    d2, dc, da, dw = t.count(DW), t.count(WA), t.count(A_), t.count(W_)
    H3, C, H, V = d2, dc, dw - d2 - dc, da - dc
    return H3, C, H, V, 3 * H3 + 4 * C + 2 * H + 2 * V


def es_corte(n, m, j, col):
    """La columna j no pide nada a la siguiente: encaja con toda columna de j + 1."""
    if j == n - 1:
        return encaja(n, m, j, col, None)
    return all(encaja(n, m, j, col, der) for der in nu.columnas(n, m, j + 1))


def u7_columnas(n, m):
    """Patrón de período 4 del Lema U7 con m = 2, filas nulas arriba, última columna nula."""
    per = [(WA, W_), (DW, DW), (W_, W_), (CERO, DW)]
    cols = []
    for j in range(n):
        a, b = per[j % 4]
        cols.append((CERO,) * (m - 2) + (a, b))
    cols[n - 1] = (CERO,) * m
    return cols


def modo_u7():
    print('Lema U7: patrón de período 4, con m - 2 filas nulas arriba.', flush=True)
    for m in (2, 3, 4):
        for n in (8, 12, 16, 20):
            cols = u7_columnas(n, m)
            filas = de_columnas(cols)
            S, K = nu.verifica(n, m, filas)
            cortes = [j for j in range(n) if es_corte(n, m, j, cols[j])]
            H3, C, H, V, carga = cuentas(filas)
            print(f'  n={n} m={m}: verifica aprueba; columnas de corte {cortes}; '
                  f'(H3, C, H, V) = ({H3}, {C}, {H}, {V}); carga {carga}, nm = {n * m}', flush=True)
    print('Proposición U8: el bloque (2w,2w), (w,w), (0,2w), (0,w) en posición genérica.', flush=True)
    bloque = [(DW, DW), (W_, W_), (CERO, DW), (CERO, W_)]
    n = 10
    cols = bloque + [(CERO, CERO)] * (n - 4)
    filas = de_columnas(cols)
    nu.verifica(n, 2, filas)
    cortes = [j for j in range(4) if es_corte(n, 2, j, cols[j])]
    print(f'  n={n}: verifica aprueba la cuadrícula del bloque y seis columnas nulas; '
          f'columnas de corte del bloque: {cortes}; cuentas {cuentas(de_columnas(bloque))[:4]}', flush=True)
    fin = bloque + [(CERO, CERO)]
    nu.verifica(5, 2, de_columnas(fin))
    print('  el final de ancho 5 con n = 5: verifica lo aprueba', flush=True)
    print('Observación de la §2.7: la unidad T1 con filas (w, 0, a) y (2w, w, 0).', flush=True)
    t1 = [(W_, DW), (CERO, W_), (A_, CERO)]
    for reps, extra in ((1, 1), (2, 0), (3, 0)):
        cols = t1 * reps + [(CERO, CERO)] * extra
        n = len(cols)
        filas = de_columnas(cols)
        nu.verifica(n, 2, filas)
        H3, C, H, V, carga = cuentas(filas)
        print(f'  {reps} unidades T1 y {extra} columna nula, n = {n}: verifica aprueba; '
              f'(H3, C, H, V) = ({H3}, {C}, {H}, {V}); carga {carga}, nm = {n * 2}', flush=True)


# ------------------------------------------------------------------ bloques

def bloques(m, kmax=4):
    """Para cada ancho k <= kmax: máximo de (d) = 2 #2w + #w y de #2w en un bloque genérico
    relajado. Un bloque son columnas válidas en posición genérica. Cada una encaja con la
    siguiente. La última es de corte. Devuelve también los contenidos si m = 2."""
    ng = 4 * m + 30
    cols = nu.columnas(ng, m, 1)          # posición genérica
    assert cols == nu.columnas(ng, m, 2)
    dval = [2 * c.count(DW) + c.count(W_) for c in cols]
    d2 = [c.count(DW) for c in cols]
    cortes = [k for k, c in enumerate(cols) if all(encaja(ng, m, 1, c, d) for d in cols)]
    sig = [[k2 for k2, d in enumerate(cols) if encaja(ng, m, 1, c, d)] for c in cols]
    NEG = -10 ** 9
    mejor_d = [dval[k] if k in set(cortes) else NEG for k in range(len(cols))]
    mejor_2 = [d2[k] if k in set(cortes) else NEG for k in range(len(cols))]
    res = [(1, max(mejor_d), max(mejor_2))]
    conts = None
    if m == 2:
        conts = {1: {nu_cont([cols[k]]) for k in cortes}}
        bloques_k = {1: [[k] for k in cortes]}
    for k in range(2, kmax + 1):
        nd = [NEG] * len(cols)
        n2 = [NEG] * len(cols)
        for a in range(len(cols)):
            if sig[a]:
                bd = max(mejor_d[b] for b in sig[a])
                b2 = max(mejor_2[b] for b in sig[a])
                if bd > NEG:
                    nd[a] = dval[a] + bd
                if b2 > NEG:
                    n2[a] = d2[a] + b2
        mejor_d, mejor_2 = nd, n2
        res.append((k, max(mejor_d), max(mejor_2)))
        if m == 2:
            nuevos = []
            for bl in bloques_k[k - 1]:
                for a in range(len(cols)):
                    if bl[0] in sig[a]:
                        nuevos.append([a] + bl)
            bloques_k[k] = nuevos
            conts[k] = {nu_cont([cols[x] for x in bl]) for bl in nuevos}
    return res, conts, len(cols), len(cortes)


def nu_cont(cols):
    d2 = sum(c.count(DW) for c in cols)
    dc = sum(c.count(WA) for c in cols)
    da = sum(c.count(A_) for c in cols)
    dw = sum(c.count(W_) for c in cols)
    return (d2, dc, da - dc, dw - d2 - dc)


def cota_ancho(m, k):
    return {1: 1, 2: m + 2, 3: 3 * m + 1, 4: 3 * m + 3}[k]


def modo_bloques(mmax):
    for m in range(2, mmax + 1):
        t0 = time.time()
        res, conts, nc, ncor = bloques(m)
        ok = all(dm == cota_ancho(m, k) for k, dm, _ in res)
        txt = '; '.join(f'ancho {k}: (d) máx {dm}, #2w máx {x2}' for k, dm, x2 in res)
        print(f'm={m}: {nc} columnas genéricas, {ncor} de corte; {txt}; '
              f'igual a 1, m + 2, 3m + 1, 3m + 3: {ok} ({time.time() - t0:.1f} s)', flush=True)
        if m == 2:
            # sumas de bloques de ancho <= 3 con ancho total 4
            from itertools import product as prod
            sumas = set()
            for partes in ((1, 3), (3, 1), (2, 2), (1, 1, 2), (1, 2, 1), (2, 1, 1), (1, 1, 1, 1)):
                for elec in prod(*[sorted(conts[p]) for p in partes]):
                    sumas.add(tuple(sum(x[i] for x in elec) for i in range(4)))
            print(f'  m=2: contenidos de bloques de ancho 4: {len(conts[4])}; '
                  f'(3, 0, 0, 0) entre ellos: {(3, 0, 0, 0) in conts[4]}; '
                  f'como suma de bloques de ancho <= 3: {(3, 0, 0, 0) in sumas}; '
                  f'máximo de dH3 en esas sumas: {max(s[0] for s in sumas)}', flush=True)


# ------------------------------------------------------------------ familia F_m

def modo_familia():
    h3 = nu.h3max_dp
    for v in ((13, 9, 23, 9, 0, 0), (30, 20, 128, 51, 0, 0), (13, 8, 22, 9, 0, 0)):
        n, m, H3, C, H, V = v
        dd = 3 * H3 + C + H
        carga = 3 * H3 + 4 * C + 2 * H + 2 * V
        hm = h3(n, m, C, V)
        print(f'{v}: en mi región: {nu.en_region(v, h3)}; h3max = {hm}; (d) = {dd}, '
              f'C(n,2) = {comb(n, 2)}; carga = {carga}, n(m - 1) = {n * (m - 1)}, nm = {n * m}; '
              f'n >= m + 3: {n >= m + 3}; Lema 6: {nu.lema6(v)}', flush=True)
        if dd == comb(n, 2) and V == 0 and carga > n * (m - 1) and n >= m + 3:
            umb = [comb(n, 2) - comb(n - k, 2) for k in range(1, 5)]
            cot = [cota_ancho(m, k) for k in range(1, 5)]
            print(f'  en F_{m}. (*) pide (d) del bloque < {umb}, con k = 1 a 4. '
                  f'Las cotas por ancho dan {cot}: (*) vale: {all(c < u for c, u in zip(cot, umb))}', flush=True)
    # (*) con las cotas por ancho, para todo n >= m + 3: control finito de la cuenta
    malos = [(m, n, k) for m in range(2, 200) for n in range(m + 3, m + 60) for k in range(1, 5)
             if not cota_ancho(m, k) < comb(n, 2) - comb(n - k, 2)]
    print(f'(*) con las cotas por ancho, 2 <= m < 200 y m + 3 <= n < m + 60: fallas {malos[:5]}', flush=True)
    malos3 = [(m, n, k) for m in range(2, 200) for n in range(m + 3, m + 60) for k in range(1, 5)
              if not 3 * m + 3 < comb(n, 2) - comb(n - k, 2)]
    print(f'(*) con la cota única 3m + 3 de B3: {len(malos3)} fallas; primeras {malos3[:6]}', flush=True)


# ------------------------------------------------------------------ extra

# Cuadrícula de (12, 9, 8, 21, 0, 0) que da z3 (cuadricula_pb.py relajado_q). Es un dato, no código.
Z3_12_9 = """
a 0 wa a wa a wa a wa a wa a
0 0 w 0 w 0 w 0 w 0 w 0
a a wa a wa a wa a w 0 wa a
0 0 w 0 w 0 w 0 wa a w 0
w 0 wa a wa a wa a w 0 wa a
wa a w 0 w 0 w 0 wa a w 0
w 0 w 0 w 0 wa a w 0 wa a
wa 2w w 0 wa 2w w 0 wa 2w w 0
w 2w w 2w w 2w w 2w w 2w w 0
"""


def modo_extra():
    filas = [[NOM[t] for t in l.split()] for l in Z3_12_9.strip().splitlines()]
    n, m = len(filas[0]), len(filas)
    nu.verifica(n, m, filas)
    cols = [tuple(filas[i][j] for i in range(m)) for j in range(n)]
    cortes = [j for j in range(n) if es_corte(n, m, j, cols[j])]
    patron = [(WA, W_), (DW, DW), (W_, W_), (CERO, DW)]
    sigue = all((filas[7][j], filas[8][j]) == patron[j % 4] for j in range(n - 1))
    print(f'z3, (12, 9, 8, 21, 0, 0): verifica aprueba; cuentas {cuentas(filas)[:4]}; '
          f'columnas de corte {cortes}; filas 7 y 8 siguen el patrón de U7: {sigue}', flush=True)
    print('Bloques genéricos chicos con (R3′) dentro, m = 2, n = 10, seguidos de columnas nulas.', flush=True)
    for bl in ([(W_, W_), (CERO, W_)], [(W_, W_), (CERO, DW), (CERO, W_)]):
        n = 10
        cols = bl + [(CERO, CERO)] * (n - len(bl))
        nu.verifica(n, 2, de_columnas(cols))
        k = len(bl)
        corte = [j for j in range(k) if es_corte(n, 2, j, cols[j])]
        # una w de abajo con vecina derecha distinta de 0 no es pura por (R3); usa (R3′)
        r3p = [j for j in range(n - 2) if cols[j][1] == W_ and cols[j + 1][1] != CERO]
        print(f'  ancho {k}: verifica aprueba; columnas de corte del bloque {corte}; '
              f'w de abajo pura solo por (R3′): columnas {r3p}', flush=True)
    # C2 con n = 6: Q con 4 rectas de tres puntos (cuadrilátero completo), L3 = 4.
    d = 3
    grado = [(x, y, d - x - y) for x in range(d + 1) for y in range(d + 1 - x)]
    S1, S2 = set(), {0}
    K1, K2 = {0, 1, 2, 3}, {1, 2, 3}
    u1 = {j: (j, d - j, 0) for j in range(d + 1)}
    u2 = {j: (j, 0, d - j) for j in range(d + 1)}
    fijo_fuera = {u1[j] for j in S1} | {u2[j] for j in S2}
    fijo_dentro = {u1[j] for j in K1} | {u2[j] for j in K2}
    assert not fijo_fuera & fijo_dentro
    libres = [x for x in grado if x not in fijo_fuera and x not in fijo_dentro]
    L3 = 4
    hay = []
    for r in range(len(libres) + 1):
        for borr in __import__('itertools').combinations(libres, r):
            fuera = fijo_fuera | set(borr)
            if len(fuera) != L3:
                continue
            puro = all(any(s not in fuera for s in ((x + 1, y, z), (x, y + 1, z), (x, y, z + 1)))
                       for x in range(d) for y in range(d - x) for z in [d - 1 - x - y])
            if puro:
                hay.append(sorted(fuera))
    print(f'C2 con n = 6, L3 = 4, S1 = [], S2 = [0], K1 = [0..3], K2 = [1..3]: '
          f'monomios libres {libres}; ideales puros con la serie y el patrón: {len(hay)}', flush=True)


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'extra':
        modo_extra()
        raise SystemExit
    if modo == 'u7':
        modo_u7()
    elif modo == 'bloques':
        modo_bloques(int(sys.argv[2]))
    elif modo == 'familia':
        modo_familia()
    else:
        raise SystemExit(__doc__)
