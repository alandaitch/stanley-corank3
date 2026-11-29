# Experimento 9: qué nacimientos hacen falta en el patrón invertido.
#   V0: sin nacimientos. V1: sólo nacen ladrillos de tamaño dos (una etiqueta).
#   V2: nacen ladrillos de hasta dos etiquetas. VI: sólo nacen en el primer piso fino. VT: todo.
import sys, json, random
from base import *
from ladrillos import resolver, armar, disponer
from collections import Counter
semilla, cuantos, nmin, nmax, patron = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
rng = random.Random(semilla)
cats = {m: catalogo(m) for m in (6, 7, 8, 9)}
C = {v: Counter() for v in ("V0", "V1", "V2", "VI", "VT")}; vistos = set(); c = 0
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
        k = len(taus)
        todos = tuple(range(1, k + 1))
        inter = (1, g + 1) if (patron == "inv" and f > 0 and g > 0) else (1, f + 1) if (f > 0 and g > 0) else (1,)
        for v, kw in (("V0", dict(nacimientos=(1,))), ("V1", dict(nacimientos=todos, niveles_nac=1)),
                      ("V2", dict(nacimientos=todos, niveles_nac=2)), ("VI", dict(nacimientos=inter)), ("VT", dict(nacimientos=todos))):
            tabla, why = resolver(n, K, sec, taus, tl=30, **kw)
            if tabla is not None:
                try:
                    fl = disponer(n, K, taus, armar(tabla))
                    ok = all(len(comp) >= 2 for _, comp in fl) and all(nested_ok(fl[i][1], fl[i+1][1], fl[i+1][0]) for i in range(len(fl) - 1))
                    why = check_ideal(stack_ideal(fl), hh)[1] if ok else "mal armado"
                except AssertionError as e:
                    why = "armado: %s" % (e,)
            C[v][why if why in ("ok", "infactible", "tiempo") else "otro"] += 1
for v in C:
    print(patron, v, dict(C[v]))
