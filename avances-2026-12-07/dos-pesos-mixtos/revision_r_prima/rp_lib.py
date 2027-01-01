"""Biblioteca de la revisión del Teorema R′.

Escrita desde el texto de TEOREMA_R_PRIMA.md, TEOREMA_R.md, TEOREMA_P_MAS.md y SEGMENTOS.md.
No usa segmentos/r_prima.py ni segmentos/reduccion_r.py.

Cajas negras ya revisadas:
- segmentos/p_mas.py: armar, estado_info, M1, fusionar_todo, transferir, acepta_G,
  ordenar, quitar, kap, chequear, DEFIC.
- segmentos/par_constructivo.py: resolver_perfil (Teorema P).
- segmentos/ds_prima.py: construir2; segmentos/ds_alineada.py: verificar.
- revision_segmentos/lib_seg.py: comprueba_sol (constructor y verificador independientes).

Propio de esta revisión:
- acc_F, O_min, hipótesis R y R′;
- empaque justo desde la prueba del Lema E;
- normalización (Pasos 3 a 6) con la regla del Lema S y con reglas alternativas;
- caso "solo cuadrados";
- armado de la solución de n columnas y su verificación.
"""
import os
import sys
import random

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, os.path.join(RAIZ, 'segmentos'))
sys.path.insert(0, os.path.join(RAIZ, 'revision_segmentos'))
import ds_alineada  # noqa: E402  (fija las rutas)
from ds_alineada import verificar  # noqa: E402
from ds_prima import construir2  # noqa: E402
import p_mas  # noqa: E402
from p_mas import (armar, estado_info, M1, fusionar_todo, transferir, acepta_G,  # noqa: E402
                   ordenar, quitar, kap, chequear, DEFIC, Falla)
import par_constructivo  # noqa: E402
import lib_seg  # noqa: E402

INF = 10 ** 6


# ---------------------------------------------------------------------------
# Columna libre, O(N, m, T), hipótesis R y R′
# ---------------------------------------------------------------------------

def columna_F(m, F):
    """Celdas de la columna libre: 2 = 2a, 1 = a, 0 = cero."""
    c, v, z = F
    col = [2, 1, 0] * c + [1, 0] * v + [0] * z
    assert len(col) == m
    return col


def acc_col(col):
    """Acceso leído de las celdas: menor b con la fila 3b nula; INF si no hay."""
    b = 0
    while 3 * b < len(col):
        if col[3 * b] == 0:
            return b
        b += 1
    return INF


def acc_F(c, v, z):
    """Fórmula de TEOREMA_R, §1."""
    if v == 0 and z >= 1:
        return c
    if v >= 2 or (v == 1 and z >= 2):
        return c + 1
    return INF


def O_min(N, m, T):
    """Menor cantidad de cajas con resto impar (programación dinámica)."""
    tmax = m // 3
    if T > N * tmax:
        return INF
    best = [INF] * (T + 1)
    best[0] = 0
    for _ in range(N):
        new = [INF] * (T + 1)
        for s in range(T + 1):
            if best[s] == INF:
                continue
            for t in range(0, min(tmax, T - s) + 1):
                val = best[s] + ((m - 3 * t) % 2)
                if val < new[s + t]:
                    new[s + t] = val
        best = new
    return best[T]


def holgura(n, m, H, C, V, V3):
    return n * m - 4 * C - 2 * H - 2 * V - 3 * V3


