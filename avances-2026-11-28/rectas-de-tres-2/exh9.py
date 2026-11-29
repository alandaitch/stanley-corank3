"""Experimento E1: catalogo completo de 9 puntos, primer centro libre, modelo de dominancia.

Para cada geometria con rectas de 3 puntos como maximo y cada orden de rangos:
prueba primero Pa (o A y B); si falla, prueba los demas primeros centros.
Registra los ordenes sin pila para ningun primer centro (candidatos a contraejemplo de T3 casi igual)
y los que agotan el tope de nodos.
Uso: python3 exh9.py m parte partes [tope]
"""
import itertools
import json
import os
import sys
import time

from dominio import AQUI, Limite, orden_r1_rangos, pila_dom, pisos_de_orden, tabla_rectas
sys.path.insert(0, os.path.join(AQUI, "..", "estrategia"))
from geom import catalogo  # noqa: E402
from nucleo import rango3  # noqa: E402


def main():
    m, parte, partes = map(int, sys.argv[1:4])
    tope = int(sys.argv[4]) if len(sys.argv) > 4 else 200000
    geos = [[tuple(L) for L in b] for b in catalogo(m) if all(len(L) <= 3 for L in b) and rango3(m, b)]
    r = {"m": m, "parte": parte, "partes": partes, "geometrias": 0, "ordenes": 0, "pa_ok": 0,
         "pa_falla": 0, "libre_ok": 0, "sin_centro": [], "limites": [], "rango_que_sirve": [0] * m}
    nombre = os.path.join(AQUI, "registros", "exh9_%d_%d_%d.json" % (m, parte, partes))
    t0 = time.time()
    for gi, R in enumerate(geos):
        if gi % partes != parte:
            continue
        r["geometrias"] += 1
        otros = tabla_rectas(m, R)
        for perm in itertools.permutations(range(m)):
            rango = list(perm)
            r["ordenes"] += 1
            pr = sorted(range(m), key=lambda x: rango[x])
            h1, h2 = pr[0], pr[1]
            pa = [otros[h1][h2][0]] if otros[h1][h2] else [h1, h2]
            resto = [p for p in sorted(range(m), key=lambda x: -rango[x]) if p not in pa]
            ok = None
            lim = False
            for p1 in pa + resto:
                try:
                    if pila_dom(pisos_de_orden(m, R, orden_r1_rangos(m, R, rango, p1)), rango, tope) is not None:
                        ok = p1
                        break
                except Limite:
                    lim = True
            if ok is not None and ok in pa:
                r["pa_ok"] += 1
            else:
                r["pa_falla"] += 1
            if ok is not None:
                r["libre_ok"] += 1
                r["rango_que_sirve"][rango[ok]] += 1
            elif lim:
                r["limites"].append({"geo": gi, "rectas": R, "rango": rango})
            else:
                r["sin_centro"].append({"geo": gi, "rectas": R, "rango": rango})
                print("SIN CENTRO", gi, R, rango, flush=True)
        r["seg"] = round(time.time() - t0, 1)
        json.dump(r, open(nombre, "w"))
        print("geo", gi, "hecha", r["ordenes"], r["seg"], flush=True)
    json.dump(r, open(nombre, "w"), indent=1)
    print({k: (len(v) if isinstance(v, list) and k in ("sin_centro", "limites") else v) for k, v in r.items()})


if __name__ == "__main__":
    main()
