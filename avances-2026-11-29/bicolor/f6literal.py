# (F6) literal en filas finas: S + p - W - Y > 0 en cada ronda del proceso par (que corre segundo).
# W = W_u/2, S = (b_O+2b_E)/2, Y = pares (reserva, fila libre mayor) en filas finas ~ Yp/4; Y' = (F - área mínima)/2.
import pickle, sys
from fractions import Fraction as Fr
for fn in sys.argv[1:]:
    F = pickle.load(open(fn, "rb")); peor = None; peor2 = None; neg = 0; neg2 = 0; tot = 0
    for f in F:
        slack = f["bO"] + 2 * f["bE"]; malo = False; malo2 = False
        for r in f["reg"]:
            if r["proc"] != "E": continue
            mg = Fr(slack, 2) + r["p"] - Fr(r["W"], 2) - Fr(r["Yp"], 4)
            mg2 = Fr(slack, 2) + r["p"] - Fr(r["W"], 2) - Fr(r["Y"], 2)
            malo |= mg <= 0; malo2 |= mg2 <= 0
            if peor is None or mg < peor[0]: peor = (mg, f["m"], f["gi"], f["bits"], f["x"], f["K"], f["u0"], f["a0"], r["p"], r["m"])
            if peor2 is None or mg2 < peor2[0]: peor2 = (mg2, f["m"], f["gi"], f["bits"], f["x"], f["K"], f["u0"], f["a0"], r["p"], r["m"])
        tot += 1; neg += malo; neg2 += malo2
    print(fn, "corridas", tot, "con (F6) literal violada (Y por pares):", neg, "peor", peor)
    print(fn, "              con (F6) violada (Y por área):", neg2, "peor", peor2)
