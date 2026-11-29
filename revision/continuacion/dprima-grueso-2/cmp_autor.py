# Comparación de control: D' propio contra el D' del autor (sólo lectura, no es la verificación final).
import sys, pickle, itertools, json
from collections import Counter
from dp2 import dprima, pisos_finos, chequeo_fino
sys.path.insert(0, "../../../avances-2026-11-28/pesos-uno-y-dos")
from dprima import dprime_chains
def lineas(m, trip):
    L = [frozenset(x) for x in trip]; cub = set()
    for x in L:
        for a, b in itertools.combinations(sorted(x), 2): cub.add((a, b))
    for a, b in itertools.combinations(range(m), 2):
        if (a, b) not in cub: L.append(frozenset((a, b)))
    return L
cat = pickle.load(open("../../../catalog3_10.pkl", "rb"))
st = Counter()
for m in range(4, 11):
    for trip in cat[m]:
        L = lineas(m, trip)
        if any(len(y) == m for y in L): continue
        big = max(len(y) for y in L)
        for L0 in [y for y in L if len(y) == big][:2]:
            tam = [len(y) for y in L if y != L0]
            sec = [t for t in tam if t >= 3]
            a, _ = dprime_chains(m, big, sec)
            for var in ("recorte", "literal"):
                b = dprima(m, big, tam, var)
                st[var + (" igual" if a == b else " distinto")] += 1
                if b is not None:
                    for o in (False, True):
                        fl = pisos_finos(m, big, b, o)
                        st[var + " fino ok" if chequeo_fino(m, big, tam, fl) else var + " fino MAL"] += 1
print(json.dumps(st))
