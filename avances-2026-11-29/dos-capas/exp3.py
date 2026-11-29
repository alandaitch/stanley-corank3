# Experimento 3: sistemas de ladrillos (ILP chico) para el patrón de dos capas, toda recta terminal.
# Modos de nacimiento: "1" sólo en el piso 1; "f" pisos 1..f+1. Cada pila se verifica contra h.
import sys, json, random, time
from base import *
from ladrillos import resolver, armar, disponer
semilla, cuantos, nmax, modo = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
rng = random.Random(semilla)
out = open("exp3_%s_%d.log" % (modo, semilla), "w")
cats = {m: catalogo(m) for m in (6, 7, 8, 9)}
vistos = {}
from collections import Counter
C = Counter()
c = 0
while c < cuantos:
    m = rng.choice([6, 7, 8, 8, 9, 9, 9])
    lines = rng.choice(cats[m])
    w = {p: rng.choice([1, 2]) for p in range(m)}
    n = sum(w.values())
    if n > nmax:
        continue
    c += 1
    hh = target_h(Geo(range(m), lines, w))
    for L0 in lines:
        n, K, sec = perfil(lines, w, L0)
        f = sum(1 for p in range(m) if w[p] == 1 and p not in L0)
        g = sum(1 for p in range(m) if w[p] == 2 and p not in L0)
        if f + g == 0:
            continue
        key = (n, K, tuple(sec), f)
        if key in vistos:
            continue
        taus = [1]*f + [2]*g
        nac = (1,) if modo == "1" else tuple(range(1, f + 2)) if f + 1 <= f + g else tuple(range(1, f + 1))
        tabla, why = resolver(n, K, sec, taus, nacimientos=nac)
        if tabla is not None:
            try:
                fl = disponer(n, K, taus, armar(tabla))
                if any(len(comp) < 2 for _, comp in fl):
                    why = "piso de una parte"
                elif not all(nested_ok(fl[i][1], fl[i+1][1], fl[i+1][0]) for i in range(len(fl) - 1)):
                    why = "no anidado"
                else:
                    why = check_ideal(stack_ideal(fl), hh)[1]
            except AssertionError as e:
                why = "armado: %s" % (e,)
        vistos[key] = why
        C[why if why in ("ok", "infactible", "piso de una parte", "tiempo") else "otro"] += 1
        if why != "ok":
            print(json.dumps({"m": m, "rectas": [sorted(L) for L in lines if len(L) > 2], "w": [w[p] for p in range(m)],
                              "L0": sorted(L0), "n": n, "K": K, "sec": sec, "f": f, "g": g, "res": why}), file=out, flush=True)
print(dict(C), file=out, flush=True)
print(dict(C))
