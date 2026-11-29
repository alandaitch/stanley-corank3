# Niveles i >= 2 del proceso par que siguen activos tras una ronda sin haber cobrado nunca x (hipótesis del Lema D2).
import pickle, sys
for fn in sys.argv[1:]:
    F = pickle.load(open(fn, "rb")); malos = 0; tot = 0; ej = None
    for f in F:
        x = f["x"]; ev = [r for r in f["reg"] if r["proc"] == "E" and "q" in r]
        if not ev: continue
        tot += 1; JE = ev[0]["p"]; bad = False
        for i in range(2, JE + 1):
            rondas = [r for r in ev if r["p"] >= i]          # rondas con el nivel i activo
            if len(rondas) < 2: continue
            cobra_x = any(r["q"] >= i and min(x, r["fp"] + r["p"] - i) == x for r in rondas)
            if not cobra_x: bad = True
        malos += bad
        if bad and ej is None: ej = (f["m"], f["gi"], f["bits"], x, f["K"], f["u0"], f["a0"])
    print(fn, "corridas con proceso par:", tot, "con un nivel i>=2 activo en dos rondas sin cobrar x:", malos, "ejemplo", ej)