def columnas(m, V3, V):
    """Toda F = (c, v, z) con c <= V3, v <= V y 3c + 2v + z = m."""
    for c in range(0, min(V3, m // 3) + 1):
        for v in range(0, min(V, (m - 3 * c) // 2) + 1):
            yield (c, v, m - 3 * c - 2 * v)


def hip_R(n, m, H, C, V, V3, cacheO=None):
    """F admitidas por la hipótesis R (TEOREMA_R, §1)."""
    N = n - 1
    D = holgura(n, m, H, C, V, V3)
    out = []
    for (c, v, z) in columnas(m, V3, V):
        T = V3 - c
        if acc_F(c, v, z) < min(m // 3, T):
            continue
        key = (N, m, T)
        if cacheO is not None and key in cacheO:
            O = cacheO[key]
        else:
            O = O_min(N, m, T)
            if cacheO is not None:
                cacheO[key] = O
        if O >= INF:
            continue
        if D - z >= max(0, O - 2 * H):
            out.append((c, v, z))
    return out


def es_justo(n, m, H, V3, D, F):
    """Empaque justo (TEOREMA_R_PRIMA, §1): T <= N y D - z = max(0, N - T - 2H)."""
    N = n - 1
    c, v, z = F
    T = V3 - c
    return 0 <= T <= N and D - z == max(0, N - T - 2 * H)


def hip_Rp(n, m, H, C, V, V3, cota=2):
    """F de la hipótesis R′ con (F′) acc(F) >= min(cota, T). La nota usa cota = 2."""
    assert m % 2 == 1
    D = holgura(n, m, H, C, V, V3)
    out = []
    for F in columnas(m, V3, V):
        c, v, z = F
        T = V3 - c
        if not es_justo(n, m, H, V3, D, F):
            continue
        if acc_F(c, v, z) >= min(cota, T):
            out.append(F)
    return out


# ---------------------------------------------------------------------------
# Empaque justo desde la prueba del Lema E (TEOREMA_R, §3)
# ---------------------------------------------------------------------------

def empaque_justo(N, m, H, C, Vp, T, W, rng=None):
    """Cajas (k, h, v, x) del Lema E con igualdad. Sigue la prueba:
    1. un tres en T cajas (O = N - T restos impares);
    2. un uno en min(2H, O) cajas impares;
    3. los doses en las partes pares;
    4. los unos restantes en el espacio libre;
    5. los doses se reparten entre k y v (sumas 2C y V').
    rng = None: elecciones canónicas. Si no, orden de cajas y reparto al azar."""
    O = N - T
    chequear(m % 2 == 1 and 0 <= T <= N, 'empaque: datos', N, m, T)
    chequear(W == max(0, O - 2 * H), 'empaque: no es justo', W, O, H)
    x = [1] * T + [0] * O
    h = [0] * N
    unos1 = min(2 * H, O)
    for i in range(T, T + unos1):
        h[i] = 1
    parte_par = [m - 3 * x[i] - ((m - 3 * x[i]) % 2) for i in range(N)]
    B = 2 * C + Vp
    chequear(2 * B <= sum(parte_par), 'empaque: doses', B, parte_par)
    orden = list(range(N))
    if rng is not None:
        rng.shuffle(orden)
    dos = [0] * N
    resto = B
    for i in orden:
        q = min(parte_par[i] // 2, resto)
        dos[i] = q
        resto -= q
    chequear(resto == 0, 'empaque: sobran doses')
    unos2 = 2 * H - unos1
    for i in orden:
        libre = m - 3 * x[i] - h[i] - 2 * dos[i]
        q = min(libre, unos2)
        h[i] += q
        unos2 -= q
    chequear(unos2 == 0, 'empaque: sobran unos')
    # reparto de los doses entre cuadrados y verticales
    k = [0] * N
    v = [0] * N
    resto_k = 2 * C
    orden2 = list(range(N))
    if rng is not None:
        rng.shuffle(orden2)
    for i in orden2:
        q = min(dos[i], resto_k)
        if rng is not None and resto_k <= sum(dos[j] for j in orden2[orden2.index(i) + 1:]):
            q = rng.randint(0, q)
        k[i] = q
        resto_k -= q
        v[i] = dos[i] - q
    if resto_k:
        # completa sin azar
        for i in range(N):
            q = min(v[i], resto_k)
            k[i] += q
            v[i] -= q
            resto_k -= q
    chequear(resto_k == 0 and sum(v) == Vp, 'empaque: reparto', k, v)
    perfil = [(k[i], h[i], v[i], x[i]) for i in range(N)]
    # Lema J: cada caja tiene a lo sumo un tres y a lo sumo una celda libre; x + delta <= 1
    for (kk, hh, vv, xx) in perfil:
        delta = m - hh - 2 * kk - 2 * vv - 3 * xx
        chequear(delta >= 0 and xx <= 1 and delta <= 1 and xx + delta <= 1, 'Lema J', perfil)
    chequear(sum(m - q[1] - 2 * q[0] - 2 * q[2] - 3 * q[3] for q in perfil) == W, 'empaque: W')
    return perfil


# ---------------------------------------------------------------------------
# Normalización (Pasos 3 a 6) con la regla del Lema S
# ---------------------------------------------------------------------------

def normalizar_S(m, est, regla, reg):
    """regla: 'no_dador' (Lema S), 'dador' (control negativo) o 'primero' (p_mas).
    reg: diccionario de contadores."""
    k0 = kap(estado_info(m, est))
    while True:                                                    # Paso 3
        inf = estado_info(m, est)
        gs = [i for i, x in enumerate(inf) if x['tipo'] == 'G']
        if len(gs) < 2:
            break
        est = M1(m, est, gs[0], gs[1])
        reg['M1'] = reg.get('M1', 0) + 1
    antes = estado_info(m, est)                                    # Paso 4
    est4 = fusionar_todo(m, est)
    despues = estado_info(m, est4)
    dadores = {i for i in range(len(est)) if despues[i]['x'] > antes[i]['x']}
    receptores = {i for i in range(len(est)) if despues[i]['x'] < antes[i]['x']}
    chequear(len(dadores) == len(receptores), 'dadores y receptores', antes, despues)
    for i in dadores:
        chequear(despues[i]['x'] - antes[i]['x'] in (1, 3), 'subida del dador')
        reg['dador+%d' % (despues[i]['x'] - antes[i]['x'])] = reg.get('dador+%d' % (despues[i]['x'] - antes[i]['x']), 0) + 1
        clave = 'fus4_%s' % antes[i]['tipo']
        reg[clave] = reg.get(clave, 0) + 1
    est = est4
    inf = estado_info(m, est)
    gs = [i for i, x in enumerate(inf) if x['tipo'] == 'G']
    if gs:                                                         # Paso 5
        g = gs[0]
        if dadores:
            reg['G_con_dadores'] = reg.get('G_con_dadores', 0) + 1
            if any(acepta_G(inf[b], inf[g]) for b in dadores):
                reg['G_aceptado_por_dador'] = reg.get('G_aceptado_por_dador', 0) + 1
        if not any(acepta_G(inf[b], inf[g]) for b in range(len(est)) if b != g):
            flex = [j for j in range(len(est)) if j != g and (est[j][1] or est[j][2])]
            chequear(flex, 'sin par flexible', est)
            if regla == 'no_dador':
                cand = [j for j in flex if j not in dadores]
                chequear(cand, 'sin flexible no dador', est, sorted(dadores))
            elif regla == 'dador':
                cand = [j for j in flex if j in dadores] or flex
            else:
                cand = flex
            j = cand[0]
            reg['paso5'] = reg.get('paso5', 0) + 1
            if dadores:
                reg['paso5_con_dadores'] = reg.get('paso5_con_dadores', 0) + 1
            if j in dadores:
                reg['j_dador'] = reg.get('j_dador', 0) + 1
            if j in receptores:
                reg['j_receptor'] = reg.get('j_receptor', 0) + 1
            xj = inf[j]['x']
            est = transferir(m, est, inf, g, j)
            xj2 = estado_info(m, est)[j]['x']
            reg['xj_max'] = max(reg.get('xj_max', 0), xj2)
            reg['subida_j_max'] = max(reg.get('subida_j_max', -9), xj2 - xj)
            antes6 = estado_info(m, est)
            est = fusionar_todo(m, est)                            # Paso 6
            despues6 = estado_info(m, est)
            if any(despues6[i]['x'] != antes6[i]['x'] for i in range(len(est))):
                reg['paso6'] = reg.get('paso6', 0) + 1
    inf = estado_info(m, est)
    chequear(kap(inf) <= k0, 'kappa subió')
    gs = [i for i, x in enumerate(inf) if x['tipo'] == 'G']
    ds = [i for i, x in enumerate(inf) if x['tipo'] in DEFIC]
    chequear(len(gs) <= 1 and len(ds) <= 1, 'quedan problemas', gs, ds)
    if gs:
        chequear(any(acepta_G(inf[b], inf[gs[0]]) for b in range(len(est)) if b != gs[0]), 'G sin aceptante')
    return est


def resolver_pmas(N, m, perfil, regla='no_dador', reg=None):
    """Teorema P+ para N columnas con la normalización propia.
    Devuelve (sol, datos). datos: x y tipos tras el Paso 2, salida máxima antes de la quita."""
    if reg is None:
        reg = {}
    H = sum(q[1] for q in perfil) // 2
    C = sum(q[0] for q in perfil) // 2
    V = sum(q[2] for q in perfil)
    V3 = sum(q[3] for q in perfil)
    Delta = N * m - 4 * C - 2 * H - 2 * V - 3 * V3
    est, total = armar(m, perfil)
    chequear(total == Delta, 'suma de D~', total, Delta)
    inf0 = estado_info(m, est)
    chequear(kap(inf0) <= Delta, 'cuenta inicial')
    datos = dict(x2=max(i['x'] for i in inf0), tipos2=sorted({i['tipo'] for i in inf0}))
    est = normalizar_S(m, est, regla, reg)
    inf = estado_info(m, est)
    chequear(kap(inf) <= Delta, 'cuenta final')
    datos['tipos_fin'] = sorted({i['tipo'] for i in inf})
    datos['x_fin'] = max(i['x'] for i in inf)
    orden = ordenar(inf)
    datos['sal_antes'] = max([i['out'] for i in inf if i['tipo'] != 'G'] + [0])
    datos['ult_antes'] = inf[orden[-1]]['out']
    sol = quitar(N, m, est, inf, orden, V3)
    return sol, datos


def solo_cuadrados(N, m, perfil):
    """H = V' = T = 0: parejas con k de igual paridad, zonas de ceros (TEOREMA_R, §1, Paso 1)."""
    ks = sorted(q[0] for q in perfil)
    imp = [k for k in ks if k % 2]
    par = [k for k in ks if k % 2 == 0]
    chequear(len(imp) % 2 == 0 and len(par) % 2 == 0, 'solo cuadrados: paridad')
    ss = []
    for g in (imp, par):
        for i in range(0, len(g), 2):
            ss.append((g[i] + g[i + 1]) // 2)
    p = N // 2
    cols = []
    for s in ss:
        E = m - 2 * s
        chequear(E >= 0, 'solo cuadrados: segmento largo')
        cols += [dict(ct=0, v=0, z=E, ga=0), dict(ct=0, v=0, z=E, ga=0)]
    return dict(n=N, m=m, s=ss, h=[0] * p, t=[0] * p, g=[0] * p,
                ct=[c['ct'] for c in cols], ga=[c['ga'] for c in cols], c=[0] * N,
                v=[c['v'] for c in cols], z=[c['z'] for c in cols], es=0, ew=0, gl=0)


def resolver_N(N, m, perfil, regla='no_dador', reg=None):
    """Elige P+, P o solo cuadrados como la prueba del Teorema R′ (§4, punto 1)."""
    H = sum(q[1] for q in perfil) // 2
    Vp = sum(q[2] for q in perfil)
    T = sum(q[3] for q in perfil)
    if H + Vp >= 1:
        sol, datos = resolver_pmas(N, m, perfil, regla, reg)
        return 'P+', sol, datos
    if T >= 1:
        sol = par_constructivo.resolver_perfil(N, m, [(q[0], q[3]) for q in perfil])
        return 'P', sol, {}
    return 'solo', solo_cuadrados(N, m, perfil), {}


# ---------------------------------------------------------------------------
# Solución de n columnas: pares + F; verificación celda por celda
# ---------------------------------------------------------------------------

def completar(solN, n, m, F):
    c, v, z = F
    return dict(n=n, m=m, s=list(solN['s']), h=list(solN['h']), t=list(solN['t']), g=list(solN['g']),
                ct=list(solN['ct']) + [c], ga=list(solN['ga']) + [0], c=list(solN['c']) + [c],
                v=list(solN['v']) + [v], z=list(solN['z']) + [z], es=0, ew=0, gl=0)


def salida_col(col):
    """Salida de una columna: e si sus 2a están en las filas 0, 3, ..., 3(e-1); None si no."""
    f = [i for i, x in enumerate(col) if x == 2]
    return len(f) if f == [3 * i for i in range(len(f))] else None


def enfrenta_ultima(P):
    """Regla de enfrentamiento de la columna n-2 a la columna n-1."""
    n = len(P)
    return all(not (a == 2 and b == 0) for a, b in zip(P[n - 2], P[n - 1]))


def verificar_todo(sol, n, m, H, C, V, V3, independiente=True):
    """Verifica con ds_alineada.verificar y, si se pide, con lib_seg (independiente).
    Devuelve la cuadrícula."""
    P = construir2(sol)
    verificar(P, n, m, H, C, V, V3, sol)
    if independiente:
        s2 = dict(sol)
        s2['c'] = list(sol['ct'])
        s2['gam'] = list(sol['ga'])
        d, fallas, usa = lib_seg.comprueba_sol(s2, vector=(H, C, V, V3))
        chequear(not fallas and not usa, 'lib_seg', fallas[:5], usa)
        chequear(d == P, 'los constructores difieren')
    return P


def construir_RP(n, m, H, C, V, V3, F, rng=None, regla='no_dador', reg=None, independiente=True):
    """Prueba del Teorema R′: empaque justo, pares, F al final, verificación.
    Devuelve (via, P, datos)."""
    N = n - 1
    c, v, z = F
    T = V3 - c
    Vp = V - v
    W = holgura(n, m, H, C, V, V3) - z
    perfil = empaque_justo(N, m, H, C, Vp, T, W, rng)
    via, solN, datos = resolver_N(N, m, perfil, regla, reg)
    sol = completar(solN, n, m, F)
    P = verificar_todo(sol, n, m, H, C, V, V3, independiente)
    datos = dict(datos)
    datos['ult_fin'] = salida_col(P[n - 2])
    datos['sal_fin'] = max([salida_col(P[j]) or 0 for j in range(1, n - 1, 2)] + [0])
    chequear(datos['ult_fin'] is not None, 'última R no contigua')
    chequear(datos['ult_fin'] <= acc_F(*F), 'F no acepta la última R')
    datos['perfil'] = perfil
    return via, P, datos


def vectores(n, m):
    """Todo (H, C, V, V3) con C >= 1, V3 >= 1 y holgura >= 0."""
    for C in range(1, n * m // 4 + 1):
        for V3 in range(1, (n * m - 4 * C) // 3 + 1):
            for H in range(0, (n * m - 4 * C - 3 * V3) // 2 + 1):
                for V in range(0, (n * m - 4 * C - 3 * V3 - 2 * H) // 2 + 1):
                    yield (H, C, V, V3)


def limpiar_log(ruta):
    """Borra las líneas de la cola de la Mac de un registro."""
    with open(ruta) as f:
        lineas = f.readlines()
    with open(ruta, 'w') as f:
        f.writelines(x for x in lineas if not x.startswith('Cola de la Mac'))
