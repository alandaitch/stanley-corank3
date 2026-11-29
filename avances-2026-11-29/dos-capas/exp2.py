# Experimento 2: sistemas de cadenas con capas ocultas para el patrón de dos capas.
# Catálogo de 6 a 9 puntos, pesos al azar, toda recta terminal. Verifica cada pila contra h.
import sys, json, random, time
from base import *
from cadenas import resolver, armar_cadenas, pisos
semilla, cuantos, nmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(semilla)
out = open("exp2_%d.log" % semilla, "w")
cats = {m: catalogo(m) for m in (6, 7, 8, 9)}
vistos = {}
tot = ok = 0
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
        if key not in vistos:
            taus = [1]*f + [2]*g
            tabla, why = resolver(n, K, sec, taus)
            if tabla is not None:
                try:
                    fl = pisos(n, K, taus, armar_cadenas(tabla))
                    if any(len(comp) < 2 for _, comp in fl):
                        why = "piso de una parte"
                    else:
                        why = check_ideal(stack_ideal(fl), hh)[1]
                except AssertionError as e:
                    why = "armado: %s" % (e,)
            vistos[key] = why
            tot += 1; ok += (why == "ok")
            if why != "ok":
                print(json.dumps({"m": m, "rectas": [sorted(L) for L in lines if len(L) > 2], "w": [w[p] for p in range(m)],
                                  "L0": sorted(L0), "n": n, "K": K, "sec": sec, "f": f, "g": g, "res": why}), file=out, flush=True)
print("perfiles", tot, "ok", ok, file=out, flush=True)
print("perfiles", tot, "ok", ok)
