# Biblioteca de la revisión de TEOREMA_R.md.
# Escrita desde el texto de la nota. No usa segmentos/reduccion_r.py.
# Cajas negras revisadas: p_mas.resolver (Teorema P+), par_constructivo.resolver_perfil
# (Teorema P), ds_prima.construir2, ds_alineada.verificar, barrido.factible y lib_seg.
# Valores de celda: 0 = 0, 1 = a, 2 = 2a, 3 = w, 4 = w + a.
import os
import sys
import random

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, os.path.join(RAIZ, 'segmentos'))
import ds_alineada  # noqa: E402  fija las rutas de RAIZ y busquedas_cuadrados
from ds_alineada import verificar as verificar_autor  # noqa: E402
from ds_prima import construir2, resolver2  # noqa: E402
import p_mas  # noqa: E402
import par_constructivo  # noqa: E402
from barrido import factible  # noqa: E402
sys.path.insert(0, os.path.join(RAIZ, 'revision_segmentos'))
import lib_seg  # noqa: E402

INF = 10 ** 9


class FallaR(Exception):
    pass


def exige(cond, *msg):
    if not cond:
        raise FallaR(msg)


# ---------------------------------------------------------------------------
# Columna libre y acceso
# ---------------------------------------------------------------------------

def columna(c, v, z):
    """Columna de arriba abajo: c ternas, v verticales, z ceros."""
    return [2, 1, 0] * c + [1, 0] * v + [0] * z


def acc_def(col):
    """Menor b con la fila 3b nula. Una fila que no existe no es nula."""
    b = 0
    while 3 * b < len(col):
        if col[3 * b] == 0:
            return b
        b += 1
    return INF


def acc_formula(c, v, z):
    """Fórmula de la §1 de la nota."""
    if v == 0 and z >= 1:
        return c
    if (v == 1 and z >= 2) or v >= 2:
        return c + 1
    return INF


# ---------------------------------------------------------------------------
# Restos impares O(N, m, T)
# ---------------------------------------------------------------------------

_cacheO = {}


def O_tabla(N, m, Tmax):
    """f[i][T]: mínimo de cajas con resto impar entre i cajas con T treses."""
    M = m // 3
    f = [[INF] * (Tmax + 1) for _ in range(N + 1)]
    f[0][0] = 0
    for i in range(1, N + 1):
        for T in range(Tmax + 1):
            mejor = INF
            for u in range(0, min(M, T) + 1):
                prev = f[i - 1][T - u]
                if prev < INF:
                    val = prev + ((m - 3 * u) % 2)
                    if val < mejor:
                        mejor = val
            f[i][T] = mejor
    return f


