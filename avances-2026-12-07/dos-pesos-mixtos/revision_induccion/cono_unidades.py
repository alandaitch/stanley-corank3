"""Ronda 7: la línea A de CONO.md con código propio de la revisión.

Usa solo nucleo.py: reglas (R1) a (R5), (R3') y alturas. No usa el código de cono/ ni de segmentos/.
La clase estándar no usa (R3'). La clase relajada hace pura toda w de abajo con j <= n - 3.

Modos:
  python3 cono_unidades.py local mmax
      Lemas U1 a U4 en todo par de columnas, en posición genérica y cerca del borde.
      Cuenta los pares relajados con w abajo y columna siguiente pesada (§2.4).
  python3 cono_unidades.py contenidos mmax
      Teorema U6: contenidos de N, P y T por enumeración de columnas, contra la fórmula.
      Repite la enumeración con la unidad al final de la cuadrícula.
  python3 cono_unidades.py estandar mmax
      Cobertura del cono por la clase estándar (§2.6), con una programación dinámica
      propia por columnas. No usa el Teorema U5.
"""
import sys
import time
from math import comb

import nucleo as nu

CERO, A_, W_, WA, DW = nu.CERO, nu.A_, nu.W_, nu.WA, nu.DW
LIVIANAS = (CERO, A_)


def encaja(n, m, j, col, der, relajada):
    """(R1) con la columna derecha y pureza de col. der es None si col es la última."""
    for i in range(m):
        if der is not None and not nu.r1(col[i], der[i]):
            return False
        aba = col[i + 1] if i + 1 < m else None
        if not nu.pura(n, m, j, i, col[i], None if der is None else der[i], aba, relajada):
            return False
    return True


def liviana(col):
    return all(d in LIVIANAS for d in col)


def contenido(cols):
    """(dH3, dC, dV, dH) de un trozo: (#2w, #(w+a), #a - #(w+a), #w - #2w - #(w+a))."""
    d2 = sum(c.count(DW) for c in cols)
    dc = sum(c.count(WA) for c in cols)
    da = sum(c.count(A_) for c in cols)
    dw = sum(c.count(W_) for c in cols)
    return (d2, dc, da - dc, dw - d2 - dc)


# ------------------------------------------------------------------ U1 a U4

def modo_local(mmax):
    for m in range(2, mmax + 1):
        t0 = time.time()
        ng = 4 * m + 20
        fallas = []
        # posición genérica: j = 0 en una cuadrícula ancha
        c0 = nu.columnas(ng, m, 0)
        c1 = nu.columnas(ng, m, 1)
        for c in c0:
            # U1: pesadas y 2w forman un sufijo
            pes = [d != CERO and d != A_ for d in c]
            dos = [d == DW for d in c]
            for i in range(m - 1):
                if pes[i] and not pes[i + 1]:
                    fallas.append(('U1 pesada', c))
                if dos[i] and not dos[i + 1]:
                    fallas.append(('U1 2w', c))
        pares = 0
        for c in c0:
            ab = c[m - 1]
            if liviana(c):
                # U2: la pureza no depende de la columna derecha
                propia = all(c[i] != A_ or c[i + 1] == CERO for i in range(m - 1))
                for rel in (False, True):
                    vals = {encaja(ng, m, 0, c, d, rel) for d in c1}
                    if vals != {propia}:
                        fallas.append(('U2', c, rel))
            for d in c1:
                for rel in (False, True):
                    if not encaja(ng, m, 0, c, d, rel):
                        continue
                    if ab == DW and d[m - 1] != W_:
                        fallas.append(('U3', c, d, rel))
                    if not rel and ab == W_ and not liviana(d):
                        fallas.append(('U4', c, d))
                    if rel and ab == W_ and not liviana(d):
                        pares += 1
        # cerca del borde: n = 6 y 7, columnas n - 3 y n - 2
        borde = 0
        for n in (6, 7):
            for j in (n - 4, n - 3, n - 2):
                ca = nu.columnas(n, m, j)
                cb = nu.columnas(n, m, j + 1)
                for c in ca:
                    ab = c[m - 1]
                    for d in cb:
                        for rel in (False, True):
                            if not encaja(n, m, j, c, d, rel):
                                continue
                            borde += 1
                            if ab == DW and d[m - 1] != W_:
                                fallas.append(('U3 borde', n, j, c, d, rel))
                            if not rel and ab == W_ and not liviana(d):
                                fallas.append(('U4 borde', n, j, c, d))
        print(f'm={m}: {len(c0)} columnas genéricas; U1 a U4: {len(fallas)} fallas; '
              f'{pares} pares relajados con w abajo y columna siguiente pesada; '
              f'{borde} pares válidos cerca del borde ({time.time() - t0:.1f} s)', flush=True)
        for f in fallas[:5]:
            print('  falla:', f, flush=True)


