# Experimento 7: cadenas con capas ocultas y sin nacimientos (tablero de D′ de (n, K)).
# Patrones dc (finos abajo) e inv (gruesos abajo). Toda recta terminal. Verifica contra h.
import sys, json, random
from base import *
from cadenas import resolver, armar_cadenas, pisos
from collections import Counter
semilla, cuantos, nmin, nmax, patron = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
rng = random.Random(semilla)
out = open("exp7_%s_%d.log" % (patron, semilla), "w")
cats = {m: catalogo(m) for m in (6, 7, 8, 9)}
C = Counter(); vistos = set(); c = 0
while c < cuantos:
    if rng.random() < 0.6:
        m = rng.choice([7, 8, 8, 9, 9, 9]); lines = rng.choice(cats[m]); pts = list(range(m))
    else:
        q = rng.choice([3, 5]); m = rng.randint(9, 13); pts, lines = sub_pg(q, m, rng)
    w = {p: rng.choice([1, 2]) for p in pts}
    n = sum(w.values())
    if n > nmax or n < nmin:
        continue
    c += 1
    hh = target_h(Geo(pts, lines, w))
    for L0 in lines:
        n, K, sec = perfil(lines, w, L0)
        f = sum(1 for p in pts if w[p] == 1 and p not in L0)
        g = sum(1 for p in pts if w[p] == 2 and p not in L0)
        if f + g == 0:
            continue
        taus = [1]*f + [2]*g if patron == "dc" else [2]*g + [1]*f
        key = (n, K, tuple(sec), tuple(taus))
        if key in vistos:
            continue
        vistos.add(key)
        tabla, why = resolver(n, K, sec, taus, tl=30)
        if tabla is not None:
            try:
                fl = pisos(n, K, taus, armar_cadenas(tabla))
                if any(len(comp) < 2 for _, comp in fl):
                    why = "piso de una parte"
                elif not all(nested_ok(fl[i][1], fl[i+1][1], fl[i+1][0]) for i in range(len(fl) - 1)):
                    why = "no anidado"
                else:
                    why = check_ideal(stack_ideal(fl), hh)[1]
            except AssertionError as e:
                why = "armado: %s" % (e,)
        C[why if why in ("ok", "infactible", "tiempo") else "otro:" + why[:30]] += 1
        if why != "ok":
            print(json.dumps({"pts": sorted(pts), "rectas": [sorted(L) for L in lines if len(L) > 2], "w": [w[p] for p in sorted(pts)],
                              "L0": sorted(L0), "n": n, "K": K, "sec": sec, "taus": taus, "res": why}), file=out, flush=True)
print(dict(C), file=out, flush=True)
print(patron, dict(C))
