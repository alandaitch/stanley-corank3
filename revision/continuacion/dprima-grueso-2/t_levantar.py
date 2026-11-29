# Levanta un testigo de la Conjetura 10.2 a una N real: agrega u0 unidades a L0' y les da
# emparejamientos disjuntos de X con rectas de dos puntos de S' que no cortan L0' (secantes de masa 5).
# Luego mide el criterio del Teorema 9.1 (D' propio, ambas reglas) y el de 10.7, y verifica ideales.
import sys, json
import networkx as nx
from collections import Counter
from geo import Esp, h_dual
from pve import ideal, verificar
from t_conj import lineas_todas
from t_teo import datos, instancia, colas
from dp2 import dprima, pisos_finos

def levantar(m, bloques, L0p, u0):
    L = lineas_todas(m, bloques); L0p = set(L0p)
    G = nx.Graph()
    for y in L:
        if len(y) == 2 and not (y & L0p): G.add_edge(*sorted(y))
    U = list(range(m, m + u0)); bl = [sorted(y) for y in L if len(y) >= 3 and set(y) != L0p]
    bl.append(sorted(L0p) + U)
    for u in U:
        M = nx.max_weight_matching(G, maxcardinality=True)
        for a, b in M:
            bl.append([u, a, b]); G.remove_edge(a, b)
    E = Esp(m + u0, bl, [2] * m + [1] * u0)
    L0 = next(y for y in E.lines if y == frozenset(sorted(L0p) + U))
    return E, L0

def informe(E, L0, verif=True):
    d = datos(E, L0); u0 = d["u0"]; x = d["x"]; a0 = d["a0"]
    tam = [len(T) for T in d["traz"]]
    out = dict(n=E.n, u0=u0, x=x, E=d["E"], cotas=dict(B=sum(min(u0, i) for i in range(x)), C=u0 * (x // 2), b2ext=d["b2ext"]))
    ch = dprima(x + a0, a0, tam)
    for o in (False, True):
        out[f"crit91_orden{int(o)}"] = sum(min(a, u0) for a in colas(pisos_finos(x + a0, a0, ch, o)))
    st = Counter(); tes = []
    instancia(E, L0, st, tes)
    out["control"] = {k: v for k, v in st.items() if k.startswith(("hip", "10.7", "10.5", "10.8"))}
    return out

if __name__ == "__main__":
    t = json.loads(open(sys.argv[1]).read().splitlines()[int(sys.argv[2])])
    for u0 in map(int, sys.argv[3].split(",")):
        E, L0 = levantar(t["m"], t["L"], t["L0"], u0)
        print(json.dumps(informe(E, L0)))