# ------------------------------------------------------------------ U6

def formula(m):
    """Conjuntos de contenidos de N, P y T según el Teorema U6 de CONO.md."""
    N = {(0, 0, al, 0) for al in range(m // 2 + 1)}
    P = set()
    for h in range(1, m + 1):
        for c in range(0, h // 2 + 1):
            A = -1
            if c <= (h - 1) // 2:
                A = max(A, m - h)
            if c >= 1:
                A = max(A, 2 * ((m - h) // 2))
            assert A >= 0
            P |= {(0, c, al, h - 2 * c) for al in range(A + 1)}
    T = set()
    for d in range(1, m + 1):
        for h in range(d, m + 1):          # T2
            L = h - d
            for c in range(0, (L + 1) // 2 + 1):
                A = -1
                if c <= L // 2:
                    A = max(A, (m - d) // 2 + (m - h) // 2 + (m - h + 1) // 2)
                if c >= 1:
                    A = max(A, (m - d) // 2 + 2 * ((m - h) // 2))
                assert A >= 0
                T |= {(d, c, al, h - d - 2 * c) for al in range(A + 1)}
        for h in range(d + 1, m + 1):      # T1
            L = h - d
            for c in range(0, L // 2 + 1):
                A = -1
                if c <= (L - 1) // 2:
                    A = max(A, (m - h) // 2 + (m - h + 1) // 2 + (m - d + 1) // 2)
                if c >= 1:
                    A = max(A, 2 * ((m - h) // 2) + (m - d + 1) // 2)
                assert A >= 0
                T |= {(d, c, al, h - d - 2 * c) for al in range(A + 1)}
    return N, P, T


def unidades(n, m, j0):
    """Contenidos de N, P y T en la clase estándar, con la unidad desde la columna j0.
    La última columna de la unidad es liviana y no mira a la derecha."""
    cols = {j: nu.columnas(n, m, j) for j in range(j0, min(j0 + 3, n))}
    N, P, T = set(), set(), set()
    if j0 in cols:
        for c in cols[j0]:
            if liviana(c) and encaja(n, m, j0, c, None, False):
                N.add(contenido([c]))
    if j0 + 1 in cols:
        liv1 = [c for c in cols[j0 + 1] if liviana(c) and encaja(n, m, j0 + 1, c, None, False)]
        for c in cols[j0]:
            if c[m - 1] != W_:
                continue
            for d in liv1:
                if encaja(n, m, j0, c, d, False):
                    P.add(contenido([c, d]))
    if j0 + 2 in cols:
        liv2 = [c for c in cols[j0 + 2] if liviana(c) and encaja(n, m, j0 + 2, c, None, False)]
        medio = [c for c in cols[j0 + 1] if c[m - 1] == W_]
        for c in cols[j0]:
            if c[m - 1] != DW:
                continue
            for d in medio:
                if not encaja(n, m, j0, c, d, False):
                    continue
                for e in liv2:
                    if encaja(n, m, j0 + 1, d, e, False):
                        T.add(contenido([c, d, e]))
    return N, P, T


def modo_contenidos(mmax):
    for m in range(1, mmax + 1):
        t0 = time.time()
        fN, fP, fT = formula(m)
        ng = 4 * m + 20
        gN, gP, gT = unidades(ng, m, 0)
        ok = (gN == fN, gP == fP, gT == fT)
        print(f'm={m}: genérica: N {len(gN)}, P {len(gP)}, T {len(gT)} contenidos; '
              f'fórmula: N {len(fN)}, P {len(fP)}, T {len(fT)}; iguales: {ok}', flush=True)
        if not all(ok):
            for nom, g, f in (('N', gN, fN), ('P', gP, fP), ('T', gT, fT)):
                if g != f:
                    print(f'  {nom}: solo enumeración {sorted(g - f)[:8]}; solo fórmula {sorted(f - g)[:8]}')
        # unidades que terminan en n - 1, n - 2 y n - 3, con n = 9 y n = 10
        for n in (9, 10):
            res = []
            for fin in (n - 1, n - 2, n - 3):
                eN, eP, eT = set(), set(), set()
                N1, _, _ = unidades(n, m, fin)
                _, P1, _ = unidades(n, m, fin - 1)
                _, _, T1 = unidades(n, m, fin - 2)
                res.append((N1 == gN, P1 == gP, T1 == gT))
            print(f'  n={n}: unidad que termina en n-1, n-2 y n-3 igual a la genérica: {res}', flush=True)
        print(f'  ({time.time() - t0:.1f} s)', flush=True)


# ------------------------------------------------------------------ cobertura estándar

def vectores_estandar(n, m):
    """Vectores (n, m, H3, C, H, V) con cuadrícula estándar: programación dinámica de
    derecha a izquierda. Estado: (columna, #2w, #(w+a), #a) -> bits de #w."""
    cols = [nu.columnas(n, m, j) for j in range(n)]
    datos = [[(c.count(DW), c.count(WA), c.count(A_), c.count(W_)) for c in cols[j]] for j in range(n)]
    est = {}
    for k, c in enumerate(cols[n - 1]):
        if encaja(n, m, n - 1, c, None, False):
            d2, dc, da, dw = datos[n - 1][k]
            clave = (k, d2, dc, da)
            est[clave] = est.get(clave, 0) | (1 << dw)
    for j in range(n - 2, -1, -1):
        compat = {}
        nuevo = {}
        for (kd, s2, sc, sa), bits in est.items():
            if kd not in compat:
                der = cols[j + 1][kd]
                compat[kd] = [k for k, c in enumerate(cols[j]) if encaja(n, m, j, c, der, False)]
            for k in compat[kd]:
                d2, dc, da, dw = datos[j][k]
                clave = (k, s2 + d2, sc + dc, sa + da)
                nuevo[clave] = nuevo.get(clave, 0) | (bits << dw)
        est = nuevo
    vec = set()
    for (k, s2, sc, sa), bits in est.items():
        x = 0
        while bits >> x:
            if (bits >> x) & 1:
                H, V = x - s2 - sc, sa - sc
                if s2 >= 1 and sc >= 1 and H >= 0 and V >= 0:
                    vec.add((n, m, s2, sc, H, V))
            x += 1
    return vec


def modo_estandar(mmax):
    h3 = nu.h3_por_tabla()
    for m in range(2, mmax + 1):
        t0 = time.time()
        tot = con = 0
        ejemplos = []
        for n in range(4, 2 * m + 4):
            reg = list(nu.region_iter(n, m, h3))
            est = vectores_estandar(n, m)
            sin = [v for v in reg if v not in est]
            tot += len(reg)
            con += len(reg) - len(sin)
            ejemplos += sin[:1]
            print(f'  m={m} n={n}: {len(reg)} vectores, {len(reg) - len(sin)} con cuadrícula estándar '
                  f'({time.time() - t0:.1f} s)', flush=True)
        print(f'm={m}: cono {tot} vectores, {con} con cuadrícula estándar, {tot - con} sin ella; '
              f'ejemplos sin ella: {ejemplos[:4]} ({time.time() - t0:.1f} s)', flush=True)


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'local':
        modo_local(int(sys.argv[2]))
    elif modo == 'contenidos':
        modo_contenidos(int(sys.argv[2]))
    elif modo == 'estandar':
        modo_estandar(int(sys.argv[2]))
    else:
        raise SystemExit(__doc__)
