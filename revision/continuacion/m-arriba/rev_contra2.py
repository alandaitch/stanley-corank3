# Revisión: contraejemplo nuevo a la Conjetura P↑ (a0 = 1, u0 = 7, x = 7, n = 23, en PG(2,7)).
# 1) datos y búsqueda exacta de sistema de pistas (propia);
# 2) pila toda gruesa con el MILP de PU (oráculo externo, sólo lectura), verificada con el verificador propio.
import sys, os, json
from geo import pg, restringir, vector_h, verificar_pve, control_espacio
from pistas_rev import datos, R, algoritmo_H, Falla
from exacto import existe_sistema
AQUI = os.path.dirname(os.path.abspath(__file__))
q = 7; P, lines = pg(q)
pts = [0, 47, 51, 9, 29, 18, 27, 38, 53, 35, 3, 48, 22, 56, 41]
U = [0, 9, 18, 27, 29, 47, 51]; L0p = [0, 9, 18, 27, 29, 38, 47, 51]
Ls = restringir(pts, lines); w = {p: 2 for p in pts}; w.update({u: 1 for u in U})
L0 = [L for L in Ls if set(L0p) <= L][0]
D = datos(pts, Ls, w, L0)
out = dict(coordenadas={str(p): P[p] for p in pts}, unidades=[P[u] for u in U], x=D["x"], a0=D["a0"], u0=D["u0"],
           n=D["n"], K=D["K"], RU=[sum(R(m, c) for m in D["haces"].values()) for c in range(1, 4)],
           RE=[R(D["E"], c) for c in range(1, 3)], espacio_lineal=control_espacio(pts, Ls),
           masas_sec=sorted((sum(w[p] for p in L) for L in Ls if L != L0), reverse=True))
out["sistema_exacto"] = existe_sistema(D, tiempo=300)[0]
try:
    algoritmo_H(D); out["algoritmo_H"] = "termina"
except Falla as e:
    out["algoritmo_H"] = "falla: " + str(e)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "avances-2026-11-28", "pesos-uno-y-dos"))
from pilas_milp import solve_stack
sec = [m for m in out["masas_sec"] if m >= 3]
H = D["n"] - D["K"]; ft = {h: (1 if h % 2 == 0 else 0) for h in range(H)}
fl, why = solve_stack(D["n"], D["K"], sec, thick=True, time_limit=600, fixed_tau=ft)
if fl is None:
    out["pila_gruesa_milp"] = str(why)
else:
    pis = [(int(t), [int(v) for v in c]) for t, c in fl]
    out["pila_gruesa_milp"] = pis
    out["verificador_propio"] = verificar_pve(pis, vector_h(pts, Ls, w), D["n"])
print(json.dumps(out))
