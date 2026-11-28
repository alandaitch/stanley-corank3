"""Experimento 14: reducir los pesos de una falla de la regla R conservando la falla.
Descenso voraz: baja un peso (en 1 o a la mitad) si R sigue fallando. Minimiza la masa n.
Uso: python3 exp_reducir_r.py 'rectas' 'pesos'
"""
import json
import random
import sys

from exp_ordenes import ordenes
from geom import Geo
from pilas import Buscador

big = json.loads(sys.argv[1])
a = json.loads(sys.argv[2])
m = 1 + max(max(L) for L in big)


def r_falla(a):
    g = Geo(m, big, a)
    return not any(Buscador(g, rc="fijo", orden=list(o)).resolver() is not None
                   for o in ordenes(g, "lxdesc", random.Random(0)))


assert r_falla(a)
mejoro = True
while mejoro:
    mejoro = False
    for i in sorted(range(m), key=lambda i: -a[i]):
        for nuevo in (a[i] // 2, a[i] - 1):
            if nuevo >= 1 and nuevo < a[i]:
                b = list(a)
                b[i] = nuevo
                if r_falla(b):
                    a = b
                    mejoro = True
                    break
print(json.dumps(dict(rectas=big, pesos=a, n=sum(a), A=Buscador(Geo(m, big, a)).resolver() is not None)))
