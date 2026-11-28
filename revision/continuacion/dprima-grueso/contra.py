# Tarea 2: los tres contraejemplos a la Conjetura 10.4 (índices 70, 97 y 147 del catálogo de 9 puntos).
# Geometría reconstruida desde el catálogo, h por dos métodos, regla M con dos buscadores exactos,
# y todos los patrones de espesor con ambos buscadores. Cada pila hallada se verifica contra h.
import pickle, json, sys, time
from geo import Esp, h_dual, h_fuerza, datos
from pve import buscar_milp, buscar_dfs, ideal, verificar, patrones, ventanas_ok

cat = pickle.load(open("../../../catalog3_9.pkl", "rb"))
casos = [(70, [0, 1, 2, 3]), (97, [0, 1, 2, 3]), (147, [0, 1, 2, 4])]
for gi, dob in casos:
    B = [list(b) for b in cat[9][gi]]
    w = [2 if p in dob else 1 for p in range(9)]
    E = Esp(9, B, w)
    D = datos(E); n, K, H, sec = D["n"], D["K"], D["H"], D["sec"]
    h = h_dual(E); hf = h_fuerza(E)
    print(json.dumps({"indice": gi, "rectas3": sorted(sorted(b) for b in B), "dobles": dob, "n": n, "K": K,
                      "bp": D["bp"], "sigma": D["sigma"], "sec": sec, "h": h, "h_fuerza_igual": h == hf}))
    g = (H - 1) // 2 if H % 2 else (H // 2 if D["sigma"] == 0 else H // 2 - 1)
    pM = tuple([2] * g + [1] * (H - 2 * g))
    r1, _ = buscar_milp(n, K, sec, pM, tl=300)
    r2, _ = buscar_dfs(n, K, sec, pM)
    print("  regla M", pM, "milp:", r1, "dfs:", r2)
    pMa = tuple([1] * (H - 2 * g) + [2] * g)
    tab = {}
    for p in patrones(H):
        a, pa = buscar_milp(n, K, sec, p, tl=120)
        b, pb = buscar_dfs(n, K, sec, p)
        okv = None
        for pis in (pa, pb):
            if pis is not None:
                v = verificar(ideal(n, pis), h)[1]
                okv = v if okv in (None, "ok") else okv
                assert ventanas_ok(n, pis)
        tab[p] = (a, b, okv)
    acuerdo = all(a == b for a, b, _ in tab.values())
    fact = [p for p, (a, b, v) in tab.items() if a == "ok"]
    print("  patrones:", len(tab), "factibles:", len(fact), "acuerdo milp/dfs:", acuerdo,
          "verificados:", all(tab[p][2] == "ok" for p in fact))
    print("  (1,1,1,1,1,2,2):", tab[(1, 1, 1, 1, 1, 2, 2)], " M-arriba", pMa, tab[pMa])
    print("  ejemplo:", buscar_dfs(n, K, sec, (1, 1, 1, 1, 1, 2, 2))[1])
    gfondo = sorted({sum(1 for t in p if t == 2) for p in fact if all(p[i] == 2 for i in range(sum(1 for t in p if t == 2)))})
    print("  g factibles con gruesos al fondo:", gfondo)
