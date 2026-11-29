"""Segundo programa sobre los 840 representantes de AG(2,3): cuenta los que tienen certificado de una hoja."""
import json
import os
import sys

import segundo_unif as S
from vivos import geometrias
from unif_ag23_orbitas import reps

AQUI = os.path.dirname(os.path.abspath(__file__))
m, R = geometrias("ag23")
G = S.Geometria(m, R)
con = [r for r in reps if any(S.vivos(S.pisos(G, r, p), r) for p in range(m))]
res = {"representantes": len(reps), "con_certificado_una_hoja": len(con)}
json.dump(res, open(os.path.join(AQUI, "registros", "segundo_ag23.json"), "w"), indent=1)
print(res)
