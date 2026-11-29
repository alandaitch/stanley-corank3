"""Pegado mixto: pila D' de Q = N - p con su primera cadena al final, pegada a un tablero de torre mixta.

Lema G' (RESULTADO.md). Sea B un ideal de orden plano con funcion de Hilbert H_P.
Sea Gamma' un ideal puro de Q con funcion de Hilbert H_Q y cara x = 0 contenida en B.
Si toda esquina de B de grado menor que W - 2 esta en la cara, entonces
([0,a) x B) union (Gamma' + a e_1) es puro con funcion de Hilbert h(N(a)^*), para todo a >= 1.

Torre mixta con umbral theta: los valores >= theta van por capas (no crecientes);
despues cada rayo visible baja de min(g, theta) - 1 a 0; al final los rayos ocultos bajan completos.
Condiciones sobre la ultima parte lam_s de la pila de Q (pisos s = 1..kQ):
  (1) lam_s >= j_s;
  (2) si s es esquina (j_{s+1} >= j_s o s es el ultimo) y j_s > 0: j_s >= 2, s <= kQ y lam_s = j_s.
"""
import itertools
from collections import Counter

import rayos as R
import pegado as P


def torre_mixta(visibles, ocultos, theta):
    """Sucesion j: capas para valores >= theta, luego descensos truncados, luego ocultos completos."""
    altos = []
    for g in visibles:
        altos.extend(range(theta, g))
    altos.sort(reverse=True)
    js = list(altos)
    for g in sorted(visibles, key=lambda x: -min(x, theta)):
        js.extend(range(min(g, theta) - 1, -1, -1))
    for g in ocultos:
        js.extend(range(g - 1, -1, -1))
    return js


def condiciones(js, lam, kQ, vivo=None):
    """Controla (1) y (2). lam[s-1] = ultima parte del piso s de Q, para s <= kQ."""
    kB = len(js)
    for s in range(1, kB + 1):
        j = js[s - 1]
        if s < kB and js[s] < j - 1:
            return False                       # el tablero no es un ideal de orden
        if s <= kQ and lam[s - 1] < j:
            return False
        esquina = (s == kB) or (js[s] >= j)
        if esquina and j > 0:
            if s > kQ or lam[s - 1] != j:
                return False
            if j < 2:
                return False               # en una esquina defectuosa pedimos j >= 2: el ladrillo vive
    return kQ <= kB


def tablero_yz(js, W):
    return {(y, z) for z in range(len(js)) for y in range(W - (z + 1) - js[z])}


def ideal_mixto(pisosQ, js, W, a):
    B = tablero_yz(js, W)
    G = R.ideal_de_pisos(pisosQ)
    cara = {(y, z) for (x, y, z) in G if x == 0}
    assert cara <= B
    I = {(x, y, z) for (y, z) in B for x in range(a)}
    I |= {(x + a, y, z) for (x, y, z) in G}
    return I


def planes(rayos, K, exts):
    """Planes de torre: (nombre, visibles, ocultos, theta, final).

    final: un rayo de tamano <= K que no entra en la torre.
    theta: umbral de la torre mixta. Candidatos: H - 1, H2 - 1, final - 1 y el descenso puro.
    Ademas el plan puro que oculta los rayos mayores de masa total <= K.
    El control de las condiciones (1) y (2) decide si el plan sirve.
    """
    rs = sorted(rayos, reverse=True)
    ex = list(exts)                                # la primera es L0 si L0 es exterior
    H = max(ex)
    H2 = max(ex[1:]) if len(ex) > 1 else 2
    out = []
    vistos = set()
    for final in sorted(set(rs), reverse=True):
        if final > K:
            continue
        vis = list(rs)
        vis.remove(final)
        if not vis:
            continue
        for theta in sorted({max(2, H - 1), max(2, H2 - 1, final - 1), max(2, final - 1), max(2, max(vis) + 1)}):
            clave = (final, theta)
            if clave in vistos:
                continue
            vistos.add(clave)
            out.append(("mixto", tuple(vis), (), theta, final))
    fuera = []
    tot = 0
    resto = []
    for g in rs:
        if tot + g <= K:
            fuera.append(g)
            tot += g
        else:
            resto.append(g)
    if fuera and resto:
        out.append(("puro", tuple(resto), tuple(fuera[1:]), max(rs) + 1, fuera[0]))
    return out


def presupuesto_simple(K, k, sec):
    """Hipotesis del Lema 16': b >= floor(k/2) + C(J,2) + J, con J = max(sec) - 2 y b = #secundarias."""
    from math import comb
    J = max(sec) - 2 if sec else 0
    if J <= 0:
        return True
    return len(sec) >= k // 2 + comb(J, 2) + J