def O_dp(N, m, T):
    key = (N, m)
    tab = _cacheO.get(key)
    if tab is None or len(tab[0]) <= T:
        tab = O_tabla(N, m, max(T, N * (m // 3)) + 1)
        _cacheO[key] = tab
    return tab[N][T]


def O_cerrado(N, m, T):
    """Forma cerrada. Una caja es mala si t y m tienen distinta paridad."""
    M = m // 3
    if T > N * M:
        return INF
    Mo = M if M % 2 == 1 else M - 1      # mayor impar <= M (-1 si no hay)
    Me = M if M % 2 == 0 else M - 1      # mayor par <= M
    factibles = []
    for j in range(0, N + 1):           # j cajas con t impar
        if j % 2 != T % 2 or j > T:
            continue
        if j >= 1 and Mo < 1:
            continue
        if j * max(Mo, 0) + (N - j) * Me >= T:
            factibles.append(j)
    if not factibles:
        return INF
    if m % 2 == 0:
        return min(factibles)
    return N - max(factibles)


def reparto_treses(N, m, T):
    """Reparto de T treses con O(N, m, T) restos impares. None si O es infinito."""
    tab = O_tabla(N, m, T)
    if tab[N][T] >= INF:
        return None
    M = m // 3
    t, resto = [], T
    for i in range(N, 0, -1):
        for u in range(0, min(M, resto) + 1):
            prev = tab[i - 1][resto - u]
            if prev < INF and prev + ((m - 3 * u) % 2) == tab[i][resto]:
                t.append(u)
                resto -= u
                break
        else:
            raise FallaR('reconstrucción de O')
    exige(resto == 0 and sum(t) == T, 'reparto de treses')
    exige(sum((m - 3 * u) % 2 for u in t) == tab[N][T], 'O del reparto')
    return t


# ---------------------------------------------------------------------------
# Lema E: empaque constructivo (la parte "si" de la prueba)
# ---------------------------------------------------------------------------

def criterio_E(N, m, A, B, T):
    O = O_dp(N, m, T)
    W = N * m - A - 2 * B - 3 * T
    if O >= INF:
        return False
    return W >= max(0, O - A)


def empaque(N, m, A, B, T, rng=None):
    """Sigue la prueba del Lema E. Devuelve cajas (a, b, t) o None."""
    if not criterio_E(N, m, A, B, T):
        return None
    t = reparto_treses(N, m, T)
    if rng is not None:
        rng.shuffle(t)
    resto = [m - 3 * u for u in t]
    a = [0] * N
    impares = [i for i in range(N) if resto[i] % 2 == 1]
    for i in impares[:min(A, len(impares))]:
        a[i] = 1
    A_left = A - sum(a)
    par = [(resto[i] - a[i]) - ((resto[i] - a[i]) % 2) for i in range(N)]
    exige(sum(par) == N * m - 3 * T - len(impares), 'suma de partes pares')
    b = [0] * N
    B_left = B
    orden = list(range(N))
    if rng is not None:
        rng.shuffle(orden)
    for i in orden:
        q = min(par[i] // 2, B_left)
        b[i] = q
        B_left -= q
    exige(B_left == 0, 'doses sin lugar')
    for i in orden:
        libre = resto[i] - a[i] - 2 * b[i]
        q = min(libre, A_left)
        a[i] += q
        A_left -= q
    exige(A_left == 0, 'unos sin lugar')
    cajas = list(zip(a, b, t))
    for (x, y, u) in cajas:
        exige(x + 2 * y + 3 * u <= m and min(x, y, u) >= 0, 'capacidad de caja')
    exige(sum(x for x, _, _ in cajas) == A and sum(y for _, y, _ in cajas) == B
          and sum(u for _, _, u in cajas) == T, 'sumas de cajas')
    return cajas


def existe_empaque(N, m, A, B, T):
    """Búsqueda exacta: conjunto de sumas (A, B, T) alcanzables con N cajas."""
    opciones = [(x, y, u) for u in range(m // 3 + 1) for y in range((m - 3 * u) // 2 + 1)
                for x in range(m - 3 * u - 2 * y + 1)]
    alc = {(0, 0, 0)}
    for _ in range(N):
        nuevo = set()
        for (x0, y0, u0) in alc:
            for (x, y, u) in opciones:
                s = (x0 + x, y0 + y, u0 + u)
                if s[0] <= A and s[1] <= B and s[2] <= T:
                    nuevo.add(s)
        alc = nuevo
    return (A, B, T) in alc


# ---------------------------------------------------------------------------
# Hipótesis R
# ---------------------------------------------------------------------------

def holgura(n, m, H, C, V, V3):
    return n * m - 4 * C - 2 * H - 2 * V - 3 * V3


def admitidas(n, m, H, C, V, V3):
    """Lista de F = (c, v, z) admitidas: c <= V3, v <= V, (F) y (E)."""
    N = n - 1
    D = holgura(n, m, H, C, V, V3)
    out = []
    for c in range(0, min(V3, m // 3) + 1):
        for v in range(0, min(V, (m - 3 * c) // 2) + 1):
            z = m - 3 * c - 2 * v
            T = V3 - c
            if acc_formula(c, v, z) < min(m // 3, T):
                continue
            O = O_dp(N, m, T)
            if O >= INF:
                continue
            if D - z >= max(0, O - 2 * H):
                out.append((c, v, z))
    return out


def saturado(n, m, C):
    p = (n - 1) // 2
    if m % 2 == 0:
        return False
    mu = (m - 1) // 2
    return C >= p * mu - 1


# ---------------------------------------------------------------------------
# Construcción del Teorema R
# ---------------------------------------------------------------------------

def solo_cuadrados(N, m, perfil):
    """Caso H = V' = T = 0: parejas de igual paridad de k; zonas de ceros."""
    imp = sorted(q[0] for q in perfil if q[0] % 2 == 1)
    par = sorted(q[0] for q in perfil if q[0] % 2 == 0)
    exige(len(imp) % 2 == 0 and len(par) % 2 == 0, 'paridad de k')
    ss = []
    for g in (imp, par):
        for i in range(0, len(g), 2):
            ss.append((g[i] + g[i + 1]) // 2)
    p = N // 2
    exige(len(ss) == p, 'cantidad de pares')
    ct, ga, v, z = [], [], [], []
    for s in ss:
        exige(2 * s <= m, 's > m/2')
        E = m - 2 * s
        ct += [0, 0]; ga += [0, 0]; v += [0, 0]; z += [E, E]
    return dict(n=N, m=m, s=ss, h=[0] * p, t=[0] * p, g=[0] * p, ct=ct, ga=ga,
                c=list(ct), v=v, z=z, es=0, ew=0, gl=0)


def perfil_desde_cajas(cajas, C, rng=None):
    """Reparte los doses de cada caja entre k (suma 2C) y v (el resto)."""
    K = 2 * C
    orden = list(range(len(cajas)))
    if rng is not None:
        rng.shuffle(orden)
    k = [0] * len(cajas)
    for i in orden:
        q = min(cajas[i][1], K)
        if rng is not None and q > 0:
            # bajar al azar sin impedir que la suma llegue a 2C
            resto_cap = sum(cajas[j][1] for j in orden[orden.index(i) + 1:])
            q = rng.randint(max(0, K - resto_cap), q)
        k[i] = q
        K -= q
    exige(K == 0, 'reparto de cuadrados')
    return [(k[i], cajas[i][0], cajas[i][1] - k[i], cajas[i][2]) for i in range(len(cajas))]


def construir_R(n, m, H, C, V, V3, F, rng=None):
    """Devuelve (sol de n columnas, sol de N columnas, vía, perfil)."""
    c, v, z = F
    exige(3 * c + 2 * v + z == m and min(c, v, z) >= 0, 'F mal formada')
    N = n - 1
    Vp, T = V - v, V3 - c
    exige(Vp >= 0 and T >= 0, 'c > V3 o v > V')
    cajas = empaque(N, m, 2 * H, 2 * C + Vp, T, rng)
    exige(cajas is not None, 'sin empaque: falla (E)')
    perfil = perfil_desde_cajas(cajas, C, rng)
    exige(sum(q[0] for q in perfil) == 2 * C and sum(q[1] for q in perfil) == 2 * H
          and sum(q[2] for q in perfil) == Vp and sum(q[3] for q in perfil) == T, 'perfil')
    for q in perfil:
        exige(q[1] + 2 * q[0] + 2 * q[2] + 3 * q[3] <= m, 'capacidad del punto', q)
    if H + Vp >= 1:
        via = 'P+'
        sol = p_mas.resolver(N, m, perfil, verificar_celdas=False)
    elif T >= 1:
        via = 'P'
        exige(C >= 1, 'Teorema P pide C >= 1')
        sol = par_constructivo.resolver_perfil(N, m, [(q[0], q[3]) for q in perfil])
    else:
        via = 'C'
        sol = solo_cuadrados(N, m, perfil)
    soln = dict(n=n, m=m, s=list(sol['s']), h=list(sol['h']), t=list(sol['t']), g=list(sol['g']),
                ct=list(sol['ct']) + [c], ga=list(sol['ga']) + [0], c=list(sol['c']) + [c],
                v=list(sol['v']) + [v], z=list(sol['z']) + [z], es=0, ew=0, gl=0)
    return soln, sol, via, perfil


# ---------------------------------------------------------------------------
# Constructor propio de la cuadrícula (es = ew = gl = 0)
# ---------------------------------------------------------------------------

def cuadricula(sol):
    n, m = sol['n'], sol['m']
    p, eps = divmod(n, 2)
    exige(sol['es'] == 0 and sol['ew'] == 0 and sol['gl'] == 0, 'solo es = ew = gl = 0')
    d = [[None] * m for _ in range(n)]

    def pon(j, i, x):
        exige(0 <= i < m, 'fila fuera', j, i)
        exige(d[j][i] is None or d[j][i] == x, 'choque', j, i, d[j][i], x)
        d[j][i] = x

    for k in range(p):
        L, R = 2 * k, 2 * k + 1
        s, h, t, g = sol['s'][k], sol['h'][k], sol['t'][k], sol['g'][k]
        exige(t in (0, 1) and g in (0, 1) and t <= h and g + t <= 1 and g <= s, 'par mal formado', k)
        ell = 2 * s + h
        exige(ell <= m, 'segmento largo', k)
        i = m - ell
        for e in 'H' * t + 'S' * s + 'H' * (h - t):
            if e == 'H':
                pon(L, i, 3); pon(R, i, 0); i += 1
            else:
                pon(L, i, 4); pon(L, i + 1, 3); pon(R, i, 1); pon(R, i + 1, 0); i += 2
        EL, ER = m - ell, m - ell + t + 2 * g
        exige(sol['ga'][L] == 0 and sol['ga'][R] == g, 'colgante', k)
        for j, E in ((L, EL), (R, ER)):
            col = [2, 1, 0] * sol['ct'][j] + [1, 0] * sol['v'][j] + [0] * sol['z'][j] \
                + ([2, 1, 0] if sol['ga'][j] else [])
            exige(len(col) == E, 'altura de zona', j, len(col), E)
            for r, x in enumerate(col):
                pon(j, r, x)
    if eps:
        j = n - 1
        exige(sol['ga'][j] == 0, 'colgante en la libre')
        col = [2, 1, 0] * sol['ct'][j] + [1, 0] * sol['v'][j] + [0] * sol['z'][j]
        exige(len(col) == m, 'altura de la libre', len(col), m)
        for r, x in enumerate(col):
            pon(j, r, x)
    for j in range(n):
        for i in range(m):
            exige(d[j][i] is not None, 'celda vacía', j, i)
    return d


# ---------------------------------------------------------------------------
# Verificador propio de las reglas locales para todo w >= a
# ---------------------------------------------------------------------------

FORMA = {0: (0, 0), 1: (0, 1), 2: (0, 2), 3: (1, 0), 4: (1, 1)}


def siempre(al, be):
    """al*w + be*a <= 0 para todo w >= a >= 1."""
    return al <= 0 and al + be <= 0


def verifica(d, n, m, H, C, V, V3, c_ult, unidades=()):
    """Lista de fallas. c_ult: ternas de la última columna (2a en las filas 3b, b < c_ult).
    unidades: columnas j con la unidad (j, n-3-j, 0) de G_Q^0; una w en (j, m-1) es pura."""
    fallas = []
    cnt = [0] * 5
    for col in d:
        for x in col:
            cnt[x] += 1
    if not (cnt[3] == H + C and cnt[4] == C and cnt[1] == V + C + V3 and cnt[2] == V3):
        fallas.append(('multiconjunto', tuple(cnt)))
    if not (0 <= c_ult <= V3 and 3 * c_ult <= m):
        fallas.append(('c_ult', c_ult))
    for j in range(n):
        for i in range(m):
            al, be = FORMA[d[j][i]]
            bal, bbe = n - 1 - j, m - 1 - i
            if not siempre(al - bal, be - bbe):
                fallas.append(('d>b', j, i))
            if j < n - 1:
                a2, b2 = FORMA[d[j + 1][i]]
                if not siempre(al - a2 - 1, be - b2):
                    fallas.append(('mono_h', j, i))
            if i < m - 1:
                a2, b2 = FORMA[d[j][i + 1]]
                if not siempre(al - a2, be - b2 - 1):
                    fallas.append(('mono_v', j, i))
            if i == m - 1 and not siempre(al - 1, be):
                fallas.append(('borde_fila', j, i))
            if j == n - 1:
                es2a_ok = d[j][i] == 2 and i % 3 == 0 and i // 3 < c_ult
                if not (siempre(al, be - 1) or es2a_ok):
                    fallas.append(('borde_col', j, i))
            if (al, be) == (0, 0) or (al, be) == (bal, bbe):
                continue
            ok = False
            if j < n - 1:
                a2, b2 = FORMA[d[j + 1][i]]
                ok = ok or (al - a2, be - b2) == (1, 0)
            if i < m - 1:
                a2, b2 = FORMA[d[j][i + 1]]
                ok = ok or (al - a2, be - b2) == (0, 1)
            if not ok and i == m - 1 and j in unidades and j <= n - 3 and (al, be) == (1, 0):
                ok = True
            if not ok:
                fallas.append(('pureza', j, i, d[j][i]))
    return fallas


def filas_2a(col):
    return [i for i, x in enumerate(col) if x == 2]


def control_completo(n, m, H, C, V, V3, F, rng=None):
    """Construye con F y verifica con tres verificadores. Devuelve un dict de datos."""
    soln, solN, via, perfil = construir_R(n, m, H, C, V, V3, F, rng)
    d = cuadricula(soln)
    P = construir2(soln)
    exige(P == d, 'construir2 difiere del constructor propio')
    fallas = verifica(d, n, m, H, C, V, V3, F[0])
    exige(not fallas, 'verificador propio', fallas[:5])
    verificar_autor(P, n, m, H, C, V, V3, soln)       # lanza AssertionError si falla
    f2, usa = lib_seg.verifica(n, m, d, unidades_q=())
    exige(not f2, 'lib_seg.verifica', f2[:5])
    # la solución de N columnas también debe ser válida (control de la caja negra)
    N = n - 1
    dN = cuadricula(solN)
    fN = verifica(dN, N, m, H, C, V - F[1], V3 - F[0], solN['c'][N - 1])
    exige(not fN, 'solución de N columnas', fN[:5])
    # Lema de frente: la última columna de los pares
    R = d[n - 2]
    exige(R == dN[N - 1], 'R cambia al agregar F')
    f2a = filas_2a(R)
    e = len(f2a)
    exige(f2a == [3 * b for b in range(e)], 'R: 2a fuera de las filas 3b', f2a)
    T = V3 - F[0]
    exige(e <= min(m // 3, T), 'Lema de frente: e', e, m // 3, T)
    exige(e <= acc_formula(*F), 'Lema de frente: acceso', e, F)
    return dict(via=via, e=e, perfil=perfil, sol=soln)
