"""revision_cw2_lib: geometrías L ∪ R con R cualquiera, pilas (P1), condiciones CW″.

Código propio del revisor (Claude Opus 5.5). Ningún humano lo revisó.
Usa solo la biblioteca de verificación de otra IA (gp5_4_ag_lib) para el chequeo final.
"""
import os
import random
import sys
from itertools import combinations, permutations

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
import gp5_4_ag_lib as AG  # noqa: E402

# Tipos de R: (cantidad de puntos, rectas largas como tuplas de índices)
TIPOS = {
    "gp4": (4, []),
    "gp5": (5, []),
    "t4": (4, [(0, 1, 2)]),
    "t5": (5, [(0, 1, 2)]),
    "t6": (6, [(0, 1, 2)]),
    "tt5": (5, [(0, 1, 2), (0, 3, 4)]),
    "tt6": (6, [(0, 1, 2), (0, 3, 4)]),
    "tdis6": (6, [(0, 1, 2), (3, 4, 5)]),
    "c4_4": (4, [(0, 1, 2, 3)]),
    "c4_5": (5, [(0, 1, 2, 3)]),
    "c4_6": (6, [(0, 1, 2, 3)]),
    "c4t6": (6, [(0, 1, 2, 3), (0, 4, 5)]),
    "c5": (5, [(0, 1, 2, 3, 4)]),
}


class Geo:
    """Espacio lineal finito (matroide simple de rango 3) dado por sus rectas largas."""

    def __init__(self, points, big):
        self.points = list(points)
        lines = []
        for b in big:
            b = frozenset(b) & frozenset(self.points)
            if len(b) >= 2 and b not in lines:
                lines.append(b)
        cov = set()
        for b in lines:
            for p, q in combinations(sorted(b), 2):
                assert (p, q) not in cov, "dos rectas comparten dos puntos"
                cov.add((p, q))
        for p, q in combinations(sorted(self.points), 2):
            if (p, q) not in cov:
                lines.append(frozenset((p, q)))
        self.lines = lines

    def classes(self, Q, j):
        Q = set(Q)
        out = []
        for l in self.lines:
            if j in l:
                c = frozenset((l & Q) - {j})
                if c:
                    out.append(c)
        assert sum(len(c) for c in out) == len(Q) - 1
        return out

    def rank3(self, Q):
        Q = set(Q)
        if len(Q) < 3:
            return False
        return not any(Q <= l for l in self.lines)

    def sub(self, P):
        P = set(P)
        return Geo([p for p in self.points if p in P], [l & P for l in self.lines if len(l & P) >= 3])


def geometria(tipo, rng, nlibres=None, modo_anf=None):
    """Devuelve (geo, R, L, info). Anfitriones al azar: propio, compartido o ausente."""
    k, largas = TIPOS[tipo]
    R = ["r%d" % i for i in range(k)]
    rl = [frozenset(R[i] for i in t) for t in largas]
    cub = set()
    for t in rl:
        for p, q in combinations(sorted(t), 2):
            cub.add((p, q))
    for p, q in combinations(R, 2):
        if (p, q) not in cub:
            rl.append(frozenset((p, q)))
    anf = {}
    L = []
    orden = list(range(len(rl)))
    rng.shuffle(orden)
    sin = set(orden)
    for i in orden:
        if i not in sin:
            continue
        sin.discard(i)
        x = rng.random() if modo_anf is None else modo_anf
        if x < 0.25:
            continue  # sin anfitrión
        h = "h%d" % len(L)
        L.append(h)
        anf[i] = h
        if x < 0.55:
            cand = [j for j in sin if not (rl[i] & rl[j])]
            if cand:
                j = rng.choice(cand)
                sin.discard(j)
                anf[j] = h
    if nlibres is None:
        nlibres = rng.choice([0, 0, 1, 2])
    for t in range(nlibres):
        L.append("f%d" % t)
    t = nlibres
    while len(L) < 2:
        L.append("f%d" % t)
        t += 1
    big = [frozenset(L)] + [rl[i] | ({anf[i]} if i in anf else set()) for i in range(len(rl))]
    geo = Geo(R + L, big)
    info = {"tipo": tipo, "largas": [sorted(b) for b in rl if len(b) >= 3],
            "anf": {"".join(sorted(rl[i])): anf[i] for i in anf}, "libres": nlibres}
    return geo, R, L, info


