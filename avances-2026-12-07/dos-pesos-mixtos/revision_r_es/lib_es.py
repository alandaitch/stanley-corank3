"""Biblioteca de la revisión de TEOREMA_R_ES.md (Teoremas R-es y R-ew).

Escrita desde el texto de la nota. No usa segmentos/reduccion_es.py.
Cajas negras: segmentos/p_mas.py (Teorema P+) y segmentos/par_constructivo.py (Teorema P).

Contenido:
- O(N, m, tau) y el empaque del Lema E, propios;
- el acceso de una columna libre, con y sin cadena es;
- las hipótesis R-es y R-ew: toda pareja (F, Z*) admitida;
- el resto: P+, P, el par a mano de n = 5 o solo cuadrados;
- el último par designado, la cadena es y el arreglo ew;
- el armado de la cuadrícula y un verificador propio de las reglas.

Códigos de celda: 0 = 0, 1 = a, 2 = 2a, 3 = w, 4 = w + a.
"""
import os
import sys
import random
from collections import Counter
from functools import lru_cache

AQUI = os.path.dirname(os.path.abspath(__file__))
SEG = os.path.join(os.path.dirname(AQUI), 'segmentos')
if SEG not in sys.path:
    sys.path.insert(0, SEG)
import ds_alineada  # noqa: E402  fija las rutas de los módulos del proyecto
import p_mas as PM  # noqa: E402
import par_constructivo as PC  # noqa: E402

INF = 10 ** 9


class Falla(Exception):
    """Una afirmación de la nota no se cumple en un caso."""


def exigir(cond, *dato):
    if not cond:
        raise Falla(dato)


# ---------------------------------------------------------------------------
# 1. Restos impares y empaque del Lema E
# ---------------------------------------------------------------------------

@lru_cache(maxsize=None)
def O(N, m, tau):
    """Menor cantidad de cajas con resto impar. Reparte tau treses en N cajas, a lo sumo m // 3 por caja."""
    M = m // 3
    if tau < 0 or tau > N * M:
        return INF
    # costo de una caja con t treses: 1 si m - 3t es impar
    mejor = [INF] * (tau + 1)
    mejor[0] = 0
    for _ in range(N):
        nuevo = [INF] * (tau + 1)
        for s in range(tau + 1):
            if mejor[s] >= INF:
                continue
            for t in range(0, min(M, tau - s) + 1):
                c = mejor[s] + (m - 3 * t) % 2
                if c < nuevo[s + t]:
                    nuevo[s + t] = c
        mejor = nuevo
    return mejor[tau]


def reparto_treses(N, m, tau, variante=0):
    """Un reparto de tau treses con O(N, m, tau) restos impares. Devuelve la lista t_i o None.

    variante 0: llena primero las cajas de la izquierda. variante 1: reparte lo más parejo posible.
    """
    M = m // 3
    objetivo = O(N, m, tau)
    if objetivo >= INF:
        return None
    # programación dinámica hacia atrás: factible[i][s] = menor costo de cajas i..N-1 con suma s
    fact = [[INF] * (tau + 1) for _ in range(N + 1)]
    fact[N][0] = 0
    for i in range(N - 1, -1, -1):
        for s in range(tau + 1):
            best = INF
            for t in range(0, min(M, s) + 1):
                c = fact[i + 1][s - t]
                if c < INF:
                    best = min(best, c + (m - 3 * t) % 2)
            fact[i][s] = best
    exigir(fact[0][tau] == objetivo, 'reparto de treses', N, m, tau)
    ts, resto, costo = [], tau, 0
    for i in range(N):
        cajas_rest = N - i
        if variante == 0:
            orden = range(min(M, resto), -1, -1)
        else:
            ideal = resto // cajas_rest
            orden = sorted(range(0, min(M, resto) + 1), key=lambda t: (abs(t - ideal), -t))
        for t in orden:
            c = (m - 3 * t) % 2
            if fact[i + 1][resto - t] < INF and costo + c + fact[i + 1][resto - t] == objetivo:
                ts.append(t)
                resto -= t
                costo += c
                break
        else:
            raise Falla('reparto sin salida', N, m, tau)
    exigir(resto == 0 and costo == objetivo, 'reparto final')
    return ts


def lema_E(N, m, alfa, beta, tau):
    """Criterio del Lema E: omega >= max(0, O - alfa)."""
    omega = N * m - alfa - 2 * beta - 3 * tau
    o = O(N, m, tau)
    return o < INF and omega >= max(0, o - alfa)


