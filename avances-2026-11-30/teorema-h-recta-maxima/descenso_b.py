"""Descenso adversario para el margen del Teorema B exacto: e - W' - x_1' al comenzar la Fase II
(x_1' = mayor fila libre). Si ese margen es negativo, B exacto no aplica; se informa si D termina igual.
Uso: python3 descenso_b.py q reinicios semilla"""
import sys
import random
from comun import pg_rectas, restringir, tablero_MT_desde_rectas, en_subcaso, run_original_D, verify_chains_C1_C2
from fase1 import fase1


def evalua(R, L0, Y, p):
    sub = sorted(set(L0) | set(Y))
    L = restringir(R, sub)
    T = tablero_MT_desde_rectas(L, sub.index(p))
    if not en_subcaso(T) or T["k"] < 2:
        return None, T, None
    k, r, holes, nu = T["k"], T["r"], T["holes"], T["nu"]
    ok, ch, razon, W = run_original_D(k, r, holes, nu)
    ok = ok and verify_chains_C1_C2(k, r, holes, nu, ch)
    F = fase1(k, r, holes, nu)
    if not F["fase2"]:
        return T["e"] - W + 1000, T, ok   # sin Fase II: no interesa
    return T["e"] - F["W"] - F["x1"], T, ok


def main():
    q = int(sys.argv[1]); reinicios = int(sys.argv[2]); semilla = int(sys.argv[3])
    rng = random.Random(semilla)
    pts, R = pg_rectas(q)
    p = pts.index((0, 0, 1))
    por_p = [l for l in R if p in l]
    L0 = por_p[0]
    otros = [x for x in range(len(pts)) if x not in L0 and x != p]
    sin_p = [l for l in R if p not in l]
    peor = None
    for _ in range(reinicios):
        R2 = por_p[1 + rng.randrange(q)]
        Y = set(x for x in R2 if x != p)
        for l in rng.sample(sin_p, rng.choice([1, 1, 2, 3])):
            Y |= set(x for x in l if x not in L0)
        for x in otros:
            if rng.random() < rng.choice([0.0, 0.02, 0.05]):
                Y.add(x)
        val, T, ok = evalua(R, L0, Y, p)
        if val is None:
            continue
        while True:
            mejor = (val, None)
            for x in otros:
                Y2 = set(Y) ^ {x}
                if len(Y2) < 3:
                    continue
                v2, T2, ok2 = evalua(R, L0, Y2, p)
                if v2 is not None and v2 < mejor[0]:
                    mejor = (v2, x)
            if mejor[1] is None:
                break
            Y ^= {mejor[1]}
            val, T, ok = evalua(R, L0, Y, p)
        if peor is None or val < peor[0]:
            peor = (val, ok, T["rays"][:8], T["k"], len(T["nu"]) - 1, sorted(T["tam"], reverse=True)[:6], T["e"])
    print(f"q={q} reinicios={reinicios}: peor margen e-W'-x1'={peor[0]} (D termina={peor[1]}) datos={peor[2:]}", flush=True)


if __name__ == "__main__":
    main()
