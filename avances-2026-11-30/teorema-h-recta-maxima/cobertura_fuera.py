"""Cobertura de los teoremas probados fuera de (HM) (g_1 <= J).
Clases: P2a (q_1 = 0); R2 sola (la ronda 1 paga todo); HF(a) (q_1 = 1, h = 0); HE (q_1 = 1, h = 1);
HF(b) (q_1 = 1, h >= 2, condicion sobre g_1, g_2, J); sin cubrir.
Fuentes: catalogo |N| <= 10 y PG(2,q) al azar (mismas fuentes que parte2_mide.py).
Uso: python3 cobertura_fuera.py"""
import random
from collections import Counter
from comun import catalogo, tablero_MT_desde_rectas, run_original_D, verify_chains_C1_C2, pg_rectas, restringir
from parte2_mide import fuera_subcaso, ronda1_ofertas


def clase(T):
    k, r, holes, nu = T["k"], T["r"], T["holes"], T["nu"]
    J = len(nu) - 1
    h = len(holes)
    f = ronda1_ofertas(k, r, holes, J)
    q1 = 0
    while q1 < J and nu[q1 + 1] >= f[q1 + 1]:
        q1 += 1
    if q1 == 0:
        return "P2a (q_1 = 0)"
    if all(nu[i] == f[i] for i in range(1, q1 + 1)):
        return "R2 sola (la ronda 1 paga todo)"
    if q1 >= 2:
        return f"sin cubrir: q_1 >= 2 (g_1={r}, h={h})"
    if h == 0:
        return "HF(a) (q_1 = 1, h = 0)"
    if h == 1:
        return "HE (q_1 = 1, h = 1)"
    g1, g2 = r, h + 1
    if g1 >= 3 and (g2 <= g1 - 2 or (g2 == g1 - 1 and 3 * g1 >= J + 8) or (g2 == g1 and 3 * g1 >= 2 * J + 7)):
        return "HF(b) (q_1 = 1, h >= 2)"
    return f"sin cubrir: q_1 = 1 (g_1={r}, h={h})"


def main():
    rng = random.Random(20261201)
    cnt = Counter()
    for m, L in catalogo(10):
        for p in range(m):
            if sum(1 for x in L if p in x) < 2:
                continue
            T = tablero_MT_desde_rectas(L, p)
            if not fuera_subcaso(T):
                continue
            c = clase(T)
            cnt[c] += 1
            cnt["casos"] += 1
            if c.startswith("sin cubrir"):
                k, r, holes, nu = T["k"], T["r"], T["holes"], T["nu"]
                ok, ch, razon, W = run_original_D(k, r, holes, nu)
                ok = ok and verify_chains_C1_C2(k, r, holes, nu, ch)
                print(f"   sin cubrir (catalogo m={m}): rayos={T['rays']} k={k} J={len(nu) - 1} nu={nu[1:]} "
                      f"e={T['e']} D termina={ok}", flush=True)
    print("Catalogo |N| <= 10 fuera de (HM):", flush=True)
    for kk in sorted(cnt):
        print(f"   {kk}: {cnt[kk]}", flush=True)
    for q, M, NT in [(4, 13, 300), (5, 18, 300), (7, 25, 200), (7, 40, 150), (8, 40, 100), (9, 50, 80)]:
        cnt = Counter()
        pts, R = pg_rectas(q)
        for _ in range(NT):
            sub = rng.sample(range(len(pts)), M)
            L = restringir(R, sub)
            if max(len(x) for x in L) == M:
                continue
            for p in rng.sample(range(M), 6):
                if sum(1 for x in L if p in x) < 2:
                    continue
                T = tablero_MT_desde_rectas(L, p)
                if fuera_subcaso(T):
                    cnt[clase(T)] += 1
                    cnt["casos"] += 1
        print(f"PG(2,{q}) M={M} fuera de (HM): {dict(sorted(cnt.items()))}", flush=True)


if __name__ == "__main__":
    main()
