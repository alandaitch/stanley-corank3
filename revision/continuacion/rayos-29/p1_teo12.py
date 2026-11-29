"""Control de los Teoremas 1 y 2 y del Corolario 2.1 por enumeración exhaustiva.

Para (N,p,L) chicos y un peso a: enumera TODAS las pilas finas de N(a) con k=W-g_L pisos
(masa final a+g_L) cuyo ideal tiene función de Hilbert h(N(a)^*).
Poda con (C) (Lema 0, controlado aparte en p1_lema0.py); cada pila hallada se verifica directo.
Luego: (T2) cada pila tiene forma torre + pared de dos lados; (T1) el tablero extraído
da pilas válidas para a' = 1..W+2.
Uso: python3 p1_teo12.py mmin mmax [modo]   modo = W (a=W) o W-1 (a=W-1) o ambos.
"""
import sys, pickle, os, itertools
from p1_lib import *

BASE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))


def objetivos(m, rectas, p, a, k):
    n = m - 1 + a
    t = sum(1 for R in rectas if p in R)
    masas = [len(R) - 1 + a if p in R else len(R) for R in rectas]
    obj = {}
    for mu in range(2, n + 1):
        obj[mu] = sum(1 for x in masas if x > mu) - (t - 1) * (a > mu) - (1 if n - k > mu else 0)
    return obj


def comps_con_presupuesto(M, pres):
    """Composiciones de M con al menos 2 partes, partes >=2 limitadas por pres."""
    out = []
    cur = []

    def rec(rest):
        if rest == 0:
            if len(cur) >= 2:
                out.append(tuple(cur))
            return
        for w in range(1, rest + 1):
            if w >= 2 and pres.get(w, 0) <= 0:
                continue
            if w >= 2:
                pres[w] -= 1
            cur.append(w)
            rec(rest - w)
            cur.pop()
            if w >= 2:
                pres[w] += 1
    rec(M)
    return out


def enumerar(m, rectas, p, a, k, limite=200000):
    n = m - 1 + a
    obj = objetivos(m, rectas, p, a, k)
    if any(v < 0 for v in obj.values()):
        return []
    res = []
    pres = dict(obj)

    def rec(s, pila):
        if len(res) > limite:
            return
        if s > k:
            if all(v == 0 for v in pres.values()):
                res.append(list(pila))
            return
        M = n - s
        # cota: partes >=2 restantes deben caber: no podamos más fino
        for comp in comps_con_presupuesto(M, pres):
            if pila:
                A = set(cortes(pila[-1]))
                if any(l2 not in A and l2 + 1 not in A for l2 in cortes(comp)):
                    continue
            for w in comp:
                if w >= 2:
                    pres[w] -= 1
            pila.append(comp)
            rec(s + 1, pila)
            pila.pop()
            for w in comp:
                if w >= 2:
                    pres[w] += 1
    rec(1, [])
    return res


def forma_tablero(m, rectas, p, L, a, pila):
    """Devuelve (torre j, paredes I, D) o None si la pila no tiene la forma."""
    W = m - 1
    gL, otros, ext = perfil(m, rectas, p, L)
    J, I, D = [], [], []
    for s, comp in enumerate(pila, start=1):
        grandes = [i for i, w in enumerate(comp) if w >= a]
        if len(grandes) != 1:
            return None, "piso %d con %d partes >= a" % (s, len(grandes))
        i = grandes[0]
        J.append(comp[i] - a)
        I.append(tuple(comp[:i]))
        D.append(tuple(reversed(comp[i + 1:])))
    multi = sorted(J)
    want = sorted(x for g in otros for x in range(g))
    if multi != want:
        return None, "multiconjunto de torre"
    # P2 por lado
    def psums(c):
        s, o = 0, set()
        for w in c:
            s += w
            o.add(s)
        return o
    for side in (I, D):
        for s in range(len(side) - 1):
            A = psums(side[s])
            for l in psums(side[s + 1]):
                if l not in A and l + 1 not in A:
                    return None, "P2"
    # P3
    cnt = {}
    for side in (I, D):
        for c in side:
            for w in c:
                if w >= 2:
                    cnt[w] = cnt.get(w, 0) + 1
    for mu in range(2, max(ext) + 3):
        bmu = sum(1 for l in ext if l > mu)
        if cnt.get(mu, 0) != bmu:
            return None, "P3 mu=%d" % mu
    for s in range(len(pila)):
        if sum(I[s]) + sum(D[s]) != W - (s + 1) - J[s] or sum(I[s]) + sum(D[s]) < 1:
            return None, "P1"
    return (J, I, D), "ok"


def pila_de_tablero(J, I, D, a):
    return [list(I[s]) + [a + J[s]] + list(reversed(D[s])) for s in range(len(J))]


LIM = 200000


def main():
    mmin, mmax = int(sys.argv[1]), int(sys.argv[2])
    modo = sys.argv[3] if len(sys.argv) > 3 else "W"
    global LIM
    LIM = int(sys.argv[4]) if len(sys.argv) > 4 else 200000
    cat = pickle.load(open(os.path.join(BASE, "catalog3_10.pkl"), "rb"))
    stats = dict(casos=0, pilas=0, t2_fallas=0, t1_fallas=0, con_tablero=0)
    for m in range(mmin, mmax + 1):
        for big in cat[m]:
            if any(len(L) == m for L in big):
                continue
            rectas = completar(m, [list(L) for L in big])
            assert es_espacio(m, rectas)
            W = m - 1
            vistos = set()
            for p in range(m):
                for L in [R for R in rectas if p in R]:
                    gL, otros, ext = perfil(m, rectas, p, L)
                    key = (gL, tuple(otros), tuple(ext))
                    if key in vistos:
                        continue
                    vistos.add(key)
                    k = W - gL
                    alist = [W] if modo == "W" else [W - 1] if modo == "W-1" else [W - 1, W]
                    for a in alist:
                        if a < 1:
                            continue
                        stats["casos"] += 1
                        hc = {}
                        pilas = enumerar(m, rectas, p, a, k, LIM)
                        for pila in pilas:
                            ok, msg = verificar_pila(m, rectas, p, a, pila, hc)
                            assert ok, (msg, pila)
                            stats["pilas"] += 1
                            tab, why = forma_tablero(m, rectas, p, L, a, pila)
                            if tab is None:
                                stats["t2_fallas"] += 1
                                if stats["t2_fallas"] <= 5:
                                    print("NO TABLERO a=%d W=%d" % (a, W), key, pila, why)
                                continue
                            for a2 in range(1, W + 3):
                                ok2, msg2 = verificar_pila(m, rectas, p, a2, pila_de_tablero(*tab, a2), hc)
                                if not ok2:
                                    stats["t1_fallas"] += 1
                                    print("T1 FALLA", key, tab, a2, msg2)
                        if pilas:
                            stats["con_tablero"] += 1
        print(m, stats, flush=True)


if __name__ == "__main__":
    main()
