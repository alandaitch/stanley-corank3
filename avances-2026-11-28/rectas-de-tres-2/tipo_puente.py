"""Experimento E6: puente del regimen casi igual al general.

Para un orden de rangos y un primer centro p1:
- pares D: pares (orden inferior, orden superior) anidados por dominancia;
- pares G: pares anidados en todas las muestras de pesos generales con ese orden.
Mide: (1) la primera pila D hallada, ¿anida con todos los pesos generales?
(2) ¿existe una pila con pares en D y en G a la vez?
(3) ¿existe una pila con pares en G (tipo comun general)?
Uso: python3 tipo_puente.py geometria permutaciones muestras semilla
"""
import itertools
import json
import os
import random
import sys

from dominio import AQUI, orden_r1_rangos, pila_dom, pisos_de_orden, prefijos, superiores_dom
from vivos import geometrias
from tipo_comun import hay_pila, pares_validos
from tipo_general import valores


def pares_dom(P, rango):
    out = []
    for s in range(len(P) - 1):
        bl, bl2, q = P[s][1], P[s + 1][1], P[s + 1][0]
        S = set()
        for o in itertools.permutations(range(len(bl))):
            pref = dict(prefijos([bl[i] for i in o]))
            for o2 in superiores_dom(bl2, pref, q, rango):
                S.add((o, o2))
        out.append(S)
    return out


def main():
    nom, nperm, nmues, sem = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rng = random.Random(sem)
    m, R = geometrias(nom, rng)
    c = {"permutaciones": 0, "pares_p1": 0, "D_primera_general": 0, "D_y_G": 0, "G": 0,
         "perm_con_D_y_G": 0, "perm_con_G": 0, "perm_con_D": 0}
    for it in range(nperm):
        rango = list(range(m))
        rng.shuffle(rango)
        mues = [valores(m, rng)[0] for _ in range(nmues)]
        hayDG = hayG = hayD = False
        for p1 in range(m):
            P = pisos_de_orden(m, R, orden_r1_rangos(m, R, rango, p1))
            pd = pila_dom(P, rango)
            inter = None
            for v in mues:
                a = [v[rango[x]] for x in range(m)]
                pv = pares_validos(a, P)
                inter = pv if inter is None else [x & y for x, y in zip(inter, pv)]
            c["pares_p1"] += 1
            if pd is not None:
                hayD = True
                ok = all((pd[s], pd[s + 1]) in inter[s] for s in range(len(P) - 1))
                c["D_primera_general"] += ok
                dg = [x & y for x, y in zip(inter, pares_dom(P, rango))]
                if hay_pila(dg, P):
                    c["D_y_G"] += 1
                    hayDG = True
            if hay_pila(inter, P):
                c["G"] += 1
                hayG = True
        c["permutaciones"] += 1
        c["perm_con_D_y_G"] += hayDG
        c["perm_con_G"] += hayG
        c["perm_con_D"] += hayD
        if not hayG:
            print("SIN TIPO COMUN", rango, flush=True)
    json.dump(c, open(os.path.join(AQUI, "registros", "tipo_puente_%s_%d.json" % (nom, sem)), "w"), indent=1)
    print(nom, c)


if __name__ == "__main__":
    main()
