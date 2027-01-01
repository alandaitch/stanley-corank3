"""Verificacion exhaustiva del Teorema H via D en todas las restricciones de PG(2,q).
Para cada subconjunto S no colineal de PG(2,q) y cada p en S con dos rectas o mas:
tablero MT, D original con (C1)+(C2), criterio OD, y la Conjetura F cuando vale (HM).
Separa los pares con (HM) (p en una recta maxima de S) y sin (HM).
Uso: python3 exhaustivo_pg.py q [procesos]"""
import sys
from collections import Counter
from multiprocessing import Pool
from comun import pg_rectas, restringir, tablero_MT_desde_rectas, run_original_D, verify_chains_C1_C2, check_criterio_OD
from fase1 import fase1

ESTADO = {}


def trabajo(args):
    q, ini, fin = args
    if q not in ESTADO:
        ESTADO[q] = pg_rectas(q)
    pts, R = ESTADO[q]
    n = len(pts)
    cnt = Counter()
    ejemplo = {}
    for mask in range(ini, fin):
        sub = [i for i in range(n) if mask >> i & 1]
        if len(sub) < 3:
            continue
        L = restringir(R, sub)
        if max(len(x) for x in L) == len(sub):
            continue
        cnt["espacios"] += 1
        for ip in range(len(sub)):
            if sum(1 for x in L if ip in x) < 2:
                continue
            T = tablero_MT_desde_rectas(L, ip)
            J = len(T["nu"]) - 1
            if J < 1 or T["k"] < 2:
                cnt["pares_triviales"] += 1
                continue
            k, r, holes, nu, e = T["k"], T["r"], T["holes"], T["nu"], T["e"]
            hm = r >= J + 1
            clave = "HM" if hm else "fuera"
            cnt[f"pares_{clave}"] += 1
            ok, ch, razon, W = run_original_D(k, r, holes, nu)
            ok = ok and verify_chains_C1_C2(k, r, holes, nu, ch)
            cnt[f"D_{clave}"] += ok
            if not ok:
                ejemplo.setdefault("falla", (mask, ip, razon))
                continue
            cnt[f"OD_{clave}"] += check_criterio_OD(k, r, holes, nu)["ok_od"]
            if hm:
                F = fase1(k, r, holes, nu)
                if F["fase2"]:
                    m = e - F["W"] - F["x1"]
                    cnt["conjF_viola"] += (m < 0)
                    if "conjF_min" not in ejemplo or m < ejemplo["conjF_min"][0]:
                        ejemplo["conjF_min"] = (m, mask, ip)
    return cnt, ejemplo


def main():
    q = int(sys.argv[1])
    procesos = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    n = len(pg_rectas(q)[0])
    total = 1 << n
    paso = max(1, total // (procesos * 32))
    tareas = [(q, i, min(total, i + paso)) for i in range(0, total, paso)]
    if procesos > 1:
        with Pool(procesos) as pool:
            res = pool.map(trabajo, tareas)
    else:
        res = [trabajo(t) for t in tareas]
    cnt = Counter()
    ejemplo = {}
    for c, ej in res:
        cnt.update(c)
        for kk, v in ej.items():
            if kk == "falla":
                ejemplo.setdefault(kk, v)
            elif kk not in ejemplo or v[0] < ejemplo[kk][0]:
                ejemplo[kk] = v
    print(f"PG(2,{q}): {n} puntos, {total} subconjuntos: {dict(sorted(cnt.items()))}")
    for kk in sorted(ejemplo):
        print("   ", kk, ejemplo[kk])


if __name__ == "__main__":
    main()
