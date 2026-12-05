"""Caza en espacios lineales abstractos (abstracto.py) dentro del subcaso r = g_1 >= J + 1.
Para cada caso: corre D original, verifica (C1)+(C2), evalua el criterio OD y las desigualdades candidatas.
Uso: python3 caza_abstracta.py N semilla [modo]"""
import sys
import random
from collections import Counter
from abstracto import genera
from comun import (tablero_MT_desde_rectas, en_subcaso, run_original_D, verify_chains_C1_C2, check_criterio_OD,
                   ronda1, es_espacio_lineal)


def parametros(rng, modo):
    if modo == "sq":  # estilo S_q: A y B_2 largos, rayos cortos, una recta larga y muchos triangulos
        g1 = rng.randint(3, 16)
        g2 = rng.randint(2, g1)
        t = rng.randint(1, g1 - 1)
        G = [g2] + [rng.choice([1, 1, 1, 2]) for _ in range(t)]
        J2 = min(g1 + 1, 1 + len(G))
        return g1, G, rng.randint(0, 3), [rng.randint(4, max(4, J2))], rng.randint(0, g1 * g2 * 2), list(range(0, len(G) + 1))
    if modo == "mixto":
        g1 = rng.randint(3, 14)
        nr = rng.randint(2, 12)
        G = sorted([rng.randint(1, g1) for _ in range(nr)], reverse=True)
        return g1, G, rng.randint(0, 8), list(range(4, min(g1 + 1, nr + 1) + 1)) or [3], rng.randint(0, 300), None
    if modo == "denso":
        g1 = rng.randint(4, 12)
        nr = rng.randint(4, 12)
        G = sorted([rng.randint(2, g1) for _ in range(nr)], reverse=True)
        return g1, G, rng.randint(5, 40), list(range(4, min(g1 + 1, nr + 1) + 1)) or [3], rng.randint(50, 600), None
    raise ValueError(modo)


def main():
    N = int(sys.argv[1]); semilla = int(sys.argv[2]); modo = sys.argv[3] if len(sys.argv) > 3 else "mixto"
    rng = random.Random(semilla)
    cnt = Counter()
    peores = {}
    for _ in range(N):
        g1, G, nl, tl, ntri, fm = parametros(rng, modo)
        tl = [s for s in tl if s <= g1 + 1] or [3]
        m, L = genera(rng, g1, G, nl, tl, ntri, forzar_max=fm)
        T = tablero_MT_desde_rectas(L, 0)
        if not en_subcaso(T):
            cnt["fuera"] += 1
            continue
        if T["rays"][0] != g1:
            cnt["L0_distinta"] += 1
        k, r, holes, nu = T["k"], T["r"], T["holes"], T["nu"]
        if k < 2:
            continue
        J = len(nu) - 1
        ok, ch, razon, W = run_original_D(k, r, holes, nu)
        ok = ok and verify_chains_C1_C2(k, r, holes, nu, ch)
        cnt["casos"] += 1
        if not ok:
            cnt["FALLA_D"] += 1
            print("FALLA D", "rays", T["rays"], "tam", sorted(T["tam"], reverse=True)[:10], razon, flush=True)
            assert es_espacio_lineal(m, L)
            continue
        c = check_criterio_OD(k, r, holes, nu)
        cnt["OD"] += c["ok_od"]
        q1, W1, res, nu1, libres = ronda1(k, r, holes, nu)
        cl = "q1=%d" % min(q1, 3)
        cnt[cl] += 1
        Bp = k + (J - 1) * (J - 2) // 2 + sum(min(z, J - 1) for z in holes)
        if q1 <= 1:
            for nom, val in (("e-Bp", T["e"] - Bp), ("e-W1-k", T["e"] - W1 - k), ("e-W", T["e"] - W)):
                kk = (cl, nom)
                if kk not in peores or val < peores[kk][0]:
                    peores[kk] = (val, T["rays"][:6], k, r, holes[-5:], nu[:6], T["e"], W1)
        else:
            for nom, val in (("e-W", T["e"] - W), ("mr1", c["mr1"])):
                kk = (cl, nom)
                if kk not in peores or val < peores[kk][0]:
                    peores[kk] = (val, T["rays"][:6], k, r, holes[-5:], nu[:6], T["e"], W1)
    print(f"modo={modo} N={N} semilla={semilla}: {dict(cnt)}")
    for kk in sorted(peores):
        print("  ", kk, peores[kk])


if __name__ == "__main__":
    main()
