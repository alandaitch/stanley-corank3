# Nucleos con camaras sin fila insertable: probar el nucleo ampliado con un punto privado (el punto k).
# Si toda camara del nucleo ampliado tiene fila insertable, el caso "nucleo mas al menos un punto privado" queda cubierto por NUC.
import json, os, sys
import insertable_dfs as D
from insertable import CLASES
AQUI = os.path.dirname(os.path.abspath(__file__))
nucs = {n["nombre"]: n for n in json.load(open(os.path.join(AQUI, "nucleos_triples.json")))}
for nm in sys.argv[1:]:
    n = nucs[nm]
    nombre = nm + "_mas1"
    CLASES[nombre] = (n["k"] + 1, [tuple(tuple(l) for l in g) for g in n["fusiones"]])
    r = D.correr(nombre, True, log=lambda s: (print(s), sys.stdout.flush()) if not s.startswith("...") else None)
    json.dump(r, open(os.path.join(AQUI, "filas_%s_na.json" % nombre), "w"))
print("FIN correr_ampliados")
