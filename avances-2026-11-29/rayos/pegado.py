"""Pegado transversal: pila D' de Q = N - p, con un ladrillo al final, pegada a la escalera de rayos.

Idea. Sea Gamma_Q la pila fina de Q que da D' (Teorema A). Su cara x = 0 es
{(y, z): y < (W - z - 1) - ultima parte del piso z+1}.
Sea E(pi) la escalera de un orden pi de los rayos, puesta en el plano (y, z).
Si la cara cabe en E(pi), entonces ([0,a) x E(pi)) union (Gamma_Q + a e_1) es un ideal puro
con funcion de Hilbert h(N(a)^*), para todo a >= 1 (Lema P con los ejes permutados).
La cara cabe si y solo si la ultima parte del piso s mide al menos rho(s) = l(s-1) - s,
donde l(s-1) es la menor suma parcial de pi que es >= s.
"""
import itertools
from collections import Counter

import rayos as R


def q_de(rectas, m, p):
    """Rectas de Q = N - p, con los puntos renumerados 0..m-2."""
    ren = {x: i for i, x in enumerate(x for x in range(m) if x != p)}
    out = []
    for L in rectas:
        T = tuple(sorted(ren[x] for x in L if x != p))
        if len(T) >= 2:
            out.append(T)
    return out


def cadenas_simple(K, k, tam_sec):
    """D' para un espacio simple: K filas de longitud k y una de cada longitud 1..k-1."""
    dem = R.demandas([t + 0 for t in tam_sec]) if tam_sec else []
    # demandas R_i = sum (|M| - 1 - i)^+ sobre las secundarias: igual que E_i.
    filas = [k] * K + list(range(1, k))
    return R.cadenas(filas, k, dem), dem


def pisos_simple(chs, K, k, ultimo):
    """Composiciones de n - s, s = 1..k, con la cadena `ultimo` como ultima parte."""
    n = K + k
    orden = [c for c in range(len(chs)) if c != ultimo]
    pared = [[1 + len(chs[c]), c] for c in orden]
    usados = sum(x[0] for x in pared) + (1 + len(chs[ultimo]) if ultimo is not None else 0)
    assert usados <= n - 1
    pared += [[1, None] for _ in range(n - 1 - usados)]
    if ultimo is not None:
        pared.append([1 + len(chs[ultimo]), ultimo])
    pisos = []
    for s in range(1, k + 1):
        assert sum(x[0] for x in pared) == n - s
        pisos.append([x[0] for x in pared])
        if s == k:
            break
        afect = [idx for idx, x in enumerate(pared)
                 if x[1] is not None and x[0] >= 2 and s in chs[x[1]]]
        nueva = []
        for idx, x in enumerate(pared):
            if idx in afect:
                assert chs[x[1]].count(s) == 1
                nueva.append([x[0] - 1, x[1]] if x[0] - 1 >= 2 else [1, None])
                if idx != afect[-1]:
                    nueva.append([1, None])
            else:
                nueva.append(x)
        if not afect:
            for idx in range(len(nueva)):
                if nueva[idx][0] == 1 and nueva[idx][1] is None and idx != len(nueva) - 1:
                    del nueva[idx]
                    break
            else:
                assert nueva[-1][0] == 1
                del nueva[-1]
        pared = nueva
    return pisos


def diente(pi, s):
    """rho(s) = l - s, con l la menor suma parcial propia de pi que es >= s. None si no existe."""
    acc = 0
    for g in pi[:-1]:
        acc += g
        if acc >= s:
            return acc - s
    return None


def escalera_yz(pi):
    """E(pi) en el plano (y, z): y < W - l_i, z < l_i."""
    W = sum(pi)
    pts = set()
    acc = 0
    for g in pi[:-1]:
        acc += g
        for z in range(acc):
            for y in range(W - acc):
                pts.add((y, z))
    return pts


def ideal_pegado(pisosQ, pi, a):
    """([0,a) x E(pi)) union (Gamma_Q + a e_1)."""
    E = escalera_yz(pi)
    G = R.ideal_de_pisos(pisosQ)
    cara = {(y, z) for (x, y, z) in G if x == 0}
    if not cara <= E:
        return None
    I = {(x, y, z) for (y, z) in E for x in range(a)}
    I |= {(x + a, y, z) for (x, y, z) in G}
    return I


def ordenes_candidatos(rayos):
    """Ordenes de rayos: uno al final, el resto decreciente."""
    out = []
    vistos = set()
    for g in sorted(set(rayos), reverse=True):
        resto = sorted(rayos, reverse=True)
        resto.remove(g)
        pi = tuple(resto) + (g,)
        if pi not in vistos:
            vistos.add(pi)
            out.append(pi)
    return out


def probar(rectas, m, p, pesos=(1, 2, 4), verifica=True):
    """Devuelve (estado, detalle). estado: 'ok', 'colineal', 'sin dominio'."""
    W = m - 1
    rq = q_de(rectas, m, p)
    if any(len(L) == W for L in rq):
        return "colineal", None
    rayos = sorted((len(L) - 1 for L in rectas if p in L), reverse=True)
    Kmax = max(len(L) for L in rq)
    for L0 in [L for L in rq if len(L) == Kmax][:1]:
        K = len(L0)
        k = W - K
        sec = [len(L) for L in rq if L != L0]
        chs, dem = cadenas_simple(K, k, sec)
        assert chs is not None, "D' fallo en Q"
        cand = list(range(len(chs))) if chs else [None]
        for ult in cand:
            pisos = pisos_simple(chs, K, k, ult) if chs else [[1] * (W - s) for s in range(1, k + 1)]
            assert R.ventanas_ok(pisos)
            for pi in ordenes_candidatos(rayos):
                if pi[-1] > K:
                    continue
                bien = True
                for s in range(1, k + 1):
                    d = diente(pi, s)
                    if d is None or pisos[s - 1][-1] < d:
                        bien = False
                        break
                if not bien:
                    continue
                if verifica:
                    for a in pesos:
                        I = ideal_pegado(pisos, pi, a)
                        assert I is not None
                        pes = [1] * m
                        pes[p] = a
                        ok, motivo = R.verificar_ideal(I, R.hvec(pes, rectas))
                        assert ok, (motivo, p, pi, a)
                return "ok", (pi, ult)
    return "sin dominio", None
