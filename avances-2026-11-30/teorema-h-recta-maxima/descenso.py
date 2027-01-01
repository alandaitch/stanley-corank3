"""Descenso por vecindario completo (alternar un punto) desde configuraciones tipo S_q en PG(2,q).
Minimiza la holgura de D (ver busqueda_local.evalua). Informa toda falla de D.
Uso: python3 descenso.py q reinicios semilla"""
import sys
import random
from comun import pg_rectas
from busqueda_local import evalua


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
    for it in range(reinicios):
        R2 = por_p[1 + rng.randrange(q)]
        Y = set(x for x in R2 if x != p)
        for l in rng.sample(sin_p, rng.choice([1, 1, 2, 3])):
            Y |= set(x for x in l if x not in L0)
        for x in otros:
            if rng.random() < rng.choice([0.0, 0.02, 0.05]):
                Y.add(x)
        val, T = evalua(R, list(L0), Y, p)
        if val is None:
            continue
        while True:
            mejor = (val, None)
            for x in otros:
                Y2 = set(Y) ^ {x}
                if len(Y2) < 3:
                    continue
                v2, T2 = evalua(R, list(L0), Y2, p)
                if v2 is not None and v2 < mejor[0]:
                    mejor = (v2, x)
            if mejor[1] is None:
                break
            Y ^= {mejor[1]}
            val, T = evalua(R, list(L0), Y, p)
            if val == -1000:
                print("FALLA D:", q, sorted(Y), T["rays"], sorted(T["tam"], reverse=True), flush=True)
                return
        if peor is None or val < peor[0]:
            peor = (val, T["rays"][:8], T["k"], len(T["nu"]) - 1, sorted(T["tam"], reverse=True)[:6], T["e"], len(Y))
    print(f"q={q} reinicios={reinicios}: peor holgura={peor}", flush=True)


if __name__ == "__main__":
    main()
