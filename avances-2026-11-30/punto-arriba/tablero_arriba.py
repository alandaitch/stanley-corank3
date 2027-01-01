"""Teorema H por la variante "punto pesado borrado arriba" (p fuera de L_0).
Tablero: K filas de largo k' (menos un agujero en k' si lo hay) y una fila de cada largo en [1,k'-1] menos los
saltos de torre z'_c = sum_i (m_i - c)^+ sobre TODAS las rectas por p (m_i = |L_i| - 1).
Demandas: rectas que no pasan por p y distintas de L_0.
Compara con el tablero del Teorema MT (L_0 = recta mas larga por p)."""
import os, sys, pickle
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, "..", "..", "avances-2026-11-29", "algoritmo-t")))
from control_teorema_od import run_original_D, verify_chains_C1_C2, nu_from_ms

BASE = os.path.normpath(os.path.join(AQUI, "..", ".."))

def todas_las_rectas(m, big):
    L = [tuple(x) for x in big]
    cub = set()
    for x in big:
        for u in x:
            for v in x:
                if u < v: cub.add((u, v))
    for u in range(m):
        for v in range(u + 1, m):
            if (u, v) not in cub: L.append((u, v))
    return L

def tablero_arriba(m, L, p, L0):
    K = len(L0); kp = m - K - 1
    ms_p = [len(x) - 1 for x in L if p in x]
    hmax = max(ms_p)
    Z = [sum(max(0, mi - c) for mi in ms_p) for c in range(1, hmax)]
    r = K - sum(1 for z in Z if z == kp)
    holes = [z for z in Z if z < kp]
    assert all(z <= kp for z in Z)
    ms = [len(x) - 1 for x in L if p not in x and tuple(x) != tuple(L0)]
    return kp, r, holes, nu_from_ms(ms)

def tablero_MT(m, L, p):
    rays = sorted([len(x) - 1 for x in L if p in x], reverse=True)
    g1, rest = rays[0], rays[1:]
    k = sum(rest)
    holes = [sum(max(0, g - u) for g in rest) for u in range(1, max(rest))] if rest else []
    ms = [len(x) - 1 for x in L if p not in x]
    return k, g1, holes, nu_from_ms(ms)

def corre(k, r, holes, nu):
    if len(nu) <= 1 or max(nu) == 0:
        return True, 0
    ok, ch, razon, W = run_original_D(k, r, holes, nu)
    return ok and verify_chains_C1_C2(k, r, holes, nu, ch), razon

if __name__ == "__main__":
    c10 = pickle.load(open(os.path.join(BASE, "catalog3_10.pkl"), "rb"))
    for m in range(4, 11):
        pares = arriba_ok = arriba_larga_ok = mt_ok = alguno = 0
        fallos = []
        for big in c10[m]:
            L = todas_las_rectas(m, big)
            Kmax = max(len(x) for x in L)
            for p in range(m):
                if len([x for x in L if p in x]) < 2: continue
                pares += 1
                # MT
                k, r, holes, nu = tablero_MT(m, L, p)
                okm = corre(k, r, holes, nu)[0] if k >= 2 else True
                mt_ok += okm
                # arriba con toda recta L0 que no pasa por p (y N - p de rango 3)
                oks = []
                for L0 in L:
                    if p in L0: continue
                    if len(L0) == m - 1: continue      # N - L0 = {p}: trivial
                    kp, r2, h2, nu2 = tablero_arriba(m, L, p, L0)
                    if kp < 1: continue
                    oks.append((len(L0), corre(kp, r2, h2, nu2)[0]))
                a_ok = any(o for _, o in oks)
                larga = [o for K0, o in oks if K0 == max((K1 for K1, _ in oks), default=0)]
                arriba_ok += a_ok
                arriba_larga_ok += any(larga)
                alguno += (a_ok or okm)
                if not (a_ok or okm): fallos.append((big, p))
        print(f"m={m:2d} pares={pares:6d} MT={mt_ok:6d} arriba(alguna L0)={arriba_ok:6d} arriba(L0 mas larga)={arriba_larga_ok:6d} alguno={alguno:6d} fallos={len(fallos)}", flush=True)
