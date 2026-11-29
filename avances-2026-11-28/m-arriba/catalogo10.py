# Catálogo de 10 puntos con pesos 1 y 2: perfiles distintos y control con los algoritmos explícitos.
# Uso: catalogo10.py perfiles            -> calcula los perfiles distintos y los guarda (pickle)
#      catalogo10.py control a b          -> corre los métodos numéricos sobre los perfiles a..b (orden barajado fijo)
# Métodos: D' fino (si b' >= 0), arena, bloques, otra terminal. Cada pila se verifica contra h.
import sys, json, pickle, random, itertools
import numpy as np
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")

if sys.argv[1] == "perfiles":
    from perfiles import lineas
    cat = pickle.load(open("../../catalog3_10.pkl", "rb")); m = 10
    W = np.array([[1 + ((bits >> p) & 1) for p in range(m)] for bits in range(1 << m)], dtype=np.int16)
    vistos = set(); total = 0
    for trip in cat[m]:
        Ls = lineas(m, trip)
        if any(len(x) == m for x in Ls): continue
        A = np.zeros((len(Ls), m), dtype=np.int16)
        for i, L in enumerate(Ls):
            for p in L: A[i, p] = 1
        M = W @ A.T                                  # masas: 1024 x rectas
        M = -np.sort(-M, axis=1)
        nn = W.sum(axis=1)
        for r in range(M.shape[0]):
            row = M[r]; total += 1
            vistos.add((int(nn[r]), int(row[0]), tuple(int(v) for v in row[1:] if v >= 3)))
    P = sorted(vistos)
    pickle.dump(P, open("perfiles_10.pkl", "wb"))
    print(json.dumps({"instancias": total, "perfiles distintos": len(P)}))
    open("catalogo10_perfiles.log", "w").write(json.dumps({"instancias": total, "perfiles distintos": len(P)}) + "\n")
else:
    from nucleo import check_ideal, stack_ideal, target_from_hist
    from perfiles import bprima
    from control_final import resolver
    from control_todo import pila_fina
    from collections import Counter
    a, b = int(sys.argv[2]), int(sys.argv[3])
    P = pickle.load(open("perfiles_10.pkl", "rb")); random.Random(10).shuffle(P)
    st = Counter(); pend = []
    for n, K, sec in P[a:b]:
        sec = list(sec); bp = bprima(n, K, sec); clase = "b'<0" if bp < 0 else "b'>=0"
        st[clase] += 1
        pisos = pila_fina(n, K, sec) if bp >= 0 else None
        if pisos is not None and check_ideal(stack_ideal(pisos), target_from_hist(n, sec + [K]))[0]:
            st[clase + ": fina"] += 1; continue
        try: metodo, pisos = resolver(n, K, sec, None)
        except Exception as e: metodo, pisos = None, None
        st["%s: %s" % (clase, metodo or "falla")] += 1
        if metodo is None: pend.append((n, K, sec, bp))
    print(json.dumps(st, sort_keys=True)); out = open("catalogo10_control_%d_%d.log" % (a, b), "w")
    print(json.dumps(st, sort_keys=True), file=out)
    for p in pend: print("pendiente", json.dumps(p), file=out)
    print(len(pend), "pendientes")