def empaque(N, m, alfa, beta, tau, variante=0):
    """Cajas (unos, doses, treses) por la prueba del Lema E. Devuelve None si el criterio falla.

    Paso 1: treses con O restos impares. Paso 2: un uno en min(alfa, O) cajas impares.
    Paso 3: doses en las partes pares. Paso 4: los unos restantes en el espacio libre.
    """
    if not lema_E(N, m, alfa, beta, tau):
        return None
    ts = reparto_treses(N, m, tau, variante)
    u = [0] * N
    impares = [i for i in range(N) if (m - 3 * ts[i]) % 2 == 1]
    for i in impares[:min(alfa, len(impares))]:
        u[i] = 1
    libre = [m - 3 * ts[i] - u[i] for i in range(N)]
    par_libre = [f - f % 2 for f in libre]
    exigir(sum(par_libre) == N * m - 3 * tau - len(impares), 'parte par libre')
    d, b = [0] * N, beta
    for i in range(N):
        d[i] = min(par_libre[i] // 2, b)
        b -= d[i]
    exigir(b == 0, 'doses sin lugar', N, m, alfa, beta, tau)
    a = alfa - sum(u)
    for i in range(N):
        q = min(m - 3 * ts[i] - u[i] - 2 * d[i], a)
        u[i] += q
        a -= q
    exigir(a == 0, 'unos sin lugar', N, m, alfa, beta, tau)
    cajas = list(zip(u, d, ts))
    for (uu, dd, tt) in cajas:
        exigir(uu + 2 * dd + 3 * tt <= m and min(uu, dd, tt) >= 0, 'caja excedida')
    exigir(sum(c[0] for c in cajas) == alfa and sum(c[1] for c in cajas) == beta
           and sum(c[2] for c in cajas) == tau, 'sumas del empaque')
    return cajas


# ---------------------------------------------------------------------------
# 2. Acceso de la columna libre
# ---------------------------------------------------------------------------

def acc_plano(c, v, z):
    """Acceso de TEOREMA_R, §1 (altura m, sin cadena)."""
    if v == 0 and z >= 1:
        return c
    if (v == 1 and z >= 2) or v >= 2:
        return c + 1
    return INF


def acc_es(c, v, z):
    """Acceso con la cadena es, fórmula de TEOREMA_R_ES.md, §1."""
    if v == 0 and z >= 1:
        return c
    if (v, z) in ((0, 0), (1, 1)):
        return INF
    return c + 1


def acc_columna(col):
    """Acceso por recorrido directo: menor b con la fila 3b nula; INF si no hay."""
    b = 0
    while 3 * b < len(col):
        if col[3 * b] == 0:
            return b
        b += 1
    return INF


# ---------------------------------------------------------------------------
# 3. Hipótesis R-es y R-ew
# ---------------------------------------------------------------------------

def holgura(n, m, H, C, V, V3):
    return n * m - 4 * C - 2 * H - 2 * V - 3 * V3


def designados(m, modo):
    """Últimos pares designados Z* = (s, h, nu) con x* >= 0 múltiplo de 3."""
    out = []
    for nu in (0, 2):
        for s in range(0, m // 2 + 1):
            for h in range(0, m - 2 * s - nu + 1):
                x = m - 2 * s - h - nu
                if x < 0 or x % 3:
                    continue
                if modo == 'es' and s < 1:
                    continue
                if modo == 'ew' and h < 1:
                    continue
                out.append((s, h, nu, x))
    return out


def columnas_libres(alto):
    return [(c, v, alto - 3 * c - 2 * v) for c in range(alto // 3 + 1) for v in range((alto - 3 * c) // 2 + 1)]


def candidatos(n, m, H, C, V, V3, modo, relajar=frozenset()):
    """Toda pareja (F, Z*) admitida por la hipótesis R-es (modo 'es') o R-ew (modo 'ew').

    relajar: conjunto de condiciones que se omiten, para medir su efecto ('P*C', 'P*5').
    """
    exigir(n % 2 == 1 and n >= 5, 'n impar >= 5')
    N = n - 1
    Np = N - 2
    D = holgura(n, m, H, C, V, V3)
    if modo == 'es':
        if C < 2:
            return []
        alto, extra, acceso = m - 2, 0, acc_es
    else:
        if C < 1 or H < 2:
            return []
        alto, extra, acceso = m, 2, acc_plano
    out = []
    for (c, v, z) in columnas_libres(alto):
        sobra = D + extra - z
        if sobra < 0:
            continue
        a = acceso(c, v, z)
        for (s, h, nu, x) in designados(m, modo):
            if modo == 'es':
                Cs, Hs, Vs = C - 1 - s, H - h, V + 1 - v - nu
            else:
                Cs, Hs, Vs = C - s, H - 1 - h, V - v - nu
            ts = V3 - c - 2 * x // 3
            if min(Cs, Hs, Vs, ts) < 0:
                continue
            if x // 3 > a:                                     # (F*)
                continue
            o = O(Np, m, ts)
            if o >= INF or sobra < max(0, o - 2 * Hs):          # (E*)
                continue
            if Hs == 0 and Vs == 0 and ts >= 1:                 # (P*)
                if Cs < 1 and 'P*C' not in relajar:
                    continue
                if n == 5 and (m - 2 * Cs) % 3 == 2 and 'P*5' not in relajar:
                    continue
            out.append(((c, v, z), (s, h, nu)))
    return out


# ---------------------------------------------------------------------------
# 4. Hipótesis R y R′, implementación propia (para cruzar con las cajas negras)
# ---------------------------------------------------------------------------

def hipotesis_R(n, m, H, C, V, V3):
    N = n - 1
    D = holgura(n, m, H, C, V, V3)
    for (c, v, z) in columnas_libres(m):
        if c > V3 or v > V:
            continue
        tau = V3 - c
        if acc_plano(c, v, z) < min(m // 3, tau):
            continue
        o = O(N, m, tau)
        if o < INF and D - z >= max(0, o - 2 * H):
            return True
    return False


def hipotesis_R_prima(n, m, H, C, V, V3):
    if m % 2 == 0:
        return False
    N = n - 1
    D = holgura(n, m, H, C, V, V3)
    for (c, v, z) in columnas_libres(m):
        if c > V3 or v > V:
            continue
        tau = V3 - c
        if tau > N:
            continue
        if D - z != max(0, N - tau - 2 * H):
            continue
        if acc_plano(c, v, z) >= min(1, tau):
            return True
    return False


# ---------------------------------------------------------------------------
# 5. El resto: N - 2 columnas
# ---------------------------------------------------------------------------

def par_dict(s, h, t, g, pal, L, R):
    """Un par: segmento (palabra de arriba abajo), t, g y contenidos (ct, v, z, ga) de L y R."""
    return dict(s=s, h=h, t=t, g=g, pal=list(pal), L=tuple(L), R=tuple(R))


def palabra_ds(s, h, t):
    return ['H'] * t + ['S'] * s + ['H'] * (h - t)


def desde_sol(sol):
    """Convierte la salida de p_mas o par_constructivo en una lista de pares."""
    pares = []
    for k in range(len(sol['s'])):
        s, h, t, g = sol['s'][k], sol['h'][k], sol['t'][k], sol['g'][k]
        L = (sol['ct'][2 * k], sol['v'][2 * k], sol['z'][2 * k], sol['ga'][2 * k])
        R = (sol['ct'][2 * k + 1], sol['v'][2 * k + 1], sol['z'][2 * k + 1], sol['ga'][2 * k + 1])
        pares.append(par_dict(s, h, t, g, palabra_ds(s, h, t), L, R))
    return pares


def perfil_pmas(cajas, C2, Vr, reparto='v primero'):
    """Puntos (k, h, v, x) desde las cajas (unos, doses, treses). Reparte los doses entre v y k."""
    pts, quedan_v = [], Vr
    if reparto == 'v primero':
        for (u, d, t) in cajas:
            vv = min(d, quedan_v)
            quedan_v -= vv
            pts.append((d - vv, u, vv, t))
    else:  # 'k primero'
        quedan_k = C2
        for (u, d, t) in cajas:
            kk = min(d, quedan_k)
            quedan_k -= kk
            pts.append((kk, u, d - kk, t))
    exigir(sum(p[0] for p in pts) == C2 and sum(p[2] for p in pts) == Vr, 'reparto de doses')
    return pts


N5_E2 = False      # control 10: con True, el par de n = 5 acepta E = 2 mod 3 (dos ceros por columna)


def par_a_mano_n5(m, Cs, ts):
    """Resto de n = 5 con H* = V* = 0 y tau* >= 1: un solo par (C*, 0, 0). TEOREMA_R_ES, §3, paso 1."""
    E = m - 2 * Cs
    exigir(E >= 0, 'n5: segmento excede')
    if E % 3 == 0:
        L, R = [E // 3, 0, 0, 0], [E // 3, 0, 0, 0]
    elif E % 3 == 1:
        L, R = [(E - 1) // 3, 0, 1, 0], [(E - 1) // 3, 0, 1, 0]
    elif N5_E2:
        L, R = [(E - 2) // 3, 0, 2, 0], [(E - 2) // 3, 0, 2, 0]
    else:
        raise Falla('n5: E = 2 mod 3, (P*) lo excluye', m, Cs)
    sobra = L[0] + R[0] - ts
    exigir(sobra >= 0, 'n5: faltan ternas', m, Cs, ts)
    for col in (L, R):
        q = min(col[0], sobra)
        col[0] -= q
        col[2] += 3 * q
        sobra -= q
    exigir(sobra == 0, 'n5: sobra')
    return [par_dict(Cs, 0, 0, 0, ['S'] * Cs, L, R)]


def solo_cuadrados(m, cajas):
    """H* = V* = tau* = 0: parejas por paridad de k_q; zonas de ceros."""
    ks = sorted((d for (u, d, t) in cajas), key=lambda k: (k % 2, k))
    pares = []
    for i in range(0, len(ks), 2):
        a, b = ks[i], ks[i + 1]
        exigir(a % 2 == b % 2, 'paridad de k')
        s = (a + b) // 2
        exigir(2 * s <= m, 'segmento excede')
        pares.append(par_dict(s, 0, 0, 0, ['S'] * s, (0, 0, m - 2 * s, 0), (0, 0, m - 2 * s, 0)))
    return pares


def construir_resto(Np, m, Hs, Cs, Vs, ts, variante=0, reparto='v primero'):
    """Devuelve (rama, lista de pares) del resto con N - 2 = Np columnas."""
    cajas = empaque(Np, m, 2 * Hs, 2 * Cs + Vs, ts, variante)
    exigir(cajas is not None, 'empaque del resto', Np, m, Hs, Cs, Vs, ts)
    if Hs + Vs >= 1:
        perfil = perfil_pmas(cajas, 2 * Cs, Vs, reparto)
        sol = PM.resolver(Np, m, perfil, verificar_celdas=False)
        return 'P+', desde_sol(sol)
    if ts >= 1:
        if Np == 2:
            return 'n5', par_a_mano_n5(m, Cs, ts)
        exigir(all(u == 0 for (u, d, t) in cajas), 'unos con H* = 0')
        perfil = [(d, t) for (u, d, t) in cajas]
        sol = PC.resolver_perfil(Np, m, perfil)
        exigir(sol is not None, 'Teorema P')
        return 'P', desde_sol(sol)
    return 'S', solo_cuadrados(m, cajas)


# ---------------------------------------------------------------------------
# 6. Armado de la cuadrícula
# ---------------------------------------------------------------------------

def zona(alto, ct, v, z, ga):
    col = [2, 1, 0] * ct + [1, 0] * v + [0] * z + ([2, 1, 0] if ga else [])
    exigir(len(col) == alto, 'altura de zona', alto, ct, v, z, ga)
    return col


def columnas_par(m, P):
    """Columnas L y R de un par. La zona de R puede invadir el frente (t o colgante): deben coincidir."""
    pal = P['pal']
    ell = sum(2 if e == 'S' else 1 for e in pal)
    exigir(ell <= m, 'segmento excede', ell, m)
    EL = m - ell
    ER = EL + P['t'] + 2 * P['g']
    exigir(P['L'][3] == 0, 'colgante en L')
    seg, frente = [], []
    for e in pal:
        if e == 'S':
            seg += [4, 3]
            frente += [1, 0]
        else:
            seg += [3]
            frente += [0]
    L = zona(EL, *P['L']) + seg
    zR = zona(ER, *P['R'])
    exigir(ER <= m, 'zona de R excede')
    for i in range(EL, ER):                    # filas compartidas por la zona de R y el frente
        exigir(zR[i] == frente[i - EL], 'zona de R y frente no coinciden', i)
    if P['t']:
        exigir(pal and pal[0] == 'H', 't = 1 sin H arriba')
    if P['g']:
        exigir(P['t'] == 0 and pal and pal[0] == 'S' and P['R'][3] == 1, 'colgante mal puesto')
    R = zR + frente[ER - EL:]
    exigir(len(L) == m and len(R) == m, 'largo de columna')
    return L, R


def armar(n, m, resto, Zs, F, modo, pal_Z=None):
    """Cuadrícula completa: resto, último par designado Z* = (s, h, nu) y columna libre F = (c, v, z).

    modo 'es': segmento H^h S^s, cadena en las filas m - 2 y m - 1.
    modo 'ew': segmento S^s H^h, arreglo en la celda (n - 2, m - 1).
    pal_Z: otra palabra para el segmento de Z* (control del Lema de orden).
    """
    s, h, nu = Zs
    x = m - 2 * s - h - nu
    exigir(x >= 0 and x % 3 == 0 and nu in (0, 2), 'Z* mal formado')
    if pal_Z is None:
        pal_Z = ['H'] * h + ['S'] * s if modo == 'es' else ['S'] * s + ['H'] * h
    exigir(sorted(pal_Z) == sorted(['H'] * h + ['S'] * s), 'palabra de Z*')
    contenido = (x // 3, nu // 2, 0, 0)
    Zpar = par_dict(s, h, 0, 0, pal_Z, contenido, contenido)
    cols = []
    for P in resto:
        cols += list(columnas_par(m, P))
    Lz, Rz = columnas_par(m, Zpar)
    c, v, z = F
    if modo == 'es':
        exigir(pal_Z[-1] == 'S', 'la cadena pide una S al final')
        exigir(Rz[m - 2] == 1 and Rz[m - 1] == 0, 'frente de la última S')
        Rz[m - 2], Rz[m - 1] = 4, 3
        libre = zona(m - 2, c, v, z, 0) + [1, 0]
    else:
        exigir(pal_Z[-1] == 'H', 'el arreglo pide una H al final')
        exigir(Rz[m - 1] == 0, 'frente de la última H')
        Rz[m - 1] = 3
        libre = zona(m, c, v, z, 0)
    cols += [Lz, Rz, libre]
    exigir(len(cols) == n, 'cantidad de columnas', len(cols), n)
    return cols


# ---------------------------------------------------------------------------
# 7. Verificador propio (SEGMENTOS.md, §1 y §3)
# ---------------------------------------------------------------------------

FORMA = {0: (0, 0), 1: (0, 1), 2: (0, 2), 3: (1, 0), 4: (1, 1)}


def no_positiva(al, be):
    """al * w + be * a <= 0 para todo w >= a > 0."""
    return al <= 0 and al + be <= 0


def verificar_propio(P, n, m, H, C, V, V3, unidad, contar=True):
    """Reglas para todo w >= a. Devuelve c' (ternas de la última columna). Lanza Falla si algo no vale.

    1. multiconjunto; 2. d <= b; 3. monotonías; 4. pureza (con la unidad en (n-3, m-1) si unidad);
    5. bordes: fila m-1 con rebajas <= w; columna n-1 con rebajas <= a, salvo 2a en las filas 3b, b < c'.
    contar = False omite el multiconjunto (solo para los controles de sensibilidad).
    """
    exigir(len(P) == n and all(len(col) == m for col in P), 'forma')
    cuenta = Counter(x for col in P for x in col)
    if contar:
        exigir(cuenta[4] == C and cuenta[3] == H + C and cuenta[2] == V3 and cuenta[1] == V + C + V3,
               'multiconjunto', dict(cuenta))
    for j in range(n):
        for i in range(m):
            d = FORMA[P[j][i]]
            b = (n - 1 - j, m - 1 - i)
            exigir(no_positiva(d[0] - b[0], d[1] - b[1]), 'cota d <= b', j, i)
            if j + 1 < n:
                r = FORMA[P[j + 1][i]]
                exigir(no_positiva(d[0] - r[0] - 1, d[1] - r[1]), 'monotonía horizontal', j, i)
            if i + 1 < m:
                u = FORMA[P[j][i + 1]]
                exigir(no_positiva(d[0] - u[0], d[1] - u[1] - 1), 'monotonía vertical', j, i)
            if i == m - 1:
                exigir(no_positiva(d[0] - 1, d[1]), 'borde: fila m - 1', j)
            if d == (0, 0) or d == b:
                continue
            ok = False
            if j + 1 < n and FORMA[P[j + 1][i]] == (d[0] - 1, d[1]):
                ok = True
            if i + 1 < m and FORMA[P[j][i + 1]] == (d[0], d[1] - 1):
                ok = True
            if unidad and (j, i) == (n - 3, m - 1) and d == (1, 0):
                ok = True
            exigir(ok, 'pureza', j, i, P[j][i])
    ult = P[n - 1]
    filas2a = [i for i in range(m) if ult[i] == 2]
    cp = len(filas2a)
    exigir(filas2a == [3 * b for b in range(cp)], 'borde: 2a de la última columna', filas2a)
    exigir(all(x in (0, 1, 2) for x in ult), 'borde: última columna <= a')
    exigir(3 * cp <= m and (cp <= V3 or not contar), "c' fuera de rango")
    return cp


def verificar_autor(P, n, m, H, C, V, V3, cp, es, ew):
    """Control con ds_alineada.verificar (verificador del proyecto)."""
    sol = dict(c=[0] * (n - 1) + [cp], es=es, ew=ew)
    ds_alineada.verificar(P, n, m, H, C, V, V3, sol)


# ---------------------------------------------------------------------------
# 8. Una construcción completa
# ---------------------------------------------------------------------------

class Resto:
    """Caché de restos por (Np, m, H*, C*, V*, tau*, variante, reparto)."""

    def __init__(self):
        self.d = {}

    def obtener(self, Np, m, Hs, Cs, Vs, ts, variante=0, reparto='v primero'):
        k = (Np, m, Hs, Cs, Vs, ts, variante, reparto)
        if k not in self.d:
            try:
                self.d[k] = construir_resto(Np, m, Hs, Cs, Vs, ts, variante, reparto)
            except (Falla, PM.Falla, PC.Falla, AssertionError) as e:
                self.d[k] = ('FALLA', repr(e)[:160])
        return self.d[k]


def numeros_resto(n, m, H, C, V, V3, F, Zs, modo):
    c, v, z = F
    s, h, nu = Zs
    x = m - 2 * s - h - nu
    if modo == 'es':
        return H - h, C - 1 - s, V + 1 - v - nu, V3 - c - 2 * x // 3
    return H - 1 - h, C - s, V - v - nu, V3 - c - 2 * x // 3


def construir(n, m, H, C, V, V3, F, Zs, modo, cache, variante=0, reparto='v primero',
              pal_Z=None, autor=True):
    """Arma y verifica una cuadrícula. Devuelve la rama del resto. Lanza Falla si algo falla."""
    Np = n - 3
    Hs, Cs, Vs, ts = numeros_resto(n, m, H, C, V, V3, F, Zs, modo)
    # holgura del resto: Delta - z (es) o Delta + 2 - z (ew)
    Dres = Np * m - 2 * Hs - 4 * Cs - 2 * Vs - 3 * ts
    D = holgura(n, m, H, C, V, V3)
    exigir(Dres == D - F[2] + (2 if modo == 'ew' else 0), 'holgura del resto', Dres, D, F)
    rama, resto = cache.obtener(Np, m, Hs, Cs, Vs, ts, variante, reparto)
    if rama == 'FALLA':
        raise Falla('resto', resto)
    exigir(len(resto) == Np // 2, 'pares del resto')
    exigir(sum(P['s'] for P in resto) == Cs and sum(P['h'] for P in resto) == Hs, 'conteo del resto')
    P = armar(n, m, resto, Zs, F, modo, pal_Z)
    cp = verificar_propio(P, n, m, H, C, V, V3, unidad=True)
    exigir(cp == F[0], "c' distinto de c", cp, F)
    if autor:
        verificar_autor(P, n, m, H, C, V, V3, cp, int(modo == 'es'), int(modo == 'ew'))
    return rama


def palabra_azar(s, h, modo, rng):
    """Una palabra de s letras S y h letras H que termina en S (es) o en H (ew)."""
    ult = 'S' if modo == 'es' else 'H'
    resto = ['S'] * (s - (ult == 'S')) + ['H'] * (h - (ult == 'H'))
    rng.shuffle(resto)
    return resto + [ult]


def vectores(n, m, Vmin3=0, Cmin=1):
    """Todo vector (H, C, V, V3) con holgura >= 0, C >= Cmin y V3 >= Vmin3."""
    for C in range(Cmin, n * m // 4 + 1):
        for H in range(0, (n * m - 4 * C) // 2 + 1):
            for V in range(0, (n * m - 4 * C - 2 * H) // 2 + 1):
                for V3 in range(Vmin3, (n * m - 4 * C - 2 * H - 2 * V) // 3 + 1):
                    yield H, C, V, V3


def semilla(*xs):
    return random.Random(hash(xs) & 0xFFFFFFFF)