def masa(a, S):
    return sum(a[p] for p in S)


def cortes(ws):
    out, s = [], 0
    for w in ws[:-1]:
        s += w
        out.append(s)
    return out


def lema4_ok(prev, nxt, aj):
    C = cortes(prev)
    return all(any(lp <= l <= lp + aj for l in C) for lp in cortes(nxt))


def buscar_pila(geo, a, sigma, rng, presupuesto=20000, todas_si=720):
    """DFS sobre órdenes de clases por etapa. Pila de 'geo' que borra sigma. None si no halla."""
    Qs = []
    Q = set(geo.points)
    for r in sigma:
        if not geo.rank3(Q):
            return None
        Qs.append((r, geo.classes(Q, r)))
        Q.discard(r)
    if geo.rank3(Q):
        return None
    cnt = [0]

    def opciones(cl):
        n = len(cl)
        if n <= 6 and len(cl) and 1:
            ps = [list(p) for p in permutations(cl)]
            if len(ps) <= todas_si:
                rng.shuffle(ps)
                return ps
        out = []
        for _ in range(300):
            p = list(cl)
            rng.shuffle(p)
            out.append(p)
        return out

    def dfs(s, prev):
        if s == len(Qs):
            return []
        r, cl = Qs[s]
        for pi in opciones(cl):
            cnt[0] += 1
            if cnt[0] > presupuesto:
                return None
            ws = [masa(a, c) for c in pi]
            if prev is not None and not lema4_ok(prev, ws, a[r]):
                continue
            rest = dfs(s + 1, ws)
            if rest is not None:
                return [(r, pi)] + rest
        return None
    return dfs(0, None)


def rayos(geo, u, R):
    Rs = set(R)
    return [frozenset(l & Rs) for l in geo.lines if u in l and (l & Rs)]


def PS(a, orden):
    out, s = [], 0
    for c in orden:
        s += masa(a, c)
        out.append(s)
    return out


def c1(a, ou, ov, v):
    """u afuera, v adentro."""
    pu, pv = PS(a, ou), PS(a, ov)
    return all(any(lp <= l <= lp + a[v] for l in pu) for lp in pv)


def c_ventana(a, orden, C, anchos):
    """Para cada s: hay M en PS con C_s <= M <= C_s + ancho_s."""
    p = PS(a, orden)
    return all(any(Cs <= M <= Cs + w for M in p) for Cs, w in zip(C, anchos))


def dist_ventana(a, orden, C, anchos):
    """Mayor distancia (sobre s) del mejor M a la ventana. 0 si vale."""
    p = PS(a, orden)
    peor = 0
    for Cs, w in zip(C, anchos):
        d = min(0 if Cs <= M <= Cs + w else (Cs - M if M < Cs else M - Cs - w) for M in p)
        peor = max(peor, d)
    return peor


def datos_pila(a, pila):
    C, s = [], 0
    f, u = [], []
    for r, pi in pila:
        s += a[r]
        C.append(s)
        f.append(masa(a, pi[0]))
        u.append(masa(a, pi[-1]))
    return C, f, u


def etapas_cert(geo, R, L, Z, X, oz, ox, pila):
    """Etapas para full_check_3axis. oz, ox: dict punto -> orden de rayos."""
    vivosL = set(L)
    et = []
    for u in Z:
        vivosL.discard(u)
        et.append((u, 2, (0, 1), list(oz[u]) + [frozenset(vivosL)]))
    for u in X:
        vivosL.discard(u)
        et.append((u, 0, (2, 1), list(ox[u]) + [frozenset(vivosL)]))
    for q, pi in pila:
        et.append((q, 1, (2, 0), list(pi)))
    return et


def condiciones(a, Z, X, oz, ox, C, f, u):
    """Devuelve dict de condiciones: lista de (nombre, vale)."""
    res = []
    for t in range(len(Z) - 1):
        res.append(("C1z%d" % t, c1(a, oz[Z[t]], oz[Z[t + 1]], Z[t + 1])))
    for t in range(len(X) - 1):
        res.append(("C1x%d" % t, c1(a, ox[X[t]], ox[X[t + 1]], X[t + 1])))
    if X:
        res.append(("C2", c_ventana(a, ox[X[-1]], C, f)))
    if Z:
        res.append(("C3", c_ventana(a, oz[Z[-1]], C, u)))
    return res
