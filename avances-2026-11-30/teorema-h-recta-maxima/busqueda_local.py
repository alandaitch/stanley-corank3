"""Busqueda local adversaria de fallas de D en el subcaso.
Familia F3: S = {p} u L_0 u Y dentro de PG(2,q), con L_0 recta completa por p e Y fuera de L_0.
Toda recta tiene a lo sumo q+1 puntos: L_0 es recta maxima de S y la mas larga por p (subcaso garantizado).
Objetivo a minimizar: holgura final de D medida como
  - si D falla: -1000 (se informa el caso);
  - si hay Fase II (nivel 1 solo): e - W' - D_pares (= 2 (S_par - mu));
  - si no: e - W (desperdicio total).
Uso: python3 busqueda_local.py q pasos reinicios semilla"""
import sys
import random
from comun import pg_rectas, restringir, tablero_MT_desde_rectas, en_subcaso, run_original_D, verify_chains_C1_C2
from fase1 import fase1


def evalua(R, base_pts, Y, ip_global):
    sub = sorted(set(base_pts) | set(Y))
    L = restringir(R, sub)
    ip = sub.index(ip_global)
    T = tablero_MT_desde_rectas(L, ip)
    if not en_subcaso(T) or T["k"] < 2:
        return None, T
    k, r, holes, nu = T["k"], T["r"], T["holes"], T["nu"]
    ok, ch, razon, W = run_original_D(k, r, holes, nu)
    if not ok or not verify_chains_C1_C2(k, r, holes, nu, ch):
        return -1000, T
    F = fase1(k, r, holes, nu)
    if F["fase2"]:
        return T["e"] - F["W"] - F["Dp"], T
    return T["e"] - W, T


def main():
    q = int(sys.argv[1]); pasos = int(sys.argv[2]); reinicios = int(sys.argv[3]); semilla = int(sys.argv[4])
    rng = random.Random(semilla)
    pts, R = pg_rectas(q)
    p = pts.index((0, 0, 1))
    L0 = [l for l in R if p in l][0]
    otros = [x for x in range(len(pts)) if x not in L0]
    mejor_global = None
    for rr in range(reinicios):
        # arranque: una recta por p (R_2) y una recta sin p, mas algunos puntos al azar
        R2 = [l for l in R if p in l][1 + rr % q]
        Fs = [l for l in R if p not in l]
        Y = set(x for x in R2 if x != p)
        for l in rng.sample(Fs, rng.randint(1, 2)):
            Y |= set(x for x in l if x not in L0)
        Y |= set(x for x in otros if x != p and rng.random() < rng.choice([0.0, 0.03, 0.08]))
        val, T = evalua(R, list(L0), Y, p)
        if val is None:
            continue
        for _ in range(pasos):
            x = rng.choice(otros)
            if x == p:
                continue
            Y2 = set(Y)
            if x in Y2:
                Y2.remove(x)
            else:
                Y2.add(x)
            if len(Y2) < 3:
                continue
            v2, T2 = evalua(R, list(L0), Y2, p)
            if v2 is None:
                continue
            if v2 <= val or rng.random() < 0.02:
                Y, val, T = Y2, v2, T2
            if val == -1000:
                break
        if mejor_global is None or val < mejor_global[0]:
            mejor_global = (val, len(Y) + q + 1, T["rays"][:8], T["k"], len(T["nu"]) - 1, sorted(T["tam"], reverse=True)[:8], T["e"])
        if val == -1000:
            print("FALLA D ENCONTRADA:", "q", q, "Y", sorted(Y), "rays", T["rays"], "tam", sorted(T["tam"], reverse=True), flush=True)
            break
    print(f"q={q} pasos={pasos} reinicios={reinicios} semilla={semilla}: peor holgura={mejor_global}", flush=True)


if __name__ == "__main__":
    main()
