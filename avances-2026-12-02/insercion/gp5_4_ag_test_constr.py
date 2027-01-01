"""gp5_4_ag_test_constr: prueba las construcciones de gp5_4_ag_constr.

Trabajo de una IA. Ningún humano revisó este código.
Para cada instancia al azar y cada rotulado (a, b, c, d) del cuadrángulo:
 - si valen las hipótesis de una construcción, la pila debe pasar el Lema 4
   (check_1axis) y, en una muestra, el chequeo completo de Γ;
 - se cuenta además cuántas veces la pila pasa sin las hipótesis.
Al final: cobertura (instancias con alguna construcción válida).
Uso: python3 gp5_4_ag_test_constr.py SEMILLA CANTIDAD MAXPESO
"""
import random
import sys
from itertools import permutations
from collections import Counter
from gp5_4_ag_lib import Geo, QUAD, check_1axis, full_check_1axis
from gp5_4_ag_constr import build, qf_conditions


def hyp(a, lab, mode):
    w = lambda p: a.get(p, 0)
    if not qf_conditions(a, lab):
        return False
    A_, b, c, d = lab
    if mode == "sin_e":
        return True
    if mode == "primero":
        hb = w("h" + b[1])
        from gp5_4_ag_constr import qf_base
        Z = qf_base(lab)[2]
        return all(w(A_) >= w(x) for x in (b, c, d)) and (
            hb == 0 or w(d) <= hb <= w(d) + w(c) or hb + w(Z) <= w(c))
    if mode == "ultimo":
        return all(w("e") <= w(x) for x in (b, c, d))
    if mode == "primero_espejo":
        hd = w("h" + d[1])
        from gp5_4_ag_constr import qf_base
        Z = qf_base(lab)[2]
        return all(w(A_) >= w(x) for x in (b, c, d)) and (
            hd == 0 or w(d) <= hd <= w(d) + w(c) or hd + w(Z) <= w(c))
    if mode == "tercero":
        return w("e") <= w(b) and w("e") <= w(c) and w("e") >= w(d)


def gen(rng, mx):
    while True:
        pres = {x for x in ("A", "B", "C", "h1", "h2", "h3", "h4") if rng.random() < 0.6}
        nf = rng.randint(0, 2)
        if len(pres) + nf >= 2 and len([x for x in pres if x in "ABC"]) + nf >= 1:
            break
    g = Geo(pres, nf)
    a = {p: rng.randint(1, mx) for p in g.points}
    if rng.random() < 0.5:
        for u in g.L:
            if rng.random() < 0.5:
                a[u] = rng.randint(1, 4 * mx)
    return g, a


def main():
    seed, cnt, mx = map(int, sys.argv[1:4])
    rng = random.Random(seed)
    stats = Counter()
    cover = Counter()
    full_done = Counter()
    inst_hyp = Counter()
    for it in range(cnt):
        g, a = gen(rng, mx)
        g0 = Geo(g.present, len([x for x in g.L if x[0] == "f"]), with_e=False)
        covered = set()
        withhyp = set()
        for lab in permutations(QUAD):
            for mode in ("sin_e", "primero", "primero_espejo", "ultimo", "tercero"):
                if mode == "sin_e":
                    # el cuadrángulo sin e y sin h (necesita |L'| >= 2)
                    if len(g0.L) < 2:
                        continue
                    st = build(g0, lab, mode)
                    ok, msg = check_1axis(g0, a, st)
                else:
                    st = build(g, lab, mode)
                    ok, msg = check_1axis(g, a, st)
                h = hyp(a, lab, mode)
                stats[(mode, "hip" if h else "sin_hip", ok)] += 1
                if h:
                    withhyp.add(mode)
                if h and not ok:
                    print("FALLA con hipótesis:", mode, lab, sorted(g.present), a, msg)
                    return
                if ok and mode != "sin_e":
                    covered.add(mode)
                if ok and h and full_done[mode] < 100:
                    gg = g0 if mode == "sin_e" else g
                    ok2, msg2 = full_check_1axis(gg, a, st)
                    assert ok2, (mode, lab, a, msg2)
                    full_done[mode] += 1
        cover[tuple(sorted(covered))] += 1
        for m in withhyp:
            inst_hyp[m] += 1
        if covered:
            inst_hyp["cubierta"] += 1
    for k, v in sorted(stats.items(), key=str):
        print(k, v)
    print("cobertura de N por modo:", dict(cover))
    print("instancias con hipótesis (algún rótulo):", dict(inst_hyp))
    print("chequeos completos de Γ por modo:", dict(full_done))


if __name__ == "__main__":
    main()
