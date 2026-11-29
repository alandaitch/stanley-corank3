# Testigos de las versiones falsas de la Conjetura 10.2, con D' propio.
import ast, json, sys
from collections import Counter
from t_conj import lineas_todas, evaluar, COMB
txt = open("../../../avances-2026-11-28/dprima-grueso/colas_psi.log").read().splitlines()[-1]
tes_autor = ast.literal_eval(txt)
for (m, L, L0, u0, A, obj, rs) in tes_autor:
    Ls = lineas_todas(m, [y for y in L])
    st = Counter(); tes = []
    evaluar(m, Ls, frozenset(L0), st, tes, "psi autor", combos=[("recorte", False, "primera"), ("recorte", True, "primera")])
    print("autor:", m, "u0", u0, "A", A, "obj", obj)
    print(" propio:", json.dumps({k: v for k, v in st.items() if "FALLA" in k}))
    print(" ", [ (t["c"], t["u0"], t["A"], t["obj"]) for t in tes if t["c"] == "psi"][:4])
# Fano
L = lineas_todas(7, [[0,1,6],[0,2,5],[0,3,4],[1,2,4],[1,3,5],[2,3,6],[4,5,6]])
st = Counter(); tes = []
evaluar(7, L, frozenset([0,1,6]), st, tes, "Fano", combos=COMB)
print("Fano:", [(t["c"], t["key"], t["u0"], t["A"], t["obj"]) for t in tes if t["c"] == "sin bext"][:2])
print("Fano niveles:", [(t["key"], t["rs"], t["bext"]) for t in tes if t["c"] == "niveles"][:1])
