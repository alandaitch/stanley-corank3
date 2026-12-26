"""Teorema de la franja (FRANJA.md §2), implementado desde el texto.

La elección sigue los casos A, B1 y B2 de la prueba, con la variante de B1 para m = 5.
Un control aparte revisa (B1) a (B6) de TEOREMA_R_SAT_BANDAS §1.
Las cuadrículas usan los bloques de TEOREMA_R_SAT §2, el orden de su §4
y las bandas de TEOREMA_R_SAT_BANDAS §2 (modo 1 en los pares p-1-k..p-2, cadena es en p-1).

Modos:
  aritmetica nmin nmax mmin [mmax]   elección y (B1)-(B6) en todo vector del rango
  cuadriculas nmin nmax mmin [mmax]  además construye y verifica cada cuadrícula
Sin mmax, m llega a 2n+1. Solo m impar.
"""
import sys
import time

from verificador import Z, A, A2, W, WA, verificar


def cdiv(x, d):
    """Techo de x/d con d > 0."""
    return -((-x) // d)


def eleccion(n, m, H, C, V, V3):
    """Elección de la §2. Devuelve (caso, k, bloques)."""
    p, mu = (n - 1) // 2, (m - 1) // 2
    de = p * mu + 1 - C
    k0 = max(0, -de)
    Y = 3 * V3 + 2 * V + 4 - m - 6 * de
    bl = dict(G=0, kT=0, k6=0, k5=0, k4=0, k2=0, k0=0)
    if V3 >= 2 * (de + k0):
        k = max(k0, cdiv(Y, 2))
        bl['kT'] = de + k
        return 'A', k, bl
    k = 0
    if V == 0 and V3 % 2 == 1:
        kT = (V3 - 1) // 2
        bl['kT'] = kT
        if m >= 7:
            bl['k0'] = de - kT
            return 'B1', k, bl
        bl['k2'] = 1
        bl['k0'] = de - kT - 1
        return 'B1m5', k, bl
    kT = V3 // 2
    k5 = V3 - 2 * kT
    vmax = V + 1 - k5
    vF = min(vmax, mu - 1)
    baja = vmax - vF
    bl['kT'], bl['k5'] = kT, k5
    bl['k4'], bl['k2'] = baja // 2, baja % 2
    bl['k0'] = de - kT - k5 - bl['k4'] - bl['k2']
    return 'B2', k, bl


def control_bandas(n, m, H, C, V, V3, k, bl):
    """(B1)-(B6) de TEOREMA_R_SAT_BANDAS §1 y el rango de k. Devuelve las fallas y (cF, vF)."""
    p, mu = (n - 1) // 2, (m - 1) // 2
    de = p * mu + 1 - C
    G, kT, k6, k5, k4, k2, k0 = (bl[x] for x in ('G', 'kT', 'k6', 'k5', 'k4', 'k2', 'k0'))
    f = []
    if min(G, kT, k6, k5, k4, k2, k0) < 0:
        f.append('negativo')
    if kT + k6 + k5 + k4 + k2 + k0 != de + k:
        f.append('suma')
    if p - de - k - G - H < 0:
        f.append('B1')
    cF = V3 - G - 2 * kT - 2 * k6 - k5
    if cF < 0:
        f.append('B2')
    vF = V + 2 * k + 1 + G - k5 - 2 * k4 - k2
    if vF < 0:
        f.append('B3')
    if 3 * cF + 2 * vF > m - 2:
        f.append('B4')
    phi = 1 if cF + vF >= 1 else 0
    if G > H + k6 + k5 + k4 + k2 + phi:
        f.append('B5')
    if kT >= 1 and phi == 0:
        f.append('B5phi')
    if k6 > p - de - k - (1 if G >= 1 else 0):
        f.append('B6')
    if not (max(0, -de) <= k <= p - 1):
        f.append('rango k')
    if k >= 1 and m < 7:
        f.append('bandas con m<7')
    if k == 0 and de < 0:
        f.append('R-sat con delta<0')
    return f, cF, vF


def vectores(n, m):
    """Vectores de la franja con H <= p - delta, V3 >= 1 y (N1)-(N4) (parte mu <= n).

    Devuelve tuplas (H, C, V, V3, n4b), con n4b = True si cumple también
    la segunda parte de (N4): delta <= 0 pide mu <= n - 1.
    """
    p, mu = (n - 1) // 2, (m - 1) // 2
    if mu > n:
        return
    dmin = cdiv(3 - mu, 2)
    for de in range(dmin, p + 1):
        C = p * mu + 1 - de
        hmax = min(p - de, p - 2 + 2 * de)
        tope = mu - 2 + 2 * de
        n4b = not (de <= 0 and mu > n - 1)
        for H in range(0, hmax + 1):
            holg = n * m - 4 * C - 2 * H
            for V3 in range(1, tope + 1):
                vmax = min(tope - V3, (holg - 3 * V3) // 2)
                for V in range(0, vmax + 1):
                    yield (H, C, V, V3, n4b)


ORDEN = ('D0', 'Z0', 'H', 'D5', 'D4', 'D2', 'DT')


def columnas_bloque(tipo, m):
    mu = (m - 1) // 2
    T3, VZ, Z3 = [A2, A, Z], [A, Z, Z], [Z, Z, Z]
    if tipo == 'Z0':
        return [Z] + [WA, W] * mu, [Z] + [A, Z] * mu
    if tipo == 'H':
        return [W] + [WA, W] * mu, [Z] + [A, Z] * mu
    zl, zr = {'DT': (T3, T3), 'D5': (T3, VZ), 'D4': (VZ, VZ),
              'D2': (VZ, Z3), 'D0': (Z3, Z3)}[tipo]
    return zl + [WA, W] * (mu - 1), zr + [A, Z] * (mu - 1)


def cuadricula(n, m, H, k, bl, cF, vF):
    """Cuadrícula de R-sat con k bandas, con el orden de TEOREMA_R_SAT §4 (G = k6 = 0)."""
    p = (n - 1) // 2
    de_k = sum(bl[x] for x in ('kT', 'k6', 'k5', 'k4', 'k2', 'k0'))
    Zc = p - de_k - bl['G'] - H
    cant = {'D0': bl['k0'], 'Z0': Zc, 'H': H, 'D5': bl['k5'], 'D4': bl['k4'],
            'D2': bl['k2'], 'DT': bl['kT']}
    orden = [t for t in ORDEN for _ in range(cant[t])]
    assert len(orden) == p
    cols = []
    for t in orden:
        L, R = columnas_bloque(t, m)
        cols += [list(L), list(R)]
    libre = [A2, A, Z] * cF + [A, Z] * vF
    assert len(libre) <= m - 2
    libre += [Z] * (m - 2 - len(libre)) + [A, Z]
    cols.append(libre)
    assert len(cols) == n
    for j in range(p - 1 - k, p):
        R = cols[2 * j + 1]
        assert R[m - 2] == A and R[m - 1] == Z
        R[m - 2], R[m - 1] = WA, W
    U = set(range(n - 3 - 2 * k, n - 2))
    return cols, U, orden


def recorrer(nmin, nmax, mmin, mmax, construir):
    t0 = time.time()
    tot = 0
    fallas = 0
    hist_k = {}
    casos = {}
    sin_n4b = 0
    kmax = (0, None)
    for n in range(nmin, nmax + 1, 2):
        p = (n - 1) // 2
        cuenta_n = 0
        fallas_n = 0
        for m in range(max(mmin, 5) | 1, min(mmax if mmax else 2 * n + 1, 2 * n + 1) + 1, 2):
            for (H, C, V, V3, n4b) in vectores(n, m):
                tot += 1
                cuenta_n += 1
                if not n4b:
                    sin_n4b += 1
                caso, k, bl = eleccion(n, m, H, C, V, V3)
                f, cF, vF = control_bandas(n, m, H, C, V, V3, k, bl)
                casos[caso] = casos.get(caso, 0) + 1
                hist_k[k] = hist_k.get(k, 0) + 1
                if k > kmax[0]:
                    kmax = (k, (n, m, H, C, V, V3))
                if not f and construir:
                    cols, U, orden = cuadricula(n, m, H, k, bl, cF, vF)
                    fv, usadas = verificar(cols, n, m, U, cuenta=(H, C, V, V3))
                    if fv:
                        f = ['cuadricula'] + [str(x) for x in fv[:3]]
                    elif not usadas <= U or (k == 0 and usadas != {n - 3}):
                        f = ['unidades', str(sorted(usadas))]
                if f:
                    fallas += 1
                    fallas_n += 1
                    if fallas <= 30:
                        print('FALLA', (n, m, H, C, V, V3), caso, k, bl, f, flush=True)
        print(f"n={n} vectores={cuenta_n} fallas={fallas_n} t={time.time() - t0:.0f}s", flush=True)
    print('total vectores', tot, 'fallas', fallas)
    print('vectores con delta <= 0 y mu = n (fuera de la segunda parte de N4):', sin_n4b)
    print('casos', dict(sorted(casos.items())))
    print('histograma de k', dict(sorted(hist_k.items())))
    print('k = 0:', hist_k.get(0, 0), ' k >= 1:', tot - hist_k.get(0, 0))
    print('mayor k', kmax)


if __name__ == '__main__':
    modo = sys.argv[1]
    nmin, nmax, mmin = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    mmax = int(sys.argv[5]) if len(sys.argv) > 5 else None
    recorrer(nmin, nmax, mmin, mmax, modo == 'cuadriculas')
