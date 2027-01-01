# Busca filas insertables (en profundidad) en los nucleos de nucleos_triples.json con k <= kmax que tienen alguna fusion triple.
import json, os, sys, time
import insertable_dfs as D
from insertable import CLASES
AQUI = os.path.dirname(os.path.abspath(__file__))
kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
nucs = json.load(open(os.path.join(AQUI, "nucleos_triples.json")))
for n in nucs:
    if n["k"] > kmax or (n["a"], n["b"]) == (2, 2): continue
    CLASES[n["nombre"]] = (n["k"], [tuple(tuple(l) for l in g) for g in n["fusiones"]])
    t0 = time.time()
    r = D.correr(n["nombre"], True, log=lambda s: (print(s), sys.stdout.flush()) if not s.startswith("...") else None)
    json.dump(r, open(os.path.join(AQUI, "filas_%s_na.json" % n["nombre"]), "w"))
print("FIN correr_triples kmax", kmax)
