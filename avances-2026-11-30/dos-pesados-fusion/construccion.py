"""Dos puntos pesados v1, v2 (pesos a1, a2; los demas puntos pesan 1).

Construccion MA ("v1 en L_0, v2 borrado en el medio"):
  - L_0: recta por v1 que no pasa por v2. M = v1 v2. g_M = |M| - 2. K = |L_0|.
  - Fase A (pisos finos): borra los k_A puntos fuera de L_0 u M, de a uno.
    Items en orden fijo: cadenas angostas, arena, torre de v2 (estilo TA), cadenas anchas, torre de v1 (estilo MT).
    Transiciones: las de MT seccion 1 (reemplazo (w-1, 1) y borrado de una unidad).
  - Piso grueso (grosor a2): borra v2. Composicion (1^{K-1}, a1 + g_M). Es un piso geometrico.
  - Fase C (pisos finos): borra los g_M puntos unitarios de M. Composiciones (1^{K-1}, a1 + c),
    c = g_M - 1, ..., 0. Son pisos geometricos. Al final queda L_0.

La construccion F (fusion con unidades guardadas) esta en construccion_f.py.
Tambien estan aca: datos geometricos, tablero de MA, D original, transiciones de MT, Lema 4 (anidado),
multicomplejo rapido y perfiles exactos de capacidad (MA, F y MT con L_0 = v1 v2).

Verificacion: multicomplejo completo y `verifica` de ../punto-arriba/construye_arriba.py
(ideal de orden, pureza y funcion de Hilbert contra hvec)."""
import os, sys
from collections import Counter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, '..', '..', 'avances-2026-11-29', 'algoritmo-t')))
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, '..', 'punto-arriba')))
from control_teorema_od import run_original_D, verify_chains_C1_C2, nu_from_ms
from construye_arriba import hvec, multicomplejo, verifica


# ------------------------------------------------------------------ datos geometricos
def saltos(tamanos):
    """Saltos de torre z_c = sum_i (t_i - c)^+ para c = 1..max(t) - 1."""
    tam = [t for t in tamanos if t >= 1]
    if not tam:
        return []
    return [sum(max(0, t - c) for t in tam) for c in range(1, max(tam))]


def perfil(Z, k):
    """x(s) = #{c : z_c >= s} para s = 1..k."""
    return [sum(1 for z in Z if z >= s) for s in range(1, k + 1)]


def recta_por(L, p, q):
    for R in L:
        if p in R and q in R:
            return tuple(R)
    raise ValueError('sin recta')


def geometria(m, L, v1, v2, L0):
    """Datos comunes a MA y F. Controla los multiconjuntos de las torres."""
    L0 = tuple(L0)
    assert v1 in L0 and v2 not in L0
    M = recta_por(L, v1, v2)
    K, gM = len(L0), len(M) - 2
    fuera = [p for p in range(m) if p not in L0 and p not in M]
    kA = len(fuera)
    g1 = [len(R) - 1 for R in L if v1 in R and tuple(R) != L0 and tuple(R) != M]
    lin2 = [R for R in L if v2 in R and tuple(R) != M]
    m2 = [len(R) - 1 for R in lin2]
    Z1, Z2 = saltos(g1), saltos(m2)
    x1, x2 = perfil(Z1, kA), perfil(Z2, kA)
    # control: multiconjuntos X1 y X2 (seccion 2 de RESULTADO.md)
    X1 = Counter(c for g in g1 for c in range(g))
    X2 = Counter()
    for R in lin2:
        d = 1 if set(R) & set(L0) else 0
        e = len(R) - 1 - d
        X2.update(range(d, e + d))
    assert sum(g1) == kA and Counter(x1) == X1, ('torre v1', g1, x1)
    assert sum(X2.values()) == kA and Counter(x2) == X2, ('torre v2', m2, x2)
    rem = [R for R in L if v1 not in R and v2 not in R and tuple(R) != L0]
    nu = nu_from_ms([len(R) - 1 for R in rem])
    return dict(m=m, L=L, v1=v1, v2=v2, L0=L0, M=M, K=K, gM=gM, kA=kA, Z1=Z1, Z2=Z2, x1=x1, x2=x2,
                rem=rem, nu=nu, e_rem=len(rem))


# ------------------------------------------------------------------ tablero de MA y cadenas de D
def tablero_MA(geo):
    """Filas: K-1+g_M de largo k_A (menos desbordes) y una de cada largo en [1, k_A-1] menos agujeros.
    Agujeros: inyeccion phi(z) >= z (menor posicion libre) de los saltos de las dos torres."""
    kA = geo['kA']
    usados, agujeros, desborde = set(), [], 0
    for z in sorted(geo['Z1'] + geo['Z2']):
        y = z
        while y in usados:
            y += 1
        if y >= kA:
            desborde += 1
        else:
            usados.add(y)
            agujeros.append(y)
    return kA, geo['K'] - 1 + geo['gM'] - desborde, sorted(agujeros)


