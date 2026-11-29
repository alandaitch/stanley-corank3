# Experimento 5: sistemas de ladrillos sin nacimientos (ILP chico) para tres patrones.
#   dc: finos abajo (uno por unidad exterior), gruesos arriba.
#   inv: gruesos abajo, finos arriba.
#   ma: regla M arriba (máximo de gruesos, finos abajo), recta terminal de masa máxima.
# Toda recta terminal en dc e inv. Cada pila se verifica contra h.
import sys, json, random, time
from base import *
from ladrillos import resolver, armar, disponer
semilla, cuantos, nmin, nmax, patron = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
nac_modo = sys.argv[6] if len(sys.argv) > 6 else "1"
rng = random.Random(semilla)
out = open("exp5_%s_%s_%d.log" % (patron, nac_modo, semilla), "w")
cats = {m: catalogo(m) for m in (6, 7, 8, 9)}
vistos = {}
from collections import Counter
C = Counter()
c = 0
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
    masa = lambda L: sum(w[p] for p in L)
    cand = lines if patron != "ma" else [max(lines, key=masa)]
    for L0 in cand:
        n, K, sec = perfil(lines, w, L0)
        f = sum(1 for p in pts if w[p] == 1 and p not in L0)
        g = sum(1 for p in pts if w[p] == 2 and p not in L0)
        if f + g == 0:
            continue
        if patron == "dc":
            taus = [1]*f + [2]*g
        elif patron == "inv":
            taus = [2]*g + [1]*f
        else:
            H = n - K
            from math import comb
            tau_ = lambda x: (x//2)*(x//2 - 1) if x % 2 == 0 else (x//2)**2
            hgr = H//2
            sg = 2*(sum(n - 2*j for j in range(1, hgr + 1)) - sum(tau_(x) for x in sec))
            gg = H//2 if (H % 2 == 1 or sg == 0) else H//2 - 1
            taus = [1]*(H - 2*gg) + [2]*gg
        key = (n, K, tuple(sec), tuple(taus))
        if key in vistos:
            continue
        k = len(taus)
        nac = (1,) if nac_modo == "1" else tuple(range(1, k + 1))
        tabla, why = resolver(n, K, sec, taus, nacimientos=nac, tl=30)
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
        C[why if why in ("ok", "infactible", "piso de una parte", "tiempo", "no anidado") else "otro"] += 1
        if why != "ok":
            print(json.dumps({"pts": sorted(pts), "rectas": [sorted(L) for L in lines if len(L) > 2], "w": [w[p] for p in sorted(pts)],
                              "L0": sorted(L0), "n": n, "K": K, "sec": sec, "taus": taus, "res": why}), file=out, flush=True)
print(dict(C), file=out, flush=True)
print(patron, nac_modo, dict(C))