def dos_partes_simple(K, k, sec):
    """Hipotesis del Lema 16': K >= J + 2, o R_{K-1} < k - (J + 1 - K)."""
    J = max(sec) - 2 if sec else 0
    if K >= J + 2:
        return True
    if K < 2:
        return False
    RK1 = sum(max(0, l - K) for l in sec)          # R_{K-1} = sum (l - 1 - (K-1))^+
    return RK1 < k - (J + 1 - K)


def opciones_L0(rayos, exts, solo_maxima=True):
    """Tamanos posibles de la recta final L0 de Q: la maxima; y, si se pide, las exteriores no maximas."""
    lineasQ = [g for g in rayos if g >= 2] + list(exts)
    K = max(lineasQ)
    out = [K]
    if not solo_maxima:
        for x in sorted(set(exts), reverse=True):
            if 3 <= x < K:
                out.append(x)                      # exteriores no maximas, de mayor a menor
    return lineasQ, out


def probar(rectas, m, p, pesos=(1, 3), verifica=True, solo_maxima=True):
    """Devuelve (estado, detalle). estado: 'ok', 'colineal', 'no'.

    solo_maxima=False permite tambien L0 = exterior mayor aunque no sea recta maxima de Q.
    En ese caso el Teorema A no garantiza las cadenas: el programa las calcula y las controla.
    """
    W = m - 1
    rq = P.q_de(rectas, m, p)
    if any(len(L) == W for L in rq):
        return "colineal", None
    rayos = [len(L) - 1 for L in rectas if p in L]
    exts = [len(L) for L in rectas if p not in L]
    lineasQ, tams = opciones_L0(rayos, exts, solo_maxima)
    for K in tams:
        kQ = W - K
        sec = sorted(lineasQ, reverse=True)
        sec.remove(K)
        if K < max(lineasQ) and not (presupuesto_simple(K, kQ, sec) and dos_partes_simple(K, kQ, sec)):
            continue                               # Lema 16': hipotesis numericas para L0 no maxima
        chs, dem = P.cadenas_simple(K, kQ, sec)
        if chs is None:
            continue
        ex2 = sorted(exts, reverse=True)
        if K < max(lineasQ):
            ex2.remove(K)                      # L0 es exterior: va primero en la lista
            ex2 = [K] + ex2
        for caso, vis, ocu, theta, final in planes(rayos, K, ex2):
            js = torre_mixta(vis, ocu, theta)
            if chs:
                pisos = P.pisos_simple(chs, K, kQ, 0)
            else:
                pisos = [[1] * (W - s) for s in range(1, kQ + 1)]
            if any(len(c) < 2 for c in pisos):
                continue
            lam = [c[-1] for c in pisos]
            if not condiciones(js, lam, kQ):
                continue
            if verifica:
                assert R.ventanas_ok(pisos)
                for a in pesos:
                    I = ideal_mixto(pisos, js, W, a)
                    pes = [1] * m
                    pes[p] = a
                    ok, motivo = R.verificar_ideal(I, R.hvec(pes, rectas))
                    assert ok, (motivo, caso, p, a, js)
            return "ok", (caso, theta, K, final)
    return "no", None


def probar_perfil(rayos, exts, solo_maxima=True):
    """Version por perfil, sin armar pisos. rayos: tamanos sin p; exts: tamanos de las exteriores.

    Usa que la ultima parte del piso s es el ladrillo de la primera cadena de D'(Q):
    lam_s = 1 + #{etiquetas >= s} mientras vive, y 1 despues.
    """
    W = sum(rayos)
    lineasQ, tams = opciones_L0(rayos, exts, solo_maxima)
    if max(lineasQ) == W:
        return "colineal"
    for K in tams:
        kQ = W - K
        sec = sorted(lineasQ, reverse=True)
        sec.remove(K)
        if K < max(lineasQ) and not (presupuesto_simple(K, kQ, sec) and dos_partes_simple(K, kQ, sec)):
            continue                               # Lema 16': hipotesis numericas para L0 no maxima
        chs, dem = P.cadenas_simple(K, kQ, sec)
        if chs is None:
            continue
        ex2 = sorted(exts, reverse=True)
        if K < max(lineasQ):
            ex2.remove(K)
            ex2 = [K] + ex2
        ch = chs[0] if chs else []
        cuenta = [0] * (kQ + 2)
        for lab in ch:
            cuenta[lab] += 1
        lam = [1] * kQ
        vivos = 0
        for s in range(kQ, 0, -1):
            vivos += cuenta[s]
            lam[s - 1] = 1 + vivos if (ch and ch[0] >= s) else 1
        if kQ >= 1 and lam[kQ - 1] >= K:
            continue                               # el ultimo piso tendria una sola parte
        for caso, vis, ocu, theta, final in planes(list(rayos), K, ex2):
            js = torre_mixta(vis, ocu, theta)
            if condiciones(js, lam, kQ):
                return "ok"
    return "no"