def cadenas(k, r, agujeros, nu):
    """D original en el tablero (k, r, agujeros). Devuelve (ok, cadenas, razon)."""
    if len(nu) <= 1 or max(nu) == 0:
        return True, [], 'trivial'
    if r < 0 or k < 1:
        return False, None, 'tablero'
    ok, ch, razon, W = run_original_D(k, r, agujeros, nu)
    if not ok:
        return False, None, razon
    if not verify_chains_C1_C2(k, r, agujeros, nu, ch):
        return False, None, 'C1C2'
    return True, ch, 'OK'


def umbral_T(ch, k):
    """T = maximo, sobre las cadenas, de la cantidad de etiquetas iguales a k."""
    return max([sum(1 for v in c if v == k) for c in ch], default=0)


# ------------------------------------------------------------------ pisos finos (MT seccion 1)
def pisos_finos(k, anchos, total1, pos_arena):
    """Composiciones pi_1..pi_k. anchos(s) da los anchos de los items (orden fijo) en el piso s.
    La arena del piso 1 va antes del item pos_arena. Transicion: MT seccion 1."""
    t1 = anchos(1)
    arena = total1 - sum(t1)
    if arena < 0:
        raise ValueError('capacidad del piso 1')
    comp = []
    for i, w in enumerate(t1):
        if i == pos_arena:
            comp += [[-1, 1] for _ in range(arena)]
        if w > 0:
            comp.append([i, w])
    if pos_arena >= len(t1):
        comp += [[-1, 1] for _ in range(arena)]
    res = [[w for _, w in comp]]
    for s in range(1, k):
        ta, tb = anchos(s), anchos(s + 1)
        afect = {i for i in range(len(ta)) if ta[i] > tb[i]}
        for i in afect:
            assert ta[i] - tb[i] == 1 or (ta[i] == 2 and tb[i] == 0), ('salto', i, ta[i], tb[i])
        nuevo, ult = [], None
        for it, w in comp:
            if it >= 0 and it in afect:
                assert w == ta[it]
                if tb[it] >= 1:
                    nuevo.append([it, w - 1])
                else:
                    nuevo.append([-1, 1])
                nuevo.append([-2, 1])
                ult = len(nuevo) - 1
            else:
                nuevo.append([it, w])
        if ult is not None:
            del nuevo[ult]
        else:
            for j in range(len(nuevo)):
                if nuevo[j][0] < 0:
                    del nuevo[j]
                    break
            else:
                raise ValueError('sin arena en el piso %d' % (s + 1))
        comp = [[-1 if it == -2 else it, w] for it, w in nuevo]
        res.append([w for _, w in comp])
    return res


def cortes(comp):
    out, acc = set(), 0
    for w in comp[:-1]:
        acc += w
        out.add(acc)
    return out


def anidado(comp_s, comp_t, tau):
    """Lema 4: E(comp_t) dentro de E(comp_s) si todo corte l' de comp_t tiene un corte l de comp_s
    con l' <= l <= l' + tau, y sum(comp_s) - sum(comp_t) = tau."""
    if sum(comp_s) - sum(comp_t) != tau:
        return False
    Cs = cortes(comp_s)
    return all(any(l in Cs for l in range(lp, lp + tau + 1)) for lp in cortes(comp_t))


def control_capas(capas):
    """Controla anidamiento (Lema 4) entre capas seguidas y al menos dos partes por capa."""
    for comp, tau in capas:
        if len(comp) < 2 or min(comp) < 1:
            return False
    return all(anidado(capas[i][0], capas[i + 1][0], capas[i + 1][1]) for i in range(len(capas) - 1))


# ------------------------------------------------------------------ construccion MA
def orden_cadenas(ch, k, anchas):
    """Indices de cadenas en orden de items. Con anchas=True, las cadenas con 2 o mas etiquetas iguales a k
    van despues de la torre de v2 (ver RESULTADO.md, Lema MA-3)."""
    if not anchas:
        return list(range(len(ch))), []
    t = [sum(1 for v in c if v == k) for c in ch]
    return [i for i in range(len(ch)) if t[i] <= 1], [i for i in range(len(ch)) if t[i] >= 2]


