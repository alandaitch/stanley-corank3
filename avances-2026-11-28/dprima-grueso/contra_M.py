# Contraejemplos a la regla M (Conjetura 10.4) en el catálogo de 9 puntos.
# Para cada perfil: geometría real, h desde la geometría, inviabilidad de la regla M por conteo,
# y búsqueda de patrones de espesor que sí funcionan (MILP del autor anterior y modelo de filas).
import sys, json, pickle, itertools
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, check_ideal, stack_ideal, target_h, brute_h
from pilas_milp import solve_stack
from perfiles import lineas, perfil, bprima
from filas import resolver, columnas, pisos
cat = pickle.load(open("../../catalog3_9.pkl", "rb"))
def patrones(H):
    if H == 0: yield []; return
    for t in (1, 2):
        if t <= H:
            for p in patrones(H - t): yield [t] + p
for m, gi, bits in [(9, 70, 15), (9, 97, 15), (9, 147, 23)]:
    L = lineas(m, cat[m][gi]); w = [1 + ((bits >> p) & 1) for p in range(m)]
    G = Geo(range(m), [set(x) for x in L], {p: w[p] for p in range(m)})
    n, K, sec = perfil(L, w); h = target_h(G)
    assert h == brute_h(G)
    dob = [p for p in range(m) if w[p] == 2]
    print("geometria", m, gi, "dobles", dob, "rectas>=3", [sorted(x) for x in L if len(x) >= 3])
    print(" perfil n=%d K=%d b'=%d" % (n, K, bprima(n, K, sec)), "h", h)
    H = n - K; g = H // 2
    ft = {i: 0 for i in range(H)}
    for i in range(g): ft[2*i] = 1
    fl, why = solve_stack(n, K, sec, thick=True, time_limit=120, fixed_tau=ft)
    print(" regla M (g=%d):" % g, why)
    buenos = []
    for p in patrones(H):
        niv, r = resolver(n, K, sec, p, tl=10)
        if niv is not None:
            fl = pisos(p, columnas(niv)); ok = check_ideal(stack_ideal(fl), h)[1]
            buenos.append((p, ok))
    print(" patrones con partición de filas:", len(buenos), "de", sum(1 for _ in patrones(H)))
    for p, ok in buenos[:6]: print("   ", p, ok)
    fl, why = solve_stack(n, K, sec, thick=True, time_limit=120)
    print(" MILP con espesores libres:", why, fl, fl and check_ideal(stack_ideal(fl), h)[1])
