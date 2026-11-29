import pickle, sys
from collections import Counter
F = pickle.load(open(sys.argv[1], "rb"))
st = Counter(); peor = {}
def upd(k, v, f):
    if k not in peor or v < peor[k][0]: peor[k] = (v, f["m"], f["gi"], f["bits"], f["x"], f["K"], f["u0"], f["a0"])
for f in F:
    reg = f["reg"]; x = f["x"]; K = f["K"]
    JO = max(f["mi"]) - 1 if f["mi"] else 0; JE = max(f["me"]) - 1 if f["me"] else 0
    slack = f["bO"] + 2 * f["bE"]
    ev = [r for r in reg if r["proc"] == "E"]; od = [r for r in reg if r["proc"] == "O"]
    st["corridas"] += 1
    if JE >= 1 and ev:
        st["par activo"] += 1
        e0 = ev[0]
        if e0["full"] < 2 * JE + 2: st["par empieza sin 2JE+2 filas x"] += 1
        if e0["u1"] < x: st["par: primera oferta nivel1 < x"] += 1
        upd("full-(2JE+2) al empezar par", e0["full"] - (2 * JE + 2), f)
    for r in reg:
        if not r["desc"]: st["descenso falla " + r["proc"]] += 1
        b = 1 if r["proc"] == "O" else 2
        # margen de (F6) en unidades: slack + p - [par] - (W+Y)
        mg = slack + r["p"] - (b == 2) - (r["W"] + r["Y"])
        upd("F6u " + r["proc"], mg, f)
        upd("filas sobrantes " + r["proc"], r["m"] - (2 * r["p"] + b), f)
        # W+Yp vs slack (pares reserva-fila libre mayor)
        upd("slack+p-(W+Yp) " + r["proc"], slack + r["p"] - (r["W"] + r["Yp"]), f)
    # odd chains vs u0
    upd("u0 - nO", f["u0"] - f["nO"], f)
    Wf = reg[-1]["Wdesc"] if reg and "Wdesc" in reg[-1] else None
    if Wf:
        tot = sum(Wf.values())
        upd("slack - Wtotal", slack - tot, f)
        upd("2S - (x + Wreg+Wsal)", slack - (x + Wf["reg"] + Wf["sal"]), f)
        upd("x - Winc", x - Wf["inc"], f)
print(st)
for k, v in sorted(peor.items()): print(k, v)