def capas_MA(geo, ch, a1, a2, anchas=False):
    """Capas (composicion, grosor) de la pila MA. Orden de items en fase A:
    cadenas angostas, arena, torre de v2, cadenas anchas (solo si anchas=True), torre de v1."""
    kA, K, gM = geo['kA'], geo['K'], geo['gM']
    x1, x2 = geo['x1'], geo['x2']
    n = geo['m'] - 2 + a1 + a2
    izq, der = orden_cadenas(ch, kA, anchas)
    orden = [ch[i] for i in izq] + [ch[i] for i in der]

    def anchos(s):
        t = [(1 + sum(1 for v in c if v >= s)) if c[0] >= s else 0 for c in orden]
        return t[:len(izq)] + [a2 + x2[s - 1]] + t[len(izq):] + [a1 + x1[s - 1]]

    capas = []
    if kA >= 1:
        capas += [(c, 1) for c in pisos_finos(kA, anchos, n - 1, len(izq))]
    capas.append(([1] * (K - 1) + [a1 + gM], a2))
    capas += [([1] * (K - 1) + [a1 + c], 1) for c in range(gM - 1, -1, -1)]
    return capas, n


def a2_minimo(geo, ch, anchas=False):
    """Menor a2 >= 1 con anidamiento entre el ultimo piso fino de la fase A y el piso grueso.
    No depende de a1. Es a lo sumo max(1, T)."""
    if geo['kA'] == 0:
        return 1
    T = umbral_T(ch, geo['kA'])
    for a2 in range(1, max(1, T) + 1):
        capas, n = capas_MA(geo, ch, 1, a2, anchas)
        i = geo['kA'] - 1
        if anidado(capas[i][0], capas[i + 1][0], a2):
            return a2
    raise AssertionError('a2 = T deberia bastar')


def prueba_MA(m, L, v1, v2, L0, pesos, completo=True, anchas=False):
    """Devuelve (estado, a2_min). estado = 'ok' si el multicomplejo pasa todos los controles con cada par de pesos."""
    geo = geometria(m, L, v1, v2, L0)
    k, r, ag = tablero_MA(geo)
    ok, ch, razon = cadenas(k, r, ag, geo['nu'])
    if not ok:
        return 'D: ' + razon, None
    amin = a2_minimo(geo, ch, anchas)
    for a1, a2 in pesos:
        if a2 < amin:
            return 'a2 < a2_min', amin
        a = [1] * m
        a[v1], a[v2] = a1, a2
        capas, n = capas_MA(geo, ch, a1, a2, anchas)
        if sum(capas[-1][0]) != a1 + geo['K'] - 1:
            return 'masa final', amin
        if not control_capas(capas):
            return 'anidamiento', amin
        if completo:
            res = verifica(multicomplejo_rapido(capas), hvec(m, L, a), n)
            if res != 'ok':
                return res, amin
    return 'ok', amin


# ------------------------------------------------------------------ multicomplejo rapido (mismo conjunto)
def multicomplejo_rapido(capas):
    """Mismo conjunto que construye_arriba.multicomplejo, sin repetir celdas.
    E(w) = {(u, v) : v < l_i y u < W - l_i para algun corte l_i}: para cada v, u < W - (menor corte > v)."""
    G = set()
    z0 = 0
    for comp, tau in capas:
        W = sum(comp)
        cs = sorted(cortes(comp))
        filas = []
        j = 0
        for v in range(cs[-1] if cs else 0):
            while cs[j] <= v:
                j += 1
            filas.append((v, W - cs[j]))
        for z in range(z0, z0 + tau):
            for v, umax in filas:
                for u in range(umax):
                    G.add((u, v, z))
        z0 += tau
    return G


# ------------------------------------------------------------------ perfiles de capacidad exactos
def perfil_H_MA(geo):
    """H_s = (n - s) - anchos de torres = (K - 1 + g_M) + (k_A - s) - x1(s) - x2(s), s = 1..k_A (indice 0 sin uso)."""
    kA = geo['kA']
    return [None] + [geo['K'] - 1 + geo['gM'] + (kA - s) - geo['x1'][s - 1] - geo['x2'][s - 1] for s in range(1, kA + 1)]


def datos_MT(m, L, v1, v2):
    """Teorema MT con L_0 = v1 v2 (r = 2): k, perfil exacto H_s = u_0 + (k - s) - #{saltos >= s}, demandas."""
    L0 = recta_por(L, v1, v2)
    ext = set(range(m)) - set(L0)
    k, u0 = len(ext), len(L0) - 2
    Z = []
    for v in (v1, v2):
        gs = [len([x for x in R if x in ext]) for R in L if v in R and tuple(R) != L0]
        Z += saltos(gs)
    H = [None] + [u0 + (k - s) - sum(1 for z in Z if z >= s) for s in range(1, k + 1)]
    rem = [R for R in L if v1 not in R and v2 not in R and tuple(R) != L0]
    return k, H, nu_from_ms([len(R) - 1 for R in rem])


def perfil_H_F(geo):
    """Perfil de la construccion F (fusion): fase A igual que MA; fase B (g_M pisos) con H_s = K - 1."""
    return perfil_H_MA(geo) + [geo['K'] - 1] * geo['gM']
