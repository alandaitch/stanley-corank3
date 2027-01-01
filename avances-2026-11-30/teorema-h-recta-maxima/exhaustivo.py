"""Verificacion exhaustiva en familias de PG(2,q) con p en una recta maxima.
F2(q): S = {p} u L_0 u R_2 u X, con L_0 y R_2 rectas completas por p y X cualquier subconjunto del resto.
F3(q): S = {p} u L_0 u Y, con L_0 recta completa por p e Y cualquier subconjunto de PG(2,q) fuera de L_0.
En ambas, L_0 es recta maxima de S: siempre vale (HM).
Para cada S: D original con (C1)+(C2), Conjetura F, criterios HA, HB (forma exacta) y OD.
Uso: python3 exhaustivo.py familia q [procesos]"""
import sys
from collections import Counter
from multiprocessing import Pool
from comun import (pg_rectas, restringir, tablero_MT_desde_rectas, en_subcaso, run_original_D, verify_chains_C1_C2,
                   check_criterio_OD)
from fase1 import fase1
from cobertura_criterios import criterio_B

ESTADO = {}


def prepara(familia, q):
    pts, R = pg_rectas(q)
    p = pts.index((0, 0, 1))
    por_p = [l for l in R if p in l]
    L0 = sorted(por_p[0])
    if familia == "F2":
        base = sorted(set(L0) | set(por_p[1]))
    else:
        base = L0
    libres = [x for x in range(len(pts)) if x not in set(base)]
    return dict(R=R, p=p, base=base, libres=libres)


def trabajo(args):
    familia, q, ini, fin = args
    if (familia, q) not in ESTADO:
        ESTADO[(familia, q)] = prepara(familia, q)
    E = ESTADO[(familia, q)]
    R, p, base, libres = E["R"], E["p"], E["base"], E["libres"]
    cnt = Counter()
    peor = {}
    for mask in range(ini, fin):
        Y = [libres[i] for i in range(len(libres)) if mask >> i & 1]
        sub = sorted(base + Y)
        L = restringir(R, sub)
        if max(len(x) for x in L) == len(sub):
            continue
        T = tablero_MT_desde_rectas(L, sub.index(p))
        J = len(T["nu"]) - 1
        if J < 1 or T["k"] < 2:
            cnt["trivial"] += 1
            continue
        assert en_subcaso(T)
        k, r, holes, nu, e = T["k"], T["r"], T["holes"], T["nu"], T["e"]
        cnt["casos"] += 1
        ok, ch, razon, W = run_original_D(k, r, holes, nu)
        ok = ok and verify_chains_C1_C2(k, r, holes, nu, ch)
        cnt["D_termina"] += ok
        if not ok:
            cnt["FALLA"] += 1
            peor.setdefault("falla", (mask, razon))
            continue
        ha = (J == 1 or nu[2] < k)
        hb = False if ha else criterio_B(k, r, holes, nu, e)[1]
        od = check_criterio_OD(k, r, holes, nu)["ok_od"]
        cnt["HA"] += ha
        cnt["HB"] += hb
        cnt["OD"] += od
        cnt["HA_o_HB_o_OD"] += (ha or hb or od)
        if not (ha or hb or od):
            peor.setdefault("sin_cubrir", (mask, T["rays"][:6], k, J))
        F = fase1(k, r, holes, nu)
        if F["fase2"]:
            cnt["faseII"] += 1
            mF = e - F["W"] - F["x1"]
            cnt["conjF_viola"] += (mF < 0)
            if "conjF" not in peor or mF < peor["conjF"][0]:
                peor["conjF"] = (mF, mask, T["rays"][:6], k, J, e)
            m2 = e - F["W"] - F["Dp"]
            if "faseII" not in peor or m2 < peor["faseII"][0]:
                peor["faseII"] = (m2, mask, T["rays"][:6], k, J, e)
    return cnt, peor


def main():
    familia = sys.argv[1]
    q = int(sys.argv[2])
    procesos = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    E = prepara(familia, q)
    n = len(E["libres"])
    total = 1 << n
    paso = max(1, total // (procesos * 16))
    tareas = [(familia, q, i, min(total, i + paso)) for i in range(0, total, paso)]
    cnt = Counter()
    peor = {}
    if procesos > 1:
        with Pool(procesos) as pool:
            resultados = pool.map(trabajo, tareas)
    else:
        resultados = [trabajo(t) for t in tareas]
    for c, pr in resultados:
        cnt.update(c)
        for kk, v in pr.items():
            if kk in ("falla", "sin_cubrir"):
                peor.setdefault(kk, v)
            elif kk not in peor or v[0] < peor[kk][0]:
                peor[kk] = v
    print(f"{familia}(q={q}): {n} puntos libres, {total} subconjuntos: {dict(sorted(cnt.items()))}")
    for kk in sorted(peor):
        print("   ", kk, peor[kk])


if __name__ == "__main__":
    main()
