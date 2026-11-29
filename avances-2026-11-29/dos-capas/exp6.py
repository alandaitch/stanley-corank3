# Experimento 6: perfil real. Fija las partes finas al perfil de la pila real del mismo orden.
#   dc: unidades exteriores primero (finos abajo). inv: dobles exteriores primero (finos arriba).
# Modelo de ladrillos con nacimientos en todo piso. Toda recta terminal. Verifica contra h.
import sys, json, random
from base import *
from ladrillos import resolver, armar, disponer
from collections import Counter
semilla, cuantos, nmin, nmax, patron = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
rng = random.Random(semilla)
out = open("exp6_%s_%d.log" % (patron, semilla), "w")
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
        Ue = [p for p in pts if w[p] == 1 and p not in L0]
        X = [p for p in pts if w[p] == 2 and p not in L0]
        f, g = len(Ue), len(X)
        if f == 0 or g == 0:
            continue
        tams = []
        for L in lines:
            if L == L0:
                continue
            e = sum(1 for p in L if p in Ue)
            wl = sum(w[p] for p in L)
            if patron == "dc":
                tams += [wl - i for i in range(1, e + 1)]          # w-1, ..., w-e
            else:
                r = wl - 2*sum(1 for p in L if p in X)
                tams += [r - i for i in range(1, e + 1)]           # r-1, ..., r-e
        I = max(max(sec) - 2, 1)
        finos = {i: sum(1 for t in tams if t >= i + 1) for i in range(1, I + 1)}
        taus = [1]*f + [2]*g if patron == "dc" else [2]*g + [1]*f
        key = (n, K, tuple(sec), tuple(taus), tuple(sorted(finos.items())))
        if key in vistos:
            continue
        vistos.add(key)
        k = len(taus)
        tabla, why = resolver(n, K, sec, taus, nacimientos=tuple(range(1, k + 1)), tl=30, finos=finos)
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
        C[why if why in ("ok", "infactible", "tiempo") else "otro:" + why[:30]] += 1
        if why != "ok":
            print(json.dumps({"pts": sorted(pts), "rectas": [sorted(L) for L in lines if len(L) > 2], "w": [w[p] for p in sorted(pts)],
                              "L0": sorted(L0), "n": n, "K": K, "sec": sec, "taus": taus, "res": why}), file=out, flush=True)
print(dict(C), file=out, flush=True)
print(patron, dict(C))
